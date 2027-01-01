"""A local derivative matching with no global ordering, as in 16."""
from itertools import combinations
import sympy as s


def check(n):
    a, b, c, d, *rest = variables = s.symbols(f"x0:{n}")
    x = a + b + sum(rest)
    y = c + d
    X = x + 4*a*b
    Y = y + 5*c*d
    A, B = 1 + X + Y, 1 + x + y
    C, D = 1 + 2*(X + y), 1 + 3*(x + Y)
    H = 1 + (4*(X + y) + 3*(x + Y)) / 5
    bases = [s.Poly(Q, variables) for Q in (A, B, C, D, H)]
    assert len(set(bases)) == 5
    for P in bases:
        assert P.coeff_monomial(1) == 1
        assert all(P.degree(i) == 1 and P.coeff_monomial(i) != 0 for i in variables)
        assert all(P.coeff_monomial(i*j) != P.coeff_monomial(i) * P.coeff_monomial(j)
                   for i, j in combinations(variables, 2))
    for i in variables:
        U, V = (B, A) if i in (c, d) else (A, B)
        assert s.diff(C, i) == 2 * s.diff(U, i)
        assert s.diff(D, i) == 3 * s.diff(V, i)
    assert s.diff(A, a) != s.diff(B, a)
    assert s.diff(A, c) != s.diff(B, c)
    F = s.expand(A*B - C*D/6 - 5*H/6)
    assert F == -20*a*b*c*d
    print("n, difference:", n, F)


if __name__ == "__main__":
    for n in (4, 7, 12):
        check(n)
