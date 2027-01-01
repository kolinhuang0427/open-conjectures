"""Test the quadratic-tail reduction via full truth tables and transforms."""
from collections import Counter
from itertools import combinations
from math import prod
from random import Random

rng = Random(0x20270101)
# All individual weights have denominator 60, before cancellation.
base = 60


def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            i = v.bit_length()
            if i in basis:
                v ^= basis[i]
            else:
                basis[i] = v
                break
    return len(basis)


def choose_pivots(matrices, nx, ny, z):
    # Work directly with ranks of minors of the original matrix.
    x = range(nx)
    y = range(nx, nx+ny)
    xm = (1 << nx)-1
    b = rank(matrices[i] & xm for i in x)
    i = next(s for s in combinations(x, b)
             if rank(matrices[j] & sum(1 << l for l in s) for j in s) == b)
    assert b % 2 == 0
    k = rank(matrices[j] for j in x) - b
    j = next(s for s in combinations(sorted(set(x)-set(i)), k)
             if rank(matrices[t] for t in i+s) == b+k)
    def independent(s):
        mask = xm + sum(1 << l for l in s)
        return rank(matrices[t] & mask for t in i+j) == b+k
    u = max((s for s in combinations(y, k) if independent(s)),
            key=lambda s: prod(base+z[t] for t in s))
    e = i+j+u
    mask = sum(1 << l for l in e)
    assert rank(matrices[j] & mask for j in e) == len(e)
    return e, b//2, k


def butterfly(v, n, phase):
    step = 1
    while step < 1 << n:
        for j in range(0, 1 << n, step*2):
            for i in range(j, j+step):
                a, b = v[i], v[i+step]
                if phase:
                    v[i], v[i+step] = a+b, a-b
                else:
                    v[i+step] = a ^ b
        step *= 2


def weights(z):
    w = [1]
    for t in z:
        w = [v*base for v in w]+[v*t for v in w]
    return w


def test(nx, ny, h, z):
    n = nx+ny

    def legal(s):
        return prod(base+z[j] for j in s) <= (base+h)*base**(len(s)-1)

    poly = [rng.randrange(2)] + [0]*((1 << n)-1)
    matrices = [0]*n
    for sz in range(1, ny+1):
        candidates = range(n) if sz <= 2 else range(nx, n)
        for s in combinations(candidates, sz):
            if legal(s) and rng.randrange(2):
                poly[sum(1 << j for j in s)] = 1
                if sz == 2:
                    u, v = s
                    matrices[u] |= 1 << v
                    matrices[v] |= 1 << u
    e, r, k = choose_pivots(matrices, nx, ny, z)
    assert prod(base+z[i] for i in e) <= (base*(base+h))**(r+k)
    other = [i for i in range(n) if i not in e]
    a = len(e)
    d = ny-k
    extra = n-a-d
    assert extra == nx-2*r-k >= 0

    butterfly(poly, n, False)
    v = [1-2*x for x in poly]
    butterfly(v, n, True)
    mass = sum(abs(x)*w for x, w in zip(v, weights(z)))
    assert mass-(base-h)*base**(n-1)*abs(v[0]) <= h*base**(n-1)*(1 << n)
    # Reorder axes to [pivot frequencies, leftover X, leftover Y].
    full = [0]*(1 << n)
    for b, x in enumerate(v):
        if x:
            full[sum(((b >> j) & 1) << t for t, j in enumerate(list(e)+other))] = x
    w = weights([z[j] for j in other[extra:]])
    scale = 1 << (n-r-k)
    for b in range(1 << a):
        row = full[b::1 << a]
        support = {s % (1 << extra) for s, val in enumerate(row) if val}
        assert len(support) == 1
        raw = row[support.pop()::1 << extra]
        assert base*sum(abs(x)*y for x, y in zip(raw, w)) <= (
            h*scale+(base-h)*abs(raw[0]))*base**d
        butterfly(raw, d, True)
        assert all(abs(x) == scale for x in raw)
        bits = [int(x < 0) for x in raw]
        butterfly(bits, d, False)
        for t, on in enumerate(bits):
            if t and on:
                assert legal([j for i, j in enumerate(other[extra:]) if (t >> i) & 1])
    return r, k, extra, 1 << a


def main():
    counts = Counter()
    for _ in range(1800):
        nx, ny = rng.randint(1, 5), rng.randint(3, 5)
        h = rng.choice([36, 48, 60])
        cheap = [i for i in range(1, h+1) if (base+i)**2 <= base*(base+h)]
        z = [rng.randint(1, h) for _ in range(nx)] + rng.choices(cheap, k=ny)
        r, k, extra, piv = test(nx, ny, h, z)
        counts["profiles"] += 1
        counts["mixed"] += bool(r and k)
        counts["dependent"] += bool(extra)
        counts["rows"] += piv
    print(dict(counts))
    print("PASS (sampled pivot fibres)")


if __name__ == "__main__":
    main()
