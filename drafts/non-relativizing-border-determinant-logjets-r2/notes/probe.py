"""Scout's finite obstruction search, separate from the independent checker.

Prime field certificates use linear rank and homogeneous consequences of
vanishing minors and the Cayley hyperdeterminant. A full span over the prime
field suffices over C. No error probability is used.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb
from fractions import Fraction
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

P = 65537


def kernel(rows, n):
    echelon = {}
    for vector in rows:
        v = list(vector)
        for j in range(n):
            a = v[j] % P
            if a:
                if j not in echelon:
                    inv = pow(a, -1, P)
                    echelon[j] = [x * inv % P for x in v]
                    break
                for k in range(j, n):
                    v[k] -= a * echelon[j][k]
        if len(echelon) == n:
            return []
    answer = []
    for j in range(n):
        if j in echelon:
            continue
        v = [0] * n
        v[j] = 1
        for k in sorted(echelon, reverse=True):
            v[k] = -sum(a*b for a,b in zip(v, echelon[k])) % P
        answer.append(v)
    return answer


def jets(m, caps, upto):
    assert 0 <= upto < P
    one = [1] + [0]*upto
    series = [one] + [[0] + [pow(i,k,P) * pow(k,-1,P) % P for k in range(1,upto+1)]
                         for i in range(1, len(caps)+1)]
    allowed = [0] + [i for i,r in enumerate(caps,1) if r]
    monomials = []
    columns = []
    for e in combinations_with_replacement(allowed,m):
        if any(e.count(i)>r for i,r in enumerate(caps,1)):
            continue
        monomials.append(e)
        col = one
        for i in e:
            if i:
                col = [sum(col[j]*series[i][k-j] for j in range(k))%P for k in range(upto+1)]
        columns.append(col)
    return monomials, kernel(zip(*columns),len(columns))


def determinant(A):
    ans = 1
    for i in range(len(A)):
        k = next((k for k in range(i,len(A)) if A[k][i] % P),None)
        if k is None:
            return 0
        if k!=i:
            ans = -ans
            A[i], A[k] = A[k], A[i]
        ans = ans * A[i][i] % P
        inv = pow(A[i][i],-1,P)
        for k in range(i+1,len(A)):
            mult = -A[k][i]*inv % P
            for j in range(i+1,len(A)):
                A[k][j] += mult*A[i][j]
    return ans


def fifth_minors(monos, basis):
    r = len(basis)
    ids = sorted(set(i for ij in monos for i in ij))
    pts = []
    for indices in combinations_with_replacement(range(r),5):
        weights = [1]+[indices.count(i) for i in range(1,r)]
        A = [[0]*(ids[-1]+1) for _ in range(ids[-1]+1)]
        for (i,j), col in zip(monos,zip(*basis)):
            c = sum(a*b for a,b in zip(weights,col))%P
            A[i][j]=A[j][i]= 2*c%P if i==j else c
        pts.append(A)
    assert len(pts) == comb(r+4,5)
    def values():
        for rows,cols in combinations_with_replacement(combinations(ids,5),2):
            yield [determinant([[A[i][j] for j in cols] for i in rows]) for A in pts]
    return len(kernel(values(),len(pts)))


def finite_cases():
    cpp = []
    counts = {}
    for m, n in [(2, 7), (3, 5), (4, 3)]:
        counts[m] = Counter()
        for caps in product(range(m + 1), repeat=n):
            if m == 3 and 0 not in caps and caps.count(1) < 3:
                continue
            B = sum(r * (2*m - r) for r in caps)
            mono, basis = jets(m, caps, B)
            if not basis:
                counts[m]["linear"] += 1
            elif m == 2 and len(basis) <= 4:
                assert fifth_minors(mono, basis) == 0, (m, caps)
                counts[m][f"fifth minors in {len(basis)} variables"] += 1
            else:
                assert m in (2, 3) and 0 not in caps, (m, caps)
                cpp.append((m, n, caps, mono, basis))
                counts[m][f"elimination in {len(basis)} variables"] += 1
    return cpp, counts


def larger_systems(instances):
    notes = Path(__file__).resolve().parent
    data = []
    for m, n, caps, mono, basis in instances:
        data.append([m, n, len(basis), len(mono), *caps])
        data.extend([*e, *row] for e, row in zip(mono, zip(*basis)))
    lines = "".join(" ".join(map(str, row)) + "\n" for row in data)
    scratch = notes.parents[2] / "scratch"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch) as tmp:
        binary = Path(tmp) / "eliminate"
        subprocess.run(["g++", "-std=c++20", "-O3", str(notes / "eliminate.cpp"),
                        "-o", str(binary)], check=True)
        result = subprocess.run([str(binary)], input=lines, capture_output=True,
                                text=True, check=True)
    out = result.stdout.splitlines()
    assert len(out) == len(instances)
    for (m, n, caps, mono, basis), line in zip(instances, out):
        assert line.startswith(f"{m} " + "".join(map(str, caps)) + " ")
    summary = Counter(" ".join(line.split()[2:]) for line in out)
    print("Larger systems:", dict(summary))


def small_witness():
    # 450(x1+x2-x3)-837 x1 x2 +864 x1 x3 -27 x2 x3 +16 x3^2
    def coeff(k):
        def L(i, j):
            return Fraction(i**j, j) if j else 0
        a = 450*(L(1,k) + L(2,k) - L(3,k))
        for j in range(1,k):
            a += (-837*L(1,j)*L(2,k-j) + 864*L(1,j)*L(3,k-j)
                  -27*L(2,j)*L(3,k-j) + 16*L(3,j)*L(3,k-j))
        return a
    assert [coeff(k) for k in range(9)] == [0]*8 + [Fraction(369,35)]
    print("Mixed-rank witness has order 8 and leading coefficient 369/35.")


def calibration_identities():
    import sympy as sp
    x = sp.symbols("x:9")
    a, b, c, d, e, f, g, h, j = x
    M = sp.Matrix(3, 3, x)
    R = M.det()
    u, v, w = a*(e*j-f*h), e*(a*j-c*g), j*(a*e-b*d)
    D = (u+v+w-R)**2 + 4*(R*a*e*j-u*v-u*w-v*w+(e*j-f*h)*(a*j-c*g)*(a*e-b*d))
    assert sp.expand(D-(b*f*g-c*h*d)**2) == 0
    t = sp.Symbol("t")
    square = sp.Poly((a+b*t+c*t**2+d*t**3)**2, t)
    h0, h1, h2, h3, h4 = [square.nth(k) for k in range(5)]
    assert sp.expand(64*h0**3*h4 - 32*h0**2*h1*h3 - 16*h0**2*h2**2
                     + 24*h0*h1**2*h2 - 5*h1**4) == 0
    n, i = sp.symbols("n i")
    rho = -t/(1-n*t)
    assert sp.cancel(1 - i*rho - (1-(n-i)*t)/(1-n*t)) == 0
    assert sp.cancel(rho/(1-n*rho/2) + t/(1-n*t/2)) == 0
    print("Symbolic checks of the cubic identities and reflection succeeded.")
    for n in range(3, 7):
        mono, basis = jets(2, (2,)*n, 4*n-2)
        assert not basis or fifth_minors(mono, basis) == 0
    print("Dense size-two upper bounds 4n-2 confirmed for n = 3, 4, 5, 6.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use regular Python with assertions enabled")
    small_witness()
    calibration_identities()
    cases, counts = finite_cases()
    larger_systems(cases)
    for m, out in counts.items():
        print(f"m = {m} ({out.total()} cases)", dict(out))
    assert [c.total() for c in counts.values()] == [2187, 832, 125]
    print("Scout found no violations in 3,144 profiles.")
