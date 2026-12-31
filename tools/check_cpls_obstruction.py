"""Recompute the negative square in Open Math Results #378 by finite convolution."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, prod

COLORS = tuple(range(8))
NODES = (1, 4, 8)
WEIGHTS = {z: abs(prod(F(-b, z-b) for b in NODES if b != z)) for z in NODES}
PI = {z: w/sum(WEIGHTS.values()) for z, w in WEIGHTS.items()}


def convolve(A, B):
    out = Counter()
    for x, a in A.items():
        for y, b in B.items():
            out[x+y] += a*b
    return out


@cache
def selector_counts(a, b):
    # Relabel colors to fix C2. Enumerate C3 and the eight conditional
    # selector choices, counting all attainable sums with multiplicity.
    left = set(range(a))
    result = Counter()
    for subset in combinations(COLORS, b):
        right = set(subset)
        hist = Counter({0: 1})
        for choices in [left or COLORS, right or COLORS] + [COLORS]*6:
            one = Counter(int(i in left)-int(i in right) for i in choices)
            hist = convolve(hist, one)
        result.update(hist)
    return result


def square(k):
    answer = F(0)
    for i, j in product((0, 1), repeat=2):
        active = 8-k-i-j
        if not 0 <= active <= 5:
            continue
        weight = F(comb(5, active), comb(7, 8-k))
        law = {0: 1}
        for _ in range(active):
            law = convolve(law, PI)
        for a, pa in (PI if i else {0: 1}).items():
            for b, pb in (PI if j else {0: 1}).items():
                counts = selector_counts(a, b)
                denom = sum(counts.values())
                for s, ps in law.items():
                    base = (a-b)*(7-3*(a+b)+s)
                    square_sum = sum(count*(base+7*w)**2 for w, count in counts.items())
                    answer += weight * pa * pb * ps * F(square_sum, denom)
    return answer


if __name__ == "__main__":
    vals = [square(k) for k in range(1, 7)]
    value = sum((-1)**(k-1)*comb(6, k)*v for k, v in enumerate(vals, 1))
    print("D1 through D6:", *vals)
    if value != F(-29488, 7203):
        raise SystemExit(f"FAIL: unexpected signed square {value}")
    print("PASS: #18 has negative signed square", value)
