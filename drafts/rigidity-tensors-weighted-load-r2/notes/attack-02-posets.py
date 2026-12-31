"""Enumerate equality constructions below limit and those at limit ending at a top.

Run from repository root with
.venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-posets.py 9

No isomorphism rejection except monotone ordering of (size of predecessor set,
bitset of predecessors, coefficient), which every poset admits by construction.
A terminal common top gate is optional. Counts are search nodes, not unlabeled
objects. See attack-02.md for the reduction. Uses one process and integer tests.
"""
from __future__ import annotations
import sys
from datetime import datetime,timezone
from time import process_time
from functools import lru_cache

def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')

@lru_cache(32768)
def next_ideals(ideals,cur,bit):
    return ideals+tuple(mask | bit for mask in ideals if mask & cur==cur)

def search(limit):
    start=process_time()
    counts=[0]*(limit+2)
    opt=[(0,()) for _ in counts]
    visits=0
    def record(abs_total,chain):
        k=len(chain)
        counts[k]+=1
        if abs_total>opt[k][0]:
            opt[k]=(abs_total,chain)
            if abs_total>k*k:
                print("REFUTATION CANDIDATE",k,opt[k],flush=True)
                raise SystemExit(1)
    def extend(ideal_masks,closed,chain,total,abs_total,vs):
        nonlocal visits
        visits+=1
        if not visits % 500000:
            print(now(), 'cpu', round(process_time()-start,2), 'visits',visits,
                  'best', [x for x,_ in opt], 'complete candidates',counts,flush=True)
        k=len(chain)
        if total in (0,1):
            record(abs_total,chain)
        # Best nonzero final coefficient joining all preceding gates.
        end=1-total if total<=0 else -total
        record(abs_total+abs(end),chain+(((1<<k)-1,end),))
        if k+1>=limit: return
        bit=1<<k
        last_p,last_c=chain[-1] if k else (0,1)
        last_size=last_p.bit_count()
        for pred in ideal_masks:
            if (pred.bit_count(),pred)<(last_size,last_p):
                continue
            # Intersection with every previous common downset is itself observed.
            new={d&pred for d in closed}.difference(closed)
            if any(vs[x] not in (0,1) for x in new):
                continue
            subtotal=vs[pred]
            for c in (-subtotal,1-subtotal):
                if not c or (pred==last_p and c<last_c):
                    continue
                next_closed=closed | new | {pred|bit}
                next_masks=next_ideals(ideal_masks,pred,bit) if k+2<limit else ()
                new_vs=vs+[v+c for v in vs] if k+2<limit else []
                extend(next_masks,next_closed,chain+((pred,c),),
                       total+c,abs_total+abs(c),new_vs)
    print(now(), 'maximum k',limit)
    extend((0,),{0},(),0,0,[0])
    print(now(),'done cpu',round(process_time()-start,2),'visits',visits)
    for k in range(1,limit+1):
        print(k,counts[k],opt[k])
    return opt

if __name__=='__main__':
    search(int(sys.argv[1]) if len(sys.argv)>1 else 9)
