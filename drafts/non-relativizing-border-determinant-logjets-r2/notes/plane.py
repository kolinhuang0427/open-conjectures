"""Author's necessary conditions for a nonexact cubic with rank-one caps."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
import os
import subprocess
import tempfile

from probe import P, jets, kernel


def data(caps):
    idx = caps.index(1)+1
    order = [j for j in range(6) if j != idx]+[idx]
    mono, basis = jets(3, caps, sum(r*(6-r) for r in caps))
    assert len(basis) == 8
    tag = "".join(map(str, caps))
    lines = [f"{tag} {len(mono)}\n"]
    for e, row in zip(mono, zip(*basis)):
        lines.append(" ".join(map(str, [*map(order.index, e), *row]))+"\n")
    return tag, "".join(lines)


def two(caps):
    low = [i for i, r in enumerate(caps, 1) if r == 1]
    rest = [i for i in range(6) if i not in low]
    mono, basis = jets(3, caps, sum(r*(6-r) for r in caps))
    assert len(basis) == 6 and len(low) == 2
    reduced = kernel([col for e, col in zip(mono, zip(*basis))
                      if all(i in e for i in low)], len(basis))
    if not reduced:
        return 0
    # The singular space must contain both coordinate directions and a
    # nonzero direction in the four remaining coordinates. The two Hessian
    # blocks, stacked, must therefore have a common right kernel.
    coeff = {e: [sum(x*y for x, y in zip(col, w)) % P for w in reduced]
             for e, col in zip(mono, zip(*basis))}
    rows = []
    for i in low:
        for a in rest:
            row = []
            for b in rest:
                term = tuple(sorted((i, a, b)))
                row.extend((1+(a == b))*x % P for x in coeff[term])
            rows.append(row)
    assert not kernel(rows, len(rest)*len(reduced)), (caps, len(reduced))
    return len(reduced)


def run():
    allcaps = list(product((1, 2, 3), repeat=5))
    counts = Counter(two(c) for c in allcaps if c.count(1) == 2)
    print("Two cap ones, residual dimensions", dict(counts), flush=True)
    cases = dict(data(c) for c in allcaps if c.count(1) == 1)
    assert len(cases) == 80
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        exe = Path(tmp)/"plane"
        subprocess.run(["g++", "-O3", "-std=c++20", str(here/"plane.cpp"),
                        "-o", str(exe)], env=dict(os.environ, TMPDIR=tmp), check=True)
        result = subprocess.run([str(exe)], input="".join(cases.values()), text=True,
                                capture_output=True, check=True)
    output = result.stdout.splitlines()
    assert len(output) == 80
    for line, tag in zip(output, cases):
        assert line.split() == [tag, "90", "0"], line
    print("One cap one, all 80 cases have degree-three nullity 90 and no degree-four lift.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    run()
