"""Probe rational radii by exact Walsh transforms. No claim beyond the printed slices."""
from fractions import Fraction
from math import prod
from random import Random


def test(radii, limit=None):
    n = len(radii)
    m = 1 << n
    den = prod(r.denominator for r in radii)
    weights = [prod(r.numerator if s >> i & 1 else r.denominator
                    for i, r in enumerate(radii)) for s in range(m)]
    terms = [s for s in range(1, m) if prod(1+r for i, r in enumerate(radii)
                                          if s >> i & 1) <= 2]
    widths = [prod(1+r for i, r in enumerate(radii) if s >> i & 1) - 1 for s in terms]
    masks = [sum(1 << x for x in range(m) if x & s == s) for s in terms]
    rng = Random(1943)
    count = limit if limit else 1 << len(terms)
    equal = unit = 0
    for t in range(count):
        a = 0
        width = Fraction(0)
        if limit is None:
            for i, mask in enumerate(masks):
                if t >> i & 1:
                    width = max(width, widths[i])
                    a ^= mask
        else:
            for i in rng.sample(range(len(masks)), rng.randrange(1, min(len(masks), 13)+1)):
                width = max(width, widths[i])
                a ^= masks[i]
        v = [1-2*((a >> j) & 1) for j in range(m)]
        k = 1
        while k < m:
            for i in range(0, m, 2*k):
                for j in range(i, i+k):
                    v[j], v[j+k] = v[j]+v[j+k], v[j]-v[j+k]
            k *= 2
        mass = sum(w*abs(y) for w, y in zip(weights, v))
        budget = den*(abs(v[0])+(m-abs(v[0]))*width)
        if mass > budget or budget > m*den:
            raise ArithmeticError((radii, hex(a), Fraction(mass, m*den)))
        equal += mass == budget
        unit += mass == m*den
    print("radii", *map(str,radii), "terms", len(terms), "checked", count, "unit", unit, "normalized equality", equal)


if __name__ == "__main__":
    F = Fraction
    for radii in ((F(1, 5), F(1, 4), F(1, 3), F(1, 3)),
                  (F(1, 5), F(1, 4), F(1, 3), F(1, 2)),
                  (F(1, 5), F(1, 4), F(1, 3), F(2, 3)),
                  (F(2599, 10000),)*4,
                  (F(1892, 10000),)*4,
                  (F(1, 100), F(1, 33), F(1, 10), F(17, 24))):
        test(radii)
    for n in (6, 8, 10):
        test((F(1, 5), F(1, 4), F(1, 3), F(1, 2))*(n//4) + (F(1, 3),)*(n%4), 2000)
        test((F(259921, 10**6),)*n, 2000)
