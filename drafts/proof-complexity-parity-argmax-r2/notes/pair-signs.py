"""Pairwise necessary conditions in the two-bit block problem (2 <= n <= 4).

See pair-signs.md for the symmetry and slice arguments. Requires python-sat.
False excludes a counterexample. True only identifies a pattern to test.
"""
from itertools import product, combinations
import sys
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
n = int(sys.argv[1])
if n not in (2, 3, 4):
    raise ValueError('Use 2, 3 or 4 blocks')
N = 4 ** n
target = 3 ** n + 1
pool = IDPool()
H = [pool.id() for i in range(N)]
C = CNF()
B = [tuple((x >> 2 * i & 3 for i in range(n))) for x in range(N)]
p = [tuple((int(t in (1, 2)) for t in b)) for b in B]
z = [tuple((x >> i & 1 for i in range(2 * n))) for x in range(N)]

def pair_add(x, y):
    d = tuple((r - s for r, s in zip(z[x], z[y])))
    v = tuple((r - s for r, s in zip(p[x], p[y])))
    if not any(v):
        return
    if next((i for i in v if i)) < 0:
        d = tuple((-i for i in d))
        v = tuple((-i for i in v))
    active = [i for i, a in enumerate(v) if a]
    if len(active) == 1 and sum((abs(r) for r in d)) == 1:
        j = next((i for i, r in enumerate(d) if r))
        if d[j] < 0:
            C.append([-H[x], -H[y]])
        return
    # Opposite input differences cannot occur for the same target difference.
    direction = next((i for i in d if i))
    C.append([-H[x], -H[y], direction * pool.id(('d', tuple((i * direction for i in d)), v))])
for x, y in combinations(range(N), 2):
    pair_add(x, y)

def sortlex(a, b):
    """Require a <= b in lexicographic order via prefix equalities."""
    pre = []
    for zz, yy in zip(a, b):
        if zz == yy:
            continue
        C.append(pre + [-zz, yy])
        nex = pool.id()
        C.append(pre + [-zz, -yy, nex])
        C.append(pre + [zz, yy, nex])
        pre = [-nex]
for i in range(n):
    sortlex(H, [H[x ^ (3 if B[x][i] in (1, 2) else 0) << 2 * i] for x in range(N)])
    for j in range(i):
        sortlex(H, [H[x ^ (B[x][i] ^ B[x][j]) << 2 * i ^ (B[x][i] ^ B[x][j]) << 2 * j] for x in range(N)])

def add_card(L, k, low=False):
    return C.extend((CardEnc.atleast if low else CardEnc.atmost)(L, bound=k, vpool=pool, encoding=EncType.totalizer))
for i, j in combinations(range(n), 2):
    for b in product(range(4), repeat=n - 2):
        L = [H[x] for x in range(N) if tuple((t for k, t in enumerate(B[x]) if k not in (i, j))) == b]
        add_card(L, 9)
for i in range(n):
    for b in range(4):
        L = [H[x] for x in range(N) if B[x][i] == b]
        add_card(L, 3 ** (n - 1))
add_card(H, target, True)
print(len(C.clauses), C.nv, flush=True)
with Solver(name='cadical195', bootstrap_with=C) as solver:
    res = solver.solve()
    print(res, solver.accum_stats())
    if res:
        M = set(solver.get_model())
        print([B[x] for x in range(N) if H[x] in M])
