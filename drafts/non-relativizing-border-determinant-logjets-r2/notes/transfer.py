"""Author checks of the dimension formula, ABP identity and kernel family."""
from itertools import combinations
from math import factorial, gcd, isqrt, lcm
from random import Random

import sympy as sp

from probe import P, determinant, kernel


def dimension_sample(m, caps):
    # Vary the two outer factors of each matrix. Evaluate each derivative
    # polynomial on test points and certify full expected rank modulo P.
    active = [s for s in caps if s]
    assert len(active) >= m*m-1
    rng = Random(51934)
    e = range(m)
    pairs = [(i, j) for i in e for j in e]
    identity = [int(i == j) for i, j in pairs]

    def draw(length):
        return [rng.randrange(P) for _ in range(length)]

    matrices = []
    derivatives = []
    for var, s in enumerate(active):
        # U and V^T have shape m by s.
        u, v = [[draw(s) for _ in e] for _ in (0, 1)]
        matrices.append([sum(x*y for x, y in zip(u[i], v[j])) % P for i, j in pairs])
        for a in e:
            for b in range(s):
                derivatives.append((var, [int(i == a)*v[j][b] for i, j in pairs]))
                derivatives.append((var, [int(j == a)*u[i][b] for i, j in pairs]))
    assert not kernel([identity]+matrices, m*m)
    expected = sum(s*(2*m-s) for s in caps) - m*m + 1

    def rows():
        for _ in range(expected+8):
            point = draw(len(active))
            mat = [(c+sum(a*b for a, b in zip(col, point))) % P
                   for c, col in zip(identity, zip(*matrices))]
            cof = [(-1)**(a+b)*determinant([[mat[i*m+j] for j in e if j != b]
                                           for i in e if i != a])
                   for a, b in pairs]
            yield [(point[v]*sum(a*b for a, b in zip(cof, ds))) % P
                   for v, ds in derivatives]

    rank = len(derivatives)-len(kernel(rows(), len(derivatives)))
    assert rank == expected
    print(f"m={m}, caps={caps}, Jacobian sample has rank {rank}")


def abps(v):
    # The polynomial identity for the complete DAG specializes to any edge
    # deletions, repetitions of variables, affine labels and graph degenerations.
    A = sp.zeros(v)
    for i, j in combinations(range(v), 2):
        A[i, j] = sp.Symbol(f"edge_{i}_{j}")
    edges = sp.eye(v)-A
    paths = sp.eye(v)
    layer = sp.eye(v)
    for _ in range(v-1):
        layer *= A
        paths += layer
    for i in range(v):
        for j in range(v):
            minor = edges.minor_submatrix(j, i).det(method="domain-ge")
            assert sp.expand(paths[i, j]-(-1)**(i+j)*minor) == 0
    print(f"{v} vertices, checked all {v*v} source-sink pairs symbolically")


def hard(n):
    q = 2**n
    m = isqrt((q-2)//n)
    L = n*m*m
    assert 1 <= m and L <= q-2
    fac = factorial(L)
    H = fac**n*(L+1)**n*n**L
    one = [1] + [0]*L
    cols = [one]
    for i in range(1, n+1):
        g = [0] + [i**j*(fac//j) for j in range(1, L+1)]
        cols += [[sum(col[k]*g[j-k] for k in range(j)) for j in range(L+1)]
                 for col in cols]
    M = sp.Matrix([[a*fac**(n-i.bit_count()) for i, a in enumerate(row)]
                   for row in zip(*cols)])
    assert all(0 <= a <= H for a in M)
    # Remove common row factors before exact elimination.
    M = sp.Matrix([[a//gcd(*map(int, row)) if any(row) else 0 for a in row]
                   for row in M.tolist()])
    R, pivots = M.rref()
    dep = next(i for i in range(q) if i not in pivots)
    w = sp.Matrix([-R[i, dep] for i in range(dep)] + [1]+[0]*(q-1-dep))
    w *= lcm(*(int(a.q) for a in w))
    assert gcd(*map(int, w)) == 1 and w[dep] > 0
    assert M*w == sp.zeros(L+1, 1)
    assert max(map(abs, w)) <= factorial(dep)*H**dep
    _, rows = M[:, :dep].T.rref()
    block = M[list(rows), :dep+1]
    # Computing one distinguished minor certifies the normalization divisor.
    det = int(block[:, :dep].det(method="domain-ge"))
    assert det and det % int(w[dep]) == 0
    if n <= 4:
        c = [int((-1)**(dep+j)*block[:, [k for k in range(dep+1) if k != j]].det())
             for j in range(dep+1)]
        assert sp.Matrix(c) == (det//int(w[dep]))*w[:dep+1, :]
    print(f"n={n}, m={m}, L={L}, first free subset {dep}, "
          f"largest coefficient magnitude has {max(abs(int(a)).bit_length() for a in w)} bits")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    for m, caps in [(1, [0]), (1, [0, 1, 1]), (2, [1, 1, 1]), (2, [0, 1, 2, 0, 1]),
                    (2, [2]*5), (3, [1]*8), (3, [2, 3, 1]*3), (3, [3]*8),
                    (4, [1]*15), (4, [1, 2, 3, 4]*4), (4, [4]*15)]:
        dimension_sample(m, caps)
    for v in range(2, 7):
        abps(v)
    for n in range(2, 7):
        hard(n)
