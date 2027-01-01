"""Author computations for the two- and three-pole degree tests."""
from fractions import Fraction
import os
from pathlib import Path
import subprocess
import tempfile

P = 307


def rank(matrix):
    rows = {}
    for row in matrix:
        for i in range(len(row)):
            x = row[i]
            if x % P:
                if i not in rows:
                    rows[i] = [z*pow(x, -1, P) % P for z in row]
                    break
                row = [(z-x*y) % P for z, y in zip(row, rows[i])]
    return len(rows)


def laurent_pivots():
    # Coefficients of (-log(1-z))^i.
    N = 100
    Y = [[0]*(N+1) for _ in range(8)]
    Y[0][0] = 1
    for i in range(1, 8):
        for h in range(1, N+1):
            Y[i][h] = sum(Y[i-1][h-j]*pow(j, -1, P) for j in range(1, h+1)) % P
    R = {}
    for n in range(2, 8):
        cols = [(i, j) for i in range(1, n) for j in range(1, n+1-i)]
        residual = {}
        for i, j in cols:
            row = Y[i][j:]
            for l in range(n+1):
                x = row[l] % P
                row = [(z-x*w) % P for z, w in zip(row, Y[l])]
            assert not any(row[:n+1])
            residual[i, j] = row[n+1:]
        for c in range(2-n, n-1):
            active = [(i, j) for i, j in cols if i-j >= c]
            matrix = []
            for h in range(30):
                matrix.append([residual[i, j][h] for i, j in active])
                if rank(matrix) == len(active):
                    R[n, c] = h+1
                    break
            assert (n, c) in R and n+R[n, c] <= 31
        print("degree", n, "tail ranks by threshold",
              [R[n, c] for c in range(2-n, n-1)])
    return R


def laurent_support(R):
    def extent(n, x):
        return max([n]+[min(n+R[n, c], int((n+R[n, -c]+c)*x+c))
                        for c in range(2-n, n-1)])

    for d, expected in enumerate([1, 4, 13, 24, 45, 68, 105, 144]):
        ratios = {Fraction(1)}
        for (n, c), r in R.items():
            if n <= d:
                for h in range(n, n+r+1):
                    w = Fraction(h-c, n+R[n, -c]+c)
                    ratios.add(max(w, 1/w))
        worst = 0
        for x in ratios:
            left = right = total = 0
            for n in range(d+1):
                left = max(left, extent(n, 1/x))
                right = max(right, extent(n, x))
                total += 1+left+right
            worst = max(worst, total)
        print("degree", d, "enclosing dimension", worst)
        assert worst == expected


def compile_run(source, out):
    subprocess.run(["g++", "-O3", "-std=c++20", str(source), "-o", str(out)],
                   env=dict(os.environ, TMPDIR=str(out.parent)), check=True)
    return subprocess.run([str(out)], check=True, text=True, capture_output=True).stdout


def two_pole_identities():
    import sympy as sp

    x, h, b = sp.symbols("x h b")
    g = -sp.log(1-b+b*sp.exp(-x))
    assert sp.simplify(g.diff(x, 2)-g.diff(x)**2+g.diff(x)) == 0
    fx, fy, fxx, fxy, fyy = sp.symbols("fx fy fxx fxy fyy")
    H = fxx*fy**2-2*fxy*fx*fy+fyy*fx**2+fx*(fx+fy)*fy
    second = fxx+2*h*fxy+h**2*fyy+(h**2-h)*fy
    assert sp.expand(H.subs(fx, -h*fy)-fy**2*second) == 0
    for m in range(1, 101):
        for r in range(1, m+1):
            for s in range(1, r+1):
                d = min(m, r+s)
                B = r*(2*m-r)+s*(2*m-s)
                assert d*d//2+2*d <= B
                if m >= 5*s:
                    assert 6*r*s-r-s+2 <= B
    print("The two-pole differential identities and comparison thresholds check.")


def checks():
    two_pole_identities()
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=root) as folder:
        tmp = Path(folder)
        for prime, degree in [(347, 24), (307, 9)]:
            code = (root/"two-poles.cpp").read_text()
            code = code.replace("prime = 347", f"prime = {prime}")
            code = code.replace("D = 24", f"D = {degree}")
            (tmp/"local.cpp").write_text(code)
            lines = compile_run(tmp/"local.cpp", tmp/"two").splitlines()
            for d, line in enumerate(lines, 1):
                M = d*d//2+2*d
                assert line == f"d={d} max={M} target={M} excess=0"
            assert len(lines) == degree
            print("two poles", prime, "degrees 1 through", degree)
        lines = compile_run(root/"three-poles.cpp", tmp/"three").splitlines()
        assert lines[0] == "4057 representatives"
        data = [list(map(int, l.split())) for l in lines[-10:]]
        assert [row[2] for row in data] == [3, 10, 21, 36, 57, 87, 123, 168, 225, 292]
        print("three poles, ordinary reductions", data)
    laurent_support(laurent_pivots())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    checks()
