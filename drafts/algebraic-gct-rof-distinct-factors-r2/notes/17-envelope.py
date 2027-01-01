"""Sorted profiles, run costs and comparison with the all-orders filter."""
from collections import Counter
from functools import cache


def flog(n, b):
    """Floor(log_b n), with n>=1,b>=2."""
    assert n >= 1 and b >= 2
    left, right = 0, 1 + (n.bit_length() - 1) // (b.bit_length() - 1)
    while right - left > 1:
        mid = (left + right) // 2
        if b**mid <= n:
            left = mid
        else:
            right = mid
    return left


def shrink(m, b):
    return (b - 1) * m // b


@cache
def all_cost(v):
    """Row budget needed to survive every permutation."""
    if not v:
        return 1
    return max((b * all_cost(v[:i] + v[i+1:]) + b - 2) // (b - 1)
               for i, b in enumerate(v) if i == 0 or b != v[i-1])


def weight(v, k):
    return sum(2*h + flog(k**(2*h), b) for b,h in Counter(v).items())

S=8192
W=[0,0]+[flog(1<<S,b) for b in range(2,36)]

@cache
def maxup(m,b,q):
    if m<=1 or b>q:
        return 0
    return max(maxup(m,b+1,q), W[b]+1+maxup(shrink(m,b),b,q))


def residual(m):
    axis=(m-1)*W[m]
    def visit(r,b,v,p):
        if p > axis:
            yield v
        if r==1:
            return
        for a in range(b,m+1):
            z=shrink(r,a)
            if p+W[a]+1+maxup(z,a,m)>axis:
                yield from visit(z,a,v+(a,),p+W[a]+1)
    yield from visit(m,2,(),0)

def h_b(m,b):
    h=0
    while m:
        m=shrink(m,b)
        if m:
            h+=1
    return h

def runseq(v):
    return tuple((a,count) for a,count in sorted(Counter(v).items()))


def dominates(u, v):
    if len(u)<len(v) or any(b>c for b,c in zip(u,v)):
        return False
    # Each equal run in v maps inside an equal run of u.
    return all(v[j-1]!=v[j] or u[j-1]==u[j] for j in range(1,len(v)))

def lower(v):
    return sum(W[x] for x in v)


def ceiling(v):
    return lower(v)+len(v)


def budget(u):
    r=1
    for b,h in runseq(u):
        r*=all_cost((b,)*h)
    return r


def convex(u, a, b):
    # Show u lies below max(a,b) for all z=2 lg(k)>=0.
    # Compare to 2len(a)-(number of runs - 1) + z slope(a).
    # Here the integer target is bounded below by its floor.
    def lowcost(v):
        return 2*len(v)+1-len(runseq(v))
    if lowcost(a)<2*len(u) or lower(b)<ceiling(u): return False
    if lower(a)>=ceiling(u) or lowcost(b)>=2*len(u): return True
    return ((lowcost(a)-2*len(u))*(lower(b)-ceiling(u))
            >= (2*len(u)-lowcost(b))*(ceiling(u)-lower(a)))



# Extra runs besides m repeated m-1 times. A tuple lists the widths in order.
EXTRA = {
    4: ((2,)*2,),
    5: ((2,)*2, (3,)*3),
    6: ((2,3,3),), 7: ((2,3,3),),
    8: ((2,)*3,), 9: ((2,)*3,), 10: ((2,)*3,),
    11: ((4,)*6, (2,)*3),  # second is redundant by log base change
    12: ((2,2,3,3),), 13: ((2,2,3,3),),
    16: ((2,)*4,), 17: ((2,)*4,),
}


def table(m):
    return ((m,)*(m-1),)+EXTRA.get(m,())


def direct(m, k):
    return max(weight(u, k) for u in table(m))


def uniform(m, k):
    val = [0] * (m+1)
    for n in range(2,m+1):
        val[n] = max(2*h + flog(k**(2*h), b) + val[n//a]
                     for a in range(2,n+1)
                     for b in range(2,a+1)
                     for h in (h_b(a,b),))
    return val[m]


def verify(m):
    # Exclude the diagonal from the comparison at m >= 18.
    if m >= 18:
        gap = (m-1)*W[m] - max(W[b]+1+maxup(shrink(m,b), b, m)
                                for b in range(2,m))
        assert gap >= 0
        return gap
    # Profiles pruned by residual() have sum of normalized slopes no larger
    # than the diagonal, certified by bounds of denominator S.
    candidates = tuple(residual(m))
    survivors = [v for v in candidates if all_cost(v) <= m]
    keep = table(m)
    for v in keep:
        assert all_cost(v) <= m
        assert budget(v) <= m
    for v in survivors:
        assert (any(dominates(u,v) for u in keep)
                or any(convex(v,a,b) for a in keep for b in keep)), (m,v)
    if m == 11:
        # If the quaternary profile is excluded, no mixed profile revives.
        rest = [u for u in keep if u != (4,)*6]
        for v in survivors:
            if v == (4,)*6:
                continue
            assert (any(dominates(u,v) for u in rest)
                    or any(convex(v,a,b) for a in rest for b in rest)), v
    return len(candidates),len(survivors)


if __name__ == "__main__":
    gaps = [verify(m) for m in range(18,36)]
    print("gaps at 18..35:", gaps)
    data = [verify(m) for m in range(2,18)]
    print("sorted and all-order candidates at 2..17:", data)
    print("total profiles:", tuple(map(sum,zip(*data))))
    for m in range(1,22):
        for k in (1,2,3,5,11,51,81,243,2**14,2**118):
            assert direct(m,k)==uniform(m,k)
    for m,k in [(3,2),(4,3),(5,81),(5,243),(6,51),(7,2**14),
                (10,873465),(11,2**80),(13,2**288),(14,2**118)]:
        u = direct(m,k)
        v = max((weight(t,k), t) for t in residual(m))
        print("m,k,all orders,sorted,sorted profile:",m,k,u,*v)
    assert W[7]+11*W[12] > 13*(W[14]+1)
    print("m=14 sorted-profile slope numerator gap:",
          W[7]+11*W[12]-13*(W[14]+1))
