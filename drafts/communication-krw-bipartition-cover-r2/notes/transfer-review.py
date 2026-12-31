"""Exact checks for transfer.md using only Python's standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

M = 36


def test_group(a, b):
    # Encode Z/a x Z/b by x + a*y, with a even. The low bit gives a
    # homomorphism pi onto F2. Count one genuinely split block exactly.
    q = a*b
    group = range(q)
    add = [[(x+y) % a + a*((x//a + y//a) % b) for y in group] for x in group]
    neg = [row.index(0) for row in add]
    # Keep (label, row test, column test). Row test is pi(z)+sum s_i*s_{i+1}
    # over disjoint pairs. Column test is sum pi(v_i)*pi(v_{i+1}).
    law = Counter((z, z % 2, 0) for z in group)
    for _ in range(M//2):
        nxt = Counter()
        for (label, r, c), count in law.items():
            for s, t, u, v in product(range(2), range(2), group, group):
                y = add[add[label][s*u]][t*v]
                nxt[y, r ^ (s*t), c ^ (u*v % 2)] += count
        law = nxt
    denom = q*(2*q)**M
    assert sum(law.values()) == denom
    split = ([law[z, 0, 0] for z in group], denom)
    local = ([int(z % 2 == 0) for z in group], q)
    free = ([1]*q, q)
    people = set(range(4))
    tests = 0
    for mask, j in product(range(1, 15, 2), people):
        cut = {i for i in people if mask >> i & 1}
        single = cut if len(cut) == 1 else people-cut if len(cut) == 3 else set()
        # Restrict precisely the three labels incident to j. Their input
        # blocks can lie wholly on one side, or can straddle the cut.
        states = Counter({(0, 0, 0, 0): 1})
        total = 1
        for u, v in combinations(range(4), 2):
            mixed = len(cut - {u, v}) == 1
            counts, den = free if j not in (u,v) else split if mixed else local
            total *= den
            nxt = Counter()
            for y, n in states.items():
                for z, num in enumerate(counts):
                    dest = list(y)
                    dest[u], dest[v] = add[y[u]][z], add[y[v]][neg[z]]
                    nxt[tuple(dest)] += n*num
            states = nxt
        mass = sum(states.values())
        assert len(states) == q**3 and mass*q**3 >= total  # singleton T
        proj = Counter()
        key = (lambda y: y[next(iter(single))]) if single else (lambda y: 0)
        for y, n in states.items():
            proj[key(y)] += (q if single else 1)*n
        assert sum(proj.values()) == len(proj)*mass
        assert max(proj.values()) <= min(total, q**3 * mass)
        assert (len(set(proj.values())) > 1) == (j in single)
        err = max(abs(q**3*n - proj[key(y)]) for y, n in states.items())
        assert (err == 0) == (j in single)
        assert err**2 * 2**M <= q**6 * mass * total
        tests += 1
    print(f"Z/{a} x Z/{b}  cut/coordinate tests={tests}")


def test_stars():
    for q in range(2, 257):
        mu = F(2*q-1, q*q)
        # Lower certificates from averaging the two disjoint star arms.
        # Compare with the two feasible symmetric vertex assignments.
        for limit, high, low in [(q, 1, 0), (1/mu, F(q,q+1), F(1,q+1))]:
            avg = F(high+(q-1)*low, q)
            assert high >= low >= 0 and high+low >= 1 and high <= limit*avg
            k = F(q-2, q-1)*limit + F(q, q-1)
            assert k >= 2 and 2/k == 2*avg
        assert 2*avg == F(2*(2*q-1), q*(q+1))
        assert (2*avg > F(2,q)) == (q > 2)
    print("star optima checked for q=2..256")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for moduli in [(4,1), (2,2), (6,1), (2,4), (8,1)]:
        test_group(*moduli)
    test_stars()
    print("PASS")
