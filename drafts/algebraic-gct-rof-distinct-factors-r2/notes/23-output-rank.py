"""Owner tests of the rank implication's formal substitution, no gate credit."""

from itertools import product
from math import prod
from random import Random

from sympy.polys.domains import GF, ZZ
from sympy.polys.rings import ring


def check(base, n, rows, need=0):
    # Each row (weight, [(a,e),...]) means weight times product of (1+a.y)^e.
    R, *y = ring(",".join(f"y{i}" for i in range(n)), base)
    S, z, *x = ring("z," + ",".join(f"x{i}" for i in range(2*n)), base)
    Y = [u*v for u, v in zip(x[::2], x[1::2])]
    Z = S.one + sum(z*u + v for u, v in zip(x[::2], x[1::2]))
    D = max(sum(e for _, e in group) for _, group in rows)
    original, actual = R.zero, S.zero
    for c, group in rows:
        d = sum(e for _, e in group)
        row, image = R.one*c, c * (Z**(D-d))
        for a, e in group:
            q = Z + sum(v*b for v, b in zip(Y, a))
            for i, v in enumerate(x):
                ci = z if i % 2 == 0 else S.one
                assert q.coeff(v) == ci.const() and (i % 2 == 1 or q.coeff(z*v) == 1)
                for j in range(i):
                    cj = z if j % 2 == 0 else S.one
                    assert S(q.coeff(v*x[j])) != ci*cj
            image *= q**e
            row *= (R.one + sum(v*b for v, b in zip(y, a)))**e
        original += row
        actual += image
    expected = S.zero
    for powers, c in original.terms():
        expected += prod(Y[i]**a for i, a in enumerate(powers)) * (Z**(D-sum(powers))) * c
    assert expected == actual and bool(original) == bool(actual)
    if not original:
        assert need == 0
        return 0, 0
    assert min(sum(a[1:]) for a in actual) == 2*min(map(sum, original))
    for i in range(n):
        divide = all(a[i] > 0 for a in original)
        for j in (1+2*i, 2+2*i):
            assert divide == all(a[j] > 0 for a in actual)
        if i < need:
            assert divide
    return 1, 2*sum(all(a[i] > 0 for a in original) for i in range(n))


def main():
    random = Random(431)
    for p in (0, 2, 3, 5):
        base = GF(p) if p else ZZ
        censuses = []
        for s in (1, 2, 3):
            coeffs = list(product((0, 1), repeat=s))
            rows = [(1-2*t, [(a+(1,), 1) for a in coeffs if sum(a) % 2 == t]) for t in (0, 1)]
            censuses.append(check(base, s+1, rows, s))
        a, b, both = (1, 0), (0, 1), (1, 1)
        e = p or 4
        rows = [(1, [(a, e), (b, 1)]), (-1, [(a, e)]), (-1, [(b, 1)]), (1, [])]
        censuses.append(check(base, 2, rows, 2))
        if p:
            zero = [(1, [(both, p)]), (-1, [(a, p)]), (-1, [(b, p)]), (1, [])]
            assert check(base, 2, zero) == (0, 0)
        for _ in range(40):
            rows = []
            for c in (1, -1, 1, -1):
                group = [(random.choice([a, b, both]), random.randint(1, 2))
                         for _ in range(random.randint(0, 3))]
                rows.append((c, group))
            censuses.append(check(base, 2, rows))
        print("characteristic", p, "nonzero", sum(i for i, _ in censuses),
              "of", len(censuses), "paired dividing variables", sum(j for _, j in censuses))
    print("owner rank checks passed")


if __name__ == "__main__":
    main()
