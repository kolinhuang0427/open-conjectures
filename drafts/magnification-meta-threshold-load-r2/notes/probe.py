"""Exact scout probes, not an independent verification. Run from the project root."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb
from z3 import Reals, Solver, And, Xor, Exists, unsat


def schedule():
    # With threshold N^(5*(d+s)), mark count is at most M*N^(z-s).
    # The residual incidence is at most M*N^(5*d+4*s+z).
    # Here e is the final dimension exponent, z the moment slack.
    d, g, l, e, s, z = Reals("d g l e s z")
    system = And(l > 0, 14*d + 15*l < 1, e > g, s > e, z > 0,
                 s > e+z, l > 3*e + 10*d + 8*s + 2*z)
    solver = Solver()
    solver.add(d >= 0, g > 0,
               Xor(Exists([l,e,s,z], system), 164*d + 165*g < 1))
    assert solver.check() == unsat
    # Equivalent choice with the cutoff q^(-1/2) in note 3.
    direct = And(14*d + 15*l < 1, e > g, z > 0, l > 11*e+10*(d+z))
    solver = Solver()
    solver.add(d >= 0, g > 0,
               Xor(Exists([l,e,z], direct), 164*d+165*g < 1))
    assert solver.check() == unsat
    # The square-root cost for restricted banks is stronger.
    restricted = And(14*d + 15*l < 1, e > g, l > 5*e+10*d)
    solver = Solver()
    solver.add(d >= 0, g > 0,
               Xor(Exists([l,e], restricted), 164*d+75*g < 1))
    assert solver.check() == unsat
    d, g, l, e, s, z = [F(t,100000) for t in (500, 100, 6170, 102, 105, 1)]
    slacks = [1-14*d-15*l, e-g, s-e-z, l-3*e-10*d-8*s-2*z]
    assert min(slacks) > 0 and l-11*e-10*(d+z) == F(38,100000)
    print("schedule equivalence on reals, interior slacks", *slacks)
    # The older two-list inequalities cannot hold even at delta = 0.
    u, v = Reals("u v")
    solver = Solver()
    solver.add(u > 0, v > 0, v < u/2, v > u)
    assert solver.check() == unsat
    # Balancing p=t^{-a} in p^{1/2} + p^{-3/4}/sqrt(t).
    a = F(2, 5)
    assert a/2 == F(1,2) - 3*a/4 == F(1,5)


def crossing(r):
    # The kth threshold fires at k. Alternating sums encode a Boolean bit.
    n = r*r
    lo, hi = n//2-r+1, n//2+r
    def code(x):
        return sum((1 if (k-lo)%2 == 0 else -1)
                   for k in range(lo, min(x,hi)+1))
    for k in range(n):
        assert code(k) in (0,1) and code(k+1) in (0,1)
        assert (code(k) != code(k+1)) == (lo <= k+1 <= hi)
    return F(sum(comb(n-1,k) for k in range(lo-1,hi)), 1 << (n-1))


def lower_bank():
    for r in (2,4,8):
        first = r**4 * 2*r * r**2
        middle = 2*r**2 * (2*r * r**4)
        demand = 2*r**2 * r**5
        assert (first+middle+demand) == 8*r**7
        assert demand * (2*r * r**4) == 4*r**12
        chance = crossing(r)*crossing(r*r)
        assert chance >= F(9,16)
        print("block parameter",r,"pins with demands",8*r**7,
              "hit probability (rational floor per million)",(chance*10**6).__floor__())


def gates():
    # Only the specified coefficient box is needed. Count distinct truth tables.
    tables = set()
    for w in product(range(-4,5), repeat=4):
        values = [sum(c*((x>>i)&1) for i,c in enumerate(w)) for x in range(16)]
        tables.add(0)
        for cut in set(values):
            tables.add(sum(1<<x for x,s in enumerate(values) if s >= cut))
    return tables


def signatures(table):
    # Bit sets of faces on which the output is constant, depends on at most
    # the first live variable, or depends on at most the second live variable.
    fixed = one = two = nfaces = 0
    for i,j in combinations(range(4),2):
        for x in range(16):
            if x & ((1<<i)|(1<<j)):
                continue
            vals = [(table >> (x|(a<<i)|(b<<j))) & 1 for a,b in product(range(2), repeat=2)]
            if len(set(vals)) == 1:
                fixed |= 1<<nfaces
            if vals[0]==vals[1] and vals[2]==vals[3]:
                one |= 1<<nfaces
            if vals[0]==vals[2] and vals[1]==vals[3]:
                two |= 1<<nfaces
            nfaces += 1
    assert nfaces == 24
    return fixed, one, two


def toy_faces():
    # Every two-point subset of F_2^2 is an affine address mask. For each
    # pair (g,h), give the four second-layer gates [g=a and h=b] demand 16
    # each. Valid faces yield either load zero or load 2^5 at one site.
    tables = sorted(gates())
    sig = {t: signatures(t) for t in tables}
    assert len(tables) == 1882
    counts = Counter()
    for (a,b,c),(x,y,z) in combinations_with_replacement(sig.values(),2):
        if a&x:
            counts["zero"] += 1
        elif (b&y) or (c&z):
            counts["one load 32"] += 1
        else:
            counts["no valid face"] += 1
    assert sum(counts.values()) == comb(len(tables)+1,2)
    print("two-live-site toy on four inputs (outside asymptotic regime)",
          sum(counts.values()),dict(counts))


def conditioned_mask():
    # In F_2^3 the planes are all level sets of nonzero linear forms.
    planes = [frozenset(x for x in range(8) if (x & a).bit_count() % 2 == b)
              for a in range(1,8) for b in (0,1)]
    assert len(set(planes)) == 14 and all(len(u)==4 for u in planes)
    for i,j in combinations(range(8),2):
        assert sum(i in u for u in planes)==7
        assert sum({i,j} <= u for u in planes)==3
    marks, hit = {0,1,2}, {4,5}
    avoid = [u for u in planes if not marks & u]
    assert avoid == [{4,5,6,7}]
    conditional = F(sum(hit <= u for u in avoid),len(avoid))
    joint = F(sum(hit <= u for u in avoid),len(planes))
    assert conditional == 1 and joint == F(1,14) < F(3,14) < F(1,4)
    # Composing two masks before conditioning keeps all final pairs uniform.
    pairs = Counter(pair for u in planes for pair in combinations(sorted(u),2))
    assert len(pairs)==28 and set(pairs.values())=={3}
    print("affine plane test, conditional pair probability", conditional,
          "joint probability", joint, "unconditional pair probability",F(3,14))


if __name__ == "__main__":
    schedule()
    lower_bank()
    toy_faces()
    conditioned_mask()
