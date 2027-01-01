"""Independent exact checks of the three notes. No owner code is imported."""

from itertools import combinations, combinations_with_replacement, product
from math import prod

from sympy import Matrix, QQ, Rational, diag, eye, kronecker_product, zeros
from sympy.polys.rings import ring


def symmetric_basis(n):
    for i, j in combinations_with_replacement(range(n), 2):
        h = zeros(n)
        h[i, j] = h[j, i] = 1
        yield h


def exchange(h, m, n):
    return Matrix([h[n*a+i, n*b+j] - h[n*a+j, n*b+i]
                   for a, b in combinations(range(m), 2)
                   for i, j in combinations(range(n), 2)])


def tiles():
    v = Rational(-1, 2)
    a = Matrix([[v, v, 0, 0, 1, 0, 0, 0, 0],
                [-1, -1, 1, 0, 0, 1, 0, 0, 0],
                [-1, -1, 0, 1, 0, 0, 1, 0, 0],
                [-1, -1, 0, 0, 0, 0, 0, 1, 1]])
    e, f, g = eye(3).columnspace()
    s = e + f + g
    left = [e, e-f, g, f-g, s]
    right = [e-f, g, f-g, e, s]
    for side in (left, right):
        assert all(Matrix.hstack(*cols).det() for cols in combinations(side, 3))
    u = Matrix.hstack(*(kronecker_product(x, y) for x, y in zip(left, right)))
    assert u.T * u == diag(2, 2, 2, 2, 9) and a * u == zeros(4, 5)
    assert (a * a.T).det() == 36
    c = (a * a.T).inv()
    p = a.T * c * a
    assert p == eye(9) - u * (u.T * u).inv() * u.T
    assert exchange(p, 3, 3) == zeros(9, 1)
    equations = Matrix.hstack(*(exchange(a.T*h*a, 3, 3) for h in symmetric_basis(4)))
    assert equations.rank() == 9
    print("Tiles: all 20 triples independent, det(AA^T)=36, dim C solutions=1")

    # Independent cubic span test. Index the coefficients directly by sorted
    # monomial indices rather than using a symmetric tensor normalization.
    cubic = list(combinations_with_replacement(range(4), 3))
    products = zeros(36, len(cubic))
    for t, row in enumerate(equations.tolist()):
        for b, q in zip(combinations_with_replacement(range(4), 2), row):
            for j in range(4):
                products[4*t+j, cubic.index(tuple(sorted(b+(j,))))] += q
    assert products.rank() == len(cubic) == 20
    print("Tiles: 36 products of a minor and a coordinate span all 20 cubics")

    # A slice M_k acts by M_k^T Z. Vectorize Z by rows for this linear map.
    for transpose in (False, True):
        mats = [a[i, :].reshape(3, 3) for i in range(4)]
        if transpose:
            mats = [m.T for m in mats]
        constraints = []
        for k in range(3):
            b = Matrix.hstack(*(m[:, k] for m in mats))
            h = kronecker_product(b, eye(3))
            constraints.extend(h[3*i+j, :] - h[3*j+i, :]
                               for i, j in combinations(range(3), 2))
        r = Matrix.vstack(*constraints)
        assert r.shape == (9, 12) and r.rank() == 9
        # Check all 78 independent entries of G directly first. This avoids
        # using any parametrization of symmetric matrices supported on ker R.
        direct = Matrix.hstack(*(Matrix.vstack((r*g).reshape(108, 1), exchange(g, 4, 3))
                                 for g in symmetric_basis(12)))
        assert direct.rank() == 78

        # Separately reproduce the six-column calculation in the stated basis.
        basis = Matrix.hstack(*r.nullspace())
        test = Matrix.hstack(*(exchange(basis*d*basis.T, 4, 3)
                               for d in symmetric_basis(3)))
        rows = test.T.rref()[1]
        minor = test[list(rows), :].det()
        assert test.shape == (18, 6) and test.rank() == 6
        assert (rows, minor) == (((0, 1, 2, 3, 4, 10), -36) if transpose
                                 else ((0, 1, 2, 3, 5, 9), 36))
        print(f"transpose={transpose}: rank R=9, direct rank=78, exchange rank=6, rows={rows}, det={minor}")


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j * x * determinant([row[:j]+row[j+1:] for row in rows[1:]])
               for j, x in enumerate(rows[0]))


def degree(f):
    return max(map(sum, f), default=-1)


def variables(r, dims):
    # Variables are indexed by (mode, summand, index within mode).
    sizes = (r,) + dims
    poly, *gens = ring(f"x:{r * sum(sizes)}", QQ)
    stream = iter(gens)
    values = [[[next(stream) for _ in range(d)] for _ in range(r)] for d in sizes]
    return poly, values


