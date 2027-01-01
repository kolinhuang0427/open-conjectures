"""Independent integer tests for near-full-degree.md and one-exception.md."""

from collections import Counter
from fractions import Fraction
from math import comb, factorial


def parity_kernel(n, k):
    """Basis of indicator tables orthogonal to all degree < k monomials."""
    width = 1 << n
    pivots = {}
    for support in range(width):
        if support.bit_count() >= k:
            continue
        row = sum(1 << x for x in range(width) if x & support == support)
        while row:
            j = row.bit_length() - 1
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
        assert row
    basis = []
    for j in range(width):
        if j in pivots:
            continue
        word = 1 << j
        for i in sorted(pivots):
            if (word & pivots[i]).bit_count() % 2:
                word |= 1 << i
        assert all((word & row).bit_count() % 2 == 0 for row in pivots.values())
        basis.append(word)
    return basis


def span(basis):
    words = [0]
    for generator in basis:
        words += [x ^ generator for x in words]
    return words


def verify_histogram(hist, k):
    n = len(hist) - 1
    f = [sum(hist[:i + 1]) for i in range(n + 1)]
    ell = [sum(h * hist[h] for h in range(i + 1)) for i in range(n + 1)]
    m, total = f[n], ell[n]
    assert m % 2 == 0
    delta = total - k * (m // 2)
    excess = sum((h - k) * hist[h] for h in range(k + 1, n + 1))
    gaps = [m - f[j] - f[k - 1 - j] for j in range(k)]
    assert min(gaps) >= 0 and sum(gaps) == 2 * (delta - excess)
    assert all(ell[j] + ell[k - j] <= total for j in range(1, k))
    for j in range(1, k // 2 + 1):
        error = total - ell[k - j] - sum((k - h) * hist[h] for h in range(j))
        assert error == (k - j + 1) * gaps[j - 1] + sum(gaps[:j - 1]) + excess
        assert 0 <= error <= 2 * k * delta
        assert hist[j] <= comb(k, j) * (hist[0] + 2 * delta)
    assert m <= (1 << k) * (hist[0] + 2 * delta) - 2 * delta
    if delta:
        assert 3 * (1 << k) * delta >= m
    else:
        assert hist == tuple(comb(k, j) for j in range(n + 1))
    return delta


def check_padded_support(n, k, word, chars):
    """Pad by fixed zeros to N. Check the full interval 0 <= p <= 3/(4N)."""
    m = word.bit_count()
    live = sum(0 < (word & chars[1 << j]).bit_count() < m for j in range(n))
    cube = live == k and m == 1 << k
    restrictions = [(a.bit_count(), word & character) for a, character in enumerate(chars)]
    if m <= 12:
        # Arbitrary signs, modulo global complement.
        masks = [1 << x for x in range(1 << n) if (word >> x) & 1]
        signs = span(masks[1:])
    else:
        signs = {mask for _, mask in restrictions}

    # Substitute p = 3x / (D(1+x)) and clear (D(1+x))^n.
    # For each x^j coefficient also cancel the positive D^(n-j).
    D = 4 * 16 * k * k * (1 << k)
    factors = [[3**h * comb(n - h, j - h) * (D - 3)**(j - h)
                for h in range(j + 1)] for j in range(n + 1)]
    target = [0]
    for j in range(1, n + 1):
        if cube:
            # Count selections hitting the k live coordinates.
            target.append(m * sum(f * (comb(n, h) - comb(n - k, h))
                                  for h, f in enumerate(factors[j])))
        else:
            target.append(3 * k * m * D**(j - 1) * comb(n - 1, j - 1))
    for y in signs:
        level = [0] * (n + 1)
        for h, mask in restrictions:
            ones = (mask ^ y).bit_count()
            level[h] += min(ones, m - ones)
        for j, row in enumerate(factors):
            lhs = 2 * sum(f * d for f, d in zip(row, level))
            if cube and y == 0:
                assert lhs == target[j]
            elif cube or j == 0:
                assert lhs >= target[j], (n, k, word, y, j)
            else:
                assert lhs > target[j], (n, k, word, y, j)
    return len(signs)


def small_supports():
    totals = [0, 0, 0]
    checks = 0
    for n in range(1, 7):
        rows = range(1 << n)
        layers = [sum(1 << x for x in rows if x.bit_count() == j)
                  for j in range(n + 1)]
        chars = [sum(1 << x for x in rows if (x & a).bit_count() % 2)
                 for a in rows]
        for k in range(1, n + 1):
            basis = parity_kernel(n, k)
            assert len(basis) == sum(comb(n, j) for j in range(n - k + 1))
            if len(basis) > 22:
                continue
            examples = {}
            cubes = set()
            count = 0
            left = span(basis[::2])
            right = span(basis[1::2])
            for x in left:
                for y in right:
                    word = x ^ y
                    if word == 0:
                        continue
                    count += 1
                    hist = tuple((word & mask).bit_count() for mask in layers)
                    # Track every possible origin-cube witness separately.
                    if hist not in examples:
                        delta = verify_histogram(hist, k)
                        examples[hist] = (word, delta)
                    if examples[hist][1] == 0:
                        cubes.add(word)
            expected = {sum(1 << x for x in rows if (x | a) == a)
                        for a in rows if a.bit_count() == k}
            assert cubes == expected and count == (1 << len(basis)) - 1
            for word, _ in examples.values():
                checks += check_padded_support(n, k, word, chars)
            result = (count, len(examples), len(cubes))
            if (n, k) == (6, 4):
                assert result == (4194303, 2631, 15)
            print("window n,k", n, k, "supports, histograms, zero gaps", *result)
            totals = [a + b for a, b in zip(totals, result)]
    print("window totals", *totals)
    print("padded signed interval checks", checks)


def arithmetic_and_two_cubes():
    assert sum(Fraction(7, 5)**j / factorial(j) for j in range(6)) > 4
    assert Fraction(7 * 32, 10 * 31) < Fraction(3, 4)
    assert Fraction(125, 256) > Fraction(5, 11)
    assert Fraction(15, 28) > Fraction(1, 2) + Fraction(1, 31)
    assert (1 + 2 * Fraction(11, 10)**2) * Fraction(3, 64) < Fraction(1, 6)
    assert Fraction(61, 64)**32 > Fraction(1, 5) > 4 * Fraction(3, 128) * Fraction(11, 10)
    assert Fraction(3, 4)**5 < Fraction(1, 4)
    for k in range(1, 65):
        size = 1 << k
        m = 2 * (size - 1)
        total = 2 * sum(j * comb(k, j) for j in range(k + 1))
        assert total - k * (m // 2) == k
        N = 16 * k**2 * size
        den = 2 * N
        # Count weighted choices in each block by size, then pair them.
        by_size = [comb(k, j) * (den - 1)**(k - j) for j in range(k + 1)]
        empty, hit = by_size[0], sum(by_size[1:])
        whole = empty + hit
        assert whole == den**k and 2 * empty > whole
        minority = 0
        for ways1, ones1 in ((empty, 0), (hit, size // 2)):
            for ways2, ones2 in ((empty, 0), (hit, size // 2)):
                ones = ones1 + ones2
                minority += ways1 * ways2 * min(ones, m - ones)
        assert minority - (m // 2) * hit * whole == hit * (2 * empty - whole)
        assert 2 * den * minority > k * m * whole**2
    print("constants and symmetric differences k=1..64 checked")


def exceptional_pair(h):
    """Average over ordinary choices for every possible initial sign vector."""
    s = 2 * h + 1
    m = s + 5
    even = [x for x in range(1 << (s + 1)) if x.bit_count() % 2 == 0]
    # Simultaneously permute the unit rows and their ordinary coordinates.
    # Keep the all-ones row distinguished.
    orbits = Counter()
    for i in even:
        for j in even:
            if (i & j).bit_count() % 2:
                pairs = [((i >> r) & 1, (j >> r) & 1) for r in range(s + 1)]
                orbits[tuple(sorted(pairs[:-1]) + pairs[-1:])] += 1
    count = sum(orbits.values())
    assert count == {1: 24, 2: 480, 3: 8064}[h]
    threshold = Fraction(33 * 35, 32 * 32)
    weights = [Fraction(33, 32), Fraction(17, 16)] + [Fraction(35, 32)] * s
    assert all(t < threshold for t in weights)
    assert [(i, j) for j in range(len(weights)) for i in range(j)
            if weights[i] * weights[j] < threshold] == [(0, 1)]
    denominator = 32 * 16 * 32**s
    numerator = 33 * 17 * 35**s
    assert Fraction(numerator, denominator) / threshold <= 2
    if h <= 2:
        assert numerator <= 2 * denominator
    maximum = 0
    for pairs in orbits:
        columns = [0b1010, 0b1100]
        for r, pair in enumerate(pairs, start=4):
            for j, bit in enumerate(pair):
                columns[j] |= bit << r
        columns.extend((1 << (4 + r)) | (1 << (m - 1)) for r in range(s))
        assert all(c.bit_count() % 2 == 0 for c in columns)
        assert (columns[0] & columns[1]).bit_count() % 2 == 0
        # Initial arbitrary signs include every shift, as well as any
        # realization of a shifted extra heavy column. The update for one
        # independent choice averages identity and XOR with its column.
        vals = [abs(m - 2 * x.bit_count()) for x in range(1 << m)]
        for c, w in zip(columns, weights, strict=True):
            num = w.numerator - w.denominator
            vals = [w.denominator * v + num * vals[x ^ c] for x, v in enumerate(vals)]
        maximum = max(maximum, max(vals))
    worst_ratio = Fraction(maximum, m * numerator) * threshold
    assert worst_ratio < 1
    print("pair h", h, "assignments, orbits, worst ratio", count, len(orbits), worst_ratio)
    for heavy in range(2 if h <= 2 else 1):
        assignments = count << (m * heavy)
        print("  heavy", heavy, "assignments, shifts covered",
              assignments, assignments << (s + 2 + heavy))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    try:
        arithmetic_and_two_cubes()
        small_supports()
        for h in range(1, 4):
            exceptional_pair(h)
    except Exception:
        print("FAIL")
        raise
    print("PASS")
