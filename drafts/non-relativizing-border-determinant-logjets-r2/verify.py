"""Independent finite certificates for the rank-capped determinant log-jet draft.

Run with the repository's .venv/bin/python. No numeric approximations or network.
A PASS checks the calibrations, not the universal conjecture or a search gate.
"""
from functools import cache
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, gcd, isqrt, lcm, prod
import sys

import sympy as sp

P = 65537


def charge(m, caps):
    assert m >= 1 and all(0 <= r <= m for r in caps)
    return sum(r * (2 * m - r) for r in caps)


def monomials(m, caps):
    return [a for a in combinations_with_replacement(range(len(caps) + 1), m)
            if all(a.count(i) <= r for i, r in enumerate(caps, start=1))]


@cache
def jet(a, end, p=P):
    # Index 0 is homogenization. Differentiate the product, use P_i'=i/(1-it),
    # and integrate termwise. This uses a distinct recurrence from convolution.
    a = tuple(i for i in a if i)
    if not a:
        return (1,) + (0,) * end
    if p:
        assert end < p
    deriv = [0] * end
    for i in set(a):
        b = list(a)
        b.remove(i)
        v = 0
        for j, t in enumerate(jet(tuple(b), end, p)[:-1]):
            v = i * (v + t)
            if p:
                v %= p
            deriv[j] += a.count(i) * v
    return (0,) + tuple(t * pow(j, -1, p) % p if p else Q(t, j)
                        for j, t in enumerate(deriv, 1))


def rref_mod(rows):
    rows = [[x % P for x in row] for row in rows]
    piv = []
    if not rows:
        return rows, piv
    for j in range(len(rows[0])):
        k = len(piv)
        i = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[k], rows[i] = rows[i], rows[k]
        inv = pow(rows[k][j], -1, P)
        basis = rows[k] = [x * inv % P for x in rows[k]]
        for i, row in enumerate(rows):
            if i != k and (c := row[j]):
                rows[i] = [(x - c * y) % P for x, y in zip(row, basis)]
        piv.append(j)
        if len(piv) == len(rows):
            break
    return rows[:len(piv)], piv


def kernel(m, caps, end, kill=()):
    mons = monomials(m, caps)
    rows = list(zip(*(jet(a, end) for a in mons)))
    for a in kill:
        assert a in mons
        rows.append([int(b == a) for b in mons])
    red, piv = rref_mod(rows)
    basis = []
    for free in range(len(mons)):
        if free in piv:
            continue
        v = [0] * len(mons)
        v[free] = 1
        for j, row in zip(piv, red):
            v[j] = -row[free] % P
        assert all(sum(x*y for x, y in zip(row, v)) % P == 0 for row in rows)
        basis.append(dict(zip(mons, v)))
    return basis


def det_mod(a):
    a = [[x % P for x in row] for row in a]
    det = 1
    for j, row in enumerate(a):
        if not row[j]:
            i = next((i for i in range(j + 1, len(a)) if a[i][j]), None)
            if i is None:
                return 0
            a[i], a[j] = row, a[i]
            row = a[j]
            det = -det
        det = (det * row[j]) % P
        inv = pow(row[j], -1, P)
        for dst in a[j+1:]:
            scale = dst[j] * inv % P
            if scale:
                for l in range(j + 1, len(a)):
                    dst[l] = (dst[l] - scale * row[l]) % P
    return det


def hessian(f, variables, diff=()):
    # diff is empty, or a single cap-one variable disjoint from variables.
    assert not set(diff).intersection(variables)
    return [[(1 + (a == b)) * f.get(tuple(sorted(diff + (a, b))), 0) % P
             for b in variables] for a in variables]


def minors(a, order):
    # Symmetry identifies row/column-interchanged minors.
    subsets = list(combinations(range(len(a)), order))
    return [det_mod([[a[i][j] for j in cols] for i in rows])
            for rows, cols in combinations_with_replacement(subsets, 2)]


def grid(h, degree):
    if h == 1:
        yield (1,)
    else:
        for j in range(degree + 1):
            for rest in grid(h - 1, degree - j):
                yield rest + (j,)


