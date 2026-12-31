"""Independent formal-coefficient tests for three boundary notes. Standard library only."""

from collections import defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def interpolate(p, m):
    # Each block 1+u+v+tuv is computed by a sum or product of affine leaves.
    result = [0] * (4 ** (m - 1))
    for t in range(m):
        weight = pow(prod(t - r for r in range(m) if r != t), -1, p)
        # At t=1 the product form has two separate, valid, linear factors.
        if t == 0:
            block = (1, 1, 1, 0)
        else:
            inv = pow(t, -1, p)
            block = (1, inv*t % p, inv*t % p, inv*t*t % p)
        check((block[3] == block[1] * block[2]) == (t == 1), "commutator")
        row = [weight]
        for _ in range(m - 1):
            row = [a * b % p for a in block for b in row]
        result = [(a + b) % p for a, b in zip(result, row)]
    check(result == [0] * (len(result)-1) + [1], "interpolated monomial")
    if (p, m) == (3, 3):
        print("F3 m=3 k=1 coefficients by support mask", result)


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def support(f):
    out = 0
    for t, c in enumerate(f):
        if c:
            out |= t
    return out


def weak(f):
    full = support(f)
    for i in bits(full):
        seen = 0
        for t, c in enumerate(f):
            if c and not (i & t):
                seen |= t
        if seen != full ^ i:
            return False
    return True


def weak_forms(p, n):
    """Generate weak full-support ROFs modulo output scaling and translation.

    Parent addition can use one relative scale. Parent multiplication can use
    two individual translations. Weak children are necessary by disjointness.
    Test the resulting polynomial's weak condition from its coefficients.
    """
    width = 1 << n

    @cache
    def build(mask):
        if mask.bit_count() == 1:
            return {tuple(int(k == mask) for k in range(width))}
        found = set()

        def add(f):
            if weak(f) and support(f) == mask:
                scale = pow(next(c for c in reversed(f) if c), -1, p)
                found.add(tuple(c*scale % p for c in f))

        left = (mask - 1) & mask
        while left:
            right = mask ^ left
            if left < right:
                for f, g in product(build(left), build(right)):
                    for r in range(1, p):
                        add(tuple((x + r*y) % p for x, y in zip(f, g)))
                    for a, b in product(range(p), repeat=2):
                        # (f+a)(g+b) minus its constant.
                        h = [(f[k & left] + a*int(k & left == 0)) *
                             (g[k & right] + b*int(k & right == 0)) % p
                             if not k & ~mask else 0 for k in range(width)]
                        h[0] = 0
                        add(h)
            left = (left - 1) & mask
        return found

    return build(width - 1)


def weak_tests(p, n):
    forms = weak_forms(p, n)
    full = (1 << n) - 1
    mult = 0
    exceptional = 0
    for f in forms:
        for i in bits(full):
            derivative = tuple(f[k | i] if not k & i else 0 for k in range(full+1))
            check(weak(derivative), "derivative")
        if not f[full]:
            continue
        mult += 1
        if n == 3:
            # For every possible scaling of this first summand the complement
            # P3-aF must fail even the weak test, or fail membership as a ROF.
            for a in range(1, p):
                h = tuple((int(k == full)-a*c) % p for k, c in enumerate(f))
                check(support(h) == full, "two-term complementary support")
                scale = pow(next(c for c in reversed(h) if c), -1, p)
                check(tuple(c*scale % p for c in h) not in forms, "P3 representation")
        offsets = {i: f[full ^ i] for i in bits(full)}
        check(all(offsets.values()), "zero leaf offset")
        for i, b in offsets.items():
            shifted = [j for j, d in offsets.items() if j != i and
                       (f[full ^ i ^ j] - b*d) % p]
            check(len(shifted) <= 1, "two nonzero sibling corrections")
            bad = []
            for t in range(p):
                if (t + b) % p == 0:
                    continue
                restricted = tuple((c+t*f[k | i]) % p if not k & i else 0
                                   for k, c in enumerate(f))
                if not weak(restricted):
                    bad.append(t)
            check(len(bad) <= len(shifted), "exception without sibling correction")
            exceptional += len(bad)
    print(f"F{p} n={n} weak classes={len(forms)} multiplicative={mult} "
          f"exceptional assignments={exceptional}")
    return forms


