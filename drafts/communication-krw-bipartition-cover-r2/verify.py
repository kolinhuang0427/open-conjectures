"""Independent exact tests for the four-party fractional cover draft.

Run with Python 3.10+ and PyYAML.  Only integers and rational numbers
enter the tests.  Finite checks cannot prove the universal conjecture.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm
from pathlib import Path

import yaml


def check(condition, witness):
    if not condition:
        raise AssertionError(witness)


def header():
    script = Path(__file__).resolve()
    directory = script.parent
    root = directory.parents[1]
    _, raw, body = (directory / "DRAFT.md").read_text().split("---", 2)
    h = yaml.safe_load(raw)
    required = set("slug title arena rung status owner updated recalibrations links_to "
                   "label verify_cmd identifiers".split())
    check(required <= h.keys() and h["slug"] == directory.name, h)
    check(h["arena"] == "communication-krw" and h["rung"] == "Rung 2", h)
    check(h["recalibrations"] in (0, 1, 2) and body.strip().startswith("# " + h["title"]), h)
    check(h["verify_cmd"].split()[-1] == str(script.relative_to(root)), h)
    for slug in h["links_to"]:
        check((root / "conjectures" / slug / "CONJECTURE.md").is_file(), slug)


@cache
def ln(x, h=16):
    # Enclose natural logs on [1,2] using the stated geometric remainder.
    check(1 <= x <= 2, x)
    t = Q(x - 1, x + 1)
    lower = sum(2 * t ** (2*j + 1) / (2*j + 1) for j in range(h))
    return lower, lower + 2*t**(2*h+1) / ((2*h+1)*(1-t*t))


@cache
def lg(x):
    check(x >= 1, x)
    k = (x.numerator // x.denominator).bit_length() - 1
    a, b = ln(Q(x, 2**k))
    l, r = ln(2)
    return k + a/r, k + b/l


def quadratic(mu, cost):
    check(0 < mu <= cost <= 1, (mu, cost))
    d = lg(1/mu)[1]
    u = lg(1/cost)[0]
    check(d <= u*u + 7*u, (mu, cost))


I = range(4)
EDGES = tuple(combinations(I, 2))
CUTS = tuple((i,) for i in I) + tuple((0, i) for i in (1, 2, 3))


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask -= b


def pack(indices):
    return sum(1 << i for i in indices)


def tables(d):
    # For each cut make all unions of nonempty row subsets, column by column.
    coords = range(d)
    cells = list(product(coords, repeat=4))
    # At d=4 only the fully symmetric duplicated-symbol family below is
    # used. All cuts of a given size are equivalent for the reduced dual.
    for left in (CUTS if d != 4 else ((0,), (0,1))):
        right = tuple(i for i in I if i not in left)
        def index(x, side):
            z = 0
            for i in side:
                z = d*z+x[i]
            return z
        rows = [[0]*d**len(right) for _ in range(d**len(left))]
        for j, x in enumerate(cells):
            rows[index(x, left)][index(x, right)] = 1 << j
        subsets = range(1, 1 << len(rows))
        if d == 4:
            # Dual mass depends on a row only via its residues mod 3.
            # Keep one subset for each vector of row-class occupancies.
            groups = {}
            for i, x in enumerate(product(coords, repeat=len(left))):
                groups.setdefault(tuple(a % 3 for a in x), []).append(i)
            prefixes = [[pack(g[:j]) for j in range(len(g)+1)] for g in groups.values()]
            subsets = (sum(ms) for ms in product(*prefixes) if any(ms))
        for mask in subsets:
            yield mask.bit_count(), tuple(map(sum, zip(*(rows[i] for i in bits(mask)))))


def solve_lp(sizes, constraints):
    # Maximize sum size_j*x_j with x_j a common per-point dual mass on
    # orbit j (scaled by |Omega|). Start with the slack basis, use Bland's
    # rule, and return both the dual masses and a fractional primal cover.
    n, m = len(sizes), len(constraints)
    basic, free = list(range(n, n+m)), list(range(n))
    rows = [list(map(Q, (*a, b))) for a, b in constraints.items()]
    obj = list(map(Q, sizes)) + [Q(0)]   # last entry = negative objective
    while True:
        positive = [j for j in range(n) if obj[j] > 0]
        if not positive:
            break
        j = min(positive, key=free.__getitem__)
        _, _, i = min((r[-1]/r[j], basic[i], i) for i, r in enumerate(rows) if r[j] > 0)
        p = rows[i]
        scale, p[j] = p[j], Q(1)
        p[:] = [x/scale for x in p]
        for r in [obj] + rows:
            if r is not p and r[j]:
                factor, r[j] = r[j], Q(0)
                r[:] = [x - factor*y for x, y in zip(r, p)]
        basic[i], free[j] = free[j], basic[i]
    x = [Q(0)] * n
    w = [Q(0)] * m
    for k, r in zip(basic, rows):
        if k < n:
            x[k] = r[-1]
    for k, c in zip(free, obj):
        if k >= n:
            w[k-n] = -c
    check(min(x + w) >= 0, (x, w))
    check(all(sum(c*a[j] for a, c in zip(constraints, w)) >= sizes[j]
              for j in range(n)), (w, sizes))
    check(sum(c*b for c, b in zip(w, constraints.values())) ==
          sum(c*s for c, s in zip(x, sizes)) == -obj[-1], (w, x))
    return x, -obj[-1]


def cover(parts, slices, volume):
    # Each part is an orbit of symmetries preserving the event.
    # Symmetrizing the extracted primal weights distributes coverage
    # equally on each orbit. Separation checks every admissible rectangle:
    # for fixed rows, the greatest mean column mass occurs among the
    # heaviest ceil(|F|/number_of_rows) columns. Ties may be broken freely.
    sizes = tuple(p.bit_count() for p in parts)
    count = sum(sizes)
    check(sum(sizes) == sum(parts).bit_count() and all(sizes), parts)
    constraints = {sizes: volume}
    while True:
        x, value = solve_lp(sizes, constraints)
        scale = lcm(*(v.denominator for v in x))
        masses = [0]*volume
        for p, v in zip(parts, x):
            for j in bits(p):
                masses[j] = int(v*scale)
        changed = False

        @cache
        def score(mask):
            return sum(masses[i] for i in bits(mask))

        for height, columns in slices:
            k = (count + height - 1)//height
            if k > len(columns):
                continue
            cols = sorted(columns, key=score, reverse=True)[:k]
            area = height*k
            if sum(map(score, cols)) > scale*area:
                rect = sum(cols)
                check(rect.bit_count() == area >= count, rect)
                a = tuple((p & rect).bit_count() for p in parts)
                constraints[a] = min(area, constraints.get(a, volume))
                changed = True
        if not changed:
            cost = Q(value, volume)
            quadratic(Q(count, volume), cost)
            return cost


def binary():
    # On a binary cube, a missing vertex is in all four projection
    # pullbacks iff its four Hamming neighbors all belong to the event.
    stars = [pack(i ^ (1 << j) for j in I) for i in range(16)]
    events = {m for m in range(1, 1 << 16)
              if all((m >> i) & 1 or (m & star) != star for i, star in enumerate(stars))}
    check(len(events) == 43145, len(events))
    perms = [[pack(p[k] for k in bits(i)) for i in range(16)] for p in permutations(I)]
    slices = tuple(tables(2))
    total = reps = 0
    worst = Q(0)
    while events:
        mask = next(iter(events))
        orbit = {pack(p[i] ^ t for i in bits(mask)) for p in perms for t in range(16)}
        check(orbit <= events, mask)
        events -= orbit
        total += len(orbit)
        reps += 1
        cost = cover([1 << i for i in bits(mask)], slices, 16)
        mu = Q(mask.bit_count(), 16)
        check(cost**7 <= mu, (mask, cost))
        if mu < 1:
            worst = max(worst, cost**7/mu)
    print(f"Binary cube: {total} intersections, {reps} exact LPs, max C^7/mu off full = {worst}")


def ternary():
    # f_i = sum_{j != i} x_j (mod 3) ranges over the zero-sum hyperplane.
    # Test all four arbitrary target sets for f_i. Quotient under input
    # translations, simultaneous sign and coordinate permutations.
    space = list(product(range(3), repeat=4))
    fibers = {}
    for i, x in enumerate(space):
        y = tuple((sum(x)-v) % 3 for v in x)
        fibers[y] = fibers.get(y, 0) | (1 << i)
    check(len(fibers) == 27 and all(v.bit_count() == 3 for v in fibers.values()), fibers)
    families = set()
    for masks in product(range(8), repeat=4):
        t = frozenset(y for y in fibers if all((m >> v) & 1 for v, m in zip(y, masks)))
        if t:
            families.add(t)
    slices = tuple(tables(3))
    total = reps = 0
    worst = Q(0)
    while families:
        f = next(iter(families))
        # Every output translation in H lifts to an input translation.
        # A fiber is transitive under the input kernel (diagonal shifts).
        orbit, images = set(), {y: set() for y in f}
        for p, sign, z in product(permutations(I), (-1,1), fibers):
            mapping = {y: tuple((sign*y[p[i]]+z[i]) % 3 for i in I) for y in f}
            image = frozenset(mapping.values())
            orbit.add(image)
            if image == f:
                for y, a in mapping.items():
                    images[y].add(a)
        parts = {sum(fibers[a] for a in points) for points in images.values()}
        check(orbit <= families, f)
        families -= orbit
        total += len(orbit)
        reps += 1
        cost = cover(sorted(parts), slices, 81)
        mu = Q(len(f), 27)
        if mu < Q(1,4):
            worst = max(worst, cost**7/mu)
    print(f"Ternary triple sums: {total} intersections, {reps} exact LPs, max sparse C^7/mu = {worst}")


def duplicated_symbol():
    # All four parties have symbols 0,1,2,3, with 0 and 3 equivalent
    # in the tests. The dual variables are constant on the orbits of
    # coordinate permutations and independent swaps of these two symbols.
    slices = tuple(tables(4))
    for forbidden in (0, 1):
        orbits = {}
        for i, x in enumerate(product(range(4), repeat=4)):
            if all((sum(x)-v) % 3 != forbidden for v in x):
                key = tuple(sorted(v % 3 for v in x))
                orbits[key] = orbits.get(key, 0) | (1 << i)
        parts = list(orbits.values())
        mu = Q(sum(p.bit_count() for p in parts), 256)
        check(mu < Q(1,4) and 4**7 * mu**6 > 1, mu)
        cost = cover(parts, slices, 256)
        print(f"Four symbols, excluded residue {forbidden}: mu={mu}, C={cost}")


def crossing(h, cut):
    for i, j in EDGES:
        others = set(I) - {i, j}
        if len(others.intersection(cut)) == 1 and h[i] != h[j]:
            return True
    return False


def group_tests(moduli):
    # Cyclic factors give explicit zero-sum fibers and all characters.
    group = list(product(*(range(a) for a in moduli)))
    q = len(group)
    period = lcm(*moduli)
    def total(terms):
        return tuple(sum(v[i] for v in terms) % a for i, a in enumerate(moduli))
    def negate(v):
        return tuple(-b % a for b, a in zip(v, moduli))
    def phase(h, v):
        return sum(x*y*(period//a) for x, y, a in zip(h, v, moduli)) % period
    h_space = [abc + (negate(total(abc)),) for abc in product(group, repeat=3)]
    check(len(set(h_space)) == q**3, moduli)
    for j in I:
        check(set(Counter(y[j] for y in h_space).values()) == {q**2}, moduli)
    # m=2. Grouping columns by exponent verifies exact cancellation,
    # including characters with nontrivial kernels.
    for h in group[1:]:
        values = [phase(h, v) for v in group]
        for s, t in combinations(product((0,1), repeat=2), 2):
            hist = Counter(((s[0]-t[0])*x+(s[1]-t[1])*y) % period
                           for x,y in product(values, repeat=2))
            check(len(hist) > 1 and len(set(hist.values())) == 1 and
                  set(hist) == set(range(0,period,period//len(hist))), (moduli,h,s,t))

    if q > 4:
        return
    # Enumerate all four-set inputs. On H, remove all points colliding
    # with a chosen tuple in one or more parts to compute a maximum matching.
    incidence = [{x: pack(j for j,y in enumerate(h_space) if y[i] == x)
                  for x in group} for i in I]
    options = [[sum(row[group[a]] for a in bits(m)) for m in range(1<<q)]
               for row in incidence]
    conflicts = []
    for y in h_space:
        bad = 0
        for i in I:
            bad |= incidence[i][y[i]]
        conflicts.append(bad)

    @cache
    def matching(mask):
        if not mask:
            return ()
        # Each nonempty matching starts at some point in the support.
        # Stop if a matching saturates the smallest active coordinate set.
        bound = min(sum(bool(mask & m) for m in row.values()) for row in incidence)
        best = ()
        for j in bits(mask):
            trial = (j,) + matching(mask & ~conflicts[j])
            if len(trial) > len(best):
                best = trial
                if len(best) == bound:
                    break
        return best

    tests = unique = 0
    seen = set()
    for a,b,c,d in product(*options):
        mask = a & b & c & d
        if not mask:
            continue
        tests += 1
        if mask in seen:
            continue
        seen.add(mask)
        unique += 1
        w = matching(mask)
        remainder = mask
        for j in w:
            check((remainder >> j) & 1, (moduli,w))
            remainder &= ~conflicts[j]
        check(not remainder, (moduli,mask,w))
        # Every nonempty W used in the proof has fiber cap 1, and the
        # resulting claimed upper bound is |W|/q <= 2^-Phi(D).
        mu = Q(mask.bit_count(), q**3)
        cost = Q(len(w), q)
        if cost >= mu:
            quadratic(mu, cost)
    print(f"Removal on {moduli}: {tests} nonempty four-set inputs, {unique} distinct supports")


def communication():
    labels = [0]*4
    for i,j in EDGES:
        a,b = sorted(set(I)-{i,j})
        labels[a] += 12
        labels[b] += 11
    check(labels == [36,35,34,33], labels)
    for q in (5,7,11,13):
        field = range(q)
        freqs = [h+(0,) for h in product(field, repeat=3)]
        for s in CUTS:
            ex = [h for h in freqs if not crossing(h,s)]
            check(len(ex) == (q if len(s)==1 else 1), (q,s))
            if len(s)==1:
                check(all(len({h[i] for i in I if i not in s})==1 for h in ex), (q,s))
            check([h for h in ex if sum(h)%q == 0] == [(0,0,0,0)], (q,s))
        check(sum(sum(h)%q == 0 for h in freqs) == q**2, q)
        # Character orthogonality in dimension two, by all differences.
        for i,j in product(field,repeat=2):
            if i or j:
                hist = Counter((i*a+j*b)%q for a,b in product(field,repeat=2))
                check(hist == dict.fromkeys(field, q), (q,i,j))
        if q > 7:
            continue
        counts = Counter()
        for edge_labels in product(field, repeat=6):
            f = [0]*4
            for (i,j),v in zip(EDGES,edge_labels):
                f[i] += v
                f[j] -= v
            counts[tuple(t%q for t in f)] += 1
        check(len(counts)==q**3 and set(counts.values())=={q**3}, q)
        check(all(sum(f)%q==0 for f in counts), q)
        common = set()
        for f in counts:
            y = f[:3]+(f[3]*pow(-3,-1,q)%q,)
            if len(set(y)) == 1:
                common.add(f)
            if q == 5:
                happy = sum(len({color[z] for z in y}) == 1
                            for color in product(range(4), repeat=q))
                check(happy == 4**(q-len(set(y))+1), (q,f))
                check(happy <= 4**(q-1) or f in common, (q,f))
        check(len(common) == q, q)
        # Every nonempty average-free subset and all its translates.
        for mask in range(1,1<<q):
            b = set(bits(mask))
            if any((x+y+z)*pow(3,-1,q)%q in b and len({x,y,z})>1
                   for x,y,z in product(b,repeat=3)):
                continue
            covered = set()
            for shift in field:
                t = {(x+shift)%q for x in b}
                piece = {f for f in counts if all(h in t for h in f[:3]) and
                         f[3]*pow(-3,-1,q)%q in t}
                check(len(piece)==len(b) and piece <= common, (q,b))
                covered |= piece
            check(covered == common, (q,b))
            # Certify the ceiling in the probabilistic translate bound.
            k = q.bit_length()-1
            a,c = ln(Q(q, 2**k))
            l,r = ln(2)
            lower = (1+a+k*l)*q/len(b)
            upper = (1+c+k*r)*q/len(b)
            n = -(-lower // 1)
            check(n == -(-upper // 1) and q*(q-len(b))**n < q**n, (q,b))
    print("Communication: all cuts and three corners for q=5,7,11,13, "
          "all shifts and translates for q=5,7, hashes for q=5")


def integer_transfer():
    total = 0
    for n in range(1,11):
        q = 3*n+1
        check(gcd(3,q)==1, q)
        for m in range(1,1<<n):
            b = {i+1 for i in bits(m)}
            solutions = {t for t in product(b,repeat=3)
                         if sum(t)%3==0 and sum(t)//3 in b}
            modular = {t for t in product(b,repeat=3)
                       if sum(t)*pow(3,-1,q)%q in b}
            check(modular==solutions, (n,b))
            if len(solutions) == len(b):
                total += 1
                quadratic(Q(1,q*q),Q(len(b),q))
    print(f"Integer transfer: {total} average-free inputs over all N=1,...,10")


def three_corners():
    for q in (5, 7, 11, 13):
        square = [(a*b, (-a*b)%q, 0, 0) for a,b in product((0,1),repeat=2)]
        check([len(set(y)) == 1 for y in square] == [True, True, True, False], q)
        # The two fixed blocks contribute an additive constant. The mixed
        # difference vanishes for every choice of the varying unary tables.
        for x0,x1,y0,y1 in product(range(q),repeat=4):
            check((x0+y0)+(x1+y1) == (x1+y0)+(x0+y1), q)


def finite_sphere():
    q = 72 * 127**28 + 1
    primes = (2,3,127)
    for p in primes:
        check(p >= 2 and all(p % a for a in range(2, isqrt(p)+1)), p)
    check(q-1 == 2**3 * 3**2 * 127**28 and pow(7,q-1,q)==1, q)
    check(all(pow(7,(q-1)//p,q)!=1 for p in primes), q)
    # Compute actual sphere populations by repeated convolution.
    counts = [1]
    for _ in range(28):
        row = [0]*(len(counts)+42**2)
        for digit in range(43):
            k = digit*digit
            for i,c in enumerate(counts):
                row[k+i] += c
        counts = row
    b = max(counts)
    b0 = (43**28 + len(counts)-1)//len(counts)
    check(len(counts)==49393 and sum(counts)==43**28 and b0<=b<=43**28, b)
    check(3*42==126 and 3*(1+42*(127**28-1)//126) < q, q)
    check(b0**6*q**3//(q+1)**7 == 1604, b0)
    # Also check the separate #737 singleton-cut lower bound.
    check(100**7*(q**10-1)**6*b0**6//(101**7*q**64) == 1496, b0)
    check(2**49*43**28 <= q and q**3 <= 2**470*b0, q)
    check(470 < 49**2 + 7*49, q)
    quadratic(Q(b,q**3), Q(b,q))
    print(f"Sphere: radius squared {counts.index(b)}, size {b}, conservative ratio floor 1604")
    return q,b


def calibrations(q0, max_sphere):
    check(16**7 - 4*13**7 == 17441388, "dense endpoint")
    for d in range(1,17):
        for length in range(1,65):
            v = d*length
            for n in range(1,v+1):
                dense = 4*n >= v
                small = d**7 * n**6 <= v**6
                check(d > 2 or dense or small, (d,length,n))
                if dense:
                    check((3*v+n)**7 <= 4**7*n*v**6, (v,n))
                if small:
                    check(n <= length and (d*n)**7 <= n*v**6, (v,d,n))

    # Test error terms after squaring at the least admissible density.
    for q in (5,7,11,13,17,127,q0):
        sizes = range(1,q+1) if q != q0 else (1,max_sphere,q)
        for b in sizes:
            mu = Q(b,q**3)
            check(mu/q**11 <= mu**2/q**8, (q,b))
            check(b*mu/q**11 <= mu**4/q**2, (q,b))
            check(Q(b,q+1) <= Q(b*q,q*q+1) <= Q(b,q), (q,b))
        # g^2+7g=2 log2 q and monotonicity imply g <= log2 q.
        low,high = lg(q)
        check(low**2+7*low >= 2*high, q)
        check(lg(q**2)[0] <= 2*high and 2*low <= lg(q**2)[1], q)
    # r=floor(sqrt(log2 q)), a=floor(q^(1/r)/3). Test floor boundaries
    # and the lower bound on beta raised to the rth power.
    values = list(range(36,600))+[q0]
    for e in range(3,17):
        values.extend([2**(e*e)+x for x in (-1,0,1)])
    for q in values:
        r = isqrt(q.bit_length()-1)
        lo,hi = 1,q
        while hi > lo+1:
            a = (lo+hi)//2
            if (3*a)**r <= q:
                lo = a
            else:
                hi = a
        a = lo
        check(2**(r*r) <= q < 2**((r+1)**2), q)
        check(a>=2 and (3*a)**r <= q < (3*(a+1))**r and (6*a)**r >= q, q)
        check((3*(a-1)+1)**r <= q, q)
        check((a**r * 6**r * (1+r))**r * q**2 >=
              (q*(1+r*(a-1)**2))**r, q)
    print("Dense, small-alphabet, error, log and digit thresholds checked")


def main():
    header()
    binary()
    ternary()
    duplicated_symbol()
    three_corners()
    communication()
    for factors in ((2,), (3,), (4,), (2,2), (6,)):
        group_tests(factors)
    integer_transfer()
    calibrations(*finite_sphere())


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("FAIL")
        raise
    print("PASS")
