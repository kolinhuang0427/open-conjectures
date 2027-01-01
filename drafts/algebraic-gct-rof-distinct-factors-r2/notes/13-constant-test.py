"""Independent enumeration of the constant families in 13, without root formulas."""
from itertools import permutations
from pathlib import Path
import runpy

folder = Path(__file__).resolve().parent
tables = runpy.run_path(str(folder / "09-matching-test.py"))["tables"]


def check(q, reported):
    plus, mul, sub = tables(q)

    def row(a, b, r, s):
        coeff = [1]
        for x in [a]*r + [b]*s:
            nxt = [0] + coeff
            for i, y in enumerate(coeff):
                nxt[i] = sub[nxt[i]][mul[x][y]]
            coeff = nxt
        return coeff

    rows = {(a, b, r, s): row(a, b, r, s) for a, b in permutations(range(q), 2)
            for r, s in [(3,1), (2,2), (2,1), (1,1)]}
    counts = []
    for k, axes in enumerate([(0,2), (0,2), (0,1), (0,4), (0,1), (4,5)]):
        count = 0
        if (k < 2 and q % 3 != 0) or (k >= 2 and q % 2 != 0):
            d = 2 + k % 2
            h = 3 if k < 4 else 2
            j = 3 if k < 2 else 2
            for other in permutations(range(2, q), 4):
                roots = list(other)
                roots.insert(axes[0], 0)
                roots.insert(axes[1], 1)
                a,b,c,t,e,f = roots
                # Exactly the orderings counted by 13.
                if (k in (0, 2, 4) and e > f) or (k in (3, 5) and c > t):
                    continue
                A, B, C = rows[a,b,h,4-h], rows[c,t,j,4-j], rows[e,f,d-1,1]
                w = sub[A[d]][B[d]]
                if w and (d == 3 or A[3] == B[3]) and all(
                        sub[A[i]][B[i]] == mul[w][C[i]] for i in range(d)):
                    count += 1
        counts.append(count)
    print(q, counts, flush=True)
    assert [c * (q*q + 1) for c in counts] == reported


if __name__ == "__main__":
    cases = 0
    for line in (folder / "13-quartic-test.md").read_text().splitlines():
        cols = line.replace(",", "").split("|")
        if len(cols) != 5 or not cols[1].strip().isdigit():
            continue
        q = int(cols[1])
        assert int(cols[2]) == (q**3 + 1) * (q**3 - 2)
        check(q, [int(n) for n in cols[3].split("/")])
        cases += 1
    assert cases == 13
