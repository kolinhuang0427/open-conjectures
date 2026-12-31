"""Second, solver-free search for 28 rows when k=2,n=3.

This reuses the same cube generator and symmetry representatives as cubes.py.
It checks all assignments of the remaining three slices via integer bit sets.
"""
from cubes import cubes, require, slice_representatives


def split(edge):
    rows = [0] * 4
    for x in edge:
        rows[x >> 4] |= 1 << (x & 15)
    return tuple(rows)


def options(obstructions, fixed):
    return {other for first, other in obstructions if (fixed & first) == first}


def allowed(config, forbidden):
    return all((config & pair) != pair for pair in forbidden)


def solve():
    representatives = slice_representatives()
    forbidden = [sum(1 << x for x in e) for e in cubes(2, 2)]
    slices = [v for v in range(1 << 16) if allowed(v, forbidden)]
    pairs = {j: [] for j in (1, 2, 3)}
    full = []
    for e in cubes(2, 3):
        edge = split(e)
        support = [i for i, mask in enumerate(edge) if mask]
        # A projection of an affine square has 1, 2 or 4 points.
        if len(support) == 4:
            full.append(edge)
        elif len(support) == 2:
            if support[0] == 0:
                j = support[1]
                pairs[j].append((edge[0], edge[j]))
        else:
            require(len(support) == 1, 'unexpected rectangle projection')
    # Translating the last block by i sends a pair of slices i,j to 0,i XOR j.
    for fixed in representatives:
        d = fixed.bit_count()
        pools = []
        for j in (1, 2, 3):
            avoid = options(pairs[j], fixed)
            groups = [[] for _ in range(d + 1)]
            for v in slices:
                size = v.bit_count()
                if 28 - 3*d <= size <= d and allowed(v, avoid):
                    groups[size].append(v)
            pools.append(groups)
        crossing = [(a, b, c) for r, a, b, c in full if r & fixed]
        # By deletion it suffices to rule out exactly 28. Swapping the last
        # block's two bits exchanges slices 1 and 2 while fixing 0 and 3.
        for p in range(d + 1):
            for q in range(p, d + 1):
                t = 28 - d - p - q
                if not 0 <= t <= d:
                    continue
                A, B, C = pools[0][p], pools[1][q], pools[2][t]
                columns = {1 << j: sum(1 << i for i, v in enumerate(C) if v >> j & 1)
                           for j in range(16)}

                def neighbors(mask, delta):
                    avoid = options(pairs[delta], mask)
                    return sum(1 << i for i, v in enumerate(C) if allowed(v, avoid))

                neighbors_b = [neighbors(b, 2 ^ 3) for b in B]
                for a in A:
                    avoid = options(pairs[1 ^ 2], a)
                    neighbors_a = neighbors(a, 1 ^ 3)
                    threats = [(v, columns[w]) for u, v, w in crossing if a & u]
                    for b, nb in zip(B, neighbors_b):
                        available = neighbors_a & nb
                        if not available or not allowed(b, avoid):
                            continue
                        for v, forbidden_c in threats:
                            if b & v:
                                available &= ~forbidden_c
                            if not available:
                                break
                        require(not available, f'survivor in slice {fixed}')
    print('No 28-row survivor in', len(representatives), 'largest-slice branches')


if __name__ == '__main__':
    solve()
