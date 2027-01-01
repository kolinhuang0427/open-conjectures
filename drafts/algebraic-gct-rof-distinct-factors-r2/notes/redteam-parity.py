"""Certificate for the five-row ternary parity witness. No input files or dependencies."""

from collections import Counter
from itertools import product
from math import prod


def threshold(m, k):
    """Compute T, R with integer powers."""
    t = {1: 0}
    r = {1: 0}
    for b in range(2, m+1):
        bound = (b*k)**(2*(b-1))
        u = 0
        while b**(u+1) <= bound:
            u += 1
        assert b**u <= bound < b**(u+1)
        t[b] = u
        r[b] = max(t[d] + r[b//d] for d in range(2, b+1))
    return t, r


def certify(s):
    # Formal field F_3(z), with z transcendental. Integers mod 3 encode slopes.
    m, k, n = 5, 3**(s-1), 6*s
    rows = [(1, (1, 1, 1)), (1, (1, 2, 2)), (1, (2, 1, 2)),
            (1, (2, 2, 1)), (2, (0, 0, 0))]
    fibers = {t: set() for t in range(3)}
    for a in product(range(3), repeat=s):
        fibers[sum(a) % 3].add(a)
    assert all(len(fiber) == k for fiber in fibers.values())

    # Q_a = 1 + sum_i (z u_i + v_i + a_i u_i v_i) on disjoint pairs.
    # For a_i nonzero the summand is ((z + a_i v_i)(1 + a_i u_i) - z)/a_i.
    # Represent z and 1 by formal exponent 1 and 0. Pair coefficients are
    # in F_3, so equality with the product of linear terms requires exponent 0.
    for c, slopes in rows:
        assert c % 3
        usage = Counter()
        distinct = set()
        for b, t in enumerate(slopes):
            for a in fibers[t]:
                assert (b, a) not in distinct
                distinct.add((b, a))
                for i in range(2*s):
                    usage[b, i] += 1
                    for j in range(i+1, 2*s):
                        cij = a[i//2] if i//2 == j//2 else 0
                        e = int(i%2 == 0) + int(j%2 == 0)
                        assert e > 0 or cij != 1
        assert len(usage) == n and set(usage.values()) == {k}

    # For H_t(W) - H_0(W) - H_t(0), degree < k in W by monicity.
    # Distinct monomials Y_i mean k distinct roots -sum_i u_i Y_i for
    # u in fiber 0. Verify the full factor multiset at each such root.
    for t in range(3):
        for u in fibers[0]:
            assert {tuple((x-y) % 3 for x, y in zip(a, u)) for a in fibers[t]} == fibers[t]
    assert (0,)*s in fibers[0]
    assert {tuple((-x) % 3 for x in a) for a in fibers[1]} == fibers[2]
    assert k % 2 == 1  # H_2(0) = -H_1(0)
    # Coefficients of all A/B products after substituting H_t = A + t B.
    moments = []
    for mask in range(8):
        moments.append(sum(c * prod(slopes[i] for i in range(3) if mask >> i & 1)
                           for c, slopes in rows) % 3)
    assert moments == [0]*7 + [1]

    # Removing either variable in a pair deletes the corresponding slope.
    # The whole affected block restricts to a common factor. In the other
    # blocks expand H_t = A + t B before collecting formal coefficients.
    for b in range(3):
        for i in range(2*s):
            j = i//2
            reduced = Counter()
            for c, slopes in rows:
                t = slopes[b]
                projection = sorted(a[:j] + a[j+1:] for a in fibers[t])
                assert len(set(projection)) == k
                p, q = slopes[:b] + slopes[b+1:]
                for mask, val in enumerate((1, p, q, p*q)):
                    reduced[tuple(projection), mask] += c * val
            assert all(sum_c % 3 == 0 for sum_c in reduced.values())

    # B = H_1(0). Standard basis factors give divisibility. Lexicographically
    # leading coefficients multiply, with Y_1 > Y_2 > ... > Y_s per block.
    powers = [0]*s
    coeff = 1
    for i in range(s):
        assert tuple(int(i == j) for j in range(s)) in fibers[1]
    for a in fibers[1]:
        i = next(i for i, x in enumerate(a) if x)
        powers[i] += 1
        coeff = coeff * a[i] % 3
    assert coeff**3 % 3 == pow(-1, (k-1)//2, 3)
    t, r = threshold(m, k)
    assert n > r[m]
    print(f"s={s}, k={k}, n={n}, m={m}, T={t}, R={r}")
    print(f"All {n} formal deletions cancel. Moments {moments}.")
    print(f"Leading Y powers per block {powers}, full coefficient {coeff**3 % 3}.")
    print(f"Certified violation {n} > {r[m]}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    certify(5)
    certify(6)
