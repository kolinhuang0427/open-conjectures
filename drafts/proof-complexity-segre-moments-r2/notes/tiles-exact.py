"""Symbolic checks of the degree-15 argument for a single Tiles block."""
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
from runpy import run_path

from sympy import Matrix, QQ, eye, ring, zeros


if not __debug__:
    raise RuntimeError("Assertions must be enabled")
A = run_path(str(Path(__file__).with_name("tiles-static.py")))["A"]
I, J = range(4), range(9)
B = eye(9)[:, [4, 2, 3, 7]]
assert A*B == eye(4)
P, *variables = ring("v:40", QQ)
x = [variables[10*i:10*i+4] for i in I]
V = [[variables[10*i+4+j//3]*variables[10*i+7+j%3] for j in J] for i in I]
H = [[sum(x[i][a]*V[i][c] for i in I) for c in J] for a in I]


def direction(base, L):
    """Linear coefficient of det((base + s x_0 V_1)L)."""
    entries = [[sum(base[a][c]*QQ.convert(L[c, k]) for c in J if L[c, k])
                for k in I] for a in I]
    weights = [sum(V[1][c]*QQ.convert(L[c, k]) for c in J if L[c, k]) for k in I]
    result = P.zero
    for order in permutations(I):
        sign = (-1)**sum(u < v and order[u] > order[v] for u, v in product(I, I))
        for a in I:
            term = sign*x[0][a]*weights[order[a]]
            for b in I:
                if b != a:
                    term *= entries[b][order[b]]
            result += term
    return result


const = [[P(QQ.convert(A[a, c])) for c in J] for a in I]
# Each coefficient has one distinguished column and three telescoping slots.
trace = sum(x[0][a]*V[1][[4, 2, 3, 7][a]] for a in I)
assert direction(H, B) == 0 and direction(const, B) == trace
kernel = eye(9)-B*A
relations = [trace]
for a in I:
    for c in J:
        v = kernel[:, c]
        if v.is_zero_matrix:
            continue
        L = B.copy()
        L[:, a] = v
        term = x[0][a]*sum(V[1][k]*QQ.convert(v[k]) for k in J)
        assert direction(H, L) == 0 and direction(const, L) == term
        relations.append(term)
assert len(relations) == 21
print("21 determinant perturbations checked at both endpoints")

# Use the actual products of V coordinates, so exchange is automatic.
basis = sorted({next(iter(x[0][a]*V[1][c]*V[1][d]))
                for a in I for c, d in combinations_with_replacement(J, 2)})
assert len(basis) == 144
indices = {m: k for k, m in enumerate(basis)}
linear = zeros(9*len(relations), len(basis))
for h, (relation, weight) in enumerate(product(relations, V[1])):
    for m, coefficient in (relation*weight).items():
        linear[h, indices[m]] = coefficient
pivots = list(linear.T.rref()[1])
assert len(pivots) == 144
minor = linear[pivots, :]
assert minor.inv()*minor == eye(144)
print("full column rank", linear.shape, "selected minor determinant", minor.det(method="domain-ge"))

# Verify cancellation before dropping individual squares and paying three
# degrees (V_j followed by x_i) on top of the determinant perturbations.
a, b, c, d = 0, 1, 4, 2
assert A[[a, b], [c, d]] == eye(2)
sos, removed = P.zero, P.zero
for i, j in permutations(I, 2):
    u, v = x[i][a]*V[j][d], x[j][b]*V[i][c]
    w, t = x[i][a]*V[j][c], x[j][b]*V[i][d]
    sos += (u-v)**2+(w+t)**2
    removed += u**2+v**2+w**2+t**2
assert sos-removed == 2*(H[a][d]*H[b][c]-H[a][c]*H[b][d])
print("PASS (determinants, linear combinations and signed squares)")
