"""Checks the tight profile arguments in 18. No inference from field sampling."""
from itertools import combinations, product


def partitions(indices, sizes):
    # Empty space after using the listed parts is the last (small) part.
    if not sizes:
        yield (indices,)
        return
    for part in combinations(indices,sizes[0]):
        left = tuple(i for i in indices if i not in part)
        for rest in partitions(left,sizes[1:]):
            if len(sizes)>1 and part>=rest[0]:
                continue
            yield (part,)+rest


def cross(p,q):
    return all(set(A).intersection(B) for A in p[:-1] for B in q[:-1])


def check(m,sizes):
    pts = tuple(range(m))
    fixed = next(partitions(pts,sizes))
    compatible = []
    count = 0
    for p in partitions(pts,sizes):
        count += 1
        if not cross(fixed,p):
            continue
        assert p[-1] == fixed[-1]
        assert all(len(set(A).intersection(B))==1 for A in fixed[:-1] for B in p[:-1])
        compatible.append(p)
    print("m, partitions, meeting fixed, bound on columns:",m,count,len(compatible),
          (m-len(fixed[-1])-1)//(sizes[0]-1))
    if m==5:
        assert len(compatible)==2 and cross(*compatible)
        # A removable pair must meet every pair in both of the other columns.
        choices = [x for x in combinations(pts,2)
                   if all(set(x).intersection(A) for p in compatible for A in p[:-1])]
        assert tuple(choices)==fixed[:-1]


def moments(p):
    # Enumerate all nonzero a,b,c with d=1. Singleton weight is forced.
    # Cross-check by direct moments without reduced formulas from note 18.
    n=0
    for u,v,w in product(range(2,p),repeat=3):
        cols=((1,1,u,u),(1,v,1,v),(1,w,w,1))
        functions=list(cols)+[tuple(x*y for x,y in zip(g,h))
                              for g,h in combinations(cols,2)]
        top=tuple(x*y*z for x,y,z in zip(*cols))
        def moment(g):
            return sum(x*y for x,y in zip(g,weights)) % p
        for a,b,c in product(range(1,p),repeat=3):
            weights=(a,b,c,1)
            if not sum(weights)%p or any(moment(g) for g in functions) or not moment(top):
                continue
            assert (a,b,c)==(1,1,1)
            assert (u,v,w)==(p-1,)*3
            n+=1
    print("prime, normalized solutions:",p,n)
    assert n==1


if __name__=="__main__":
    check(5,(2,2))
    check(11,(3,3,3))
    for p in (3,5,7,11):
        moments(p)
