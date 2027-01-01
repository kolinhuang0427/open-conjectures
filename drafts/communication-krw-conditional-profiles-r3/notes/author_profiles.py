"""Author calculations for the conditional-profile draft. Standard library only.

This is not the independent verification script. All reported finite inequalities
are checked as rational inequalities. Small raw tests use toy widths and check
identities, not the full conjecture.
"""
from fractions import Fraction
from itertools import product
from math import isqrt

SCALE = 1 << 30


def parameters(m):
    n = 1 << m
    return n, n // (m*m), m//2 - isqrt(m-1) - 1


def mixed_bound(m):
    """Upper bound on the normalized profile error under the coupling condition."""
    n, budget, t = parameters(m)
    possible = 1
    total = 0
    for k in range(m+1):
        # p/q = 2^k (2 + 2^(t+1)(m-k)/m^2)/(B-2k)
        p = ((2*m*m) + ((m-k) << (t+1))) << k
        q = (budget - 2*k)*m*m
        assert q > 0
        a, b = (p, 4*q) if p <= 2*q else (p-q, p)
        total += possible * ((a*SCALE + b-1)//b)
        possible = possible * (m-k)//(k+1)
    # denominator of the binomial probability is n. Add E[2^-K]=(3/4)^m.
    return Fraction(total, SCALE*n) + Fraction(3**m, n*n)


def finite_bounds():
    worst_small = worst_large = (Fraction(0), 0)
    for m in range(64, 1600):
        n, budget, t = parameters(m)
        ell = (m-1).bit_length()
        assert budget > 2*m and (1 << t) >= 16*m**3
        assert 4*m*m*(ell+4) <= (1 << (t-2))
        assert 4*m*m <= Fraction(1 << (t+1), m)
        assert 4*(16*m-1).bit_length() <= m
        assert 4*t >= m and 25*t >= 25+m
        assert budget*(16*m-1).bit_length() <= n//(4*m)
        assert (m**(m//ell)) <= n
        assert m <= 1 << ell
        upper = mixed_bound(m)
        assert 1000*upper < 242
        if m <= 576:
            worst_small = max(worst_small, (upper, m))
        else:
            worst_large = max(worst_large, (upper, m))
    assert worst_small[1] == 64
    for title, (v, m) in (('64..576', worst_small), ('577..1599', worst_large)):
        print('coupling estimate', title, 'largest upper bound at m =', m,
              'below', (10**9*v.numerator)//v.denominator+1, '/ 1000000000')
    assert (Fraction(5, 6)-Fraction(3, 40))**2 > Fraction(53, 100)**2 * (2+Fraction(2, 1600))
    assert Fraction(47, 200) + Fraction(8*1600, 1 << 20) < Fraction(1, 4)
    print('tail estimates at m = 1600 checked')


def prefix_tests():
    checked = 0
    for k in range(13):
        for d in range(1 << k, -1, -1):
            retained = set(range(d))
            branch = unary = 0
            for _ in range(k):
                parents = {x//2 for x in retained}
                branch += len(retained) - len(parents)
                unary += 2*len(parents) - len(retained)
                retained = parents
            assert branch == max(d-1, 0) and unary <= k
            checked += 1
    print('retained prefixes through k = 12:', checked)


def parity(number):
    return number.bit_count() & 1


def mixed_rows(m, width):
    """Exhaustively test signs for the cross-row mask example at small arities."""
    ell = (m-1).bit_length()
    rows = []
    for y, z, a, f, r in product(range(1 << width), range(1 << width),
                                range(2), range(2), range(1 << ell)):
        rows.append((y, z, a*f, r == 0, parity(y) ^ (a*f)))
    sums = [0]*(1 << m)
    counts = [0]*(1 << m)
    for x in product(rows, repeat=m):
        h = b = 0
        for i, (y, _, af, flag, label) in enumerate(x):
            yprime = (y & x[(i+1) % m][1]) if flag else y
            h ^= parity(yprime) ^ af
            b |= label << i
        sums[b] += (-1)**h
        counts[b] += 1
    assert len(set(counts)) == 1
    q = Fraction(1, 1 << ell)
    for b, total in enumerate(sums):
        prediction = (-1)**parity(b)
        for i in range(m):
            sign = (-1)**((b >> i) & 1)
            prediction *= 1-q + q * Fraction(2+sign, 1 << (width+1))
        assert Fraction(total, counts[b]) == prediction
    l1 = Fraction(sum(map(abs, sums)), sum(counts))
    assert l1 == (1-q + q * Fraction(1, 1 << width))**m
    print('raw mask formula m =', m, 'width =', width, 'inputs =', sum(counts), 'mean absolute profile =', l1)


def weighted_test():
    w = (-1, 0, 0, -1, 0, -1, 1, 0)
    v = (-1, 1, 0, -1, 0, -1, 1, 0)
    columns = [(1,)*8] + [tuple(1-2*((j >> k) & 1) for j in range(8)) for k in range(3)]

    def gap(test):
        def dot(vector):
            return sum(x*y for x, y in zip(test, vector))
        return Fraction(dot(w)-max(abs(dot(col)) for col in columns), 8)

    assert gap(v) == Fraction(3, 8)
    assert max(gap(test) for test in product((-1, 1), repeat=8)) == Fraction(1, 4)
    print('toy profile: 256 sign tests, max gap 1/4, weighted gap 3/8')


def raised_budget():
    """The proof at m=65536 uses only bounds, with no outer truth table search."""
    m = 1 << 16
    delta = Fraction(1, 1 << 22)
    u = m//2 - 62
    d = 24*m
    assert 3*(m//2)+1 > 300**2
    assert (2*m+1)*2 <= (2*m)*(1 << d)
    assert (1 << (u+2))*m == (1 << (m//2))*delta**2
    assert 4*m > 4*64**2
    gap = Fraction(1, 2) - Fraction(62, 300) - m*delta - Fraction(1, 64)
    assert gap == Fraction(629, 2400) and gap > Fraction(1, 4)
    print('raised-budget distance strictly exceeds', gap, 'at m =', m)


if __name__ == '__main__':
    prefix_tests()
    raised_budget()
    weighted_test()
    for m, width in ((2, 1), (2, 2), (2, 4), (3, 1)):
        mixed_rows(m, width)
    finite_bounds()
