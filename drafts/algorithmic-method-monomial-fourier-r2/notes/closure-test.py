"""Owner test for the marked Fourier rules. Exact integer calculations."""
from collections import Counter
from fractions import Fraction as Q
from math import prod
from random import Random

rng = Random(12782027)
totals = Counter()


def transform(values, weights=None):
    """The unnormalised Walsh matrix, or tensor [[b,a],[a,b]] for weights a/b."""
    values = list(values)
    step = 1
    while step < len(values):
        if weights is not None:
            q = weights[step.bit_length() - 1]
            a, b = q.numerator, q.denominator
        for j in range(0, len(values), 2*step):
            for k in range(j, j+step):
                x, y = values[k], values[k+step]
                if weights is None:
                    values[k], values[k+step] = x + y, x - y
                else:
                    values[k], values[k+step] = b*x + a*y, a*x + b*y
        step *= 2
    return values


def all_marks(name, weights, budget, truth):
    """Check each mark, folding out the immaterial shift of the marked bit."""
    assert budget <= 2 and all(0 <= w <= budget-1 for w in weights)
    n = len(weights)
    assert len(truth) == 1 << n and set(truth) <= {0, 1}
    for v, t in enumerate(weights):
        other = weights[:v] + weights[v+1:]
        s = [x for x in range(1 << n) if not (x >> v) & 1]
        u, r = t.numerator, t.denominator
        a, b = (budget-1).numerator, (budget-1).denominator
        left, right = [[abs(c) for c in transform(1-2*truth[x ^ i] for x in s)]
                       for i in (0, 1 << v)]
        mean = [x+y for x, y in zip(left, right)]
        pair = [r*(x+y) + u*abs(x-y) for x, y in zip(left, right)]
        scale = r*prod(z.denominator for z in other)
        for i, (raw, c) in enumerate(zip(transform(pair, other), mean)):
            # Common denominator b * scale * 2^n.
            gap = (a << n)*scale - b*raw + (b-a)*scale*c
            if gap < 0:
                raise ArithmeticError((name, weights, truth, v, i, gap))
            totals[name, "checked"] += 1
            totals[name, "equal"] += gap == 0


def pin_one(name, weights, budget, f):
    vals = [f([(x >> j) & 1 for j in range(len(weights))])
            for x in range(1 << len(weights))]
    all_marks(name, weights, budget, vals)
    for v in range(len(weights)):
        for i in range(2):
            all_marks(name, weights[:v]+weights[v+1:], budget,
                      [y for x, y in enumerate(vals) if (x >> v) & 1 == i])


def quadratic(x, code):
    terms = [1] + x + [a*b for i, a in enumerate(x) for b in x[:i]]
    return sum(b*((code >> i) & 1) for i, b in enumerate(terms)) % 2


def main():
    # Address selects an arbitrary quadratic on five data bits. Disjoint AND
    # with one more bit. Finally XOR a two-bit table reusing one of nine bits.
    # U * (1+p) * (1+z_AND) = (10/9)^2 (9/8)^2 (32/25) = 2.
    addr = [Q(1, 9)]*2 + [Q(1, 8)]*5
    assert prod(1+z for z in addr[:2]+addr[2:4]) == Q(25, 16)
    for k in range(36):
        codes = [rng.getrandbits(16) for _ in range(4)]
        if not k:
            codes = [0, 0, 0, 1 << 6]
        table = rng.randrange(16) if k else 0

        def select(x):
            return quadratic(x[2:7], codes[x[0]+2*x[1]])

        def conjunction(x):
            return select(x) & (x[7] ^ (k & 1))

        def product(x):
            return conjunction(x) ^ ((table >> (x[k % 8]+2*x[8])) & 1)

        pin_one("address", addr, Q(25, 16), select)
        pin_one("AND", addr+[Q(7, 25)], Q(2), conjunction)
        pin_one("XOR", addr+[Q(7, 25), Q(9, 16)], Q(2), product)
    for name in ("address", "AND", "XOR"):
        print(name, totals[name, "checked"], totals[name, "equal"])
    print("PASS (finite marked checks only)")


if __name__ == "__main__":
    main()
