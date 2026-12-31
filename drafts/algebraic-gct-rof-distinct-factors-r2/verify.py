#!/usr/bin/env python3
"""Independent, deterministic finite checks for the distinct-factor ROP draft.

Use .venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/verify.py
from the repository root. All arithmetic is exact. No research files are read.
"""
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
import traceback


def check(condition, *witness):
    if not condition:
        raise AssertionError(witness)


@cache
def threshold(b, k):
    # Find the adjacent bounding powers by binary search, without logs.
    endpoint = (b * k) ** (2 * (b - 1))
    lo, hi = 0, endpoint.bit_length()
    while lo + 1 < hi:
        u = (hi + lo) // 2
        if b**u <= endpoint:
            lo = u
        else:
            hi = u
    check(b**lo <= endpoint < b**(lo + 1), b, k, lo)
    return lo


@cache
def envelope(m, k):
    if m == 1:
        return 0
    return max(threshold(b, k) + envelope(m // b, k) for b in range(2, m + 1))


def check_bounds():
    num = 0
    for k in [*range(1, 33), 63, 64, 65, 127, 128, 129, 2**64 - 1, 2**64]:
        # Independent enumeration of all sorted feasible multiplicative partitions.
        table = [0] * 129

        def visit(first, size, score):
            table[size] = max(table[size], score)
            for b in range(first, 128 // size + 1):
                visit(b, size * b, score + threshold(b, k))

        visit(2, 1, 0)
        for m in range(1, 129):
            table[m] = max(table[m], table[m-1])
            r = envelope(m, k)
            check(r == table[m], "partition", m, k, r, table[m])
            check(r >= 2*(m-1), m, k)
            if m >= 32:
                check(r == threshold(m, k), "large m", m, k)
            if k == 1:
                check(r == 2*(m-1), "one-read", m, k)
            if m == 2:
                check(2*k.bit_length() <= r <= 2*k.bit_length()+1, "two rows", k)
            for j in range(1, 128 // m + 1):
                check(envelope(j*m, k) >= r + envelope(j, k), m, j, k)
            num += 1
    check((threshold(4, 8), envelope(4, 8)) == (15, 16))
    check(2*(3-1)+2*((3).bit_length()-1)**2 == 6 < envelope(3, 3) == 8)
    for m, k, old, new in [(3, 3, 12, 8), (1024, 128, 3325, 3478)]:
        check((3*m+2*k-3, envelope(m, k)) == (old, new), "comparison", m, k)
    print(f"Thresholds: {num} envelope checks plus (1024,128), all comparisons exact")


# Multilinear polynomials: tuple of coefficients indexed by support bit mask.
def submasks(mask):
    a = mask
    while a:
        yield a
        a = (a - 1) & mask
    yield 0


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


def all_rops(p, n):
    """Pruned formulas with exactly the indicated essential variables.

    All nonzero gate scales are absorbed into children. Both operations
    preserve all child variables by disjointness and nonconstancy.
    """
    size = 1 << n
    rows = {0: [(c,) + (0,)*(size-1) for c in range(p)]}
    for mask in range(1, size):
        rows[mask] = out = set()
        if mask.bit_count() == 1:
            for scale, offset in product(range(1, p), range(p)):
                f = [0]*size
                f[mask], f[0] = scale, offset
                out.add(tuple(f))
            continue
        for a in submasks(mask):
            b = mask ^ a
            if not 0 < a < b:
                continue
            for g, h in product(rows[a], rows[b]):
                f = [0]*size
                for op in ["add", "mul"]:
                    for t in submasks(mask):
                        f[t] = (g[t] + h[t] if op == "add" else g[t & a]*h[t & b]) % p
                    for c in range(p):
                        f[0] = c
                        out.add(tuple(f))
    return rows


def variables(f):
    mask = 0
    for i, c in enumerate(f):
        if c:
            mask |= i
    return mask


def weak(f):
    mask = variables(f)
    for i in bits(mask):
        remaining = 0
        for t, c in enumerate(f):
            if c and not t & i:
                remaining |= t
        if remaining != mask ^ i:
            return False
    return True


def derivative(f, j):
    return tuple(0 if i & j else f[i | j] for i in range(len(f)))


def irreducible(f, mask, p):
    # For a disjoint variable split the coefficient matrix has rank one.
    pivot = next(t for t, c in enumerate(f) if c)
    for a in submasks(mask):
        b = mask ^ a
        if 0 < a < b and all(
                (f[t]*f[pivot] - f[(t & a) | (pivot & b)]*f[(t & b) | (pivot & a)]) % p == 0
                for t in submasks(mask)):
            return False
    return True


def tree_checks(rows, p, n):
    normalized, valid, weak_count = {}, 0, 0
    target = (0,)*((1 << n)-1) + (1,)
    weak_rows = set()
    for mask, family in rows.items():
        for f in family:
            if f[0] == 1 and all(f[i] for i in bits(mask)):
                key = tuple(x for t, x in enumerate(f) if t.bit_count() in (1, 2))
                check(normalized.setdefault(key, f) == f, "quadratic collision", p, f)
                if mask and all((f[i+j]-f[i]*f[j]) % p for i, j in combinations(bits(mask), 2)):
                    valid += 1
                    for a in submasks(mask):
                        if a:
                            g = tuple(x if not t & ~a else 0 for t, x in enumerate(f))
                            check(g in rows[a] and irreducible(g, a, p), "restriction", f, a)
            if not weak(f):
                continue
            weak_rows.add(f)
            weak_count += 1
            for a in submasks(mask):
                g = derivative(f, a)
                check(weak(g) and g in rows[variables(g)], "mixed derivative", p, f, a)
            if not f[mask] or mask.bit_count() < 2:
                continue
            offsets = {i: (f[mask ^ i] * pow(f[mask], -1, p)) % p for i in bits(mask)}
            check(all(offsets.values()), "zero offset", p, f)
            bad_leaves = 0
            for i, b in offsets.items():
                anomalies = [j for j in bits(mask ^ i)
                             if (f[mask ^ i ^ j] - f[mask]*b*offsets[j]) % p]
                check(len(anomalies) <= 1, "reciprocal anomalies", p, f, i)
                bad = []
                for beta in range(p):
                    g = tuple(0 if t & i else (c+beta*f[t | i]) % p for t, c in enumerate(f))
                    if (beta + b) % p:
                        check(variables(g) == mask ^ i, "substitution", p, f, i)
                        if not weak(g):
                            bad.append(beta)
                    else:
                        check(variables(g) != mask ^ i, "lost sibling", p, f, i)
                check(len(bad) <= 1, "bad substitutions", f, i, bad)
                bad_leaves += bool(bad)
            if mask.bit_count() % 2:
                check(bad_leaves < mask.bit_count(), "odd leaf", p, f)
    if n == 3:
        for f in weak_rows:
            g = tuple((x-y) % p for x, y in zip(target, f))
            check(g not in weak_rows, "weak base case", p, f, g)
    print(f"F{p}, n={n}: {sum(map(len, rows.values()))} ROPs, {weak_count} weak, "
          f"{len(normalized)} normalized strong, {valid} valid nonconstants")


def binary_products(n, k, exponents):
    # In F2 a valid factor on S is 1 + sum_{i in S} x_i. The pair
    # inequalities force all quadratic terms to vanish. Check this also
    # by enumeration of actual ROPs separately. All exponents remain integers.
    # After deleting i, at most two distinct S can merge at any nonempty S'.
    base = 2*max(exponents) + 1
    masks = range(1, 1 << n)
    projections = {}
    for s in masks:
        for e in exponents:
            projections[s, e] = tuple(e * base**(s & ~i) if s & ~i else 0
                                      for i in bits((1 << n)-1))
    signatures = {}

    def visit(first, used, key, row):
        # Equal signatures mean equality as formal polynomials after every
        # deletion by unique factorization. No two full rows have the same UFD.
        check(key not in signatures, "two rows", n, k, signatures.get(key), row)
        signatures[key] = row
        for s in range(first, 1 << n):
            if s & used[-1]:
                continue
            reads = (used[0] | s,) + tuple(b | (a & s) for a, b in zip(used, used[1:]))
            for e in exponents:
                new_key = tuple(x+y for x, y in zip(key, projections[s, e]))
                visit(s + 1, reads, new_key, row + ((s, e),))

    check(n > 2*k.bit_length(), n, k)
    visit(1, (0,)*k, (0,)*n, ())
    print(f"F2, n={n}, k={k}, e={list(exponents)}: {len(signatures)} distinct deletion signatures")


def three_row_projections():
    # Constant cancellation for three nonzero rows over F3 forces equal
    # scalars. A single variable at k=1 has a pure univariate restriction.
    # Enumerate the possible profiles, including missing variables.
    E = 27
    profiles = {0: (1,) + (0,)*E}
    for e, a in product(range(1, E+1), [1, -1]):
        profiles[a*e] = tuple(comb(e, d)*a**d % 3 for d in range(E+1))
    mixed = set()
    for triple in combinations_with_replacement(profiles, 3):
        if len(set(triple)) > 1 and all(
                sum(c) % 3 == 0 for c in zip(*(profiles[t] for t in triple))):
            mixed.add(triple)
    check(mixed == {(0, e, -e) for e in (1, 3, 9, 27)}, "three-row profiles", mixed)
    # With the same non-Frobenius exponent at both coordinates and all
    # linear entries fixed, the three bivariate restrictions have the form
    # (U + b_a xy)^e. Inspect the coefficients of (1 + b_a t)^e.
    count = 0
    for e in range(1, E+1):
        if e in (1, 3, 9, 27):
            continue
        for bs in product((0, 1, -1), repeat=3):
            zero = all(sum(c) % 3 == 0 for c in zip(*(profiles[e*b] for b in bs)))
            check(zero == (len(set(bs)) == 1), "pair profile", e, bs)
            count += 1
    print(f"F3, m=3, k=1: {len(mixed)} mixed univariate triples, {count} pair profiles, e<=27")


class Ring:
    """Sparse formal polynomials. Keys are sorted tuples of variable indices.

    Repeated indices are powers, never reduced modulo a field's order.
    F4 and F32 coefficients use a polynomial basis over F2.
    """
    def __init__(self, q):
        self.q = q
        binary_modulus = {4: 0b111, 32: 0b100101}.get(q)

        def multiply(a, b):
            if not binary_modulus:
                return a*b % q
            c = 0
            while b:
                if b & 1:
                    c ^= a
                b >>= 1
                a <<= 1
                if a & q:
                    a ^= binary_modulus
            return c

        self.F = range(q)
        self.plus = [[a ^ b if binary_modulus else (a+b) % q for b in self.F]
                     for a in self.F]
        self.times = [[multiply(a, b) for b in self.F] for a in self.F]
        self.neg = [row.index(0) for row in self.plus]
        self.inv = [None] + [row.index(1) for row in self.times[1:]]
        self.one = {(): 1}

    def x(self, i):
        return {(i,): 1}

    def add(self, *args):
        result = {}
        for f in args:
            for t, a in f.items():
                v = self.plus[result.get(t, 0)][a]
                if v:
                    result[t] = v
                else:
                    result.pop(t, None)
        return result

    def scale(self, a, f):
        return {t: self.times[a][c] for t, c in f.items()} if a else {}

    def mul(self, *args):
        f = self.one
        for g in args:
            h = {}
            for m, a in f.items():
                for t, b in g.items():
                    j = tuple(sorted(m + t))
                    c = self.plus[h.get(j, 0)][self.times[a][b]]
                    if c:
                        h[j] = c
                    else:
                        h.pop(j, None)
            f = h
        return f

    def power(self, f, e):
        # These checks use powers of three. Repeated cubing uses
        # ordinary formal products at every step, with exact cancellation.
        while e > 1:
            check(e % 3 == 0)
            f = self.mul(f, f, f)
            e //= 3
        return f

    def total(self, values):
        s = 0
        for x in values:
            s = self.plus[s][x]
        return s

    def moment(self, c, degree):
        def term(t):
            a = c[t]
            for _ in range(degree):
                a = self.times[a][t]
            return a
        return self.total(term(t) for t in c)


def interpolation():
    cases = 0
    for q in (2, 3, 4, 5, 7):
        r = Ring(q)
        u, v = r.x(0), r.x(1)
        for m in range(2, q+1):
            weights, pieces = {}, []
            for t in range(m):
                d = 1
                for j in range(m):
                    if j != t:
                        d = r.times[d][r.plus[t][r.neg[j]]]
                weights[t] = r.inv[d]
                block = r.add(r.one, u, v, r.scale(t, r.mul(u, v)))
                if t:
                    factors = r.mul(r.add(r.one, r.scale(t, u)), r.add(r.one, r.scale(t, v)))
                    check(block == r.add(r.one, r.scale(r.inv[t], r.add(factors, r.scale(r.neg[1], r.one)))))
                    if t == 1:
                        check(block == factors)
                if m <= 5:
                    # Expand on all 2m-2 variables as an additional check.
                    copies = [{tuple(i + 2*b for i in t0): c for t0, c in block.items()}
                              for b in range(m-1)]
                    pieces.append(r.scale(weights[t], r.mul(*copies)))
            check([r.moment(weights, d) for d in range(m)] == [0]*(m-1) + [1], "weights", q, m)
            if m <= 5:
                check(r.add(*pieces) == {tuple(range(2*m-2)): 1}, "one read", q, m)
            if q == m == 3:
                check(list(weights.values()) == [2]*3)
            cases += 1
        for n in range(3, 11):
            Qprime = r.add(r.one, u)
            Q = r.add(Qprime, {tuple(range(n)): 1})
            check(r.add(Q, r.scale(r.neg[1], Qprime)) == {tuple(range(n)): 1})
            check((1,) not in Q)
    print(f"Interpolation: {cases} (field,m) cases, F3 weights all -1, missing-linear family n=3..10")


def cosets(q, s):
    r = Ring(q)
    z, w, u, v = [r.x(i) for i in (-1, -2, -3, -4)]
    # Validate the bilinear block expression with z still indeterminate.
    for a in r.F:
        block = r.add(r.mul(z, u), v, r.scale(a, r.mul(u, v)))
        if a:
            g = r.mul(r.add(z, r.scale(a, v)), r.add(r.one, r.scale(a, u)))
            check(r.scale(a, block) == r.add(g, r.scale(r.neg[1], z)))
        check(r.add(r.scale(a, r.one), r.scale(r.neg[1], z)), q, s, a)
    # For small cases expand in the original x_i and z. Otherwise keep
    # W and the Y_j formal. W -> Z, Y_j -> x_{2j-1}x_{2j} is a substitution.
    full = (q, s) in [(2, 4), (3, 2), (2, 1)]
    if full:
        Y = [{(2*j, 2*j+1): 1} for j in range(s)]
        w = r.add(r.one, *(r.add(r.mul(z, r.x(2*j)), r.x(2*j+1)) for j in range(s)))
    else:
        Y = [r.x(j) for j in range(s)]
    H = [[] for _ in r.F]
    Bfactors = []
    for a in product(r.F, repeat=s):
        t = r.total(a)
        p = r.add(*(r.scale(c, y) for c, y in zip(a, Y)))
        H[t].append(r.add(w, p))
        if t == 1:
            Bfactors.append(p)
    k = q**(s-1)
    check(all(len(row) == k for row in H))
    check(len({frozenset(f.items()) for row in H for f in row}) == q**s)
    check(all(Bfactors) and all(y in Bfactors for y in Y))
    B = r.mul(*Bfactors)
    check(B and all(set(range(2*s if full else s)).issubset(mon) for mon in B))
    H = [r.mul(*row) for row in H]
    for t in r.F:
        check(H[t] == r.add(H[0], r.scale(t, B)), "affine pencil", q, s, t)
    # Products of disjoint copies are multilinear in their A_b,B_b.
    # The coefficient of any choice of d copies of B is this exact moment.
    weights = {t: r.neg[1] for t in r.F}
    check([r.moment(weights, d) for d in r.F] == [0]*(q-1) + [1], "moments", q)
    if full and q == 3:
        def copy(f):
            return {tuple(i + 2*s if i >= 0 else i for i in mon): a for mon, a in f.items()}
        output = r.add(*(r.scale(r.neg[1], r.mul(f, copy(f))) for f in H))
        check(output == r.mul(B, copy(B)) and output)
        check(all(set(range(8)).issubset(mon) for mon in output))
    if full and q == 2 and s == 4:
        # Multiply both copies of the sum, obtaining four products in
        # disjoint x variables. The shared parameter z remains untouched.
        check(B == r.add(*H))
        second = {tuple(i + 8 if i >= 0 else i for i in mon): a for mon, a in B.items()}
        output = r.mul(B, second)
        check(output and all(set(range(16)).issubset(mon) for mon in output))
    d = 2*s*(q-1)
    check(threshold(q, k) == d <= envelope(q, k), q, s, d)
    if q in (2, 3) or q >= 32:
        check(d == envelope(q, k))
    print(f"Cosets: q={q}, s={s}, k={k}, dividing={d}, T={threshold(q,k)}, "
          f"R={envelope(q,k)}, {'expanded x,z' if full else 'formal W,Y'}")


def binary_lift():
    # Interacting irreducible and disjoint linear bases. For every 5-bit
    # exponent expand powers both directly and by lifting the binary digits.
    r = Ring(4)
    q = r.add(r.one, r.x(0), r.x(1), {(0, 1): 2})
    h = r.add(r.one, r.scale(3, r.x(2)))
    count = 0
    for e in range(1, 32):
        for f in [q, h]:
            actual = r.mul(*([f]*e))
            lifted = r.one
            for j in range(e.bit_length()):
                if e >> j & 1:
                    twist = {}
                    for t, c in f.items():
                        for _ in range(j):
                            c = r.times[c][c]
                        twist[tuple(i+3*j for i in t)] = c
                    lifted = r.mul(lifted, twist)
            check(all(len(t) == len(set(t)) for t in lifted))
            decoded = {tuple(sorted(i % 3 for i in t for _ in range(1 << (i//3)))): c
                       for t, c in lifted.items()}
            check(len(decoded) == len(lifted) and decoded == actual, "binary lift", e, f)
            count += 1
    print(f"F4: {count} binary lifts checked against raw powers")


def three_powered_products():
    """m=3, k=2, n=8. Use all factors W + a.Y on four paired blocks.

    Set W=1+sum(z*x[2j]+x[2j+1]), Y[j]=x[2j]*x[2j+1] over F3(z).
    W stays transcendental over F3[Y] by z, even after one deletion
    (omit the corresponding Y). Hence vanishing after every deletion
    amounts exactly to divisibility by the product of the Y's.
    """
    r = Ring(3)
    s = 4
    check(envelope(3, 2) == 6 < 2*s)
    vectors = list(product(r.F, repeat=s))
    factors = [r.add(r.x(0), *(r.scale(c, r.x(j+1)) for j, c in enumerate(a))) for a in vectors]
    powers = {(i, e): r.mul(*([f]*e)) for i, f in enumerate(factors) for e in (1, 2, 3)}
    count = probes = cancellations = 0
    # Constant cancellation forces equal row scalars. The pure W terms
    # force equal total degree d, and d < s cannot give nonzero output.
    for d in range(s, 7):
        indices = {t: j for j, t in enumerate(combinations_with_replacement(range(s+1), d))}

        def encode(f):
            high = low = 0
            for t, c in f.items():
                if not all(i in t for i in range(1, s+1)):
                    if c == 1:
                        low |= 1 << indices[t]
                    else:
                        high |= 1 << indices[t]
            return low, high

        def complete(a, b):
            # Negative componentwise sum of two ternary coefficient vectors.
            i, j = a
            k, l = b
            zero_a, zero_b = ~(i | j), ~(k | l)
            return (i & k) | (j & zero_b) | (zero_a & l), (j & l) | (i & zero_b) | (zero_a & k)

        lookup, tails, representatives = {}, {}, []
        for u, v in combinations(range(len(vectors)), 2):
            for a in range(1, 4):
                b = d-a
                if not 1 <= b <= 3:
                    continue
                poly = r.mul(powers[u, a], powers[v, b])
                key = encode(poly)
                row = (u, a, v, b)
                check(key not in lookup, "coincident proper coefficients", lookup.get(key), row)
                lookup[key] = row
                tails[key] = {t: c for t, c in poly.items() if all(i in t for i in range(1, s+1))}
                # W -> W-c.Y, then independent nonzero scalings and
                # permutation of the Y's, normalize any first row this way.
                t = sum(bool(c) for c in vectors[v])
                if u == 0 and vectors[v] == (1,)*t + (0,)*(s-t):
                    representatives.append(key)
        count += len(lookup)
        for first in representatives:
            for second in lookup:
                third = complete(first, second)
                if third in lookup:
                    cancellations += 1
                    check(not r.add(tails[first], tails[second], tails[third]),
                          "three-product witness", lookup[first], lookup[second], lookup[third])
                probes += 1
    print(f"F3(z), m=3, k=2, n=8: {count} powered rows, {probes} normalized pairs, "
          f"{cancellations} cancellations all identically zero")


def shift_checks(rows):
    # For F3,n=3 this is formal substitution, even when univariate
    # degrees exceed 2. No inference from a sample of field values.
    p, n = 3, 3
    r = Ring(p)
    y, z = r.x(0), r.x(1)
    L = []
    for i in range(n):
        f = r.one
        for j in range(n):
            if i != j:
                f = r.mul(f, r.scale(r.inv[(i-j) % p], r.add(y, r.scale((-j) % p, r.one))))
        for j in range(n):
            check(sum(c * j**len(mon) for mon, c in f.items()) % p == int(i == j))
        L.append(r.mul(z, f))
    images = [r.mul(*(L[i] for i in range(n) if t >> i & 1)) for t in range(1 << n)]

    def sub(f):
        return r.add(*(r.scale(a, v) for a, v in zip(f, images) if a))

    pairs = irreducibles = 0
    for mask, family in rows.items():
        if not mask:
            continue
        for f in family:
            value = sub(f)
            check(any(1 in t for t in value), "lost Z", f)
            if not irreducible(f, mask, p):
                continue
            irreducibles += 1
            d = {i: sub(derivative(f, i)) for i in bits(mask)}
            check(all(d.values()), "partial", f)
            for i, j in combinations(bits(mask), 2):
                check(r.mul(value, sub(derivative(f, i | j))) != r.mul(d[i], d[j]), "Delta", f, i, j)
                pairs += 1
    # Two high-degree products plus x_2 collapse to 1+x_2. Substitute
    # first and compare with the small-degree formal output over F3.
    a = r.mul(L[0], r.add(r.one, L[1]))
    exponent = 3**6
    h = r.add(r.power(r.add(r.one, a), exponent), r.scale(2, r.power(a, exponent)), L[1])
    check(h == r.add(r.one, L[1]) and all(t.count(0) <= n-1 and t.count(1) <= 1 for t in h))
    check(r.add(r.power(y, 3), r.scale(2, y)) and all((x**3-x) % 3 == 0 for x in range(3)))
    print(f"Shift: {irreducibles} irreducible F3 ROPs, {pairs} commutators, degree {2*exponent} -> 1")


def check_grid():
    count = 0
    for q in [2, 3, 4, 5, 7, 8, 9, 11, 16, 25, 32]:
        for n, D in product(range(1, 13), range(1, 41)):
            w, ell = n*D + 1, 1
            while q**ell < w:
                ell += 1
            check(sum(q**d for d in range(1, ell//2+1)) < q**ell)
            if ell > 1:
                check(q**ell < q*w < w*w)
            check(max(D, (n-1)*D) < w)
            count += 1
    for n, D in product(range(1, 9), [1, 3, 7]):
        for i in range(n):
            for y in range(n*D+1):
                term = prod((Fraction(y-j, i-j) for j in range(n) if j != i), start=Fraction(1))
                check(y >= n or term == int(i == y), "Lagrange", n, i, y)
                check(max(abs(term.numerator), term.denominator) <= (n*D)**(n-1))
    print(f"Grids: {count} finite-field size checks, rational Lagrange nodes n=1..8")


def main():
    check_bounds()
    for p, n in [(2, 3), (2, 5), (3, 3), (3, 4), (5, 3)]:
        rows = all_rops(p, n)
        tree_checks(rows, p, n)
        if (p, n) == (3, 3):
            shift_checks(rows)
    binary_products(3, 1, [1, 2, 3, 4, 5])
    binary_products(5, 2, [1, 2])
    binary_products(5, 3, [1])
    three_row_projections()
    binary_lift()
    three_powered_products()
    interpolation()
    for q, s in [(2, 1), (2, 4), (3, 2), (3, 3), (4, 2), (5, 2), (32, 2)]:
        cosets(q, s)
    check_grid()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("FAIL")
        raise SystemExit(1)
    print("PASS")
