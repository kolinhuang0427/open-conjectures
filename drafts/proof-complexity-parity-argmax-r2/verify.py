"""Independent finite checks for block parity argmax. Requires z3-solver.

Rows and responses use low bits for the first block. A subset of rows is
a bitset with bit x recording row x. No coefficient bound is used for the
three small global optima. Those checks use both enumeration and Boolean SAT.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product

import z3


def require(test, detail):
    if not test:
        raise AssertionError(detail)


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def block(x, k, i):
    return (x >> (i * k)) & ((1 << k) - 1)


def target(x, k, n):
    return sum((block(x, k, i).bit_count() % 2) << i for i in range(n))


def mixed(k, n):
    for a in range(1, 1 << (k * n)):
        for b in range(1, 1 << n):
            if a.bit_count() + b.bit_count() <= k:
                yield a, b


def wins(scores, p):
    return all(scores[p] >= y + 1 for v, y in enumerate(scores) if v != p)


def forbidden(k, n, expected):
    """Partition input bits into fixed bits (0) or one of k switches.

    For each coset, certify the sum of target-minus-rival comparisons is
    zero on each possible mixed monomial and each label indicator separately.
    """
    rows = range(1 << (k * n))
    p = [target(x, k, n) for x in rows]
    cubes = {}
    for partition in product(range(k + 1), repeat=k * n):
        masks = [sum(1 << i for i, j in enumerate(partition) if j == h)
                 for h in range(1, k + 1)]
        if not all(masks) or masks != sorted(masks):
            continue
        moves = [p[m] for m in masks]
        counts = [sum((u >> i) & 1 for u in moves) for i in range(n)]
        common = sum(1 << i for i, c in enumerate(counts) if c == k)
        if not common or common not in moves or any(1 < c < k for c in counts):
            continue
        space = [0]
        for m in masks:
            space += [x ^ m for x in space]
        remaining = set(rows)
        while remaining:
            origin = min(remaining)
            coset = {x ^ origin for x in space}
            require(len(coset) == 1 << k, (k, n, masks))
            cubes[sum(1 << x for x in coset)] = common
            remaining -= coset
    require(len(cubes) == expected, (k, n, len(cubes)))
    terms = list(mixed(k, n))
    for cube, flip in cubes.items():
        vertices = list(bits(cube))
        require(Counter(p[x] for x in vertices) ==
                Counter(p[x] ^ flip for x in vertices), ("offset", cube))
        for a, b in terms:
            total = sum((p[x] & b == b) - ((p[x] ^ flip) & b == b)
                        for x in vertices if x & a == a)
            require(total == 0, (k, n, cube, a, b))
    print(f"({k},{n}) {expected} cubes, each tested on {len(terms)} mixed terms and all offsets")
    return cubes


def slices_and_orbits(rectangles):
    allowed = [s for s in range(1 << 16)
               if not any(s & c == c for c in rectangles)]
    histogram = Counter(x.bit_count() for x in allowed)
    require(histogram == dict(enumerate(
        [1, 16, 120, 560, 1756, 3600, 4224, 2320, 448, 32])), histogram)
    # Two within-block swaps, block exchange, and 16 translations.
    left = {x for x in allowed if x.bit_count() >= 7}
    reps = []
    while left:
        rep = min(left)
        reps.append(rep)
        for i, j, exchange in product(range(2), repeat=3):
            order = [i, 1 - i, j + 2, 3 - j]
            if exchange:
                order = order[2:] + order[:2]
            perm = [sum(((x >> b) & 1) << a for a, b in enumerate(order))
                    for x in bits(rep)]
            left.difference_update(sum(1 << (x ^ t) for x in perm) for t in range(16))
    counts = Counter(x.bit_count() for x in reps)
    require(counts == {7: 31, 8: 9, 9: 2}, counts)
    print("(2,2) avoiding sets by size", [histogram[i] for i in range(10)])
    print("(2,3) slice orbits", dict(sorted(counts.items())))
    return allowed, reps


def sat_checks(rectangles, reps, cubes):
    w = [z3.Bool(f"w{x}") for x in range(64)]

    def solver(family, goal):
        s = z3.SolverFor("QF_FD")
        s.add(z3.AtLeast(*w, goal))
        for c in family:
            s.add(z3.Or([z3.Not(w[x]) for x in bits(c)]))
        return s

    for d in (7, 8, 9):
        s = solver(rectangles, 28)
        for i, a in product(range(3), range(4)):
            face = [v for x, v in enumerate(w) if block(x, 2, i) == a]
            s.add(z3.AtLeast(*face, 28 - 3 * d), z3.AtMost(*face, d))
        for r in reps:
            if r.bit_count() == d:
                fixed = [w[i] if (r >> i) & 1 else z3.Not(w[i]) for i in range(16)]
                require(s.check(*fixed) == z3.unsat, ("(2,3) SAT check", r))
    # At least one row and one column have 7 winners by averaging, since
    # a full row or column is forbidden. Translate them independently to 0.
    s = solver(cubes, 50)
    s.add(z3.AtLeast(*w[:8], 7), z3.AtLeast(*w[::8], 7))
    require(s.check() == z3.unsat, "(3,2) SAT check")
    print(f"Z3 {z3.get_version_string()} UNSAT for all 42 (2,3) cases and (3,2)")


def join_slices(allowed, reps, rectangles):
    """Solver-free exhaustion at (2,3). Keep exactly 28 rows, retaining
    a largest face r, and swap the last two input bits to make |A| >= |B|.
    Look up allowed final faces C as bitsets indexed by the list 'allowed'.
    """
    pairs = {p: [] for p in combinations(range(4), 2)}
    four = []
    for rect in rectangles:
        parts = {j: block(rect, 16, j) for j in range(4) if block(rect, 16, j)}
        if len(parts) == 2:
            first, second = parts.values()
            x, y = bits(second)
            pairs[tuple(parts)].append((first, x, y))
        elif len(parts) == 4:
            a, b, c, d = bits(rect)
            four.append((1 << a, 1 << (b - 16), c - 32, d - 48))
        else:
            require(len(parts) == 1, ("projection", rect))
    contains = [sum(1 << j for j, face in enumerate(allowed) if face >> x & 1)
                for x in range(16)]
    sizes = [sum(1 << j for j, face in enumerate(allowed) if face.bit_count() == m)
             for m in range(10)]

    @cache
    def compatible(i, j, face):
        ok = (1 << len(allowed)) - 1
        for first, x, y in pairs[i, j]:
            if face & first == first:
                ok &= ~(contains[x] & contains[y])
        return ok

    survivors = 0
    for r in reps:
        d = r.bit_count()
        ra, rb, rc = (compatible(0, j, r) for j in range(1, 4))
        # 2|A| >= |A| + |B| >= 28 - 2d.
        for m in range(14 - d, d + 1):
            for a_idx in bits(ra & sizes[m]):
                a = allowed[a_idx]
                bs = rb & compatible(1, 2, a)
                cs = rc & compatible(1, 3, a)
                exclude = [0] * 16
                for x, y, u, v in four:
                    if r & x and a & y:
                        exclude[u] |= contains[v]
                for h in range(28 - 2 * d - m, m + 1):
                    options = cs & sizes[28 - d - m - h]
                    if not options:
                        continue
                    for b_idx in bits(bs & sizes[h]):
                        b = allowed[b_idx]
                        last = options & compatible(2, 3, b)
                        survivors += last.bit_count()
                        for u in bits(b):
                            last &= ~exclude[u]
                            if not last:
                                break
                        require(not last, ("(2,3) avoiding set", r, a, b, last))
    require(survivors == 10113501, survivors)
    print(f"(2,3) {survivors} candidates after two-face constraints, 0 after four-face constraints")


def residual_holes(cubes):
    """A 2-regular bipartite graph splits into two perfect matchings
    by alternating edges around each even cycle. Generate matching pairs.
    """
    from itertools import permutations

    all_indices = set(range(1, 8))
    counts = []
    for size in range(6):
        seen = set()
        for rows in combinations(range(1, 8), size):
            for cols in combinations(range(1, 8), size):
                axes = {(i, 0) for i in all_indices.difference(rows)}
                axes |= {(0, j) for j in all_indices.difference(cols)}
                for f in permutations(cols):
                    for g in permutations(cols):
                        if any(a & b for a, b in zip(f, g)):
                            continue
                        if any(rows[f.index(j)] & rows[g.index(j)] for j in cols):
                            continue
                        holes = axes.union(zip(rows, f), zip(rows, g))
                        mask = sum(1 << (8 * i + j) for i, j in holes)
                        require(mask.bit_count() == 14, mask)
                        require(any(c & mask == 0 for c in cubes), ("(3,2)", mask))
                        seen.add(mask)
        counts.append(len(seen))
    require(counts == [1, 0, 36, 6, 72, 0], counts)
    print("(3,2) hole patterns by residual size", counts, "all contain a fully occupied cube")


def sign(b):
    return 1 - 2 * (b.bit_count() % 2)


def degree(table):
    """Boolean Möbius inversion in place on a copy."""
    coeff = table[:]
    for bit in range(len(table).bit_length() - 1):
        for x in range(len(table)):
            if x >> bit & 1:
                coeff[x] -= coeff[x ^ (1 << bit)]
    return max((x.bit_count() for x, a in enumerate(coeff) if a), default=-1)


def corrected(k, a, z):
    return sign(z) - (1 << k) * sign(a) * (z == a)


def proof_checks(k, n):
    q = 1 << k
    rows = range(q ** n)
    labels = range(1 << n)
    optimum = (q - 1) ** n
    # Literal clauses against each prohibited triple. The last clause
    # says t is not the all-ones assignment.
    clauses = list(product(range(n), range(q)))
    require(len(clauses) + 1 == n * q + 1, "clause count")
    cover_counts = [0] * len(rows)
    for x in rows:
        p = target(x, k, n)
        for u in labels:
            admissible = []
            for t in labels:
                if t == (1 << n) - 1:
                    continue
                if all(block(x, k, i) != a or ((u >> i) & 1) != a.bit_count() % 2
                       or (t >> i) & 1 for i, a in clauses):
                    admissible.append(t)
            require(len(admissible) == (1 << (p ^ u).bit_count()) - 1,
                    ("matrix", k, n, x, u))
    # None denotes the uncorrected degree-(k+1) construction.
    for box in [None, *rows]:
        won = 0
        for x in rows:
            p = target(x, k, n)
            z = [block(x, k, i) for i in range(n)]
            holes = 0
            if box is None:
                ds = list(map(sign, z))
            else:
                a = [block(box, k, i) for i in range(n)]
                holes = sum(v == w for v, w in zip(z, a))
                ds = [corrected(k, w, v) for v, w in zip(z, a)]
                cover_counts[x] += holes == 0
            sums = [0] * len(labels)
            for j in range(n + 1):
                if j:
                    for u in labels:
                        sums[u] += (1 - 2 * ((u >> (j - 1)) & 1)) * ds[j - 1]
                line = [j - 1 - y + (q + 2) * holes for y in sums]
                truth = [v >= 0 for v in line]
                if holes:
                    require(min(line) >= 4 * holes - 1, ("box margin", k, n, j))
                expected = [bool(holes or ((u ^ p) & ((1 << j) - 1))) for u in labels]
                require(truth == expected, ("prefix", k, n, j, box, x))
                if j:
                    # The conjunction of both restrictions equals F_{j-1}.
                    bit = 1 << (j - 1)
                    require(all((truth[u] and truth[u ^ bit]) == previous[u] for u in labels),
                            ("reduction", box, x, j))
                previous = truth
            require(wins(sums, p) == (holes == 0), ("extremizer", box, x))
            if not holes:
                # F_n agrees with all matrix extensions. Restricting the
                # final bit of the single-flip neighbor to p_n forces failure.
                require(not truth[p] and truth[p ^ (1 << (n - 1))] and
                        wins([-v for v in line], p), ("first failure", x, box))
                won += 1
        require(won == (len(rows) if box is None else optimum), ("wins", k, n, won))
    require(set(cover_counts) == {optimum}, "probability per box")
    # Exact expectations after m independent choices, with no log estimates.
    lower = -(-len(rows) // optimum)
    m = -(-(k * n + 1) * len(rows) // optimum)
    require(len(rows) * (len(rows) - optimum) ** m < len(rows) ** m, "cover")
    steps = 1 + sum(3 for _ in range(n))
    require(len(clauses) + 1 + steps == n * q + 3 * n + 2, "upper at k+1")
    require(lower <= len(clauses) + 2 + steps * m == n * q + 2 + (3 * n + 1) * m,
            "bounds at k")


def check_constructions():
    for k in range(1, 9):
        q = 1 << k
        for a in range(q):
            d = [corrected(k, a, z) for z in range(q)]
            require(degree(d) == k - 1 and degree(d + [-v for v in d]) == k,
                    ("degrees", k, a))
        plain = [sign(z) for z in range(q)]
        require(degree(plain + [-v for v in plain]) == k + 1, "degree collapse")
    cases = [(k, n) for k in range(1, 7) for n in range(1, 5) if k * n <= 6]
    for k, n in cases:
        proof_checks(k, n)
    print(f"Degrees for all omissions through k=8, matrix/lines/boxes for {len(cases)} cases")


def boundary_checks():
    # Mixed degree 2 with a cubic pure offset. No affine score difference
    # in (x,p2,p3) separates all eight rows, by zero signed moments.
    selected = []
    moment = Counter()
    for x in range(64):
        p = target(x, 2, 3)
        score = [-10 * (u.bit_count() % 2) +
                 sum(((u >> i) & 1) * (2 * ((x >> (2 * i)) & 1) - 1) for i in (1, 2))
                 for u in range(8)]
        a, b = (x >> 2) & 1, (x >> 4) & 1
        argmax = (a ^ b) + 2 * a + 4 * b
        require(wins(score, argmax), ("offset argmax", x))
        if wins(score, p):
            selected.append(x)
            features = [1] + [(x >> i) & 1 for i in range(6)] + [a, b]
            for j, value in enumerate(features):
                moment[j] += (2 * (p & 1) - 1) * value
    require(len(selected) == 8 and not any(moment.values()), (selected, moment))
    # Input-degree-only counterexample, using the written left-to-right order.
    won = []
    for x in range(16):
        word = f"{x:04b}"
        a, b, c, d = map(int, word)
        score = [u * (-1 - 3*a + 3*b + c + d) + v * (-1 + 2*c + 2*d)
                 + u*v * (1 + 5*a - 5*b - 2*c - 2*d)
                 for u, v in product(range(2), repeat=2)]
        if wins(score, target(x, 2, 2)):
            won.append(word)
        require(not wins([0] * 4, target(x, 2, 2)), "ties")
    require(won == "0000 0001 0010 0100 0111 1001 1010 1100 1101 1110".split(), won)
    print("Boundary witnesses verified on 8 and 10 rows respectively")


def independent_blocks():
    # All ternary intercepts and doubled ternary slopes on each block, with independently
    # chosen ternary offsets for the three labels other than 00.
    polynomials = []
    for a, b, c in product(range(-1, 2), repeat=3):
        d = [a + 2*b * (z & 1) + 2*c * (z >> 1) for z in range(4)]
        odd, even = next((i, j) for i in [1, 2] for j in [0, 3] if d[i] <= d[j])
        polynomials.append((d, [even if z == odd else z for z in range(4)]))
    best = 0
    for (d, f), (e, g) in product(polynomials, repeat=2):
        for a, b, c in product(range(-1, 2), repeat=3):
            reduced = set()
            for x, y in product(range(4), repeat=2):
                score = [0, a + d[x], b + e[y], c + d[x] + e[y]]
                if wins(score, target(x + 4*y, 2, 2)):
                    key = f[x], g[y]
                    require(key not in reduced, ("collision", d, e, key))
                    reduced.add(key)
            best = max(best, len(reduced))
    require(best <= 9, best)
    print(f"Independent-block injection for {3**9} scores, largest set {best}")


def perturbations(k, n):
    """Check arbitrary rational slopes along specified directions through
    the box omitting zero in each block. Comparisons use strict > 0.
    """
    from fractions import Fraction
    from random import Random

    rng = Random(37)
    rows, labels = range(1 << (k * n)), range(1 << n)
    threshold = ((1 << k) - 1) ** n
    terms = list(mixed(k, n))
    p = [target(x, k, n) for x in rows]
    gaps = []
    for x in rows:
        d = [corrected(k, 0, block(x, k, i)) for i in range(n)]
        scores = [sum(v * (1 - 2 * ((u >> i) & 1)) for i, v in enumerate(d))
                  for u in labels]
        gaps.append([scores[p[x]] - y for y in scores])
    require(sum(wins([-t for t in gaps[x]], p[x]) for x in rows) == threshold,
            ("larger box", k, n))

    def directions():
        for a, b in terms:
            yield [(x & a == a) * (u & b == b) for x in rows for u in labels]
        for label in labels:
            yield [int(u == label) for u in labels] * len(rows)
        for _ in range(16):
            # Mixed monomials and an independent offset on each label.
            offset = [rng.randint(-5, 5) for u in labels]
            coeff = [(a, b, rng.randint(-3, 3)) for a, b in terms]
            yield [offset[u] + sum(c for a, b, c in coeff if x & a == a and u & b == b)
                   for x in rows for u in labels]

    for idx, direction in enumerate(directions()):
        events = Counter()
        population = 0
        for x in rows:
            start = x << n
            low = high = None
            for u in labels:
                if u == p[x]:
                    continue
                slope = direction[start + p[x]] - direction[start + u]
                if not slope:
                    if gaps[x][u] <= 0:
                        break
                    continue
                cut = Fraction(-gaps[x][u], slope)
                if slope > 0 and (low is None or cut > low):
                    low = cut
                if slope < 0 and (high is None or cut < high):
                    high = cut
            else:
                if low is not None and high is not None and low >= high:
                    continue
                if low is None:
                    population += 1
                else:
                    events[low] += 1
                if high is not None:
                    events[high] -= 1
        # At a shared endpoint all intervals starting or ending there
        # exclude it. Testing the open cells suffices to find the maximum.
        best = population
        for endpoint in sorted(events):
            population += events[endpoint]
            best = max(best, population)
        require(best == threshold, ("perturbation", k, n, idx, best))
    print(f"({k},{n}) {idx+1} one-parameter families through the box, maximum {threshold}")


def main():
    check_constructions()
    boundary_checks()
    independent_blocks()
    small = forbidden(2, 2, 64)
    rectangles = forbidden(2, 3, 2704)
    cubes = forbidden(3, 2, 688)
    allowed, reps = slices_and_orbits(small)
    sat_checks(rectangles, reps, cubes)
    join_slices(allowed, reps, rectangles)
    residual_holes(cubes)
    perturbations(2, 4)
    perturbations(3, 3)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("FAIL", exc)
        raise
    print("PASS")
