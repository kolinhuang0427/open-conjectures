"""Exact component checks for the limit LP. No large rectangle LP is solved."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import Counter

import z3


def total(e):
    return z3.Sum(list(e))


def solve(q, edges, normalized=True):
    # Unnormalized objective sum g, using mu*q = |T|/q^2.
    # Certify optimality by equal primal and dual values over rationals.
    s = z3.SolverFor("QF_LRA")
    g = [z3.RealVector(f"g{i}", q) for i in range(4)]
    z = [z3.RealVector(f"z{i}", q) for i in range(4)]
    d = z3.RealVector("d", len(edges))
    v = z3.Real("value")
    for group in g + z + [d]:
        s.add(*(x >= 0 for x in group))
    s.add(v == total(d), v == total(total(row) for row in g))
    for y in edges:
        s.add(total(g[i][a] for i, a in enumerate(y)) >= 1)
    c = z3.Q(len(edges) if normalized else 0, q*q)
    for i, a in product(range(4), range(q)):
        s.add(total(g[i]) >= c*g[i][a])
        incident = total(w for w, y in zip(d, edges, strict=True) if y[i] == a)
        s.add(incident + total(z[i]) - c*z[i][a] <= 1)
    assert s.check() == z3.sat
    return s.model()[v].as_fraction() / q


def hyperplane(q, xor=False):
    for a, b, c in product(range(q), repeat=3):
        yield a, b, c, (a ^ b ^ c) if xor else (-(a+b+c)) % q


def products(q, xor=False):
    rows = list(hyperplane(q, xor))
    cases = set()
    # All nonempty choices up to permutation of the four parts. The hyperplane
    # equation is symmetric for both groups used here.
    for masks in combinations_with_replacement(range(1, 1 << q), 4):
        t = tuple(y for y in rows if all((m >> a) & 1 for m, a in zip(masks, y)))
        if t:
            cases.add(t)
    for t in sorted(cases):
        mu = F(len(t), q**3)
        lp = solve(q, t)
        assert mu <= lp <= 1 and lp**7 <= mu
        if mu <= F(1, q):
            assert lp == solve(q, t, False)
    print("cyclic", q, "distinct product edge sets after sorting masks", len(cases))


def special():
    for q in range(2, 9):
        for xor in ([False, True] if q in (4, 8) else [False]):
            h = list(hyperplane(q, xor))
            stars = [y for y in h if 0 in y[:2]]
            assert solve(q, stars) == F(2*(2*q-1), q*(q+1))
            assert solve(q, stars, False) == F(2, q)
            for r in (1, q//2, q):
                t = [y for y in h if y[0] == y[1] == y[2] < r]
                if len({y[3] for y in t}) == r:
                    assert solve(q, t) == F(r, q)
    print("stars, matchings over cyclic groups 2..8 and binary groups of order 4, 8")


def orthogonality():
    count = 0
    for q, m in ((2, 4), (3, 3), (4, 3), (6, 3), (9, 2)):
        for s, t in combinations(product(range(2), repeat=m), 2):
            values = Counter(sum((a-b)*x for a, b, x in zip(s, t, v)) % q
                             for v in product(range(q), repeat=m))
            assert len(values) == q and set(values.values()) == {q**(m-1)}
            # Multiplying by a nonunit still sums to zero in the character.
            for h in range(1, q):
                spread = Counter((i*h) % q for i in values)
                assert len(spread) >= 2 and len(set(spread.values())) == 1
                count += 1
    print("orthogonal pairs with nontrivial cyclic characters", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    orthogonality()
    products(2)
    products(3)
    special()
    print("PASS")
