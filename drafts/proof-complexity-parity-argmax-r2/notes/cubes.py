"""Finite forbidden-cube certificates for the scout, with all rows encoded as bitmasks."""
from itertools import combinations, permutations, product
from collections import Counter



def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def cubes(k, n):
    """Pairwise disjoint switch masks. Every output switches either 0, 1 or
    k times, and one switch changes precisely the nonempty all-k subset.
    """
    N = 1 << (k*n)
    low = (1 << k) - 1
    masks = [sum((((x >> (k*i)) & low).bit_count() % 2) << i for i in range(n))
             for x in range(N)]
    edges = set()
    for dirs in combinations(range(1, N), k):
        if any(a & b for a, b in combinations(dirs, 2)):
            continue
        effects = [masks[a] for a in dirs]
        common = effects[0]
        for mask in effects[1:]:
            common &= mask
        if not common or common not in effects:
            continue
        if any((a & b) != common for a, b in combinations(effects, 2)):
            continue
        offsets = [sum(m for i, m in enumerate(dirs) if t >> i & 1)
                   for t in range(1 << k)]
        for x in range(N):
            orbit = tuple(sorted(x ^ d for d in offsets))
            if x == orbit[0]:
                edges.add(orbit)
    return sorted(edges)


def slice_representatives():
    """All square-free two-block slices, modulo translations and block/bit permutations."""
    forbidden = [sum(1 << x for x in e) for e in cubes(2, 2)]
    allowed = [v for v in range(1 << 16) if not any((v & e) == e for e in forbidden)]
    pop = Counter(v.bit_count() for v in allowed)
    print('k=2 n=2 rectangles and histogram', len(forbidden), sorted(pop.items()))
    require(len(forbidden) == 64 and max(pop) == 9, 'wrong two-block calibration')
    maps = [p + q for p in permutations((0, 1)) for q in permutations((2, 3))]
    maps += [p[2:] + p[:2] for p in maps]
    actions = [[sum(((x >> i) & 1) << j for i, j in enumerate(p)) ^ b for x in range(16)]
               for b in range(16) for p in maps]
    unseen = {v for v in allowed if v.bit_count() >= 7}
    result = []
    while unseen:
        v = min(unseen)
        occupied = [x for x in range(16) if v >> x & 1]
        unseen -= {sum(1 << act[x] for x in occupied) for act in actions}
        result.append(v)
    return result


def three_blocks():
    import z3
    reps = slice_representatives()
    edges = cubes(2, 3)
    q = z3.Solver()
    q.set(timeout=120000)
    win = [z3.Bool(f'W{i}') for i in range(64)]
    q.add(z3.PbGe([(w, 1) for w in win], 28))
    for e in edges:
        q.add(z3.Or([z3.Not(win[i]) for i in e]))
    checks = []
    for d in (9, 8, 7):
        # A largest slice has d rows. Every parallel slice has at least
        # 28 - 3*d, since the other three contain at most d rows each.
        for k in range(3):
            for t in range(4):
                sl = [(win[i], 1) for i in range(64) if ((i >> (2*k)) & 3) == t]
                q.add(z3.PbLe(sl, d), z3.PbGe(sl, 28 - 3*d))
        count = 0
        for v in reps:
            if v.bit_count() != d:
                continue
            first = [win[j] if (v >> j) & 1 else z3.Not(win[j]) for j in range(16)]
            result = q.check(*first)
            require(result == z3.unsat, f'Unresolved d={d}, first slice={v}, {result}')
            count += 1
        checks.append(count)
    print('k=2 n=3 rectangles, UNSAT branches at d=9,8,7', len(edges), checks)
    require(len(edges) == 2704 and checks == [2, 9, 31], 'wrong orbit counts')


def two_blocks():
    edges = cubes(3, 2)
    nonzero = set(range(1, 8))
    counts = []
    # Translate the exceptional row and column to 0. For >=50 winning cells,
    # every one-hole row has its hole in column 0. Dually for one-hole columns.
    # The residual ell by ell array has two holes in every row and column.
    for ell in range(6):
        count = 0
        for cols in combinations(sorted(nonzero), ell):
            pairs = [(a, b) for a, b in combinations(cols, 2) if a & b == 0]
            for choices in product(pairs, repeat=ell):
                if any(sum(c in pair for pair in choices) != 2 for c in cols):
                    continue
                for rows in combinations(sorted(nonzero), ell):
                    if any((rows[i] & rows[j]) and set(choices[i]).intersection(choices[j])
                           for i, j in combinations(range(ell), 2)):
                        continue
                    holes = ((nonzero - set(cols)) | {8*i for i in nonzero - set(rows)}
                             | {8*i+j for i, pair in zip(rows, choices) for j in pair})
                    require(len(holes) == 14 and any(holes.isdisjoint(e) for e in edges),
                            f'Unresolved hole set {holes}')
                    count += 1
        counts.append(count)
    print('k=3 n=2 cubes, hole sets eliminated by residual size', len(edges), counts)
    require(len(edges) == 688 and counts == [1, 0, 36, 6, 72, 0], 'wrong hole counts')


if __name__ == '__main__':
    three_blocks()
    two_blocks()
