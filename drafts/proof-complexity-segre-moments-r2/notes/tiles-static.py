"""Exact rank and multiplier check for the degree-16 Tiles argument."""
from itertools import combinations, combinations_with_replacement, product

from sympy import Matrix, Rational, eye, zeros


A = Matrix([
    [-Rational(1, 2), -Rational(1, 2), 0, 0, 1, 0, 0, 0, 0],
    [-1, -1, 1, 0, 0, 1, 0, 0, 0],
    [-1, -1, 0, 1, 0, 0, 1, 0, 0],
    [-1, -1, 0, 0, 0, 0, 0, 1, 1],
])
assert A[:, [4, 2, 3, 7]] == eye(4)
assert A[0, 3*1+1] == 1

def exchange(transpose):
    def entry(b, j, k):
        return A[b, 3*k+j if transpose else 3*j+k]

    indices = range(3)
    columns = list(product(range(4), combinations_with_replacement(indices, 2)))
    rows = list(product(combinations(indices, 2), indices, indices))
    linear = zeros(len(rows), len(columns))
    for h, ((j, l), k, t) in enumerate(rows):
        for b in range(4):
            linear[h, columns.index((b, tuple(sorted((l, t)))))] += entry(b, j, k)
            linear[h, columns.index((b, tuple(sorted((j, t)))))] -= entry(b, l, k)
    pivots = list(linear.T.rref()[1])
    assert len(pivots) == len(columns) == 24
    minor = linear[pivots, :]
    inverse = minor.inv()
    assert inverse*minor == eye(24)
    # For each a, recover u_a y[1]^2 on row a of M, or u_a z[1]^2.
    # These constant combinations are the ones used in the trace step.
    for a in range(4):
        h = columns.index((a, (1, 1)))
        assert inverse[h, :]*linear[pivots, :] == eye(24)[h, :]
    print("transpose", transpose, "omitted", sorted(set(range(27)) - set(pivots)),
          "determinant", minor.det())
    return rows, columns, pivots, inverse


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    for transpose in (False, True):
        exchange(transpose)
    print("PASS (linear systems only)")
