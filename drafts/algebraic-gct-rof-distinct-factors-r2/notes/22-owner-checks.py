"""Owner checks for the first recalibration, separate from independent verification."""
from functools import cache
from itertools import product


@cache
def score(width, h, k):
    target = (width * k) ** (2 * h)
    lo, hi = 0, target.bit_length()
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if width**mid <= target:
            lo = mid
        else:
            hi = mid
    assert width**lo <= target < width**(lo+1)
    return lo


@cache
def length(a, b):
    """Compute a uniform run by inverting each step."""
    current, h = 1, 0
    while current <= a:
        current += -(-current // (b - 1))
        h += 1
    return h - 1


def envelope(m, k):
    j, old = [0] * (m + 1), [0] * (m + 1)
    for a in range(2, m+1):
        # Either split into two smaller budgets or use one run.
        j[a] = max(score(b, length(a,b), k) for b in range(2, a+1))
        old[a] = score(a, a-1, k)
        for c in range(2, a):
            j[a] = max(j[a], j[c] + j[a//c])
            old[a] = max(old[a], old[c] + old[a//c])
    return j, old


def enumerate_tuples(m, k):
    """Independent direct expansion of ordered, possibly empty choices."""
    best, old, count = 0, 0, 0

    def extend(rem, value, diagonal):
        nonlocal best, old, count
        count += 1
        best = max(best, value)
        if diagonal:
            old = max(old, value)
        for a in range(2, rem + 1):
            for b in range(2, a+1):
                r, h = a, 0
                while r >= 2:
                    r -= (r + b - 1) // b
                    h += 1
                limit, charge = (b*k)**(2*h), 0
                while limit >= b:
                    limit //= b
                    charge += 1
                extend(rem//a, value+charge, diagonal and a==b)
    extend(m, 0, True)
    return best, old, count


def certificate():
    """Recheck the diagonal proof by propagating lower and upper integers from the start."""
    B = 8192
    q = [0] * 36
    for b in range(2,36):
        t = 1
        while t*b <= 1 << B:
            t *= b
            q[b] += 1
    gaps = []
    for m in range(18,36):
        # For every first width b<m, propagate optimal prefix weights.
        step = {(m, 2): 0}
        best = 0
        for _ in range(m-1):
            nxt = {}
            for (n, minimum), prefix in step.items():
                if n==1:
                    continue
                for b in range(minimum, m + (n<m)):
                    key = n - (n+b-1)//b, b
                    value = prefix + q[b] + 1
                    nxt[key] = max(nxt.get(key,0), value)
                    best = max(best, value)
            step = nxt
        gaps.append((m-1)*q[m] - best)
    assert gaps == [68,157,133,209,184,214,194,280,235,260,281,313,269,305,299,311,316,365]
    print("shape gaps:", gaps)


def run():
    certificate()
    total = 0
    for m, k in product(range(1, 25), (1,2,3,5,8,27,51,81,243,506,2**27,11*2**72)):
        v,r,n = enumerate_tuples(m,k)
        total += n
        a,b = envelope(m,k)
        assert (v,r)==(a[m],b[m])
    print("direct tuple count:",total)
    K = [*range(1,129), 243,506, *[2**i for i in range(8,49)],
         11*2**72, 7*2**80]
    maxima = [0] * 97
    for k in K:
        j,r = envelope(96,k)
        for m in range(2,97):
            assert j[m]>=r[m] and j[m]>=j[m-1]
            assert 0<=j[m]-r[m]<=8
            if m>=18 or m in (2,3,14,15):
                assert j[m]==score(m,m-1,k)
            if k==1:
                assert j[m]==2*(m-1)
            maxima[m]=max(maxima[m], j[m]-r[m])
    print("grid size:",len(K)*96)
    print("observed positive changes:",[(m,x) for m,x in enumerate(maxima) if x])
    for m,k in ((5,81),(5,243),(5,506),(11,11*2**72)):
        j,r=envelope(m,k)
        print("m, k, old, new:",m,k,r[m],j[m])
    assert score(1024,1023,128)==3478
    print("large comparison: 3478 and",3*1024 + 2*128 - 3)


if __name__=="__main__":
    run()
