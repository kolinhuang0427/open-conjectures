"""Independent exact checks of the monomial Fourier conjecture. No proof is claimed."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod
from random import Random


def bitmap(indices):
    return sum(1 << i for i in indices)


@cache
def cube(n):
    # Truth tables are integers indexed by x. Use direct character dot
    # products via Hamming distances, without a Walsh transform routine.
    X = range(1 << n)
    mon = [bitmap(x for x in X if x & a == a) for a in X]
    chi = [bitmap(x for x in X if (x & s).bit_count() % 2) for s in X]
    return mon, chi


def truth(n, family):
    mon, _ = cube(n)
    t = 0
    for a in family:
        t ^= mon[a]
    return t


def anf(n, t):
    # Inversion over F_2 by summing the indicator over submasks of a.
    X = range(1 << n)
    return [a for a in X if (t & lower_ideal(a)).bit_count() % 2]


@cache
def lower_ideal(a):
    return bitmap(x for x in range(a + 1) if x & a == x)


def walsh(n, t):
    _, chi = cube(n)
    return [(1 << n) - 2 * (t ^ c).bit_count() for c in chi]


def scaled(values):
    """Return a common denominator times each subset product."""
    w = [1]
    for v in values:
        w = [x * v.denominator for x in w] + [x * v.numerator for x in w]
    return w


class Profile:
    def __init__(self, z):
        self.z = tuple(z)
        assert all(0 <= x <= 1 for x in self.z)
        self.w = scaled(self.z)
        self.e = scaled(1 + x for x in self.z)
        self.q = self.w[0]
        assert self.q == self.e[0]

    def check(self, family, c):
        # Raw Walsh numerators c, scaled weights w, scaled constraints e.
        npts = len(c)
        d = max((self.e[a] for a in family), default=self.q)
        a = sum(abs(x) * w for x, w in zip(c, self.w, strict=True)) - abs(c[0]) * self.q
        gap = (npts - abs(c[0])) * (d - self.q) - a
        if d > 2 * self.q or a > (npts - abs(c[0])) * self.q or gap < 0:
            raise AssertionError((family, self.z, c, d, a, gap))
        return gap


def fresh(p, t, family, c, gap):
    n = len(p.z)
    d = Q(max((p.e[a] for a in family), default=p.q), p.q)
    w = 2 / d - 1
    if c[0] < 0:
        t ^= (1 << (1 << n)) - 1
    u = t << (1 << n)  # lower half zero, upper half P
    f = anf(n + 1, u)
    b = walsh(n + 1, u)
    r = Profile(p.z + (w,))
    assert max((r.e[a] for a in f), default=r.q) <= 2 * r.q
    mass = Q(sum(abs(x) * v for x, v in zip(b, r.w)), len(b) * r.q)
    assert 1 - mass == Q(gap, len(c) * p.q) / d


@cache
def at_radius(d, levels):
    """Sign of sum L_k rho_d^k - N, by reduction and rational bracketing."""
    total = 1 << (len(levels) - 1)
    # Substitute rho = v - 1 and reduce modulo v^d - 2.
    rem = [-total] + [0] * (d - 1)
    for k, l in enumerate(levels):
        for j in range(k + 1):
            rem[j % d] += l * comb(k, j) * (-1)**(k - j) * 2**(j // d)
    if not any(rem):
        return 0
    lo, hi = Q(0), Q(1)
    for _ in range(100):
        if sum(l * hi**k for k, l in enumerate(levels)) < total:
            return -1
        if sum(l * lo**k for k, l in enumerate(levels)) > total:
            return 1
        mid = (lo + hi) / 2
        if (1 + mid)**d < 2:
            lo = mid
        else:
            hi = mid
    raise ArithmeticError((d, levels))


def exhaustive():
    profiles = [(Q(1, 5), Q(1, 4), Q(1, 3), r) for r in (Q(1, 3), Q(1, 2), Q(2, 3))]
    profiles += [(Q(t, 10000),) * 4 for t in (2599, 1892)]
    profiles.append((Q(1, 100), Q(1, 33), Q(1, 10), Q(17, 24)))
    ps = list(map(Profile, profiles))
    counts = [[0, 0] for _ in ps]
    for n in range(1, 5):
        N = 1 << n
        tight = 0
        for t in range(0, 1 << N, 2):  # choose the representative with P(0)=0
            f = anf(n, t)
            assert truth(n, f) == t
            c = walsh(n, t)
            assert sum(x*x for x in c) == N*N
            levels = [0] * (n + 1)
            for s, x in enumerate(c):
                levels[s.bit_count()] += abs(x)
            d = max(map(int.bit_count, f), default=1)
            assert levels[1] <= d * (N - abs(c[0]))
            sign = at_radius(d, tuple(levels))
            assert sign <= 0, (n, f, levels)
            tight += sign == 0
            if n < 4:
                for z in product((0, Q(1, 3), Q(1, 2), 1), repeat=n):
                    p = Profile(z)
                    if all(p.e[a] <= 2 * p.q for a in f):
                        gap = p.check(f, c)
                        fresh(p, t, f, c, gap)
            else:
                for p, row in zip(ps, counts):
                    if all(p.e[a] <= 2 * p.q for a in f):
                        gap = p.check(f, c)
                        row[0] += 1
                        row[1] += gap == 0
        print(f"Uniform radius n={n}, {1 << (N-1)} representatives, {tight} equalities")
    print("Four-bit feasible and tight counts", counts)
    assert counts == [[4096, 45], [2048, 37], [512, 29], [16384, 61],
                      [32768, 77], [32768, 77]]


def matching(adj, mask):
    if not mask:
        return True
    i = mask & -mask
    return any(mask & j and adj[i.bit_length() - 1] & j and matching(adj, mask ^ i ^ j)
               for j in (1 << k for k in range(len(adj))))


def quadratics():
    n = 5
    edges = [e for e in range(1 << n) if e.bit_count() == 2]
    for g in range(1 << len(edges)):
        graph = [e for k, e in enumerate(edges) if g >> k & 1]
        adj = [sum(e ^ (1 << i) for e in graph if e >> i & 1) for i in range(n)]
        span, basis, high = {0}, 0, 0
        for i, row in enumerate(adj):
            if row not in span:
                span |= {x ^ row for x in span}
                basis |= 1 << i
            if not (row & high):
                high |= 1 << i
        h, r = divmod(basis.bit_count(), 2)
        assert r == 0 and matching(adj, basis)
        assert len({x & basis for x in span}) == len(span) == 4**h
        # Give a maximal independent set large weights. Saturate all
        # edges crossing the cut, then test a strict interior as well.
        ps = [Profile(hi if high >> i & 1 else lo for i in range(n))
              for hi, lo in ((1, 0), (Q(3, 4), Q(1, 7)), (Q(2, 3), Q(1, 6)))]
        for shift in range(1 << n):
            f = graph + [1 << i for i in range(n) if shift >> i & 1]
            c = walsh(n, truth(n, f))
            supp = [i for i, x in enumerate(c) if x]
            assert {x ^ supp[0] for x in supp} == span
            assert all(abs(c[i]) == 1 << (n - h) for i in supp)
            for p in ps:
                p.check(f, c)
    flat = {(a, b, 1 ^ a, 1 ^ b) for a, b in product(range(2), repeat=2)}
    assert sum(sum(v) == 2 for v in flat) == 4 > comb(3, 2)
    print("Quadratics n=5, 32768 representatives on three profiles each. Affine plane checked.")


def read_once():
    # The ten essential binary gates up to input/output flips.
    gates = {(x & y if op else x ^ y) ^ flip for x in (10, 5) for y in (12, 3)
             for flip in (0, 15) for op in (0, 1)}
    assert gates == set(range(16)) - {0, 15, 10, 5, 12, 3}
    rng = Random(17821)
    n = 8
    mon, _ = cube(n)

    def tree(bits, target):
        if len(bits) == 1:
            z[bits[0]] = target - 1
            return mon[1 << bits[0]]
        split = rng.randrange(1, len(bits))
        op = rng.randrange(2)
        if op:
            left = 1 + (target - 1) * Q(rng.randint(1, 6), 7)
            right = target / left
        else:
            left = right = target
        x = tree(bits[:split], left) ^ rng.choice((0, mon[0]))
        y = tree(bits[split:], right) ^ rng.choice((0, mon[0]))
        return x & y if op else x ^ y

    for i in range(600):
        z = [None] * n
        target = (Q(2), Q(5, 3), Q(1))[i % 3]
        t = tree(rng.sample(range(n), n), target)
        p, f = Profile(z), anf(n, t)
        assert max(p.e[a] for a in f) == target * p.q
        p.check(f, walsh(n, t))
    print("All 16 binary gates classified, 600 read-once formulas with prescribed D")


def adversarial():
    # Two high-weight variables and all triples adding two of four light
    # variables. Every triple is exactly saturated, and collisions are common.
    p = Profile((Q(17, 32),) * 2 + (Q(1, 7),) * 4)
    triples = [a for a in range(64) if a.bit_count() == 3 and p.e[a] == 2 * p.q]
    assert len(triples) == 12
    for g in range(1 << 12):
        f = [a for i, a in enumerate(triples) if g >> i & 1]
        p.check(f, walsh(6, truth(6, f)))
    print("4096 subfamilies of twelve saturated triples")
    rng = Random(652913)
    for n in (6, 8, 10):
        tested = 0
        for j in range(10):
            # Bias toward shared variables and nearly active constraints.
            light = [Q(1, rng.randrange(7, 17)) for _ in range(n - 2)]
            heavy = [2 / prod(1 + x for x in rng.sample(light, k)) - 1
                     for k in (2, 3)]
            p = Profile(heavy + light)
            allowed = [a for a in range(1, 1 << n) if p.e[a] <= 2 * p.q]
            tight = [a for a in allowed if p.e[a] == 2 * p.q]
            assert tight
            for k in range(400):
                pool = allowed if k % 2 else [a for a in allowed if a & 3]
                m = rng.randint(1, min(len(pool), (6, 25, len(pool))[k % 3]))
                f = sorted(set(rng.sample(pool, m)) | {rng.choice(tight)})
                t = truth(n, f)
                c = walsh(n, t)
                p.check(f, c)
                tested += 1
        print(f"Overlapping families n={n}, {tested} deterministic samples")


def krawtchouk(n):
    # For a fixed s-set, character sum on all t-subsets.
    return [[sum((-1)**i * comb(s, i) * comb(n - s, t - i)
                 for i in range(t + 1)) for t in range(n + 1)] for s in range(n + 1)]


def symmetric():
    # All functions invariant under permutations within each of two blocks,
    # for a nonuniform profile. Type (i,j) means every monomial
    # with i heavy and j light variables.
    for m, n in ((2, 3), (10, 20)):
        z = Q(1, 8)
        w = 2 / (1 + z)**3 - 1
        M, N = range(m + 1), range(n + 1)
        types = [(i, j) for i in M for j in N if (1 + w)**i * (1 + z)**j <= 2 and i+j]
        assert (1, 3) in types
        R, S = krawtchouk(m), krawtchouk(n)
        q = w.denominator**m * z.denominator**n
        vals = [(i, j, int(q * w**i * z**j) * comb(m, i) * comb(n, j),
                 int(q * (1 + w)**i * (1 + z)**j)) for i in M for j in N]
        for g in range(1 << len(types)):
            family = [a for k, a in enumerate(types) if g >> k & 1]
            d = max([q] + [e for i, j, _, e in vals if (i, j) in family])
            phase = [[(-1)**(sum(comb(u, i) * comb(v, j) for i, j in family) % 2)
                      for v in N] for u in M]
            rows = [[sum(R[i][u] * phase[u][v] for u in M) for v in N] for i in M]
            c = [[sum(x * y for x, y in zip(row, s)) for s in S] for row in rows]
            a = sum(abs(c[i][j]) * weight for i, j, weight, _ in vals if i+j)
            assert a <= ((1 << (m+n)) - abs(c[0][0])) * (d - q), (m, n, family)
            assert sum(c[i][j]**2 * comb(m, i) * comb(n, j) for i in M for j in N) == 4**(m+n)
            if m == 2:
                f = [x for x in range(1 << (m+n))
                     if ((x % 4).bit_count(), (x >> 2).bit_count()) in family]
                direct = walsh(m+n, truth(m+n, f))
                assert direct == [c[(x % 4).bit_count()][(x >> 2).bit_count()]
                                  for x in range(len(direct))]
        print(f"Block sizes {m} and {n}, all {1 << len(types)} admissible representatives")


def products():
    for d in range(1, 11):
        N = 1 << d
        c = walsh(d, truth(d, [N - 1]))
        assert c[0] == N - 2 and all(abs(x) == 2 for x in c[1:])
        z = (Q(1, 2*d),) * (d-1)
        edge = Q(2) / prod(1 + v for v in z) - 1
        for v in (edge / 2, edge, (1 + edge) / 2):
            p = Profile(z + (v,))
            total = Q(sum(abs(x)*w for x, w in zip(c, p.w)), N*p.q)
            D = Q(p.e[-1], p.q)
            assert total == 1 + Q(2, N) * (D - 2)
            assert (total > 1) == (v > edge)
        if d == 1:
            assert walsh(10, truth(10, [1 << i for i in range(10)]))[-1] == 1024
        elif d >= 3:
            B = Q(6731, 1000) * 2**(d-3) - 1
            assert (1 + 1/B)**d < 2  # Correia's radius versus the target
    assert Q(6731, 1000) - 1 == Q(5731, 1000)
    for d in range(2, 6):
        family = [(1 << d) - 1, ((1 << d) - 1) << d]
        c = walsh(2*d, truth(2*d, family))
        for v in (Q(1, d), Q(1, 2*d)):
            p = Profile((v,) * (2*d))
            mass = Q(sum(abs(x)*w for x, w in zip(c, p.w)), len(c) * p.q)
            assert mass == (1 + Q(2, 1 << d) * ((1 + v)**d - 2))**2
            assert (mass > 1) == (v == Q(1, d))
    print("Monomial thresholds d=1..10 and disjoint tensor identities d=2..5")


def literal_gate(literals):
    """Literal i means x_i, -i means 1-x_i. Input indices start at 1."""
    if any(-x in literals for x in literals):
        return 0, 0
    mask = bitmap(abs(i)-1 for i in set(literals))
    wanted = bitmap(i-1 for i in set(literals) if i > 0)
    return mask, bitmap(x for x in range(8) if x & mask == wanted)


def circuits():
    gates = [literal_gate(tuple(a*b for a, b in enumerate(signs, 1) if b))
             for signs in product((-1, 0, 1), repeat=3)]
    gates.extend([literal_gate((1, 1, -3)), literal_gate((-2, 2))])
    assert gates[-2] == literal_gate((1, -3)) and gates[-1] == (0, 0)
    total = 0
    for z in ((0, 0, 0), (1, 0, Q(1, 3)), (Q(1, 3), Q(1, 2), Q(1, 4)),
              (Q(2, 3), Q(1, 3), Q(1, 6)), (1, 1, 1)):
        p = Profile(z)
        for eta in (Q(1, 5), Q(1, 2), Q(1)):
            b = tuple(eta * (-1)**i * v for i, v in enumerate(z))
            prob = [prod(1 + (-1)**(x >> i & 1) * v for i, v in enumerate(b)) / 8
                    for x in range(8)]
            assert sum(prob) == 1
            advantage = [abs(sum(v - Q(1, 8) for x, v in enumerate(prob) if t >> x & 1))
                         for t in range(256)]
            for (i, t), (j, u) in combinations_with_replacement(gates, 2):
                dropped = Q()
                kept = 0
                for mask, table in ((i, t), (j, u)):
                    if p.e[mask] > 2*p.q:
                        factor = prod(1 + abs(b[k]) for k in range(3) if mask >> k & 1)
                        dropped += Q(1 + factor, 1 << mask.bit_count())
                    else:
                        kept ^= table
                f = anf(3, kept)
                c = walsh(3, kept)
                p.check(f, c)
                D = Q(max((p.e[a] for a in f), default=p.q), p.q)
                assert 2*advantage[kept] <= eta * (1 - Q(abs(c[0]), 8)) * (D - 1)
                assert advantage[t ^ u] == advantage[255 ^ t ^ u] <= eta/2 + dropped
                total += 1
    print(f"Nonidentical coin and gate-dropping estimates on {total} pairs and profiles")


def restriction_derivatives():
    # Check an alternative route from a level-one bound to uniform coin
    # estimates. Compare the Fourier derivative with random restrictions.
    b = (Q(1, 3), Q(-1, 2), Q(1, 4))
    delta = max(map(abs, b))
    for table in range(0, 256, 2):
        d = max(map(int.bit_count, anf(3, table)), default=0)
        c = walsh(3, table)
        for t in (Q(0), Q(2, 3), Q(1)):
            deriv = sum(Q(c[s], 8) * s.bit_count() * t**(s.bit_count()-1) *
                        prod(v for i, v in enumerate(b) if s >> i & 1)
                        for s in range(1, 8))
            avg = Q(0)
            for fixed in range(8):
                weight = prod(t*abs(v) if fixed >> i & 1 else 1-t*abs(v)
                              for i, v in enumerate(b))
                # Only coordinate 1 (zero based) has negative bias.
                restricted = bitmap(x for x in range(8)
                                    if table >> ((x & ~fixed) | (fixed & 2)) & 1)
                r = walsh(3, restricted)
                avg += weight * sum(Q(r[1 << i], 8)*v/(1-t*abs(v))
                                    for i, v in enumerate(b))
            assert deriv == avg and abs(avg) <= d*delta/(1-t*delta)
    print("Level-one restriction derivative on all three-bit representatives at three times")


def exp_bounds(x):
    # For 0 <= x <= 2, after degree 24 the terms have ratio <= x/26.
    assert 0 <= x <= 2
    lo = sum(x**j / factorial(j) for j in range(25))
    return lo, lo + x**25 / factorial(25) / (1 - x / 26)


def asymptotic():
    a, threshold = Q(1, 10), Q(1, 8)
    for d in range(2, 16):
        m, delta = 1 << (d - 2), Q(1, d)
        p = (1 + delta) / 2
        biased = (1 - 2*p**d)**m
        uniform = (1 - Q(2, 1 << d))**m
        assert (uniform - biased)/2 >= threshold
        if d <= 3:
            # Evaluate the disjoint-gate example by summing the full cube.
            f = [((1 << d) - 1) << (d*i) for i in range(m)]
            t = truth(m*d, f)
            for v, expected in ((p, biased), (Q(1, 2), uniform)):
                assert sum((-1)**(t >> x & 1) * v**x.bit_count() *
                           (1-v)**(m*d - x.bit_count()) for x in range(1 << (m*d))) == expected
        if delta < 2*a:
            factor = 1 + delta/(2*a)
            h = 0
            while factor**(h+1) <= 2:
                h += 1
            assert factor**h <= 2 < factor**(h+1) and d >= h+1
            assert m >= (threshold-a)/2 * (2/(1 + delta))**(h+1)
    elo, ehi = exp_bounds(Q(1))
    u, v = exp_bounds(Q(1, 2))
    lo = (1/v - 1/exp_bounds(elo/2)[0])/2
    hi = (1/u - 1/exp_bounds(ehi/2)[1])/2
    assert threshold < Q(174, 1000) < lo < hi < Q(175, 1000)
    print("Disjoint coin examples d=2..15, floor and size bounds d=6..15")
    print("Limiting advantage certified strictly between 174/1000 and 175/1000")


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        exhaustive()
        quadratics()
        read_once()
        adversarial()
        symmetric()
        products()
        circuits()
        restriction_derivatives()
        asymptotic()
    except Exception:
        print("FAIL")
        raise
    print("PASS (finite exact checks only)")
