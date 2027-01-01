"""Exact substitution and degree checks for owner note 12. Run with assertions on."""
import sympy as s

X, e, w, v, L = s.symbols("X e w v L")
checks = 0


def zero(poly):
    """Clear denominators over the integers and impose L^2 = 2."""
    global checks
    num, den = s.together(poly).as_numer_denom()
    assert s.rem(s.expand(den), L**2 - 2, L) != 0
    rem = s.rem(s.expand(num), L**2 - 2, L)
    assert rem == 0, rem
    checks += 1


def degree(num, den, variable, target, exceptions):
    """Degree after reduction outside a specified set of characteristics.

    The resultant certifies coprimality and one leading coefficient must
    survive in the target degree. Use the norm from Q(sqrt(2)) when needed.
    """
    n, d = s.Poly(num, variable), s.Poly(den, variable)
    assert max(n.degree(), d.degree()) == target
    r = s.resultant(n.as_expr(), d.as_expr(), variable)
    tests = []
    for lead in (n.nth(target), d.nth(target)):
        norm = s.rem(s.expand(r * lead * (r * lead).subs(L, -L)), L**2 - 2, L)
        assert norm.is_Integer
        tests.append(abs(norm))
    g = s.gcd(*tests)
    assert g and set(s.factorint(g)).issubset(exceptions), (num, den, g)
    return num / den


# Column 1
f = (1 - 3 * e) / (3 * (1 - 2 * e))
c = degree(e - 3 * e**2, 1 - 3 * e + 3 * e**2, e, 2, {3})
b = c + 3
zero(X**3 * (X - b) - (X - 1)**3 * (X - c) + 3 * (c + 1) * (X - e) * (X - f))
zero(3 * (e + f) - 1 - 6 * e * f)

# Column 2
b = degree(6 * e**2 - 4 * e + 1, 3 * e**2, e, 2, {3})
c = degree(-e * (3 * e - 2), 3 * (e - 1)**2, e, 2, {3})
f = degree(e * (3 * e - 2), 6 * e**2 - 6 * e + 1, e, 2, {3})
zero(X**3 * (X - b) - (X - 1)**3 * (X - c) - (c + 3 - b) * (X - e)**2 * (X - f))
zero(6 * e**2 - 6 * e + 1 + 3 * e**2 * (e - 1)**2 * (c + 3 - b))

# Column 3
c = 1 / (2 * (1 - w**2))
d = -w**2 * c
t = c * d
roots = [degree(-w**2, 2 * (1 - w**2) * (1 - w**2 + sign * L * w), w, 4, {2})
         for sign in (-1, 1)]
zero(2 * (c + d) - 1)
zero(4 * (X**3 * (X - 1) - (X - c)**2 * (X - d)**2)
     + (1 + 8 * t) * (X - roots[0]) * (X - roots[1]))

# Column 4
b = degree(1 - v**2, s.Integer(1), v, 2, {2})
a = -(v - 1) * (3 * v - 1) / (2 * v)
t = -(v - 1)**2 / (2 * v)
f = t**2 / (2 * a - b)
zero(X**3 * (X - b) - (X**2 - a * X + t)**2 - (2 * a - b) * (X - 1)**2 * (X - f))
zero(4 * v**2 * (a**2 - 4 * t) - (v - 1)**2 * (9 * v**2 + 2 * v + 1))
zero(v - (1 - a + t))

# Column 5
c = degree(1 - 2 * w, 1 - 2 * w**2, w, 2, {2})
g = degree(w * (1 - 2 * w), 1 - 2 * w**2, w, 2, {2})
zero(2 * g * (1 - g) - c * (1 - c))
zero(X**2 * (X - 1)**2 - (X - c)**2 * (X - 1 + c)**2
     + 2 * c * (1 - c) * (X - g) * (X - 1 + g))

# Column 6
U = 1 - 2 * (1 + w) / (1 + w**2)
V = 1 + w * (U - 1)
h = degree(-(1 + w**2)**2, w * (w - 1) * (w + 1), w, 4, {2})
zero(h * (U**2 - 1) - 4)
zero(h * (V**2 - 1) + 4)
zero((X**2 + h * (X - 1))**2 - (X**2 - h * (X - 1))**2 - 4 * h * X**2 * (X - 1))
print("six columns verified,", checks, "identities")
