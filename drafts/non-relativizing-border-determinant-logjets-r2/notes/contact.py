"""Author tests of the proposed upper bound and the sharper order B-2."""
from collections import Counter
from itertools import product
from pathlib import Path
import os
import argparse
import subprocess
import tempfile

from probe import jets


def paired(caps):
    for index in reversed(range(len(caps))):
        if caps[index]:
            break
    return caps[index] == 2 and caps[:index] == caps[:index][::-1] and (
        index % 2 == 0 or caps[index//2] != 1)


def data(profile, drop):
    active = [j for j, r in enumerate(profile, 1) if r]
    m = 2
    B = sum(r*(2*m-r) for r in profile)
    mono, basis = jets(m, profile, B-drop)
    tag = "".join(map(str, profile))+"_"+str(drop)
    if not basis:
        return tag, "", [0, 0]
    if len(active) == 3:
        return tag, "", [len(basis), 1]
    ids = [0]+active
    rows = [[tag, len(ids), len(basis), len(mono)]]
    rows.extend([ids.index(i), ids.index(j), *c] for (i, j), c in zip(mono, zip(*basis)))
    return tag, "".join(" ".join(map(str, row))+"\n" for row in rows), None


def run(binary, cases):
    inputs = []
    results = {}
    for profile, drop in cases:
        tag, rows, res = data(profile, drop)
        inputs.append(rows)
        results[tag] = res
    test = subprocess.run([str(binary)], input="".join(inputs), text=True,
                          capture_output=True, check=True)
    for line in test.stdout.splitlines():
        tag, *info = line.split()
        assert tag in results and results[tag] is None
        results[tag] = list(map(int, info))
    assert all(res for res in results.values())
    return results


def analyze(binary, k, drops):
    profiles = [p for p in product((0, 1, 2), repeat=7) if p.count(0) == 7-k]
    results = run(binary, [(p, drop) for p in profiles for drop in drops])
    for drop in drops:
        summary = Counter()
        for p in profiles:
            key = "".join(map(str, p))+"_"+str(drop)
            d, *ranks = results[key]
            summary[(d, ranks[-1] == 0, paired(p))] += 1
            if ranks[-1] and (drop == 2 or not paired(p)):
                raise AssertionError((key, d, ranks))
        print("Active", k, "drop", drop, "summary", dict(summary), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--eight", action="store_true",
                        help="run the separate seven-profile eight-pole sweep")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        exe = Path(tmp)/"contact"
        subprocess.run(["g++", "-O3", "-std=c++20", str(here/"contact.cpp"),
                        "-o", str(exe)], check=True, env=dict(os.environ, TMPDIR=tmp))
        if args.eight:
            for tag in ("22222222", "11111111", "11121112", "21212121",
                        "11112222", "12222112", "21121122"):
                profile = tuple(map(int, tag))
                results = run(exe, [(profile, 0)])
                assert results == {tag+"_0": [12, 0]}, results
                print(tag, "12 coordinates, full span in degree five", flush=True)
        else:
            for k in range(3, 8):
                analyze(exe, k, [2, 3] if k < 7 else [2])