def cofactors(r):
    """Symbolic tests with the first slice equal to I, r >= 2."""
    _, (first, y, z) = variables(r, (r, 2))
    ids = range(r)
    x = [[first[i][a] for i in ids] for a in ids]
    b = [[y[i][a]*z[i][0] for a in ids] for i in ids]
    err = [[sum(x[u][i]*b[i][a] for i in ids) - int(u == a)
            for a in ids] for u in ids]

    def minor(rows, cols):
        return determinant([[x[u][j] for j in cols] for u in rows])

    # Descent including the empty minor. a is appended last, as is each new column.
    for t in range(r-1):
        for rows in combinations(range(r-1), t):
            a = min(set(range(r-1)) - set(rows))
            for cols in combinations(ids, t):
                small = minor(rows, cols)
                enlarged = sum(minor(rows+(a,), cols+(i,))*b[i][a] for i in ids)
                rows2 = rows + (a,)
                error = sum((-1)**(i+t)*minor(rows2[:i]+rows2[i+1:], cols)*err[u][a]
                            for i, u in enumerate(rows2))
                assert small - enlarged + error == 0
                assert 2*t <= 2*r and t+2 <= r

    # For k=0, W_i[j,0] is the cofactor L_i[j]. Check the largest multiplier
    # in the argument for R^2, retaining the left side as an expanded polynomial.
    det = determinant(x)
    for i in ids:
        l = [(-1)**(i+a)*minor([u for u in ids if u != a],
                               [v for v in ids if v != i]) for a in ids]
        for j in ids:
            assert sum(l[a]*err[a][j] for a in ids) == det*b[i][j] - l[j]
        j, h = 0, 1
        rel = l[j]*y[i][h] - l[h]*y[i][j]
        assert degree(rel) == r and degree(det*z[i][1]) == r+1
        assert max(degree(rel * val * y[i][h]) for val in l) == 2*r
        assert rel**2 == sum(rel*l[a]*(err[a][h]*y[i][j] - err[a][j]*y[i][h])
                             for a in ids)
    print(f"cofactors r={r}: descent and R^2 exact, largest multiplier={2*r}")


def certificate(r, p, kind):
    """Recover actual multipliers of all factor equations in a sparse QQ ring."""
    n = max(r, 2)
    dims = (n,) + (2,)*(p-2)
    poly, factors = variables(r, dims)
    ids = range(r)
    cols = list(product(*(range(d) for d in dims)))

    # Use the unit coordinate in each extra mode. For r=1 use A=vec(I_2).
    def index(j, k):
        return (j, k) + (0,)*(p-3)

    def entry(a, q):
        j, k, *extra = q
        if any(extra):
            return 0
        if r == 1:
            return int(j == k)
        if k == 0:
            return int(a == j)
        return int((a, j) == (0, 1)) - int(kind == "rotation" and (a, j) == (1, 0))

    def term(i, a, q):
        return prod(factors[d][i][j] for d, j in enumerate((a,) + q))

    err = {(a, q): sum(term(i, a, q) for i in ids) - entry(a, q)
           for a in ids for q in cols}
    mult = {key: poly.zero for key in err}
    anchors = [index(a, 0) for a in ids]
    scalars, extra_squares = [], poly.zero

    for i in ids:
        def project(a, q):
            return sum(entry(b, q)*term(i, a, anchors[b]) for b in ids)

        def residual(q, weight):
            # Start with the target determinant, replace its columns one by one
            # with source columns. The distinguished column is first.
            if q in anchors:
                assert term(i, 0, q) == project(0, q)
                return
            target = [[project(a, q) - term(i, a, q)] +
                      [int(a == b) - term(i, a, anchors[b]) for b in range(1, r)]
                      for a in ids]
            assert determinant(target) == project(0, q) - term(i, 0, q)
            for col in ids:
                if col:
                    coeff = {anchors[col]: 1}
                else:
                    coeff = {anchors[b]: -entry(b, q) for b in ids}
                    coeff[q] = 1
                for a in ids:
                    cofactor = (-1)**(a+col) * determinant(
                        [row[:col]+row[col+1:] for j, row in enumerate(target) if j != a])
                    for h, c in coeff.items():
                        if c:
                            mult[a, h] += r * c * weight * cofactor
                            target[a][col] += c * err[a, h]
            assert determinant(target) == 0

        x = term(i, 0, anchors[0])
        scalars.append(x)
        if kind == "rotation":
            extra_squares += term(i, 0, anchors[1])**2
        # Projected determinant minus original zero determinant. Replace one
        # factor at a time in each product, always changing the second slice first.
        for j, k, sign in ((0, 1, 1), (1, 0, -1)):
            q, h = index(j, 0), index(k, 1)
            residual(h, -sign * term(i, 0, q))
            residual(q, -sign * project(0, h))

    mult[0, anchors[0]] -= sum(scalars) + 1
    sos = sum((x-y)**2 for x, y in combinations(scalars, 2)) + r*extra_squares
    assert sos + 1 == sum(mult[key]*err[key] for key in err)
    actual = (sum(bool(m) for m in mult.values()), max(map(degree, mult.values())))
    assert actual[1] == p*r
    if p == 3 and r in (2, 3):
        assert actual[0] == {2: 8, 3: 15}[r]
    assert max(degree(mult[key]*err[key]) for key in err) == p*(r+1)
    print(f"{kind} r={r}, p={p}: {actual[0]} multipliers, max degree={actual[1]}, "
          f"max term degree={p*(r+1)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    tiles()
    for size in (2, 3, 4):
        cofactors(size)
    for modes in (3, 4):
        certificate(1, modes, "identity")
        for size in (2, 3):
            for example in ("nilpotent", "rotation"):
                certificate(size, modes, example)
    print("PASS (local algebraic checks only)")
