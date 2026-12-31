"""Replay the position-splitting construction in spiky-equivalence.md.

The bucket assignment is only needed for the layer count. Exact recovery must
hold for every assignment, including collisions and repeated, cancelling gates.
"""
from collections import defaultdict
from itertools import product
from math import comb
from random import Random


def split(rows, cols, buckets):
    row_slots = defaultdict(lambda: defaultdict(list))
    col_slots = defaultdict(lambda: defaultdict(list))
    # Different order on the two sides exercises independent local positions.
    for sides, slots, order in (
        (rows, row_slots, range(len(buckets))),
        (cols, col_slots, reversed(range(len(buckets)))),
    ):
        seen = defaultdict(int)
        for gate in order:
            for index, value in enumerate(sides[gate]):
                if value:
                    key = buckets[gate], index
                    slots[gate][seen[key]].append(index)
                    seen[key] += 1

    layers = defaultdict(list)
    for t, bucket in enumerate(buckets):
        for a, I in row_slots[t].items():
            for b, J in col_slots[t].items():
                layers[bucket, a, b].append((t, I, J))

    covered = set()
    output = defaultdict(int)
    for terms in layers.values():
        used_rows, used_cols = set(), set()
        for t, I, J in terms:
            assert used_rows.isdisjoint(I) and used_cols.isdisjoint(J)
            used_rows.update(I)
            used_cols.update(J)
            for i, j in product(I, J):
                assert (t, i, j) not in covered
                covered.add((t, i, j))
                output[i, j] += rows[t][i] * cols[t][j]

    for i, j in product(range(len(rows[0])), range(len(cols[0]))):
        total = 0
        for t in range(len(buckets)):
            value = rows[t][i] * cols[t][j]
            assert ((t, i, j) in covered) == bool(value)
            total += value
        assert output[i, j] == total
    return len(layers)


def main():
    # All triples of nonempty two-bit row and column masks.
    sides = [(a, -b) for a, b in ((0, 1), (1, 0), (1, 1))]
    trials = 0
    for data in product(sides, repeat=6):
        for buckets in product(range(2), repeat=3):
            assert split(data[:3], data[3:], buckets) <= 9
            trials += 1
    print("all 2 by 2 cases with three gates, two buckets", trials)
    # Large repeated supports, pairs with opposite coefficients, and rectangular shapes.
    random = Random(9)
    for m, n, h in [(1, 9, 40), (13, 2, 86), (17, 15, 228), (9, 7, 512)]:
        rows, cols = [], []
        for _ in range(h // 2):
            u = [1] + [random.randint(-3, 3) for _ in range(m-1)]
            v = [1] + [random.randint(-3, 3) for _ in range(n-1)]
            rows.extend([u, [-x for x in u]])
            cols.extend([v, v])
        D = h  # all gates meet row and column 0
        k = (2 * (m+n) * D - 1).bit_length()
        B = (D+k-1) // k
        assert comb(D, 4*k) * (m+n) * B < B**(4*k)
        buckets = [random.randrange(B) for _ in range(h)]
        assert max(buckets.count(b) for b in range(B)) < 4*k
        layers = split(rows, cols, buckets)
        assert layers <= 32 * D * k
        print("m n D k buckets layers", m, n, D, k, B, layers)
    print("PASS")


if __name__ == "__main__":
    main()
