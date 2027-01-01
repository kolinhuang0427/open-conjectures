"""Jacobian samples for the two reflected families. Author code."""
from random import Random

from probe import P, determinant, kernel


def sample(m, transposed, caps, h):
    rng = Random(96526)
    draw = lambda: rng.randrange(P)
    pairs = [(i, j) for i in range(m) for j in range(m)]
    u = m//2
    assert transposed or m == 2*u
    I = [int(i == j) for i, j in pairs]
    matrices = [I]
    variations = []

    def partner(A):
        if transposed:
            return [A[j*m+i] for i, j in pairs]
        return [v if (i < u) == (j < u) else -v for v, (i, j) in zip(A, pairs)]

    def product(start, side, cap, index, symmetric=False, paired=False):
        # Both outer factors have 'cap' columns and are supported on one
        # principal block. Multiply the first by the transpose of the second.
        def factor():
            return [[draw() if start <= i < start+side else 0
                     for _ in range(cap)] for i in range(m)]

        left = factor()
        right = left if symmetric else factor()
        A = [sum(x*y for x, y in zip(left[i], right[j])) % P for i, j in pairs]
        for a in range(start, start+side):
            for b in range(cap):
                X = [int(i == a)*right[j][b] for i, j in pairs]
                Y = [int(j == a)*left[i][b] for i, j in pairs]
                for T in ([[x+y for x, y in zip(X, Y)]] if symmetric else [X, Y]):
                    delta = [(index, T)]
                    if paired:
                        delta.append((index+1, partner(T)))
                    variations.append(delta)
        return A

    for cap in caps:
        A = product(0, m, cap, len(matrices), paired=True)
        matrices += [A, partner(A)]
    if h:
        if transposed:
            S = product(0, m, h, len(matrices), symmetric=True)
        else:
            X = product(0, u, h//2, len(matrices))
            Y = product(u, u, h-h//2, len(matrices))
            S = [x+y for x, y in zip(X, Y)]
        assert partner(S) == S
        matrices.append(S)
    K = [0]*(m*m)
    for a, b in pairs:
        if transposed:
            if a >= b:
                continue
            T = [int((i, j) == (a, b))-int((i, j) == (b, a)) for i, j in pairs]
        else:
            if (a < u) == (b < u):
                continue
            T = [int((i, j) == (a, b)) for i, j in pairs]
        variations.append([(len(matrices), T)])
        k = draw()
        K = [v+k*w for v, w in zip(K, T)]
    assert partner(K) == [-x for x in K]
    matrices.append(K)
    assert not kernel(matrices, m*m)
    actual = [I]
    for A in matrices[1:-1]:
        actual.append(A)
    actual.append([(2*v-sum(col))*pow(2, -1, P) % P
                   for v, col in zip(K, zip(*matrices[1:-1]))])
    for i in range(1, 2*len(caps)+1, 2):
        assert partner(actual[i]) == actual[i+1]
    assert all((a+sum(col)) % P == 0
               for a, col in zip(partner(actual[-1]), zip(*actual[1:])))
    A = sum(s*(2*m-s) for s in caps)
    D = h*(2*m-h)
    expected = A+((D+h)//2 if transposed else (D-h % 2)//2+1)

    def rows():
        for _ in range(expected+8):
            x = [draw() for _ in matrices]
            B = [sum(c*y for c, y in zip(col, x)) % P for col in zip(*matrices)]
            cof = [(-1)**(a+b)*determinant(
                [[B[i*m+j] for j in range(m) if j != b]
                 for i in range(m) if i != a]) for a, b in pairs]
            yield [sum(x[k]*sum(c*z for c, z in zip(cof, T))
                       for k, T in delta) % P for delta in variations]

    rank = len(variations)-len(kernel(rows(), len(variations)))
    assert rank == expected
    print("transpose" if transposed else "balanced", m, caps, h, "rank", rank)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for m, caps, h in [(2, [1], 1), (2, [1, 2], 0), (3, [3]*4, 3),
                       (3, [1, 2, 3, 1], 1), (3, [1]*5, 0),
                       (4, [1, 2, 3, 4]*2, 4), (4, [1]*9, 0)]:
        sample(m, True, caps, h)
    for m, caps, h in [(2, [1], 1), (2, [2], 0), (2, [1], 2),
                       (4, [4]*7, 0), (4, [1]*7, 3), (4, [1, 2, 3, 4]*2, 4)]:
        sample(m, False, caps, h)
