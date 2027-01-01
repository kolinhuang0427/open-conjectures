"""Owner finite checks for 27 and integer constant checks for 28."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            p = v.bit_length()
            if p not in pivots:
                pivots[p] = v
                break
            v ^= pivots[p]
    return len(pivots)


def connected_tests(arity, cap):
    rows = list(product((1, 2, 3), repeat=arity))
    indices = list(range(len(rows)))
    polys = [sum(prod((v >> c) & 1 for v, c in zip(row, bits)) << i
                 for i, bits in enumerate(product((0, 1), repeat=arity)))
             for row in rows]

    @lru_cache(None)
    def trank(key):
        return rank(polys[j] for j in key)

    count, connected = 0, 0
    for n in range(1, cap+1):
        for key in combinations(indices, n):
            count += 1
            r = trank(key)
            direct = False
            for size in range(1, n):
                for a in combinations(key[1:], size):
                    if trank(a) + trank(tuple(i for i in key if i not in a)) == r:
                        direct = True
                        break
                if direct:
                    break
            if not direct:
                connected += 1
                dims = [rank(rows[i][j] for i in key) for j in range(arity)]
                assert r >= 1 + sum(d-1 for d in dims)
    print("F2 tensor arity", arity, "lists", count, "connected", connected)


def arithmetic():
    # Midpoint and trapezoid bounds on ln 2 from the integral of 1/x.
    lo, hi = F(2, 3), F(3, 4)
    u0 = 2**16
    end = 2**32
    assert (u0-1)/lo < 100000
    assert (end-u0)/(40*(32*hi)**2) > 100000
    assert 16*lo > 10
    assert F(11, 4)**6 < F(7, 2)**5
    assert F(2**5, 6) > F(7, 2)
    for rho in range(5):
        for delta in range(rho+1):
            for b in range(2, 8):
                if 2*b**rho >= 7*(rho+1):
                    continue
                assert b <= 6 or rho == 0
                assert delta*b**delta <= 70
    assert u0 > F(7, 8)*u0+70
    assert 3**10 < u0
    assert u0/(24*16*hi) > 2/lo
    assert (F(10, 5)-F(6, 5))/(10+F(6, 5)) > F(1, 15)
    assert 40*(10-hi)**2 > 15*10**2
    print("rational comparisons passed")


if __name__ == "__main__":
    connected_tests(2, 9)
    connected_tests(3, 5)
    arithmetic()
    print("owner tensor and large-row checks passed")
