"""Short replay of the selected author calibrations. This is not verify.py."""
from itertools import product, combinations
from collections import Counter
from math import comb, factorial

import sympy as sp

from balancing import check, examples
from exact_cubic import double_coefficient_zero
from pathlib import Path
from runpy import run_path
from probe import P, determinant, fifth_minors, jets, kernel, small_witness
from transfer import dimension_sample, hard


def all_four():
    total = 0
    for caps in product(range(1, 4), repeat=5):
        if caps.count(1) != 4:
            continue
        cutoff = sum(r*(6-r) for r in caps)
        mono, basis = jets(3, caps, cutoff)
        assert len(basis) == 2
        rows = []
        for drop in range(1, 6):
            if caps[drop-1] != 1:
                continue
            letters = [i for i in range(6) if i != drop]
            evaluations = []
            for t in range(10):
                H = [[0]*5 for _ in range(5)]
                for vs, a, b in zip(mono, *basis):
                    if drop not in vs:
                        continue
                    i, j = [letters.index(v) for v in vs if v != drop]
                    H[i][j] += (a+t*b) % P
                    H[j][i] += (a+t*b) % P
                evaluations.append(determinant(H))
            for k in range(5):
                rows.append([val*pow(t, k, P) % P for t, val in enumerate(evaluations)])
        assert not kernel(rows, 10)
        total += 1
    assert total == 10
    print("All ten cubic profiles with four cap ones gave rank ten.")


def central_counts():
    mono, basis = jets(3, (3,)*5, 45)
    assert len(mono) == 56 and len(basis) == 10
    for k in range(3, 7):
        mono, basis = jets(2, (2,)*k, 4*k-2)
        expected = (0, 1, 2, 5)[k-3]
        assert len(basis) == expected
        assert not basis or fifth_minors(mono, basis) == 0
        print("Dense quadratic", k, "kernel", expected, "rank", comb(expected+4, 5))


def sparse_pairs():
    tested = Counter()
    for q in range(3, 17):
        for pairs in (1, 2):
            for subset in combinations(range(1, (q+1)//2), pairs):
                for signs in product((1, 2), repeat=pairs):
                    for mid in ([0, 2] if (q % 2 == 0 and pairs == 1) else [0]):
                        caps = [0]*(q-1)+[2]
                        for i, a in zip(subset, signs):
                            caps[i-1] = caps[q-i-1] = a
                        if mid:
                            caps[q//2-1] = mid
                        k = sum(bool(a) for a in caps)
                        B = sum(a*(4-a) for a in caps)
                        mono, basis = jets(2, caps, B-2)
                        assert not basis or not fifth_minors(mono, basis), caps
                        tested[k, len(basis)] += 1
    assert tested == {(5, 2): 448, (3, 0): 112, (4, 1): 56}
    print("Reflected quadratics with largest pole through 16", tested)


def cubic_identity():
    a, b, c, d, e, f, g, h, ell, x, y = sp.symbols("a b c d e f g h ell x y")
    M = sp.Matrix([[x+a, b, c], [d, y+e, f], [g, h, ell]])
    F = sp.Poly(M.det(), x, y)
    L, Q, R, S = [F.coeff_monomial(term) for term in (x*y, x, y, 1)]
    assert L == ell
    assert sp.expand(Q*R-L*S-(b*ell-c*h)*(d*ell-f*g)) == 0
    vals = sp.Poly((a+b*x+c*x**2)**2, x)
    u, v, w, z = [vals.nth(k) for k in range(4)]
    assert sp.expand(8*u**2*z-4*u*v*w+v**3) == 0
    total = 0
    for caps in product(range(1, 4), repeat=5):
        if caps.count(1) == 2:
            double_coefficient_zero(caps)
            total += 1
    assert total == 80
    print("The common-plane and quartic tests passed for 80 profiles.")


def mixed_pencil():
    x, y, z, u = sp.symbols("x y z u")
    c = sp.sqrt(sp.Rational(1875, 92))
    pencil = sp.Matrix([[-837*x+450-27*z, z-c],
                        [sp.Rational(368, 31)*(z+c), y-(450+864*z)/837]])
    out = pencil.det().expand()
    assert out == 450*(x+y-z)-837*x*y+864*x*z-27*y*z+16*z*z
    assert [pencil.diff(a).rank() for a in (x, y, z)] == [1, 1, 2]
    jets = {a:sum((i*u)**k/k for k in range(1, 9))
            for i, a in enumerate((x, y, z), 1)}
    series = out.subs(jets).expand()
    assert [series.coeff(u, j) for j in range(9)] == [0]*8+[sp.Rational(369, 35)]
    print("Checked the exact mixed quadratic pencil, caps and leading coefficient.")


def supports():
    for n in range(1, 4):
        for entries in product((0, 1), repeat=n*n):
            mat = sp.Matrix(n, n, entries)
            covers = {0}
            for i in range(n):
                covers.update({m | (1 << j) for j in range(n) if mat[i, j]
                               for m in covers if not (m & (1 << j))})
            support_cap = max(m.bit_count() for m in covers)
            assert mat.rank() <= support_cap <= min(n, sum(entries))
    print("Checked matching bounds for binary matrices of size through three.")


def cofactor():
    for v in range(2, 6):
        A = sp.zeros(v)
        for i in range(v):
            for j in range(i+1, v):
                A[i, j] = sp.Symbol(f"a_{i}_{j}")
        I = sp.eye(v)
        P = I.copy()
        for _ in range(v-1):
            P = I + P*A
        for i in range(v):
            for j in range(v):
                if i == j:
                    continue
                assert sp.expand(P[i, j]-(-1)**(i+j)*(I-A).minor_submatrix(j, i).det()) == 0
    print("Checked symbolic cofactor deletion on all ordered pairs through five vertices.")


def hit_inputs():
    for n in range(1, 5):
        for m in range(1, 4):
            for caps in product(range(m+1), repeat=n):
                B = sum(c*(2*m-c) for c in caps)
                assert B <= n*m*m
                for d in range(m+1):
                    scale = factorial(B)
                    for j in {0, d*B}:
                        for i in range(1, n+1):
                            num = sum((scale//a)*(i*j)**a for a in range(1, B+1))
                            if d*B == 0:
                                assert num == 0
                            else:
                                assert 0 <= num <= B*scale*(n*d*B)**B
    print("Endpoint bit-size tests, including zero degrees and budgets, succeeded.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert all(P % j for j in range(2, 257))
    small_witness()
    central_counts()
    sparse_pairs()
    all_four()
    cubic_identity()
    run_path(str(Path(__file__).with_name("pole-checks.py")))["two_pole_identities"]()
    mixed_pencil()
    supports()
    cofactor()
    hit_inputs()
    for m, caps in [(1, [0]), (2, [1, 2, 1]), (2, [2, 2, 2]),
                    (3, [1]*8), (3, [1, 2, 3, 0]*3), (4, [1, 2, 3, 4]*4)]:
        dimension_sample(m, caps)
    for n in range(2, 6):
        hard(n)
    for circuit in examples():
        for d in (1, 2, 3, 4, 5, 7, 8):
            check(circuit, d, all_pairs=d <= 3)
    print("Finished the selected author replays.")
