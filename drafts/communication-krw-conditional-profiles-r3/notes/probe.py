"""Exact scout checks for calibrations. No unproved general inequality is tested."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt

def ceil_log2(x):
    assert x > 0
    return (x-1).bit_length()

def budgets(m):
    t = m//2 - isqrt(m-1) - 1
    return t, (1<<m)//(m*m)

def check_budgets():
    for m in range(64,4097):
        t,B = budgets(m)
        N = 1 << m
        ell = ceil_log2(16*m)
        assert 4*t >= m and (B+1)*ell <= N//128
        assert ell*4 <= m and m*m <= N
        assert 2*(1<<(3*m//4)) <= B
        assert N//128 > m+2
        if m >= 1024:
            assert (B+1)*ell <= N//2048 and N//2048 > m+2
        assert F(3,16)**2/4 - F(1,128) == F(1,1024)
        assert F(1,16)**2/4 - F(1,2048) == F(1,2048)
        assert (1+F(3,16)+F(1,4))/2 == F(23,32)
        assert F(23,32)+F(1,64) < F(3,4)
        k = m//ceil_log2(m)
        assert N//2 + m**k <= 2*N
        r = 2*ceil_log2(m)
        W = 1 << (m-1)
        selector = r*(1<<r)
        assert (1<<r) <= 4*m*m and r <= m
        assert W*W + 2*selector + 1 <= 2*W*W
        Q = m*(W*W + m*(1<<m)*selector)
        R = (1<<(2*m))*m*(selector+1)
        assert Q <= 2*m*W*W and R <= 20*m**4*W*W
        assert (m*Q + R)*16*m**4 <= m**10*W*W
    print('budgets, selector and outer-table bounds, 64 <= m <= 4096')
    print('m=64, t and B', budgets(64))

def small_profiles():
    # Two blocks of two bits. A restricted function has 4 outputs.
    # For every truth table and every balanced labeling, compare direct
    # conditioning with independent draws of one representative per label.
    case_count = 0
    for g in range(16):
        if g.bit_count() != 2:
            continue
        bins = [[i for i in range(4) if (g>>i)&1 == b] for b in (0,1)]
        pairs = list(product(*bins))
        blocks = list(product(range(2),repeat=2))
        fibers = [sum(1<<(4*x+y) for x,y in product(bins[a], bins[b])) for a,b in blocks]
        reps = [[4*u[a]+v[b] for a,b in blocks] for u,v in product(pairs, repeat=2)]
        seen = set()
        for h in range(1<<16):
            counts = tuple((h & f).bit_count() for f in fibers)
            summed = tuple(sum((h>>p[j])&1 for p in reps) for j in range(4))
            assert all(4*x == y for x,y in zip(counts,summed))
            seen.add(counts)
            case_count += 1
        assert len(seen)==5**4
    print('conditional profiles versus representatives',case_count,'cases, 625 distinct profiles per g')

def edge_probe():
    # For every Boolean function up through 4 input bits, verify each
    # influence dominates the absolute parity correlation. All denominators
    # are 2**d, so the comparison is integral.
    cases = 0
    for d in range(1,5):
        n = 1<<d
        parity = sum((x.bit_count()%2)<<x for x in range(n))
        for h in range(1<<n):
            corr = abs(n-2*(parity^h).bit_count())
            for j in range(d):
                delta = sum(((h>>x)^(h>>(x^(1<<j))))&1 for x in range(n))
                assert corr <= delta
            cases += 1
    print('absolute parity correlation <= each influence',cases,'truth tables')

def switch_probe():
    # Validate the address recovery for every selector mask and label word,
    # and all cutoffs. Recovering the word suffices for every outer table.
    cases = 0
    for m in range(1,9):
        for mask in range(1<<m):
            hard = [i for i in range(m) if (mask>>i)&1]
            for b in range(1<<m):
                val = sum(((b>>i)&1)<<j for j,i in enumerate(hard))
                for k in range(m+1):
                    w = val & ((1<<k)-1)
                    if len(hard)<=k:
                        word = (b & ~mask) | sum(((w>>j)&1)<<i for j,i in enumerate(hard))
                        assert word == b
                    else:
                        assert val.bit_length() <= len(hard)
                    cases += 1
    print('selector, label and cutoff triples',cases)
    for m in [64,128,256,512,1024]:
        t,_ = budgets(m)
        r = 2*ceil_log2(m)
        den = 1<<r
        p = den//2+1
        prob = F(sum(comb(m,j)*p**j*(den-p)**(m-j) for j in range(t+1)),den**m)
        assert prob < F(1,32)
        # Four-place lower grid, no floating point.
        print('m, t, floor(10000*Pr[K<=t])', m,t,int(10000*prob))
    assert F(25,106) < F(1,4)
    for j in range(10000):
        assert (2*j+1)**2*(j+2) <= (2*j+2)**2*(j+1)
    m=1<<22
    u=m//2-10*ceil_log2(m)
    assert 1400**2 < m//2 + 1
    assert 10*ceil_log2(m) == 220
    assert m**10 == 1<<(m//2-u)
    lower = F(1,2)-F(220,1400)-F(1,m)
    assert lower-F(1,16)>F(1,4)
    print('m=2^22, raised exponent m/2, lower bound on separation',lower-F(1,16))

if __name__ == '__main__':
    check_budgets()
    edge_probe()
    switch_probe()
    small_profiles()
    print('scout calibration checks complete')
