"""Exact checks of the rational six-factor obstruction and a parameter family."""
from sympy import Poly, QQ, Rational, cancel, diff, expand, factor, symbols

x, y, a, b, z, h = symbols("x y a b z h")
W = (x+2)*(y+2)
T = (x+1)*(y+1)
R, S = W+Rational(11, 9), W-Rational(7, 9)
U, V = T+Rational(8, 9), T+Rational(32, 9)
L, M = (x+2)*(y-1)+Rational(2, 9), (x-1)*(y+2)+Rational(2, 9)
assert expand(3*(R**2*U-S**2*V)-4*L*M) == 0
roots, normalized = [], set()
for Q in [R, S, U, V, L, M]:
    P = Poly(Q, x, y, domain=QQ)
    c, r, s, t = [P.coeff_monomial(m) for m in [1, x, y, x*y]]
    assert c*r*s*t*(c*t-r*s) != 0
    normalized.add(tuple(v/c for v in (r, s, t)))
    roots.append(cancel(-Q.subs(x, 0)/diff(Q, x)))
assert len(normalized) == len(set(roots)) == 6
ratio = cancel((roots[2]-roots[0])/(roots[1]-roots[0]))
print("normalized U root", factor(ratio))
assert cancel(diff(ratio, y)) != 0

# Independent two-parameter form before shifting by 2 in each variable.
ell = -h**2*(z-1)/z**2
r, s = ell-h, ell+h
u, v = -(z-h)**2*(z-1)/z**2, -(z+h)**2*(z-1)/z**2
w, t = a*b, (a-1)*(b-1)
identity = ((w-r)**2*(t-u)-(w-s)**2*(t-v)
            -4*h/z*(w-z*a-ell)*(w-z*b-ell))
assert cancel(identity) == 0
assert [cancel(poly.subs({a:x+2, b:y+2, h:1, z:3})-target)
        for poly, target in zip([w-r, w-s, t-u, t-v, w-z*a-ell, w-z*b-ell],
                                [R, S, U, V, L, M])] == [0]*6
print("six distinct valid factors, identity over Q, and rational parameter identity checked")