def eval_rank(basis, equations, eq_degree, target):
    """Evaluate homogeneous equations and their complementary multiples.

    Full rank gives a nonzero integral minor modulo P. A deficient rank must
    not be interpreted as the existence of a characteristic-zero solution.
    """
    h = len(basis)
    if h == 0:
        return 0
    multipliers = list(combinations_with_replacement(range(h), target - eq_degree))
    rows = []
    for v in grid(h, target):
        f = {a: sum(c*b[a] for c, b in zip(v, basis)) % P for a in basis[0]}
        values = equations(f)
        rows.append([z*prod(v[i] for i in t) % P for t in multipliers for z in values])
    assert len(rows) == comb(h + target - 1, target)
    return len(rref_mod(rows)[1])


def quartic(a, b):
    # Newton interpolation from det(a + t*b) at t = 0, ..., 4.
    ys = [det_mod([[x+t*y for x, y in zip(row, other)] for row, other in zip(a, b)])
          for t in range(5)]
    h = [0] * 5
    factor = [1]
    for j in range(5):
        u = ys[0] * pow(factorial(j), -1, P) % P
        for i, c in enumerate(factor):
            h[i] = (h[i] + c*u) % P
        ys = [(v-u) % P for u, v in zip(ys, ys[1:])]
        factor = [v-j*u for v, u in zip([0] + factor, factor + [0])]
    assert h[4] == det_mod(b)
    return h


def square_test(h):
    a, b, c, d = h[:4]
    return 8*a*a*d - 4*a*b*c + b**3


def finite_tables():
    assert isqrt(P) == 256 and all(P % j for j in range(2, 257))
    for n, dim, rank, maximum in [(3, 0, 0, 10), (4, 1, 1, 14),
                                   (5, 2, 6, 18), (6, 5, 126, 22)]:
        caps = (2,) * n
        assert maximum == charge(2, caps) - 2
        basis = kernel(2, caps, maximum)
        assert len(basis) == dim, (n, dim)
        got = eval_rank(basis, lambda f: minors(hessian(f, range(n + 1)), 5), 5, 5)
        assert got == rank == comb(dim + 4, 5), (n, got)
    print("Quadratic cutoff/kernel/fifth-minor rank: 10/0/0, 14/1/1, 18/2/6, 22/5/126")
    counts = [0, 0]
    for caps in product((1, 2, 3), repeat=5):
        if caps.count(1) not in (4, 2):
            continue
        end = charge(3, caps)
        ones = [i for i, r in enumerate(caps, 1) if r == 1]
        basis = kernel(3, caps, end)
        if len(ones) == 4:
            assert end in (28, 29) and len(basis) == 2, caps

            def eq(f):
                return [det_mod(hessian(f, [j for j in range(6) if j != i], (i,)))
                        for i in ones]

            assert eval_rank(basis, eq, 5, 9) == 10, caps
            counts[0] += 1
        else:
            assert 34 <= end <= 37 and len(basis) == 6, caps
            z = [j for j in range(6) if j not in ones]
            kill = [tuple(sorted(ones + [j])) for j in z]
            basis = kernel(3, caps, end, kill)
            assert len(basis) == 2, caps
            for i in ones:
                def eq(f):
                    return minors(hessian(f, z, (i,)), 3)
                assert eval_rank(basis, eq, 3, 3) == 4, (caps, i)

            def sq(f):
                h = quartic(*(hessian(f, z, (i,)) for i in ones))
                return [square_test(h), square_test(h[::-1])]

            assert eval_rank(basis, sq, 12, 23) == 24, caps
            counts[1] += 1
    assert counts == [10, 80]
    print("Cubics: 10 four-one profiles (h=2, rank 10), 80 two-one profiles"
          " with L=0 (h=6->2, ranks 4,4,24)")
    caps = (3,) * 5
    assert charge(3, caps) == 45 and len(monomials(3, caps)) == 56
    assert len(kernel(3, caps, 45)) == 10
    print("Full cubic: 46 independent rows, 56 columns, kernel 10 (inconclusive)")


