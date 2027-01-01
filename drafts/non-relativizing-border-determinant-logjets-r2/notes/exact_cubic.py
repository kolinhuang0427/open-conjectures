"""Author's supplementary test of high-order cubics with two cap ones."""
from itertools import product
from pathlib import Path
import os
import subprocess
import tempfile

from probe import jets


def data(caps, excess=2):
    cutoff = sum(r*(6-r) for r in caps)+excess
    mono, basis = jets(3, caps, cutoff)
    assert len(basis) == 6-excess
    if excess == 1:
        from probe import P
        point, coeff = marked(caps)
        base = [sum(a*b for a,b in zip(col, point)) % P for col in zip(*basis)]
        j = next(i for i,c in enumerate(point) if c)
        basis = [base] + basis[:j] + basis[j+1:]
    tag = "".join(map(str, caps))
    lines = [f"{tag} {len(basis)} {len(mono)}"]
    lines += [" ".join(map(str, [*e, *row])) for e, row in zip(mono, zip(*basis))]
    return "\n".join(lines)+"\n"



def marked(caps):
    from probe import kernel, determinant, P
    from itertools import permutations
    cutoff = sum(r*(6-r) for r in caps)+1
    mono, basis = jets(3, caps, cutoff)
    assert len(basis) == 5
    low = [j for j,r in enumerate(caps, 1) if r == 1]
    rem = [j for j in range(6) if j not in low]
    L = [row for e,row in zip(mono,zip(*basis)) if all(a in e for a in low)]
    assert len(L)==4
    (basepoint,) = kernel(L,5)
    assert any(basepoint)
    vals = {e:sum(a*b for a,b in zip(row,basepoint)) % P
            for e,row in zip(mono,zip(*basis))}
    Q,R = [[[vals.get(tuple(sorted((i,j,x))),0)*(1+(i==j)) % P for j in rem] for i in rem]
           for x in low]
    # Coefficients of det(Q+sR), then the seven-by-seven Sylvester test.
    coeff = [0]*5
    for perm in permutations(range(4)):
        row = [(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))]
        for i,j in enumerate(perm):
            row = [a*Q[i][j]+b*R[i][j] for a,b in zip(row+[0],[0]+row)]
        coeff = [(x+y)%P for x,y in zip(coeff,row)]
    assert coeff[0] and coeff[-1]
    derivative = [(i+1)*coeff[i+1]%P for i in range(4)]
    syl = [[0]*i+coeff+[0]*(2-i) for i in range(3)]
    syl += [[0]*i+derivative+[0]*(3-i) for i in range(4)]
    assert determinant(syl)%P
    return basepoint,coeff


def double_coefficient_zero(caps):
    """Test the face L=0 even at the original jet cutoff B."""
    from probe import kernel, determinant, P
    from itertools import combinations
    mono, basis = jets(3, caps, sum(r*(6-r) for r in caps))
    assert len(basis) == 6
    low = [j for j, r in enumerate(caps, 1) if r == 1]
    rem = [j for j in range(6) if j not in low]
    L = [row for e, row in zip(mono, zip(*basis)) if all(a in e for a in low)]
    f, g = kernel(L, 6)
    matrices = []
    for s in range(24):
        vec = [(a+s*b) % P for a,b in zip(f,g)]
        vals = {e:sum(a*b for a,b in zip(row,vec)) % P
                for e,row in zip(mono,zip(*basis))}
        matrices.append([[[vals.get(tuple(sorted((i,j,x))), 0)*(1+(i==j)) % P
                           for j in rem] for i in rem] for x in low])
    # Full span of cubics by third minors, in both Hessians.
    for j in range(2):
        minor_rows = []
        for R in combinations(range(4), 3):
            for C in combinations(range(4), 3):
                minor_rows.append([determinant([[pair[j][a][b] for b in C] for a in R])
                                   for pair in matrices[:4]])
        assert not kernel(minor_rows, 4), (caps, j)
    # For a square quartic sum h_j z^j, use 8 h_0^2 h_3-4 h_0 h_1 h_2+h_1^3.
    from itertools import permutations
    checks = []
    for Q, R in matrices:
        row = []
        for A, B in [(Q,R), (R,Q)]:
            h = [0]*5
            for perm in permutations(range(4)):
                term = [(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))]
                for a,b in enumerate(perm):
                    term = [c*A[a][b]+d*B[a][b] for c,d in zip(term+[0],[0]+term)]
                h = [(x+y) % P for x,y in zip(h,term)]
            a,b,c,d,_ = h
            row.append((8*a*a*d-4*a*b*c+b**3) % P)
        checks.append(row)
    multipliers = [[checks[s][j]*pow(s,k,P) % P for s in range(24)]
                   for j in range(2) for k in range(12)]
    assert not kernel(multipliers, 24), caps


def run(all_near):
    import platform
    import re

    cases = [c for c in product((1, 2, 3), repeat=5) if c.count(1)==2]
    assert len(cases) == 80
    for caps in cases:
        double_coefficient_zero(caps)
        marked(caps)
    print("All 80 profiles, the mixed coefficient cannot vanish at a violation.")
    source = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=source) as tmp:
        binary = Path(tmp)/"test"
        flags = ["-std=c++20", "-O3"]
        if platform.machine() == "x86_64":
            flags += ["-march=native", "-mprefer-vector-width=512"]
        subprocess.run(["g++", *flags, str(source/"exact-cubic.cpp"), "-o", str(binary)],
                       env=dict(os.environ, TMPDIR=tmp), check=True)
        for excess in (2, 1):
            profiles = cases if excess == 2 or all_near else [(1,1,3,3,3)]
            text = "".join(data(c, excess) for c in profiles)
            result = subprocess.run([str(binary)], input=text, text=True,
                                    capture_output=True, check=True)
            lines = iter(result.stdout.splitlines())
            for caps in profiles:
                tag = "".join(map(str, caps))
                if excess == 2:
                    assert next(lines) == f"{tag} vars=4 rank=1140/1140"
                else:
                    assert next(lines) == f"{tag} vars=5 rank=2886/3876"
                    steps = next(lines)
                    assert re.fullmatch(r" dual=990( ->\d+)* ->16 ->16", steps), steps
            assert next(lines, None) is None
            print(f"Through B+{excess}: {len(profiles)} profiles excluded.")


if __name__ == "__main__":
    import argparse

    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-near", action="store_true",
                        help="apply the slower B+1 tests to every two-cap-one profile")
    run(parser.parse_args().all_near)
