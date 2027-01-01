"""Owner's finite probes for near-full-degree.md. Uses integer and rational arithmetic."""
from fractions import Fraction as Q
from math import comb


def check_layers(counts, k):
    m = sum(counts)
    assert m and m % 2 == 0
    total = sum(i*a for i, a in enumerate(counts))
    gap = total - k*m//2
    assert gap >= 0 and m <= (counts[0]+2*gap)*2**k
    assert gap == 0 or 3*gap*2**k >= m
    for j in range(k):
        assert sum(counts[:j+1])+sum(counts[:k-j]) <= m
        if j:
            assert sum(i*a for limit in (j, k-j)
                       for i,a in enumerate(counts[:limit+1])) <= total
    for j in range(1, k//2+1):
        assert counts[j] <= (counts[0]+2*gap)*comb(k,j)
    return gap


def small(n, k):
    # Cycle through every nonempty support via its binary monomial coefficients.
    masks = [sum(1 << x for x in range(2**n) if x.bit_count() == i)
             for i in range(n+1)]
    basis = [sum(1 << x for x in range(2**n) if x & a == a)
             for a in range(2**n) if a.bit_count() <= n-k]
    seen = set()
    equal = current = 0
    for i in range(1, 1 << len(basis)):
        current ^= basis[(i & -i).bit_length()-1]
        counts = tuple((current & mask).bit_count() for mask in masks)
        if counts not in seen:
            check_layers(counts, k)
            seen.add(counts)
        if 2*sum(h*c for h,c in enumerate(counts)) == k*current.bit_count():
            union = 0
            for x in range(1 << n):
                if (current >> x) & 1:
                    union |= x
            assert union.bit_count() == k and current.bit_count() == 2**k
            equal += 1
    assert equal == comb(n,k)
    return 2**len(basis)-1, len(seen), equal


def two_cubes(k):
    # Two coordinate k-cubes on disjoint blocks crossing at zero, XOR their indicators.
    counts = [0] + [2*comb(k,h) for h in range(1, k+1)]
    assert check_layers(counts,k) == k
    n = 16*k*k*2**k
    p = Q(1,2*n)
    # q**(n-k) >= 1-(n-k)*p by Bernoulli.
    assert 2*(1-(n-k)*p) > 1
    a = (1-p)**k
    m = sum(counts)
    minority = 2*a*(1-a)*2**(k-1) + (1-a)**2*(2**k-2)
    assert minority - (1-a)*m/2 == (1-a)*(2*a-1)
    assert 2*minority > k*m*p


if __name__ == "__main__":
    assert Q(171,50)*Q(3,4)/16 < Q(1,6)
    for n in range(1,7):
        for k in range(1,n+1):
            if sum(comb(n,i) for i in range(n-k+1)) <= 22:
                print(n,k,*small(n,k),flush=True)
    for k in range(1,65):
        two_cubes(k)
    print("two cubes through k=64")
    print("PASS")
