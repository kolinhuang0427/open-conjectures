"""Exact component checks of the all-k two-block proof, using only integers."""
from itertools import combinations
from math import comb


def check(k):
    q = 1 << k
    full = q - 1
    bits = [1 << i for i in range(k)]
    for y in range(q):
        # The explicit score has upper-degree term (-2)^k-q*(-1)^k = 0.
        assert (-2)**k == q*(-1)**k
        d = (-1)**y.bit_count() - q*(y == 0)
        assert (d * (-1)**y.bit_count() > 0) == bool(y)
    if k <= 2:
        return
    # Every constructed two-switch move has disjoint supports and at
    # least one even move. Record rows for projections 00, 10, 01, 11.
    def switch(x, b, c):
        assert not (b & c) and ((b.bit_count() & c.bit_count()) & 1) == 0
        return x, x ^ b, x ^ c, x ^ b ^ c

    for x in range(1, full):
        absent = [t for t in bits if not t & x]
        if len(absent) >= 3:
            b = sum(absent[:2])
            assert all(z.bit_count() > x.bit_count()
                       for z in switch(x, b, full ^ x ^ b)[1:])
        if len(absent) == 2:
            for p in absent:
                r = sum(absent) ^ p
                for s in bits:
                    if s & x:
                        _, xp, a, b = switch(x, p ^ s, r)
                        assert a.bit_count() == b.bit_count() == k-1
                        assert xp.bit_count() == k-2
                        assert switch(xp, p ^ s, r)[1] == x
    for t in bits:
        w = full if k % 2 else full ^ t
        rows = {r for r in range(q) if k % 2 or r & t}
        assert len(rows) == (2 if k % 2 else 1)*(q//2)
        assert {r ^ w for r in rows} == rows
        for r in rows:
            b = t ^ r
            assert switch(t, b, w ^ b) == (t, r, r ^ w, t ^ w)
        for s in bits:
            if t != s:
                assert switch(t, t ^ s, full ^ t ^ s) == (t, s, full ^ s, full ^ t)

    pairs = [(y, z) for y, z in combinations(range(1, full), 2) if not y & z]
    def separates(y, z, a, b):
        return all(not (cell & y and cell & z) for cell in (a, b, full ^ a ^ b))

    def strict(y, a):
        return y != a and y & a == y

    def aligned(p, r):
        a, b = r
        return (a, b) if p[0] & a else (b, a)

    neighbors = {p: set() for p in pairs}
    for p, r in combinations(pairs, 2):
        if set(p) & set(r):
            continue
        if separates(*p, *r) and separates(*r, *p):
            y, z = p
            a, b = aligned(p, r)
            assert (strict(y, a) and strict(b, z)) or (strict(a, y) and strict(z, b))
            neighbors[p].add(r)
            neighbors[r].add(p)
    # For a fixed reference the orientations of every compatible triple agree.
    # Iterating unordered triples suffices, since simultaneous reversal is harmless.
    triples = 0
    for p, adj in neighbors.items():
        for r in adj:
            if p < r:
                for s in adj & neighbors[r]:
                    if r < s:
                        a, b = aligned(p, r)
                        c, d = aligned(p, s)
                        assert a & c and b & d
                        triples += 1
    assert comb(k, 2) >= 3
    print(f"k={k} disjoint pairs={len(pairs)} compatible triples={triples}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for k in range(1, 8):
        check(k)
    print("PASS")
