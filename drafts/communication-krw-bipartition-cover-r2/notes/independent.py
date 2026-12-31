#!/usr/bin/env python3
"""Independent finite checks for the all-cuts construction. Pure integer/rational arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt


def check(test, *details):
    if not test:
        raise AssertionError(details)


def edges(k):
    return tuple(combinations(range(k), 2))


def cuts(k):
    # Exactly one representative of every unordered nontrivial cut.
    return tuple(frozenset(i for i in range(k) if mask >> i & 1)
                 for mask in range(1, (1 << k) - 1, 2))


def isolated(k, side):
    other = frozenset(range(k)) - side
    return next(iter(side if len(side) == 1 else other)) if min(len(side), len(other)) == 1 else None


def partitions(k, word=(0,)):
    # All equality patterns of frequency coordinates, up to renaming residues.
    if len(word) == k:
        yield word
    else:
        for a in range(max(word) + 2):
            yield from partitions(k, word + (a,))


def check_topology(k):
    pairs = edges(k)
    masks = {}
    for side in cuts(k):
        # Each bit detects a particular private dot product in the phase.
        masks[side] = sum(1 << (e * len(pairs) + g)
                          for e, ij in enumerate(pairs) for g, ab in enumerate(pairs)
                          if set(ij).isdisjoint(ab) and len(side.intersection(ab)) == 1)
    patterns = count = 0
    lowest = len(pairs) ** 2
    for u in partitions(k):
        patterns += 1
        active = sum(((1 << len(pairs)) - 1) << (e * len(pairs))
                     for e, (i, j) in enumerate(pairs) if u[i] != u[j])
        common = len(set(u)) == 1
        exceptions = {s for s in range(k) if len(set(u[:s] + u[s + 1:])) == 1}
        for side, mask in masks.items():
            terms = (mask & active).bit_count()
            s = isolated(k, side)
            check((terms == 0) == (common or s in exceptions), k, side, u, terms)
            if terms:
                lowest = min(lowest, terms)
            count += 1
    print(f"  k={k}: {patterns} frequency partitions x {len(masks)} cuts = {count},"
          f" minimum positive crossing count {lowest}")


def divergence(k, q, edge_values):
    f = [0] * k
    for (i, j), value in zip(edges(k), edge_values, strict=True):
        f[i] += value
        f[j] -= value
    return tuple(x % q for x in f)


def check_labels(k, q):
    # With every dot product fixed and non-star shifts fixed, enumerate
    # just the independent shifts on edges meeting the final vertex.
    pairs = edges(k)
    blocks = {i: set() for i in range(k)}
    for edge in pairs:
        available = sorted(set(range(k)) - set(edge))
        blocks[available[0]].add((edge, "shift"))
        for a, b in combinations(available, 2):
            blocks[a].add((edge, (a, b)))
            blocks[b].add((edge, (a, b)))
    for i, entries in blocks.items():
        check(all(i not in edge for edge, _ in entries), i)
    offsets = tuple((i * i + j + 1) % q for i, j in pairs)
    images = set()
    for star in product(range(q), repeat=k - 1):
        vals = [d + (star[i] if j == k - 1 else 0)
                for (i, j), d in zip(pairs, offsets, strict=True)]
        f = divergence(k, q, vals)
        check(sum(f) % q == 0, k, q, f)
        images.add(f)
    check(len(images) == q ** (k - 1), k, q)
    return sorted(images)


def check_binary_space():
    # Small auxiliary case k=4,q=2,m=1. Here 2 does not divide k-1.
    # Each edge owns three bits, one shift and one dot product of two bits.
    counts = Counter()
    for word in range(1 << 18):
        vals = [((word >> r) & 1) ^ (((word >> (r + 1)) & 3) == 3)
                for r in range(0, 18, 3)]
        counts[divergence(4, 2, vals)] += 1
    check(len(counts) == 8 and set(counts.values()) == {1 << 15}, counts)
    print("  262144 binary inputs give 32768 occurrences of each of 8 divergences")


def root_sum(hist):
    # For prime q, equal counts in residues 1,...,q-1 certify the root
    # sum is the integer hist[0]-hist[1], without computing any roots.
    check(len(set(hist[1:])) == 1, hist)
    return hist[0] - hist[1]


def dot(x, y, q):
    return sum(a * b for a, b in zip(x, y, strict=True)) % q


def check_cross_matrix(q, m):
    vectors = list(product(range(q), repeat=m))
    n = len(vectors)
    exps = [[dot(x, y, q) for y in vectors] for x in vectors]
    for i, row in enumerate(exps):
        for j, col in enumerate(exps):
            hist = [0] * q
            for a, b in zip(row, col, strict=True):
                hist[(a - b) % q] += 1
            check(root_sum(hist) == n * int(i == j), q, m, i, j)
    if q in (2, 3):
        # All subsets on both sides. Use only integer squared moduli.
        subsets = [[i for i in range(n) if mask >> i & 1] for mask in range(1 << n)]
        for left in subsets:
            for right in subsets:
                counts = [0] * q
                for i in left:
                    for j in right:
                        counts[exps[i][j]] += 1
                sqmod = ((counts[0] - counts[1]) ** 2 if q == 2 else
                         sum(x * x for x in counts) - sum(x * y for x, y in combinations(counts, 2)))
                check(sqmod <= n * len(left) * len(right), q, m, left, right)
        print(f"  q={q}, m={m}: exact Gram and {len(subsets)**2} rectangles")
    else:
        print(f"  q={q}, m={m}: exact Gram of size {n}")


def check_fourier(k, q, sample):
    """Reconstruct the whole indicator and all exceptional sums on every y in H."""
    points = check_labels(k, q)
    freqs = [u + (0,) for u in product(range(q), repeat=k - 1)]
    coeff = (1,) * (k - 1) + ((1 - k) % q,)
    kernels = [freqs]
    for s in range(k):
        kernels.append([u for u in freqs if len(set(u[:s] + u[s + 1:])) == 1])
    kernels.append([(0,) * k])
    # Group characters by residue at each possible difference y-b*c.
    sums = {}
    for h in points:
        values = []
        for group in kernels:
            hist = [0] * q
            for u in group:
                hist[dot(u, h, q)] += 1
            values.append(root_sum(hist))
        sums[h] = values
    for values in [(q - 1,), tuple(sample), tuple(range(q))]:
        targets = {tuple(a * b % q for a in coeff) for b in values}
        projections = [{t[i] for t in targets} for i in range(k)]
        for y in points:
            recovered = [0] * len(kernels)
            for t in targets:
                h = tuple((yi - ti) % q for yi, ti in zip(y, t, strict=True))
                for i, val in enumerate(sums[h]):
                    recovered[i] += val
            check(recovered[0] == len(points) * (y in targets), k, q, y)
            check(recovered[-1] == len(values), k, q, y)
            for i in range(k):
                check(recovered[i + 1] == q * (y[i] in projections[i]), k, q, y, i)
            if len(values) < q:
                check(all(yi in proj for yi, proj in zip(y, projections, strict=True))
                      == (y in targets), k, q, y)
    print(f"  k={k}, q={q}: all {len(points)} target-space points, singleton,"
          f" B={tuple(sample)}, and full line")


def check_powers():
    cases = 0
    for k in range(4, 13):
        m = 3 * k - 1
        for q in (5, 7, 11, 13, 17, 19, 23, 29, 31):
            if q < k:
                continue
            rho = Fraction(1, q ** (k - 2))
            for n in range(1, q + 1):
                beta = Fraction(n, q)
                mu = rho * beta
                for delta in (mu, (mu + 1) / 2, Fraction(1)):
                    squared_error = n * delta / (q ** m)
                    check(squared_error <= (mu * delta / (n * q)) ** 2, k, q, n)
                    check(squared_error <= (rho * delta / q ** 2) ** 2, k, q, n)
                    if delta == mu:
                        check(squared_error == (rho * delta / q ** 2) ** 2, k, q, n)
                    mixed_cap = rho * delta * (1 + Fraction(1, q ** 2))
                    balanced_cap = mu * delta * (1 + Fraction(1, n * q))
                    check(mu * delta / mixed_cap == beta / (1 + Fraction(1, q ** 2)), k, q, n)
                    check(mu * delta / balanced_cap == 1 / (1 + Fraction(1, n * q)), k, q, n)
                    # For the whole line D, the Fourier l1 norm is 1.
                    check(delta / q ** m <= (rho * delta / q ** 2) ** 2 / n, k, q, n)
                    cases += 1
    print(f"  {cases} rational threshold checks, including singleton B and full D")


def check_sphere(k, alphabet, dim, q):
    check(q > 1 and all(q % d for d in range(2, isqrt(q) + 1)), q)
    base = (k - 1) * (alphabet - 1) + 1
    check(base ** dim <= q, k, base, dim, q)
    shells = {}
    for x in product(range(alphabet), repeat=dim):
        label = sum(a * base ** i for i, a in enumerate(x))
        shells.setdefault(sum(a * a for a in x), []).append(label)
    sample = max(shells.values(), key=len)
    n = len(sample)
    check(n * (dim * (alphabet - 1) ** 2 + 1) >= alphabet ** dim, k, q)
    averages = {(k - 1) * b % q: b for b in sample}
    for row in product(sample, repeat=k - 1):
        target = averages.get(sum(row) % q)
        check(target is None or all(x == target for x in row), k, q, row, target)
    print(f"  k={k}, q={q}: base {base}, dimension {dim}, {n} labels,"
          f" {n ** (k - 1)} sums tested")


def main():
    print("Equality patterns and cuts")
    for k in range(4, 9):
        check_topology(k)
    print("Uniformity and crossing matrices")
    check_binary_space()
    for q, m in ((2, 3), (3, 2), (5, 2), (7, 1)):
        check_cross_matrix(q, m)
    print("Star shifts, cylinder equivalence and exact Fourier reconstruction")
    for k, q, sample in ((4, 5, (0, 1)), (4, 7, (1, 5)), (4, 13, (0, 1, 4)),
                         (5, 5, (1, 2))):
        check_fourier(k, q, sample)
    print("Powers and sphere samples")
    check_powers()
    check_sphere(4, 3, 3, 347)
    check_sphere(5, 3, 4, 6563)
    check_sphere(6, 2, 5, 7789)
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("FAIL")
        raise
