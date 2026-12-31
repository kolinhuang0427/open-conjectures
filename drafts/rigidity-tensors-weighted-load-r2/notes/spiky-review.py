"""Independent, exact small tests of the auxiliary matrix and the spectral constants."""
from collections import defaultdict
from itertools import product


def vectors(n):
    return list(product((0, 1), repeat=n))


def matrices(m, n):
    return list(product(vectors(n), repeat=m))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % 2


def act(a, x):
    return tuple(dot(row, x) for row in a)


def plus(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def transpose(a):
    return tuple(zip(*a))


def check(d, b):
    # For d <= 2 the only proper nonzero subspaces are lines.
    vec = vectors(d)
    spaces = [((), 1)] + [((x,), -1) for x in vec[1:]]
    if d == 2:
        spaces.append((((0, 1), (1, 0)), 2))
    xx, uu = matrices(d, d), matrices(d, b)
    n, m = len(xx), len(uu)
    words = list(product(uu, xx))
    size = len(words)
    s = len(spaces)
    r = sum(2**(b*len(basis)) for basis, _ in spaces)

    def entry(x, u, y, v):
        rows = tuple(plus(plus(a, c), act(v, h)) for a, c, h in zip(x, y, u))
        return int(len({act(rows, z) for z in vec}) == 2**d)

    h = [[entry(x, u, y, v) for v, y in words] for u, x in words]
    for reverse in (False, True):
        out = [[0]*size for _ in words]
        loads = [[0]*size for _ in range(2)]
        for basis, coefficient in spaces:
            fixed, multi = defaultdict(list), defaultdict(list)
            for i, (u, x) in enumerate(words):
                w = transpose(x) if reverse else x
                g = tuple(act(w, z) for z in basis)
                fixed[tuple(act(transpose(u), z) for z in basis), g].append(i)
                for f in product(vectors(b), repeat=len(basis)):
                    multi[f, tuple(plus(y, act(u, a)) for y, a in zip(g, f))].append(i)
            assert fixed.keys() == multi.keys()
            left, right = (fixed, multi) if reverse else (multi, fixed)
            for label in left:
                for i in left[label]:
                    loads[0][i] += 1
                    for j in right[label]:
                        out[i][j] += coefficient
                for j in right[label]:
                    loads[1][j] += 1
        assert out == h
        assert loads == ([[s]*size, [r]*size] if reverse else [[r]*size, [s]*size])

    # Apply the unnormalized character transform on both sides, leaving U,V alone.
    def transform(rows):
        return [[sum(sign*z for sign, z in zip(char, row[k:k+n]))
                 for k in range(0, size, n) for char in chars] for row in rows]

    chars = [[(-1)**sum(dot(t, z) for t, z in zip(a, x)) for x in xx] for a in xx]
    transformed = transpose(transform(transpose(transform(h))))
    for i, row in enumerate(transformed):
        assert all(z == 0 for j, z in enumerate(row) if i % n != j % n)
    count = 0
    mu = (-1)**d * 2**(d*(d-1)//2)
    for k, a in enumerate(xx):
        if any(act(a, z) == vec[0] for z in vec[1:]):
            continue
        count += 1
        block = [row[k::n] for row in transformed[k::n]]
        assert block[0][0] == n*mu
        for i, row in enumerate(block):
            for j, other in enumerate(block):
                assert sum(x*y for x, y in zip(row, other)) == (i == j)*m*(n*mu)**2
    assert 4*count > n
    # Square the partial nuclear-norm lower bound and clear the denominator.
    assert 16*(count*m*mu)**2*m >= size**2 * 2**(d*d+d*b-d)
    print(f"d={d} b={b} order={size} incidences={r},{s} invertible blocks={count}/{n}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required")
    for pair in product((1, 2), repeat=2):
        check(*pair)
