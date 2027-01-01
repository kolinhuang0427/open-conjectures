"""Expand the Tiles certificate for one distinguished summand in QQ[40 variables].

All four copies follow by relabeling the summands. Only SymPy is required.
Run without -O so that the polynomial identity checks are active.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

from sympy import QQ, ring


if not __debug__:
    raise RuntimeError("Assertions must be enabled")
tests = run_path(str(Path(__file__).with_name("tiles-static.py")))
A = tests["A"]
P, *variables = ring("v:40", QQ)
I, J = range(4), range(9)
anchors = [4, 2, 3, 7]
x = [variables[10*i:10*i+4] for i in I]
y = [variables[10*i+4:10*i+7] for i in I]
z = [variables[10*i+7:10*i+10] for i in I]
T = [[[x[i][a]*y[i][j//3]*z[i][j%3] for j in J] for a in I] for i in I]
F = {(a, j): sum(term[a][j] for term in T) - QQ.convert(A[a, j])
     for a, j in product(I, J)}


def det(rows):
    if not rows:
        return P.one
    return sum((-1)**b * entry * det([r[:b]+r[b+1:] for r in rows[1:]])
               for b, entry in enumerate(rows[0]))


def degree(f):
    return max(map(sum, f), default=-1)


def evaluate(multipliers):
    return sum(f*F[key] for key, f in multipliers.items())


def accumulate(target, coeff, source):
    for key, val in source.items():
        target[key] = target.get(key, P.zero) + coeff*val


@lru_cache(None)
def expansion(slot=None, j=None):
    """Return equation multipliers for tr(M)-1 or (T_0-MA)[slot,j]."""
    coeff = [{anchors[b]: QQ.one} for b in I]
    current = [[int(a == b)-T[0][a][anchors[b]] for b in I] for a in I]
    if slot is None:
        goal = sum(T[0][a][anchors[a]] for a in I)-1
    else:
        if j in anchors:
            return {}
        # Replace column slot by -(T_0-MA)[:,j]. Add F(I-BA)[:,j] later.
        coeff[slot] = {j: QQ.one}
        for b in I:
            if A[b, j]:
                coeff[slot][anchors[b]] = -QQ.convert(A[b, j])
        for a in I:
            current[a][slot] = -sum(T[0][a][k]*c for k, c in coeff[slot].items())
        goal = -current[slot][slot]
    assert det(current) == -goal

    h = {}
    for b in I:
        for a in I:
            cofactor = (-1)**(a+b)*det([row[:b]+row[b+1:]
                                        for s, row in enumerate(current) if s != a])
            for k, c in coeff[b].items():
                h[a, k] = h.get((a, k), P.zero) + cofactor*c
                current[a][b] += F[a, k]*c
    assert max(map(degree, h.values())) <= 9
    assert evaluate(h) == goal
    return h


def vector_square(transpose):
    w = z[0] if transpose else y[0]
    rows, columns, pivots, inverse = tests["exchange"](transpose)

    def position(j, k):
        return 3*k+j if transpose else 3*j+k

    out = {}
    for a in I:
        for pos, coeff in enumerate(inverse[columns.index((a, (1, 1))), :]):
            if not coeff:
                continue
            (j, l), k, t = rows[pivots[pos]]
            scale = w[t]*QQ.convert(coeff)
            accumulate(out, -scale*w[l], expansion(a, position(j, k)))
            accumulate(out, scale*w[j], expansion(a, position(l, k)))
    accumulate(out, -w[1]**2, expansion())
    assert max(map(degree, out.values())) <= 11
    assert evaluate(out) == w[1]**2
    return out


h = vector_square(False)
accumulate(h, x[0][0]**2, vector_square(True))
entry = (0, 4)
q = y[0][1] - x[0][0]*z[0][1]
assert evaluate(h) - 2*T[0][0][4] == q**2
assert max(map(degree, h.values())) == 13
assert all(degree(value*F[key]) <= 16 for key, value in h.items())
# Sum the four relabeled identities. Since sum_i T_i[0,4] = 1+F[0,4],
# the full certificate has SOS sum_i q_i^2 / 2 and equation multipliers
# 1_{key=(0,4)} - sum_i h_i[key] / 2.
assert sum(T[i][0][4] for i in I) == 1+F[entry]
print("multipliers", sum(bool(f) for f in h.values()),
      "monomials", sum(len(f) for f in h.values()), "maximum degree", max(map(degree, h.values())))
print("PASS (expanded distinguished summand and target equation)")


def rotate(f, i):
    """Cyclically shift the four consecutive groups of ten variables."""
    split = 10*(4-i)
    return P.from_dict({m[split:]+m[:split]: c for m, c in f.items()})


half = QQ(1, 2)
sos = sum((y[i][1]-x[i][0]*z[i][1])**2 for i in I)*half
certificate = {key: int(key == entry)-sum(rotate(f, i) for i in I)*half
               for key, f in h.items()}
assert entry in certificate
assert all(degree(f) <= 13 for f in certificate.values())
assert sos + evaluate(certificate) == -P.one
print("full certificate:", sum(bool(f) for f in certificate.values()), "multipliers,",
      sum(len(f) for f in certificate.values()), "monomials, maximum term degree",
      3+max(map(degree, certificate.values())))
print("PASS (expanded degree-16 identity in all 40 variables)")
