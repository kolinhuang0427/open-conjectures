"""Exact optimization of variation for the equality-subclass polynomial.

Takes one terminal size, e.g. from the repository root
.venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-bound.py 13
The companion attack-02-posets.py is loaded for the same ideal and twin logic.
"""
from pathlib import Path
from time import process_time
from runpy import run_path
import sys
from itertools import combinations

_helpers=run_path(str(Path(__file__).with_name("attack-02-posets.py")))
next_ideals=_helpers["next_ideals"]
next_candidates=_helpers["next_candidates"]
break_twins=_helpers["break_twins"]
now=_helpers["now"]

def verify(chain):
    """Independent recheck of the resulting complete coefficient system."""
    k=len(chain)
    full=(1<<k)-1
    ideals=[p|(1<<i) for i,(p,c) in enumerate(chain)]
    assert all(c and 0<=p<(1<<i) for i,(p,c) in enumerate(chain))
    assert all(not (ideals[j]>>i&1) or ideals[j]&ideals[i]==ideals[i]
               for i in range(k) for j in range(k))
    for D in range(1<<k):
        common=full
        for i in range(k):
            if D>>i&1:
                common &= ideals[i]
        mass=sum(c for i,(_,c) in enumerate(chain) if common>>i&1)
        assert mass in (0,1)
    return sum(abs(c) for p,c in chain)

def complete(prefix):
    total=sum(c for p,c in prefix)
    return prefix+(((1<<len(prefix))-1,1-total if total<=0 else -total),)

def seed(k):
    """Use a linear set family with points of mass one and negative blocks."""
    assert k>=2
    if 9<=k<=12:
        pts=6
        blocks=['123','145','246','356','16'][:k-7]
    elif 13<=k<=14:
        pts=6
        blocks=['123','145','246','356','16','25','34'][:k-7]
    elif k>=15:
        pts=k-9+1
        blocks=['123','145','167','246','257','347','356']
    else:
        pts=k-1
        blocks=[]
    prefix=((0,1),)*pts+tuple((sum(1<<(int(a)-1) for a in b),-len(b)) for b in blocks)
    assert len(prefix)==k-1
    return complete(prefix)

def solve(limit):
    start=process_time()
    witness=seed(limit)
    best=verify(witness)
    calls=[0]*limit
    seen=pruned=0
    fib=[0,1]
    for _ in range(limit+1): fib.append(fib[-1]+fib[-2])
    print(now(),'branch and bound k',limit,'seed',best,witness)
    def rec(ideals,closed,chain,P,B,vs,twins):
        nonlocal best,witness,seen,pruned
        k=len(chain)
        left=limit-1-k
        calls[k]+=1
        seen+=1
        if not seen%1000000:
            print(now(),'cpu',round(process_time()-start,2),'visits',seen,
                  'bound cuts',pruned,'best',best,flush=True)
        bit=1<<k
        last_p,last_c=chain[-1] if k else (0,1)
        for pred in next_candidates(ideals,twins,last_p):
            subtotal=vs[pred]
            new=None
            for c in (-subtotal,1-subtotal):
                if not c or (pred==last_p and c<last_c): continue
                p,b=(P+c,B) if c>0 else (P,B-c)
                if left==1:
                    bound=max(2*p,2*b-1)
                elif left==2:
                    bound=2*(p+b)
                else:
                    bound=2*(fib[left]*max(p,b)+fib[left-1]*min(p,b))
                if bound<=best:
                    pruned+=1
                    continue
                if new is None:
                    # All previous intersections are valid, so rechecking
                    # duplicates here is harmless.
                    new={d&pred for d in closed}
                    if any(vs[x] not in (0,1) for x in new):
                        break
                next_chain=chain+((pred,c),)
                if left==1:
                    witness=complete(next_chain)
                    best=verify(witness)
                    assert best==bound
                    print(now(),'new best',best,witness)
                    if best>limit**2: raise SystemExit("REFUTATION CANDIDATE")
                    continue
                next_masks=next_ideals(ideals,pred,bit)
                next_vs=vs.copy()
                next_vs.update((m,vs[m^bit]+c) for m in next_masks[len(ideals):])
                next_twins=break_twins(twins,pred,bit,k and (pred,c)==chain[-1])
                rec(next_masks,closed|new|{pred|bit},next_chain,p,b,next_vs,next_twins)
    rec((0,),{0},(),0,1,{0:0},())
    assert verify(witness)==best
    print(now(),'done cpu',round(process_time()-start,2),'visits',seen,'calls',calls,'bound cuts',pruned)
    print('max',limit,best,'witness',witness)

if __name__=='__main__': solve(int(sys.argv[1]))
