"""Exact small tests for the support bounds in CALIBRATION.md."""
from collections import Counter
from fractions import Fraction
from itertools import product


def exact_example():
    # Independently check both possible two-blocky patterns with a SAT encoding.
    import z3
    vertices = list(product(range(7), range(2)))
    M = [[(a == b) - (-1)**(a+b)*(i == j) for j, b in vertices] for i, a in vertices]
    assert all(x in (0, 1) for row in M for x in row)
    # The support is the union of equality masks minus their intersection.
    assert all(M[s][t] == ((i == j) ^ (a == b))
               for s, (i, a) in enumerate(vertices) for t, (j, b) in enumerate(vertices))
    for mode in ("difference", "disjoint sum"):
        # In the disjoint case it suffices to exclude the diagonal 7x7 restriction.
        ids = list(range(14)) if mode == "difference" else list(range(0, 14, 2))
        bit = {(i, j): z3.Bool(f"{i}_{j}") for i in ids for j in ids}
        solver = z3.Solver()
        masks = [{}, {}]
        for (i, j), x in bit.items():
            if mode == "difference":
                pair = (True, False) if M[i][j] else (x, x)
            else:
                pair = (x, z3.Not(x)) if M[i][j] else (False, False)
            for mask, entry in zip(masks, pair):
                mask[i, j] = entry
        # Two rows of a blocky matrix coincide or have disjoint supports.
        for mask in masks:
            for i in ids:
                for j in ids:
                    if i < j:
                        same = z3.And([mask[i, k] == mask[j, k] for k in ids])
                        disjoint = z3.And([z3.Not(z3.And(mask[i, k], mask[j, k])) for k in ids])
                        solver.add(z3.Or(same, disjoint))
        result = solver.check()
        print(mode, len(ids), result)
        assert result == z3.unsat


def cancellation():
    # Check the two-pointwise-label rule at a common cell, including zero products.
    count = 0
    for p in (2, 3, 5, 7, 11):
        for u, v, s, t in product(range(p), repeat=4):
            e, f = bool(u*v % p), bool(s*t % p)
            c = e and f and u*pow(s, -1, p) % p == -t*pow(v, -1, p) % p
            assert e+f-(e and f)-c == bool((u*v+s*t) % p)
            count += 1
    print("field tuples", count)


def three_labels(q):
    # The four terms are simultaneously diagonal in tensor products of
    # the constant space and its orthogonal complement in each coordinate.
    spectrum = Counter()
    for a, b, c in product((0, 1), repeat=3):
        value = q*q*((1-b)*(1-c)+(1-a)*(1-c))-q*(1-c)-1
        spectrum[value] += (q-1)**(a+b+c)
    assert sum(spectrum.values()) == q**3
    norm = Fraction(sum(abs(k)*v for k, v in spectrum.items()), q**3)
    x = Fraction(q-1, q)
    assert 2*(2*x+x**2+x**3)-4 <= norm <= 4
    if q <= 6:
        triples = list(product(range(1, q+1), repeat=3))
        ones = 0
        for (a, b, c), (d, e, f) in product(triples, repeat=2):
            row = f*(a == d)-c*(b == e)
            F = (a == d)+(b == e)-(a == d and b == e)-((a,b,c) == (d,e,f))
            assert F == bool(row)
            ones += F
        assert ones == sum(k*k*v for k, v in spectrum.items())
    print("q, normalized nuclear norm", q, norm)


def lines(q):
    # Enumerate incidences, group by point, and count the terms of tr((P P^T)^2).
    degrees = Counter()
    for a, b in product(range(1, q+1), range(1, q*q+1)):
        for x in range(1, q+1):
            y = a*x+b
            assert 1 <= y <= 2*q*q
            degrees[x, y] += 1
    assert sum(degrees.values()) == q**4 and max(degrees.values()) <= q
    fourth = q**5+sum(d*(d-1) for d in degrees.values())
    assert fourth <= q**5+q**4*(q-1)
    print("q, incidences, fourth moment", q, q**4, fourth)


if __name__ == "__main__":
    exact_example()
    cancellation()
    for q in (2, 3, 4, 5, 6, 16, 256, 4096):
        three_labels(q)
        if q <= 16:
            lines(q)
    print("PASS")
