"""Owner's finite probes for 06. These use formal polynomials, never field functions."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

triples = [(a, 2 + b, 4 + c) for a, b, c in product(range(2), repeat=3)]


def separable(active):
    """Every pair of the six vertices can be disconnected by omitting two edges."""
    pairs = set(combinations(range(6), 2))
    for omit in combinations(range(len(active)), 2):
        blocks = [{i} for i in range(6)]
        for i, tr in enumerate(active):
            if i in omit:
                continue
            joined = set().union(*(blocks[x] for x in tr))
            for j in joined:
                blocks[j] = joined
        pairs = {(u, v) for u, v in pairs if v in blocks[u]}
    return not pairs


for n in (4, 5):
    total = good = 0
    for edges in combinations_with_replacement(triples, n):
        total += 1
        good += separable(edges)
    print(f"edges={n}: {good}/{total} separable multisets")
    assert good == {4: 102, 5: 0}[n]

# Normalized valid full-support bivariate factors over F3.
factors = [(1, a, b, a*b*c % 3) for a, b, c in product([1, 2], [1, 2], [0, 2])]
# Dense coefficients in radix six for individual degrees up to five, lowest first.
one = (1,) + (0,) * 35


def mul(row, idx):
    out = list(row)
    for k, v in enumerate(row):
        if v:
            for j, w in zip((1, 6, 7), factors[idx][1:]):
                assert k % 6 < 5 and k // 6 < 5
                out[k+j] = (out[k+j] + v*w) % 3
    return tuple(out)


rows = {one: ()}
counts = Counter()
for d in range(1, 6):
    block = {}
    for i, j in combinations(range(8), 2):
        for e in range(d+1):
            ids = (i,)*e + (j,)*(d-e)
            row = one
            for idx in ids:
                row = mul(row, idx)
            assert row not in block or block[row] == ids
            block[row] = ids
    for f, g in combinations(sorted(block), 2):
        h = tuple((-x-y) % 3 for x, y in zip(f, g))
        if h in block:
            raise AssertionError(("equal degrees", block[f], block[g], block[h]))
        if h in rows:
            u, v, w = map(Counter, (block[f], block[g], rows[h]))
            common = u & v & w
            reduced = tuple((t - common).total() for t in (u, v, w))
            counts[reduced] += 1
    rows.update(block)
print(f"F3 bivariate products={len(rows)}, distinct triple identities={sum(counts.values())}")
print("degrees after gcd", sorted(counts.items()))
assert set(counts) == {(1, 1, 0), (2, 2, 1), (3, 3, 0)}
