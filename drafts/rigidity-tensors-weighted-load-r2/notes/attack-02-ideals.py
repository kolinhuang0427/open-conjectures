"""Optimize the equality coefficient problem by recursively updating legal ideals.

Run with .venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-ideals.py 15
See attack-02.md for validity of the recurrence and pruning. This implementation
does not build the intersection closure. Shares labeling and witness checking.
"""
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from time import process_time
import sys
_h=run_path(str(Path(__file__).with_name('attack-02-bound.py')))
next_candidates,break_twins,now,verify,seed,complete=(
    _h[k] for k in ('next_candidates','break_twins','now','verify','seed','complete'))

@lru_cache(None)
def gain(d,a,b):
    # Largest possible additional positive mass. Use only for d<=6.
    if d==0: return 0
    return max(b+gain(d-1,a+b,b),gain(d-1,a,b+a))

def solve(k):
    start=process_time()
    winner=seed(k)
    best=verify(winner)
    calls=[0]*k
    elapsed=cuts=0
    print(now(),'admissible ideals k',k,'seed',best,winner)
    def branch(legal,chain,P,B,twins):
        nonlocal best,winner,elapsed,cuts
        n=len(chain)
        d=k-1-n
        calls[n]+=1
        elapsed+=1
        if not elapsed%1000000:
            print(now(),'cpu',round(process_time()-start,2),'visits',elapsed,'cuts',cuts,'best',best)
        bit=1<<n
        lastp,lastc=chain[-1] if n else (0,1)
        if d<=6:
            a=max(legal.values())
            b=1-min(legal.values())
            if 2*(P+gain(d,a,b))<=best and 2*(B+gain(d,b,a))-1<=best:
                cuts+=1
                return
        for pred in next_candidates(tuple(legal),twins,lastp):
            subtotal=legal[pred]
            base=None
            for c in (-subtotal,1-subtotal):
                if not c or (pred==lastp and c<lastc): continue
                p,e=(P+c,B) if c>0 else (P,B-c)
                if d==1:
                    bound=max(2*p,2*e-1)
                    if bound>best:
                        winner=complete(chain+((pred,c),))
                        best=verify(winner)
                        assert best==bound
                        print(now(),'new best',best,winner)
                        if best>k*k: raise SystemExit("REFUTATION CANDIDATE")
                    else: cuts+=1
                    continue
                if d<=6:
                    x,y=(a+c,b) if c>0 else (a,b-c)
                    if 2*(p+gain(d-1,x,y))<=best and 2*(e+gain(d-1,y,x))-1<=best:
                        cuts+=1
                        continue
                if base is None:
                    # Previously legal A may omit the new point exactly if its
                    # intersection with pred is legal AND has Boolean mass.
                    base={A:v for A,v in legal.items() if legal.get(A&pred) in (0,1)}
                    # It may include the new point exactly if pred is contained.
                    more=[(A|bit,v) for A,v in legal.items() if A&pred==pred]
                after=base.copy()
                after.update((A,v+c) for A,v in more)
                new_twins=break_twins(twins,pred,bit,n and (pred,c)==chain[-1])
                branch(after,chain+((pred,c),),p,e,new_twins)
    branch({0:0},(),0,1,())
    print(now(),'done cpu',round(process_time()-start,2),'visits',elapsed,'calls',calls,'cuts',cuts)
    assert verify(winner)==best
    print('max',k,best,'witness',winner)

if __name__=='__main__':
    solve(int(sys.argv[1]))
