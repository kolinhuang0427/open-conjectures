"""Check the modified elimination step against the table in note 17."""
import runpy
from pathlib import Path

env=runpy.run_path(str(Path(__file__).with_name("17-envelope.py")))
plain=env["shrink"]
cache=env["cache"]


def change(n,q):
    if q>=3 and n>q*(q+1):
        return plain(n,q+1)
    return plain(n,q)


@cache
def cost(v):
    if not v:
        return 1
    result=1
    for i,b in enumerate(v):
        if i and b==v[i-1]:
            continue
        need=cost(v[:i]+v[i+1:])
        n=need+1
        while change(n,b)<need:
            n+=1
        result=max(result,n)
    return result


# Reuse only the fixed table, integer slope bounds and dominance test of 17.
# Result of runpy.run_path is a copy, so update the function globals.
globals17=env["verify"].__globals__
globals17.update(shrink=change, all_cost=cost)
print("gaps at 18..35:",[env["verify"](m) for m in range(18,36)])
print("residuals 2..17:",[env["verify"](m) for m in range(2,18)])