@cache
def scaled_column(a, end):
    """Literal integer convolution, scaled by (end!)**len(a), zeros included."""
    if not a:
        return (1,) + (0,) * end
    c = factorial(end)
    v = scaled_column(a[:-1], end)
    i = a[-1]
    if not i:
        return tuple(c*t for t in v)
    w = [0] + [i**j * (c // j) for j in range(1, end + 1)]
    return tuple(sum(w[b] * v[j-b] for b in range(1, j+1)) for j in range(end+1))


def exact_order(coeffs, terms, end):
    cols = [scaled_column(a, end) for a in terms]
    for j, row in enumerate(zip(*cols)):
        if (u := sum(x*y for x, y in zip(coeffs, row))):
            return j, Q(u, factorial(end)**len(terms[0]))
    raise AssertionError(("no nonzero jet", coeffs, terms, end))


def small_cases():
    # Every cap profile, with zero positions retained. A trivial kernel
    # excludes counterexamples even in the ambient monomial subspace.
    profiles = 0
    for m, n in [(1, 5), (2, 3), (3, 3), (4, 3), (5, 3)]:
        for caps in product(range(m+1), repeat=n):
            assert not kernel(m, caps, charge(m, caps)), (m, caps)
            profiles += 1
    for m in range(1, 10):
        for a, b in permutations((1, 2, 5), 2):
            caps = tuple(m if i == a else int(i == b) for i in range(1, 6))
            assert not kernel(m, caps, 4*m - 2), (m, a, b)
            assert 4*m - 2 <= charge(m, caps)
    for n in range(1, 7):
        for idx in combinations(range(1, 7), n):
            # Vandermonde top coefficient, attaining order n, and its powers.
            vals = [Q(1, i*prod(i-j for j in idx if j != i)) for i in idx]
            c = [sum(v * jet((i,), n, 0)[j] for i, v in zip(idx, vals))
                 for j in range(n+1)]
            assert c == [0]*n + [Q(1, n)]
            for m in range(1, 10):
                assert m*n <= charge(m, [1]*n)
    for a in monomials(3, (3,)*4):
        u = jet(a, 24, 0)
        assert tuple(v*factorial(24)**3 for v in u) == scaled_column(a, 24)
        assert tuple(v.numerator*pow(v.denominator, -1, P) % P for v in u) == jet(a, 24)
    print(f"Ambient injectivity: {profiles} profiles, 54 bivariate tests; "
          "63 exact affine equality witnesses")

    # All 2x2 determinants arise as differences of two products. Compress
    # repeated products, then check each distinct nonzero difference over Q.
    for n, alphabet in [(2, (-1, 0, 1)), (3, (0, 1))]:
        forms = list(product(alphabet, repeat=n+1))
        terms = monomials(2, [2]*n)
        products = {tuple(u[i]*v[j] + (i != j)*u[j]*v[i] for i, j in terms)
                    for u, v in product(forms, repeat=2)}
        polys = {tuple(x-y for x, y in zip(u, v))
                 for u, v in permutations(products, 2)}
        for f in polys:
            # If x_i is absent one can set A_i=0. Otherwise its squared
            # coefficient is det(A_i) and decides between ranks 1 and 2.
            caps = [max(a.count(i) for a, c in zip(terms, f) if c)
                    for i in range(1, n+1)]
            assert exact_order(f, terms, charge(2, caps))[0] <= charge(2, caps)
        print(f"All {len(forms)**4} small 2x2 pencils for n={n} over "
              f"{alphabet}: {len(polys)} nonzero coefficient vectors")


def symbolic_checks():
    x0, x, y, z, c = sp.symbols("x0 x y z c")
    det = sp.Matrix([[-837*x+450-27*z, z-c],
                     [sp.Rational(368, 31)*(z+c), y-(450+864*z)/837]]).det()
    f = 450*(x+y-z)-837*x*y+864*x*z-27*y*z+16*z*z
    assert sp.expand(det).subs(c**2, sp.Rational(1875, 92)) == f.expand()
    terms = monomials(2, (1, 1, 2))
    poly = sp.Poly(f, x, y, z)
    coeffs = [int(poly.coeff_monomial(prod((1, x, y, z)[i] for i in a)))
              for a in terms]
    assert charge(2, [1, 1, 2]) == 10
    assert exact_order(coeffs, terms, 10) == (8, Q(369, 35))
    assert 8 > 10-2**2+1 == 7
    # The determinant identity, its two incidence planes and the obstruction
    # from the block determinant on a common plane hold as symbolic identities.
    a, b, c, d, e, f, g, h, l = sp.symbols("a b c d e f g h l")
    s = sp.Matrix([[a, b, c], [d, e, f], [g, h, l]]).det()
    q, r = e*l-f*h, a*l-c*g
    u, v = b*l-c*h, d*l-f*g
    assert sp.expand(q*r-l*s-u*v) == 0
    assert all(p.subs({l: 0, h: 0}) == 0 for p in (u, q))
    assert all(p.subs({l: 0, c: 0}) == 0 for p in (u, r))
    block = sp.Matrix([[0, 0, a, b], [0, 0, c, d], [a, c, e, f], [b, d, f, g]])
    assert sp.expand(block.det()-(a*d-b*c)**2) == 0
    squares = [a*a, 2*a*b, b*b+2*a*c, 2*b*c, c*c]
    assert all(sp.expand(square_test(t)) == 0 for t in (squares, squares[::-1]))
    # Every cap-one cubic with the corresponding coefficient E11 yields
    # a quadratic partial of rank at most four, even in five variables.
    w = sp.symbols("w:5")
    matrix = sp.Matrix(3, 3, lambda i, j: w[(i+j)%5] + (i-j)*w[(2*i+j)%5])
    matrix[0, 0] += x
    partial = matrix.det().diff(x)
    assert sp.expand(partial-matrix[1:, 1:].det()) == 0
    assert sp.hessian(partial, w).rank() <= 4
    # Eliminate the image parameters first. For the rank-one x coefficient
    # of a size-two diagonal pencil, the x^2 coordinate is identically zero.
    p, t, c0, c1, c2 = sp.symbols("p t c0 c1 c2")
    ring = sp.groebner([c0-a*t, c1-p*t, c2], a, t, p, c0, c1, c2, order="lex")
    assert [r.as_expr() for r in ring.polys if not r.as_expr().has(a, t, p)] == [c2]
    # Converging coefficients can lose an active variable and gain order.
    assert sp.Matrix([[x + t*y]]).det().subs(t, 0).diff(y) == 0
    assert exact_order([1, 1], [(0,), (1,)], 1)[0] == 0
    assert exact_order([0, 1], [(0,), (1,)], 1)[0] == 1
    print("Exact mixed quadratic order 8 (369/35); cubic identities, "
          "incidence, coefficient elimination and degeneration checks OK")


def reflection():
    t = sp.Symbol("t")
    count = 0
    for q in range(3, 9):
        rho = -t/(1-q*t)
        z = t/(1-q*t/2)
        assert sp.cancel(z.subs(t, rho) + z) == 0
        for i in range(1, q+1):
            assert sp.cancel(1-i*rho-(1-(q-i)*t)/(1-q*t)) == 0
        for choices in product((0, 1, 2), repeat=(q-1)//2):
            mids = ((0,), (2,)) if q % 2 == 0 else ((),)
            for mid in mids:
                caps = choices + mid + choices[::-1] + (2,)
                indices = [0] + [i for i, r in enumerate(caps, 1) if r]
                k = len(indices)-1
                if k < 3:
                    continue
                basis = sp.eye(k+1)
                cols = [basis[:, 0]]
                for i in indices[1:-1]:
                    cols.append(basis[:, indices.index(q-i)]-basis[:, -1])
                cols.append(-basis[:, -1])
                r = sp.Matrix.hstack(*cols)
                assert r*r == basis
                a, b = (r+basis).rank(), (r-basis).rank()
                assert (a, b) == (1+k//2, 1+(k-1)//2) and min(a, b) >= 2
                p = choices.count(1)
                dim = 2*a-1+2*b-1
                assert dim == 2*k
                assert 2*(dim-1-p) == charge(2, caps)-2
                if q == 5 and caps == (2,)*5:
                    e = sp.Matrix.hstack(*(r-basis).nullspace())
                    o = sp.Matrix.hstack(*(r+basis).nullspace())
                    h = (e+o)*(e+o).T
                    assert h.rank() == 3
                    assert (h+r*h*r.T).rank() == (h-r*h*r.T).rank() == 6
                count += 1
    x, y = sp.symbols("x y")
    assert sp.expand((1+x-y)*(1-y)).coeff(y, 2) == 1
    print(f"Reflection: {count} paired cap profiles, rank 3 -> 6 for both projections")


def tangent_rank(m, caps):
    # E_ij except the last diagonal, shifted by I for a full cap.
    # Vary each coefficient by all left and right matrix units to span
    # its rank-stratum tangent space. Take the Jacobian in coefficient space.
    I = sp.eye(m)
    units = [I[:, i]*I[j, :] for i in range(m) for j in range(m)]
    xs = sp.symbols(f"x:{1+len(caps)}")
    mats = [I]
    for i, r in enumerate(caps):
        A = units[i]
        if r == m:
            A += I
        elif r == 2:
            assert i == 0 and m == 3
            A += units[4]
        assert A.rank() == r
        mats.append(A)
    assert sp.Matrix.hstack(*(a.reshape(m*m, 1) for a in mats)).rank() == m*m
    pencil = sum((x*a for x, a in zip(xs, mats)), sp.zeros(m))
    stack = I.col_join(pencil.subs(xs[0], 1))
    adj = pencil.adjugate()
    rows = []
    for x, a in zip(xs[1:], mats[1:]):
        residue = sp.zeros(2*m)
        residue[m:, :m] = a
        assert residue*residue == sp.zeros(2*m)
        assert residue.rank() == a.rank()
        assert stack.diff(x) == residue * stack
        variations = [e*a for e in units]+[a*e for e in units]
        local = sp.Matrix.hstack(*(v.reshape(m*m, 1) for v in variations))
        piv = local.rref()[1]
        assert len(piv) == a.rank()*(2*m-a.rank())
        for i in piv:
            w = sp.Poly(x*(adj*variations[i]).trace(), *xs)
            rows.append({key: int(val) for key, val in w.terms()})
    exps = sorted(set().union(*rows))
    rank = len(rref_mod([[row.get(t, 0) for t in exps] for row in rows])[1])
    assert rank == charge(m, caps)-m*m+1, (caps, rank)
    return rank


def costs(d):
    power = sp.eye(d.rows)
    ranks = [d.rows]
    for _ in range(d.rows):
        power *= d
        ranks.append(power.rank())
        if not ranks[-1]:
            break
    assert ranks[-1] == 0
    b = [i-j for i, j in zip(ranks, ranks[1:])]
    assert b == sorted(b, reverse=True) and sum(b) == d.rows
    return (d.rows**2-sum(i**2 for i in b))//2


def differential_thresholds():
    x, beta = sp.symbols("x beta")
    g = -sp.log(1-beta+beta*sp.exp(-x))
    den = (1-beta)*sp.exp(x)+beta
    assert sp.simplify(den*g.diff(x)-beta) == 0
    for d in range(1, 5):
        a = sum((j+1)*x**j for j in range(d))
        c = x**d-x+1
        u = c*a.diff(x)-a*c.diff(x)
        phi = beta*a*a-den*u
        assert sp.cancel((beta/den-(-c/a).diff(x))*den*a*a-phi) == 0
        # Apply the two commuting differential factors independently.
        v = sp.diff(phi, x, 2*d-1).expand()
        for _ in range(2*d-1):
            v = (v.diff(x)-v).expand()
        assert v == 0
        for shift in range(10):
            m = d+shift
            assert shift+4*d-2 <= 4*m-2 <= charge(m, [m, 1])
    for m in range(1, 101):
        for r in range(1, m+1):
            threshold = 2*(r+1)*(2*m-r)
            for R in (isqrt(threshold), isqrt(threshold)+1):
                cost = Q(r*R*R, 2*(r+1))
                assert (R*R <= threshold) == (cost <= charge(m, [r]))
    print("Bivariate differential operator and derivative-dimension thresholds OK")


def wronskian(f, xs, caps):
    # Construct the derivative space over Q and all differentiation matrices.
    poly = sp.Poly(f, *xs)
    m, n = max(1, poly.total_degree()), len(xs)
    terms = monomials(m, [m]*n)

    def vec(g):
        y = sp.Poly(g, *xs)
        return sp.Matrix([y.coeff_monomial(prod(((1,)+xs)[j] for j in a))
                          for a in terms])

    ders = [f]
    for u in ders:
        for x in xs:
            if (v := u.diff(x)) != 0 and v not in ders:
                ders.append(v)
    cols = sp.Matrix.hstack(*(vec(g) for g in ders))
    piv = cols.rref()[1]
    basis = [ders[j] for j in piv]
    R = len(piv)
    bmat = cols[:, list(piv)]
    rows = list(bmat.T.rref()[1])
    inv = bmat[rows, :].inv()
    ds = []
    for x, cap in zip(xs, caps):
        der = sp.Matrix.hstack(*(vec(g.diff(x)) for g in basis))
        d = inv * der[rows, :]
        assert bmat*d == der and d**(cap+1) == sp.zeros(R)
        assert 2*(cap+1)*costs(d) <= cap*R**2
        ds.append(d)

    # Multiply the j-th derivative row by den**j. Translation invariance
    # permits computing the determinant at formal logarithm symbols zero.
    t = sp.Symbol("t")
    den = prod(1-i*t for i in range(1, n+1))
    conn = sum((i*sp.cancel(den/(1-i*t))*d for i, d in enumerate(ds, 1)), sp.zeros(R))
    w = [sp.Matrix([[g.subs(dict.fromkeys(xs, 0)) for g in basis]])]
    for j in range(R-1):
        row = w[-1]
        w.append((den*row.diff(t)-j*den.diff(t)*row+row*conn).applyfunc(sp.expand))
    num = sp.Matrix.vstack(*w).det(method="domain-ge").expand()
    assert num != 0

    def val(pt):
        g = num
        j = 0
        while g.subs(t, pt) == 0:
            j += 1
            g = g.diff(t)
        return j

    pairs = comb(R, 2)
    cinf = costs(sum(ds, sp.zeros(R)))
    for i, d in enumerate(ds, 1):
        assert pairs-val(sp.Rational(1, i)) <= costs(d)
    assert n*pairs-sp.degree(num, t) >= R*(R-1)-cinf
    bound = sum(map(costs, ds))+cinf-(R-1)**2
    coeffs = list(map(int, vec(f)))
    actual = exact_order(coeffs, terms, charge(m, caps))[0]
    assert actual <= val(0)+R-1 <= bound < n*R**2+R
    assert R <= comb(2*m, m)
    if m == 2:
        h = sp.hessian(f, xs).rank()
        assert R == h+2
        assert bound <= 2*h*n+caps.count(2)-h*h
    return R, bound


def structural():
    ranks = [tangent_rank(m, caps) for m, caps in [
        (1, ()), (2, (1,)*3), (2, (1, 1, 2)), (2, (2,)*3),
        (3, (1,)*8), (3, (2, 1, 3, 1, 3, 1, 1, 1)), (3, (3,)*8)]]
    print("Coefficient Jacobian ranks for spanning tuples:", ranks)
    x, y, z, w = sp.symbols("x y z w")
    cases = [(sp.Integer(1), (x,), [0]), (x-2*y+z, (x, y, z), [1]*3),
             (450*(x+y-z)-837*x*y+864*x*z-27*y*z+16*z*z, (x, y, z), [1, 1, 2]),
             ((x-y)**2, (x, y), [2, 2]), (x*y*z, (x, y, z), [1]*3),
             (x*x+y*y+z*z+w*w, (x, y, z, w), [2]*4)]
    print("Derivative-space dimensions and local bounds:", [wronskian(*u) for u in cases])
    for m in range(1, 31):
        R = 2**m
        assert (R//2)*(R-R//2) == 4**(m-1)
        assert R <= sum(comb(m, j)**2 for j in range(m+1)) == comb(2*m, m)
        if m <= 6:
            assert jet(tuple(range(1, m+1)), m, 0)[m] == factorial(m)
    for k in range(1, 21):
        for h in range(1, min(k, 4)+1):
            for b in range(k+1):
                rhs = 2*h*k+b-h*h
                if k <= 3 or h == 1:
                    assert rhs <= 3*k+b
                if b == k and h == 4:
                    assert rhs == 9*k-16


def hitting_sets():
    # Clear the advertised factorial denominators, including at dB = 0.
    # On these tiny examples, even the ambient evaluation matrix has full rank.
    tests = 0
    for m, n in ((1, 3), (2, 3), (3, 2)):
        for caps in product(range(m+1), repeat=n):
            B = charge(m, caps)
            assert B <= n*m*m
            D = factorial(B)
            for d in range(m+1):
                terms = monomials(d, caps)
                rows = []
                for t in range(d*B+1):
                    nums = [D]+[sum(D//a*(i*t)**a for a in range(1, B+1))
                                for i in range(1, n+1)]
                    assert all(0 <= u <= B*D*(n*d*B)**B for u in nums[1:])
                    rows.append([prod(nums[i] for i in w) for w in terms])
                assert len(rref_mod(rows)[1]) == len(terms), (caps, d)
                tests += 1
    print(f"Rational generators: {tests} cap/degree profiles, including zero cutoffs")


def abp_check():
    # Independent sums over the subsets of internal vertices compare the
    # generic path polynomial to every signed minor, including no-path cases.
    for v in range(2, 6):
        adj = sp.Matrix(v, v, lambda i, j: sp.Symbol(f"a{i}_{j}") if i < j else 0)
        M = sp.eye(v)-adj
        assert adj**v == sp.zeros(v) and M.det() == 1
        for src, sink in permutations(range(v), 2):
            total = 0
            if src < sink:
                for size in range(sink-src):
                    for mid in combinations(range(src+1, sink), size):
                        path = (src,)+mid+(sink,)
                        total += prod(adj[i, j] for i, j in zip(path, path[1:]))
            minor = M.minor_submatrix(sink, src)
            assert sp.expand(total-(-1)**(src+sink)*minor.det()) == 0
        # At the canonical source and sink inspect every binary support.
        edges = list(combinations(range(v), 2))
        for support in product((0, 1), repeat=len(edges)):
            a = sp.zeros(v-1)
            for (i, j), c in zip(edges, support):
                a[i, j-1] = c
            matching = max(sum(int(a[i, j]) for i, j in enumerate(pi))
                           for pi in permutations(range(v-1)))
            assert a.rank() <= matching <= min(v-1, sum(support))
    # Nonintegral parallel edge labels, cofactor padding and denominator clearing.
    x, y = sp.symbols("x y")
    a, b, c = x/2+x/3, (1+y)/7, x/11
    m = sp.Matrix([[-a, -c], [1, -b]])
    f = a*b+c
    assert sp.expand(sp.diag(m, sp.eye(2)).det()-f) == 0
    d, B = 2, charge(2, [1, 1])
    for j in range(d*B+1):
        vals = {u: sum(sp.Rational((i*j)**k, k) for k in range(1, B+1))
                for i, u in enumerate((x, y), 1)}
        scale = factorial(B)*2*3*7*11
        mat = scale*m.subs(vals)
        assert all(u.is_Integer for u in mat)
        assert mat.det() == scale**2*f.subs(vals)
        assert abs(mat.det()) <= 2*max(map(abs, mat))**2
    assert 3*2**2 < (1+(3-1)*2)**2  # #20 can cost less at length 3, width 2
    print("ABP path/cofactor identity for 2..5 vertices; binary matchings and rational scaling OK")


def balancing():
    # Enumerate every legal degree configuration of a crossing arc. Setting
    # the lower label to zero also checks the gate cut.
    for top in range(2, 41):
        for bottom in range(top-1):
            gap = top-bottom
            cut = (top+bottom)//2
            for g in range(cut+1, top+1):
                for h in range(max((g+1)//2, bottom), cut+1):
                    light = g-h
                    assert max(top-g, h-bottom) <= gap//2 and 0 < light <= gap
                    if not bottom:
                        assert max(top-g, light, h) <= top//2
    for s in (1, 3, 13, 100):
        for d in range(1, 65):
            H = 8*s*(d+1)**2
            assert s*(1+sum(2*e+1 for e in range(1, d+1))) <= H
            T = (5*H*H)**(d.bit_length()-1)
            if d == 1:
                assert T == 1
            else:
                prev = (5*H*H)**((d//2).bit_length()-1)
                assert 3*H*prev <= H*(2+3*H)*prev <= T == 5*H*H*prev
            M = (d+1)*T
            assert M >= d
            assert 1+d*charge(M, [M]*3) == 1+d*3*M**2
    # Shared repeated squares with constant terms and high-degree cancellation.
    for d in range(1, 13):
        v = [1, 1]+[0]*(d-1)
        for j in range(1, 9):
            v = [sum(v[b]*v[a-b] for b in range(a+1)) for a in range(d+1)]
            assert v == [comb(2**j, a) for a in range(d+1)]
    print("Balancing inequalities through label 40, recursion through d=64, repeated squares OK")


def coefficient_family():
    examples = []
    for n in range(2, 129):
        q = 1 << n
        m = isqrt((q-2)//n)
        L = n*m*m
        assert m >= 1 and L+1 < q and n*(m+1)**2 > q-2
        if n > 6:
            continue
        D = factorial(L)**n
        H = D*(L+1)**n*n**L
        # Exact ceil(log2 of the displayed integer product) without floats.
        A = ((L+1)*L**(n*L)*(L+1)**n*n**L)**(L+1)
        bit_cap = 2+(A-1).bit_length()
        terms = [tuple(i+1 if mask >> i & 1 else 0 for i in range(n)) for mask in range(q)]
        cols = [scaled_column(a, L) for a in terms]
        assert all(0 <= u <= H for col in cols for u in col)
        assert all(tuple(v*D for v in jet(a, L, 0)) == col for a, col in zip(terms, cols))
        # Divide each row by its content to keep exact elimination inexpensive.
        rows = [[u//g for u in row] for row in zip(*cols) for g in [gcd(*row) or 1]]
        mat = sp.Matrix(rows)
        red, piv = mat.rref()
        a = next(i for i in range(q) if i not in piv)
        assert 1 <= a <= L+1
        rat = [sp.Integer(0)]*q
        rat[a] = sp.Integer(1)
        for i, k in enumerate(piv):
            rat[k] = -red[i, a]
        scale = lcm(*(int(u.q) for u in rat))
        f = [int(u*scale) for u in rat]
        assert f[a] > 0 and not any(f[a+1:]) and gcd(*f) == 1
        assert all(sum(c*u for c, u in zip(f, row)) == 0 for row in zip(*cols))
        assert max(map(abs, f)) <= factorial(a)*H**a <= A
        assert max(abs(u).bit_length() for u in f)+1 <= bit_cap
        if n <= 5:
            rows = list(mat[:, :a].T.rref()[1])
            sub = mat[rows, :a+1]
            cof = [(-1)**i * int(sub[:, [j for j in range(a+1) if j != i]].det(
                   method="domain-ge")) for i in range(a+1)]
            common = gcd(*cof) * (1 if cof[-1] > 0 else -1)
            assert common and [v//common for v in cof] == f[:a+1]
        # Find the actual next coefficient independently of membership in X.
        order, _ = exact_order(f, terms, L+8)
        assert order > L
        examples.append((n, m, L, a, order))
    print("Squarefree relations (n,m,L,a,ord):", examples)


def main():
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    finite_tables()
    small_cases()
    symbolic_checks()
    reflection()
    differential_thresholds()
    structural()
    hitting_sets()
    abp_check()
    balancing()
    coefficient_family()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("FAIL", file=sys.stderr)
        raise
    print("PASS")
