"""Formal tests of the last matching step in 09 for unit exponents."""
from collections import defaultdict
from itertools import combinations, product


def tables(q):
    # Polynomial bases with binary moduli X^2+X+1, X^3+X+1, X^4+X+1.
    # Use i^2=-1 over F_3 or i^2=-2 over F_5.
    if q in (4, 8, 16):
        def add(x, y):
            return x ^ y

        def mul(x, y):
            z = 0
            while y:
                if y & 1:
                    z ^= x
                y >>= 1
                x <<= 1
                if x & q:
                    x ^= q + 3
            return z
    elif q in (9, 25):
        p, h = (3, 1) if q == 9 else (5, 2)

        def add(x, y):
            return (x + y) % p + p * ((x // p + y // p) % p)

        def mul(x, y):
            a, b, c, d = x % p, x // p, y % p, y // p
            return (a*c - h*b*d) % p + p * ((a*d + b*c) % p)
    else:
        def add(x, y):
            return (x + y) % q

        def mul(x, y):
            return (x * y) % q

    field = range(q)
    assert all(mul(x, y) for x in field[1:] for y in field[1:])
    neg = [next(y for y in field if not add(x, y)) for x in field]
    return [[[op(x, y) for y in field] for x in field]
            for op in (add, mul, lambda x, y: add(x, neg[y]))]


def check(q):
    add, mul, sub = tables(q)
    labels = [x for x in range(q) if x != 1]
    factors = {}
    for a, b, c in product(labels, repeat=3):
        if len({a, b, c}) > 2:
            continue
        t = mul[a][c if a == b else b]
        # Exponent codes in base 3, in the order 1,x,y,z,xy,xz,yz,xyz.
        factors[a,b,c] = dict(zip([0,1,3,9,4,10,12,13], [1,1,1,1,a,b,c,t]))
    groups = defaultdict(list)
    for u, v in combinations(factors, 2):
        if any(a == b for a,b in zip(u,v)):
            continue
        groups[tuple(tuple(sorted((a,b))) for a,b in zip(u,v))].append((u,v))

    def coefficients(pair):
        u, v = pair
        f = [0] * 27
        for i, a in factors[u].items():
            for j, b in factors[v].items():
                f[i + j] = add[f[i + j]][mul[a][b]]
        return f

    triples = 0
    for pairs in groups.values():
        if len(pairs) < 3:
            continue
        for a, b, c in combinations(map(coefficients, pairs), 3):
            triples += 1
            p = [sub[u][v] for u,v in zip(a,b)]
            r = [sub[u][v] for u,v in zip(a,c)]
            assert all(not p[i] and not r[i] for i in range(27)
                       if not (i % 3 and i // 3 % 3 and i // 9))
            assert any(mul[p[i]][r[j]] != mul[p[j]][r[i]]
                       for i,j in combinations((13,14,16),2))
    assert triples == (q - 1)**2 * (q - 2)
    print("field, factors, groups, triples:", q, len(factors), len(groups), triples)


if __name__ == "__main__":
    for size in (3, 4, 5, 7, 8, 9, 11, 13, 16):
        check(size)
