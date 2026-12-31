"""Exact checks for the two-scale sharpness example. Run with Python 3."""

from fractions import Fraction
from itertools import product


def cuts(u):
    center = u * u // 2
    return range(center - u + 1, center + u + 1)


def one_step(u):
    # Test all Hamming weights, weighting adjacent pairs by multiplicity.
    n = u * u
    values = []
    for w in range(n + 1):
        value = sum((-1) ** j for j, cut in enumerate(cuts(u)) if w >= cut)
        assert value == min(max(w, n // 2 - u), n // 2 + u) % 2
        values.append(value)
    multiplicity, total, hits = 1, 0, 0
    for w in range(n):
        total += multiplicity
        changed = values[w] != values[w + 1]
        assert changed == (n // 2 - u <= w < n // 2 + u)
        hits += changed * multiplicity
        multiplicity = multiplicity * (n - 1 - w) // (w + 1)
    assert total == 1 << (n - 1)
    probability = Fraction(hits, total)
    assert probability >= 1 - Fraction(n - 1, (2 * u + 1) ** 2) > Fraction(3, 4)
    return probability


def signed_cuts(bits, signs, u):
    # Compile XORs into weights and a cutoff. No extra input pins.
    score = sum((1 - 2 * sign) * bit for sign, bit in zip(signs, bits, strict=True))
    return tuple(int(score >= k - sum(signs)) for k in cuts(u))


def exhaustive_masks():
    # XOR with any fixed table permutes the masks. Check the zero table
    # and its first neighbor, exploiting within-block symmetry.
    for signs in product((0, 1), repeat=4):
        for bits in product((0, 1), repeat=4):
            a = signed_cuts(bits, signs, 2)
            assert a[0] - a[1] + a[2] - a[3] == sum(
                x ^ s for x, s in zip(bits, signs)
            ) % 2
    # Each little block with r=2 realizes every prefix length 0 through 4.
    # A little-bit flip toggles the first grouped input. Test all 2^16
    # fresh masks on one fixed attainable pair of predecessor lists.
    counts = [0] * 9
    for mask in range(1 << 16):
        signs = [(mask >> i) & 1 for i in range(16)]
        weights = [(1 - 2 * sign) * (-1) ** j for sign in signs for j in range(4)]
        assert len(weights) == 64
        results = []
        for first in (2, 3):
            lengths = [first] + [i % 5 for i in range(15)]
            previous = [int(j < size) for size in lengths for j in range(4)]
            score = sum(a * w for a, w in zip(previous, weights))
            outputs = tuple(int(score >= k - sum(signs)) for k in cuts(4))
            direct = sum((size % 2) ^ sign for size, sign in zip(lengths, signs))
            assert outputs == tuple(int(direct >= k) for k in cuts(4))
            results.append(outputs)
        counts[sum(a != b for a, b in zip(*results))] += 1
    assert sum(counts[2:]) == 0 and counts[1] == 63232
    print(f"r=2, one sensitive output for {counts[1]} of {sum(counts)} fresh masks")


def run():
    exhaustive_masks()
    for r, expected in [(2, 964843), (4, 921554), (8, 913535)]:
        first = r**4 * len(cuts(r)) * r**2
        second = len(cuts(r**2)) * r**4 * len(cuts(r))
        demands = len(cuts(r**2)) * r**5
        assert (first, second, demands) == tuple(a * r**7 for a in (2, 4, 2))
        probability = one_step(r) * one_step(r**2)
        assert probability > Fraction(9, 16)
        assert probability * 10**6 // 1 == expected
        print(f"r={r}, costs {(first, second, demands)}, hit millionths rounded down {expected}")
    # Union bound with s padded gates and M possible predecessor/output labels.
    for m in range(6, 1001):
        s = m**4
        bits = (m + s + 1).bit_length()  # ceil(log2(m + s + 2))
        assert m + bits + s * (4 + 2 * bits) <= 3 * m + 1 + s * (6 + 4 * m) < m**6
    # A legal parameter point with m divisible by 128, delta=1/128, lambda=1/64.
    m = 16384
    assert 14 + 2 * 15 < 128
    power = 1 << (m // 128)
    r = 1 << ((power // m**6).bit_length() - 1)
    assert 2 <= r and r * m**6 <= power < 2 * r * m**6
    assert (1 << m) % r**6 == 0 and r**6 * (1 << (m // 64)) <= (1 << m)
    assert m**6 * r**5 <= power**5
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("FAIL (enable assertions)")
    try:
        run()
    except AssertionError:
        print("FAIL")
        raise