def four_variable_tests(forms):
    # Restore f(0)=1 and scale each orbit so all linear coefficients are one.
    forms = sorted((1,) + tuple(c*f[1] % 3 for c in f[1:]) for f in forms
                   if f[1] and len({f[i] for i in bits(15)}) == 1)
    edges = [x | y for x, y in combinations(bits(15), 2)]
    valid = [f for f in forms if all(f[e] != 1 for e in edges)]
    check(len(valid) == len({tuple(f[e] for e in edges) for f in valid}) == 52,
          "normalized factor count or quadratic collision")
    # Degree <=2 in each variable. Ordinary base-3 exponent addition has no carry.
    digit = {i: 3**j for j, i in enumerate(bits(15))}
    index = [sum(digit[i] for i in bits(k)) for k in range(16)]
    grouped = defaultdict(list)
    proper = defaultdict(int)
    for f, g in combinations_with_replacement(valid, 2):
        h = [0] * 81
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                h[index[i] + index[j]] += a*b
        h = tuple(z % 3 for z in h)
        grouped[tuple(f[e]+g[e] for e in edges)].append(h)
        proper[tuple(z for k, z in enumerate(h)
                     if any((k // j) % 3 == 0 for j in digit.values()))] += 1
    triples = sum(comb(len(rows), 3) for rows in grouped.values())
    bad = sum(all((a+b+c) % 3 == 0 for a, b, c in zip(f, g, h))
              for rows in grouped.values() for f, g, h in combinations(rows, 3))
    check((len(grouped), triples, bad) == (645, 5130, 0), "restricted triples")
    check(max(proper.values()) == 2, "two-factor matching boundary")
    print(f"F3 n=4 valid={len(valid)} edge classes={len(grouped)} "
          f"tested triples={triples} zero triples={bad} "
          f"equal-deletion pairs={sum(comb(z, 2) for z in proper.values())}")
    return set(valid)


@cache
def ternary_factors(n):
    """Edge 0 or 2. A realizable pattern has a uniform cut in every induced set.
    Each monomial of degree d>0 has coefficient 2^(d-1) on cliques, else 0.
    """
    edges = [i | j for i, j in combinations(bits((1 << n)-1), 2)]
    out = set()
    for mask in range(1 << len(edges)):
        color = {pair: (mask >> k) & 1 for k, pair in enumerate(edges)}
        poly = [1] * (1 << n)
        for subset in range(1, 1 << n):
            if subset.bit_count() <= 1:
                continue
            inside = [e for e in edges if e & subset == e]
            left = (subset-1) & subset
            while left:
                if len({color[e] for e in inside if e & left and e & ~left}) == 1:
                    break
                left = (left-1) & subset
            if not left:
                break
            poly[subset] = (pow(2, subset.bit_count()-1, 3)
                            if all(color[e] for e in inside) else 0)
        else:
            out.add(tuple(poly))
    return out


@cache
def one_read(n):
    # One distinguished factor contains the first variable.
    full = (1 << n) - 1
    out = set(ternary_factors(n))
    for first in range(1, full, 2):
        b = first.bit_count()

        def compress(k, subset):
            return sum(1 << j for j, i in enumerate(bits(subset)) if i & k)

        pairs = [(compress(k, first), compress(k, full ^ first)) for k in range(full+1)]
        for f, g in product(ternary_factors(b), one_read(n-b)):
            out.add(tuple(f[i]*g[j] % 3 for i, j in pairs))
    return out


def ternary_tests(n, want):
    rows = sorted(one_read(n))
    projections = {r[:-1]: r[-1] for r in rows}
    check(len(projections) == len(rows), "one-read deletion")
    pairs = 0
    for f, g in combinations(rows, 2):
        neg = tuple((-x-y) % 3 for x, y in zip(f, g))
        top = projections.get(neg[:-1])
        if top is not None and top != neg[-1]:
            pairs += 1
    print(f"F3 n={n} one-read profiles={len(rows)} cancelling first pairs={pairs}")
    check((len(rows), pairs) == want, "one-read count")


def five_variable_power_test():
    # An equal deletion of coprime products requires a match for every
    # restricted factor, regardless of integer multiplicity. Discard those
    # multiplicities entirely, retaining just incidence as a necessary test.
    forms = sorted(ternary_factors(5))
    fibers = [defaultdict(int) for _ in range(5)]
    for a, f in enumerate(forms):
        for j, bit in enumerate(bits(31)):
            fibers[j][tuple(c for s, c in enumerate(f) if not s & bit)] |= 1 << a
    mates = [[] for _ in forms]
    for d in fibers:
        for group in d.values():
            for vertex in bits(group):
                mates[vertex.bit_length()-1].append(group ^ vertex)
    tested = survivors = 0
    for a, row in enumerate(mates):
        coverage = defaultdict(int)
        for j, group in enumerate(row):
            for b in bits(group):
                coverage[b.bit_length()-1] |= 1 << j
        # Thus each side must use exactly 3 distinct factors if it uses <=3.
        check(all(c.bit_count() <= 2 for c in coverage.values()), "three deletions")
        for x, y, z in combinations(coverage, 3):
            if coverage[x] | coverage[y] | coverage[z] != 31:
                continue
            tested += 1
            # Can any positive side match all deletions of all negative factors?
            positive = ~((1 << x) | (1 << y) | (1 << z))
            for u, v, w in zip(mates[x], mates[y], mates[z]):
                positive &= u | v | w
            if (positive.bit_count() >= 3 and
                    all(positive & group for b in (x, y, z) for group in mates[b])):
                survivors += 1
    print(f"F3 n=5 k<=3 valid={len(forms)} anchor-triples={tested} survivors={survivors}")
    check(survivors == 0, "power incidence test")


def run():
    for p in (2, 3, 5, 7):
        for m in range(2, p + 1):
            interpolate(p, m)
        weak_tests(p, 3)
    valid = four_variable_tests(weak_tests(3, 4))
    check(valid == ternary_factors(4), "agreement of the two enumerations")
    ternary_tests(4, (109, 54))
    ternary_tests(5, (1053, 0))
    five_variable_power_test()
    print("PASS")


if __name__ == "__main__":
    try:
        run()
    except Exception:
        print("FAIL")
        raise
