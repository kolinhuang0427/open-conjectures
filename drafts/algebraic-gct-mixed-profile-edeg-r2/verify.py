"""Independent exact probes for the mixed-profile error degree draft.

A PASS certifies the checks below. No search over all output arcs is claimed.
Run from the repository root with .venv/bin/python and this file's path.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

import sympy as sp
import z3

x, y, z, t, s = sp.symbols("x y z t s")
a, b, c, u, p, v = sp.symbols("a b c u p v")


def require(test, where):
    if not test:
        raise AssertionError(where)


def same(left, right):
    delta = sp.expand(left - right)
    require(delta == 0, delta)


def impossible(*constraints):
    solver = z3.Solver()
    solver.add(*constraints)
    result = solver.check()
    if result != z3.unsat:
        raise AssertionError(solver.model() if result == z3.sat else result)


def bound(k, d):
    return 2 * (k - 1) * max(d - 2, 0)


def conversion():
    # For h evaluation points the weights must reproduce every power below h.
    sizes = {bound(k, d) + 1 for k in range(1, 6) for d in range(1, 10)}
    for h in sizes:
        nodes = [i * (i + 1) for i in range(1, h + 1)]
        weights = [prod(sp.Rational(-j, i-j) for j in nodes if j != i)
                   for i in nodes]
        for degree in range(h):
            require(sum(w * i**degree for w, i in zip(weights, nodes)) == int(degree == 0),
                    (h, degree))
    # Universal comparison and truncation slacks in nonnegative coordinates.
    D, K, delta = sp.symbols("D K delta", nonnegative=True)
    d, k = D + 3, K + 1
    same(2*k*d - (1 + 2*(k-1)*(d-2)), 4*K + 2*D + 5)
    same(k*(k-1)*(d-2) - 2*(k-1)*(d-2), K*(K-1)*(D+1))
    same(2*(k-1)*(d-2) - (k-1)*(d-1), K*D)
    for d in (1, 2):
        same(2*k*d - 1, 2*d*K + (2*d-1))
    d = D + 1
    same((d*delta + 1) - (d-1)*delta, delta + 1)
    same(d*(d*delta), d**2 * delta)
    # Affine padding incl. 0, empty product, constants and cancellations.
    affine = [i*x + j + (i-j)*y for i, j in product(range(-1, 2), repeat=2)]
    for count in range(4):
        for terms in combinations_with_replacement(affine, count):
            hom = z**(3-count) * prod(L + (z-1)*L.subs({x: 0, y: 0}) for L in terms)
            expected = z**3 * prod(L.subs({x: x/z, y: y/z}) for L in terms)
            same(hom, expected)
            same(hom.subs(z, 1), prod(terms))
    print(f"Interpolation at {len(sizes)} node counts through h={max(sizes)}, "
          "affine padding, cost and Laurent truncation identities")


def closed_quadrics():
    # Entries of twice the symmetric coefficient matrix, upper triangle.
    vecs = list(product((-1, 0, 1), repeat=3))
    ij = list(combinations_with_replacement(range(3), 2))

    def gram(L, M):
        return tuple(L[i]*M[j] + L[j]*M[i] for i, j in ij)

    def rank(row):
        A, B, C, D, E, F = row
        if A*D*F + 2*B*C*E != A*E*E + D*C*C + F*B*B:
            return 3
        if any((A*D-B*B, A*F-C*C, D*F-E*E, A*E-B*C, B*E-C*D, B*F-C*E)):
            return 2
        return int(any(row))

    W = {gram(L, L) for L in vecs}
    TC = {gram(L, M) for L in vecs for M in vecs}
    same((x+sp.I*y)*(x-sp.I*y), x**2 + y**2)
    require(W <= TC and (0,)*6 in W, "zero or nesting")
    count = 0
    for k in (1, 2):
        for types in combinations_with_replacement("WTC", k):
            capacity = sum(1 if typ == "W" else 2 for typ in types)
            ranks = {rank(tuple(map(sum, zip(*summands))))
                     for summands in product(*(W if typ == "W" else TC for typ in types))}
            require(ranks == set(range(1 + min(3, capacity))), (types, ranks))
            require(bound(k, 2) == bound(k, 1) == 0, k)
            count += 1
    print(f"Closed quadratic tests for {count} profiles on all ternary "
          "linear factors with coefficients in {-1,0,1}")


def collisions():
    # Common-base products of x+t*Y. Set x=t=1, then the total (y,z) grade
    # recovers the t exponent and the missing x exponent is d minus that grade.
    # Compare every unordered pair of distinct products. Divide their difference
    # by the highest common power t^q, retaining the two designated slots.
    contacts, kinds = Counter(), set()
    for d in range(3, 8):
        factors = [1, 1+y, 1+z, 1-y-z]
        slots = []
        for indices in combinations_with_replacement(range(len(factors)), d):
            peak = max(Counter(indices).values())
            typ = "W" if peak == d else "T" if peak == d-1 else "C"
            terms = sp.Poly(prod(factors[i] for i in indices), y, z).as_dict()
            grades = [tuple(terms.get((i, j-i), 0) for i in range(j+1)) for j in range(d+1)]
            slots.append((typ, grades))
        for (L, left), (R, right) in combinations(slots, 2):
            diff = [j for j in range(d+1) if left[j] != right[j]]
            require(diff and diff[0] > 0 and diff[-1]-diff[0] <= bound(2, d),
                    (d, L, R, diff))
            contacts[diff[0]] += 1
            kinds.add(tuple(sorted((L, R))))
    require(len(kinds) == 6, kinds)
    for d in range(1, 13):
        for expr in ((x+s*y)**d, prod(x+i*y+s*(z-i*y) for i in range(d))):
            odd = sp.Poly(sp.expand((expr-expr.subs(s, -s))/(2*s)), s)
            require(all(j % 2 == 0 and j//2 <= (d-1)//2 for j, in odd.monoms()), d)
            same(odd.nth(0), sp.diff(expr, s).subs(s, 0))
            require((d-1)//2 <= bound(2, d), d)
    print(f"All six slot pairs, {sum(contacts.values())} coalescing pairs at d=3..7 "
          f"by order {dict(contacts)}, odd-part contacts through d=12")


def mixed_contact():
    # Cancel orders 0 and 1 against the tangent, then order 2 against
    # a moving split product. The three slots may all diverge after division.
    for d in range(3, 13):
        W = (x+t*y)**d
        T = x**(d-1)*(x+d*t*y-t**3*a)
        C = comb(d, 2)*t**2*(x+t*b)**(d-2)*(y+t*u)*(y+t*v)
        numerator = sp.Poly(sp.expand(W-T-C), t)
        require(min(j for j, in numerator.monoms()) == 3, d)
        limit = (x**(d-1)*a + comb(d, 3)*x**(d-3)*y**3
                 - comb(d, 2)*x**(d-3)*y*((d-2)*b*y+x*(u+v)))
        same(numerator.nth(3), limit)
        require(numerator.degree()-3 == d-1 <= bound(3, d), d)
    print("Simultaneous W+T+C third-order contacts at d=3..12")


def coeffs(q):
    G = sp.Poly(q, x, y, z)
    return [G.coeff_monomial(m) for m in (x*x, x*y, x*z, y*y, y*z, z*z)]


def polar(form, d):
    current = {form}
    for _ in range(d-2):
        current = {sp.diff(G, w) for G in current for w in (x, y, z)} - {0}
    rows, pivots = sp.Matrix([coeffs(q) for q in current]).rref()
    return rows[:len(pivots), :]


def square_equations(rows):
    return [n.dot(sp.Matrix(coeffs((a*x+b*y+c*z)**2))) for n in rows.nullspace()]


def no_common_zero(equations):
    require(list(sp.groebner(equations, a, b, c, u)) == [1], equations)


def power_tangent():
    for d in range(3, 15):
        H = x**(d-2)*y**2 + x**(d-1)*z
        denom = comb(d, 2)
        numerator = (x+t*y)**d - x**(d-1)*(x+d*t*y-denom*t*t*z)
        output = sp.Poly(sp.expand(numerator/(denom*t*t)), t)
        same(output.nth(0), H)
        require(output.degree() == d-2 <= bound(2, d), d)
        derivatives = [sp.diff(H, w) for w in (x, y, z)]
        marks = (x**(d-3)*y**2, x**(d-2)*y, x**(d-1))
        minor = sp.Matrix([[sp.Poly(F, x, y, z).coeff_monomial(m) for m in marks]
                           for F in derivatives])
        require(minor.det() != 0, d)
        target = polar(H, d)
        regular = polar(x**d + y**(d-1)*z, d)
        require(target.rows == regular.rows == 3, d)
        proposed = sp.Matrix([coeffs(F) for F in (x*x, x*y, y*y+(d-1)*x*z)])
        require(target == proposed.rref()[0], (d, target))
        require(regular == sp.Matrix([coeffs(F) for F in (x*x, y*y, y*z)]), (d, regular))
        # Nonzero square charts, normalized after excluding the coordinate axes.
        for variable in (b, c):
            no_common_zero(square_equations(target) + [variable-1])
        no_common_zero(square_equations(regular) + [c-1])
        no_common_zero(square_equations(regular) + [u*a*b-1])
        for base, dim in ((x, 1), (y, 2)):
            times = sp.Matrix([coeffs(base*w) for w in (x, y, z)])
            require(6 - regular.col_join(times).rank() == dim, base)
    # Difference of each degree lower bound from d-2. All products below
    # are nonnegative on that branch for d>=4. The cubic uses nonmembership.
    D, l, m = sp.symbols("D l m")
    same((D-2)*l-2*m-(D-2), (D-2)*(l-m-1)+(D-4)*m)  # l>=m+1
    same((D-1)*m-l-m+1-(D-2), (D-3)*(m-1)+(m-l))    # m>=l, m>=1
    print("Power+tangent polar ranks, square loci, partners and arcs at d=3..14, "
          "both primitive-degree inequalities")


def split_pencils():
    # Independent obstruction. A ternary split cubic's Hessian determinant
    # is proportional to it (possibly zero), by linear substitution in xyz.
    same(sp.hessian(x*y*z, (x, y, z)).det(), 2*x*y*z)
    # If G has three independent factors take G=xyz. For U in their span,
    # vanishing of these three minors forces U=0. An external U can first
    # be projected to any nonzero linear combination of x,y,z.
    F = x*y*z + s*(a*x+b*y+c*z)**3
    H = sp.Poly(sp.hessian(F, (x, y, z)).det(), x, y, z)
    F = sp.Poly(F, x, y, z)
    for var, val in zip((x, y, z), (a, b, c)):
        minor = (H.coeff_monomial(var**3)*F.coeff_monomial(x*y*z)
                 - F.coeff_monomial(var**3)*H.coeff_monomial(x*y*z))
        same(sp.expand(minor).coeff(s, 1), -8*val**3)
    # G spans two variables and U is external. Binary products with exactly
    # two or three distinct projective roots have these two normal forms.
    for G in (x*x*y, x*y*(x+y)):
        H = sp.Poly(sp.hessian(G+s*z**3, (x, y, z)).det(), z)
        require(not H.is_zero and H.degree() == 1, G)
    print("Split pencil obstruction via ternary Hessian minors and binary normal forms")


def tangent_split():
    base = (x, u, p, v, a)
    f = x*x*a + 4*x*u*p + x*v*v - 4*u**3
    # Work on t=s^2 to split the ramified factors, then descend the output.
    P = (x+s**2*u+sp.I*s**3*v)*(x+s**2*u-sp.I*s**3*v)*(x-2*s**2*u+s**4*p)
    T = (x-s**2*u)**2*(x+2*s**2*u+s**4*p-s**6*a)
    output = sp.Poly(sp.expand((P-T)/s**6), s)
    same(output.as_expr(), f-2*s**2*(x*u*a+u*v*v)+s**4*(p*v*v+a*u*u))
    require(output.degree() == 2*bound(2, 3) == 4, output)
    same(sp.hessian(f, base).det(), 128*x**5)
    # A simultaneous choice of independent coordinates on the two summands
    # exposes the two and three powers of the scalar coefficients.
    same(sp.hessian(y*x*x*u+z*p*v*a, base).det(), -8*y**2*z**3*x*x*p*v*a)
    mean = (a+b+c)/3
    same(a*b+a*c+b*c-3*mean**2, -(a-mean)**2-(b-mean)**2-(a-mean)*(b-mean))
    require(sp.hessian(f.coeff(x, 1), (u, p, v, a)).rank() == 3, "simple pole")
    same(f.subs(x, 0), -4*u**3)
    l, m, C, q, Q, Z, r = z3.Ints("l m C q Q Z r")
    pole = [l >= 1, m >= 0, C >= 0, q >= 2, Q >= q, Z == Q+1-C, Z >= 0,
            r == 5-2*l-C, 3*Z <= r]
    unique = [l == 1, C == 3, Q == 2, q == 2, Z == 0, r == 0]
    impossible(*pole, z3.Not(z3.And(*unique)))
    impossible(*pole, 1-2*l-m == -Q, m != 1)
    solver = z3.Solver()
    solver.add(*pole, *unique, 1-2*l-m == -Q, m == 1)
    require(solver.check() == z3.sat, "inconsistent pole constraints")
    # Final obstruction, with U=span(x,u,p) after choice of basis, L1 and
    # M1 arbitrary subject to 2*L1+M1 in U. Check both jet and dimension.
    L1 = sum(coef * var for coef, var in zip(sp.symbols("l0:5"), base))
    M1 = y*x+z*u+b*p-2*L1
    jet = sp.Poly((x+t*L1)**2*(x+t*M1), t)
    same(jet.nth(1), x*x*(2*L1+M1))
    same(jet.as_expr().subs(x, 0), t**3*(L1**2*M1).subs(x, 0))
    coords = sp.Matrix([x+t*L1, x+t*M1, x, u, p]).jacobian(base)
    same(coords.det(), 0)
    print("Tangent+split cubic at B=2, ramified arc, Hessians, rank and pole constraints, "
          "final jets and dimension obstruction")


if __name__ == "__main__":
    try:
        conversion()
        closed_quadrics()
        collisions()
        mixed_contact()
        power_tangent()
        split_pencils()
        tangent_split()
    except Exception as error:
        print("FAIL", error)
        raise
    print("PASS")
