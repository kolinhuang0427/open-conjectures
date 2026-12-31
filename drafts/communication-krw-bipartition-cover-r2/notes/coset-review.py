"""Independent exact checks of the subgroup rectangle cover calculation.

Uses only the standard library. Direct checks produce dual and primal witnesses
without assuming either the greedy formula or optimality of a particular cut.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Rat
from itertools import combinations, permutations, product
from math import isqrt, prod


def require(ok, *context):
    if not ok:
        raise ValueError(context)


def cuts(r):
    # Orient each cut with coordinate zero on the left.
    for n in range(r - 1):
        for tail in combinations(range(1, r), n):
            left = (0,) + tail
            yield left, tuple(i for i in range(r) if i not in left)


def project(x, indices):
    return tuple(x[i] for i in indices)


def blocks(event, cut):
    neighbors = defaultdict(set)
    for x in event:
        neighbors[project(x, cut[0])].add(project(x, cut[1]))
    counts = Counter(map(frozenset, neighbors.values()))
    q = len(counts)
    a, b = counts[next(iter(counts))], len(next(iter(counts)))
    require(all(k == a and len(v) == b for v, k in counts.items()), cut)
    require(len(set().union(*counts)) == q * b, cut)
    return q, a, b


def greedy(s, t, q, a, b):
    return sum(min(a, max(0, s - a*j)) * min(b, max(0, t - b*j))
               for j in range(q))


def formula(q, a, b):
    # Values are divided by mu throughout this minimization.
    return min(Rat(s*t, greedy(s, t, q, a, b))
               for s in range(1, q*a + 1) for t in range(1, q*b + 1)
               if s*t >= q*a*b)


def padding_checks():
    # Arbitrary per-block choices by dynamic programming, no sorting.
    tested = 0
    for q, a, b in product(range(1, 11), range(1, 6), range(1, 6)):
        best = {(0, 0): 0}
        for _ in range(q):
            nxt = defaultdict(int)
            for (s, t), hits in best.items():
                for i, j in product(range(a+1), range(b+1)):
                    nxt[s+i, t+j] = max(nxt[s+i, t+j], hits + i*j)
            best = nxt
        # Outside either projection there is room for a second copy.
        # Padding is independent on each side, including both sides at once.
        padded = Rat(q)
        for s, t in product(range(1, 2*q*a+1), range(1, 2*q*b+1)):
            hits = best[min(s, q*a), min(t, q*b)]
            require(hits == greedy(s, t, q, a, b), q, a, b, s, t)
            if s*t >= q*a*b and padded * hits > s*t:
                padded = Rat(s*t, hits)
            tested += 1
        require(padded == formula(q, a, b), q, a, b)
    print(f"Padding and greedy overlap: 250 block profiles, {tested} size pairs")


def cyclic(n):
    return [[(i+j) % n for j in range(n)] for i in range(n)]


def symmetric_three():
    perms = list(permutations(range(3)))
    return [[perms.index(tuple(p[i] for i in q)) for q in perms] for p in perms]


def subgroups(table):
    identity = frozenset({0})
    pending, seen = [identity], {identity}
    while pending:
        h = pending.pop()
        yield h
        for g in range(len(table)):
            if g in h:
                continue
            gens = h | {g}
            closure, boundary = set(h), list(h)
            while boundary:
                x = boundary.pop()
                for y in gens:
                    z = table[x][y]
                    if z not in closure:
                        boundary.append(z)
                        closure.add(z)
            new = frozenset(closure)
            if new not in seen:
                seen.add(new)
                pending.append(new)


def slabs(space, side):
    fibers = defaultdict(int)
    for i, x in enumerate(space):
        fibers[project(x, side)] |= 1 << i
    masks = [0]
    for m in fibers.values():
        masks += [mask | m for mask in masks]
    return masks[1:]


def rectangles(space, cut):
    rows, cols = (slabs(space, side) for side in cut)
    for m in rows:
        for n in cols:
            yield m & n


def translate(mask, action):
    return sum(1 << y for x, y in enumerate(action) if (mask >> x) & 1)


def exhaustive(name, factors):
    r = len(factors)
    space = list(product(*(range(len(f)) for f in factors)))
    idx = {x: i for i, x in enumerate(space)}
    table = [[idx[tuple(f[i][j] for i, j, f in zip(x, y, factors))]
              for y in space] for x in space]
    inv = [row.index(0) for row in table]
    catalog = {cut: [(m.bit_count(), m) for m in rectangles(space, cut)]
               for cut in cuts(r)}
    groups = cosets = cylinders = nonnormal = eligible = 0
    for h in subgroups(table):
        groups += 1
        remaining = set(range(len(space)))
        while remaining:
            g = min(remaining)
            f = {table[g][x] for x in h}
            remaining -= f
            cosets += 1
            nonnormal += f != {table[x][g] for x in h}
            event = [space[i] for i in f]
            mask = sum(1 << i for i in f)
            mu = Rat(len(f), len(space))
            hull = (1 << len(space)) - 1
            best, witness, qmin = Rat(len(space)+1), None, len(space)+1
            for cut, candidates in catalog.items():
                if min(map(len, cut)) == 1:
                    complement = max(cut, key=len)
                    support = {project(x, complement) for x in event}
                    hull &= sum(1 << i for i, x in enumerate(space)
                                if project(x, complement) in support)
                q, a, b = blocks(event, cut)
                qmin = min(qmin, q)
                # Scan every admissible rectangle for the uniform dual bound.
                area, hits = len(space)+1, 1
                for size, m in candidates:
                    if size < len(f):
                        continue
                    eligible += 1
                    inside = (m & mask).bit_count()
                    if size * hits < area * inside:
                        area, hits, chosen = size, inside, m
                ratio = Rat(area, hits)
                require(ratio == formula(q, a, b), name, event, cut)
                if ratio < best:
                    best, witness = ratio, chosen
            # Verify a matching primal certificate directly, even when gH != Hg.
            cover = Counter()
            for x in h:
                k = table[table[g][x]][inv[g]]
                cover[translate(witness, table[k])] += 1
            weight_den = (witness & mask).bit_count()
            require(all(sum(n for m, n in cover.items() if m >> i & 1)
                        == weight_den for i in f), name, event)
            cost = Rat(sum(n*m.bit_count() for m, n in cover.items()),
                       weight_den * len(space))
            require(all(m.bit_count() >= len(f) for m in cover), name)
            require(cost == mu * best, name, event)
            require(qmin <= best**2 and best <= isqrt(qmin-1)+1, name)
            if hull == mask:
                cylinders += 1
                require(qmin**r * mu**(r-1) <= 1, name)
                require(cost**2 <= mu and (cost-mu)**(2*r) <= mu**(r+1), name)
            if name == "C2^4" and all(sum(x) % 2 == 0 for x in event) and len(f) == 8:
                require(hull != mask and cost == Rat(9, 10), "parity")
    print(f"{name}: {groups} subgroups, {cosets} cosets, {cylinders} cylinders, "
          f"{nonnormal} with gH != Hg, {eligible} eligible rectangle incidences")


def independent_tests(r, t, order):
    # Solve each test directly for its final coordinate. Only the first t
    # parties have tests. No coordinates belonging to deleted tests are kept.
    rows = []
    for i in range(t):
        allowed = []
        for v in product(range(order), repeat=r-2):
            y = list(v) + [(-sum(v)) % order]
            y.insert(i, None)
            allowed.append(y)
        rows.append(allowed)
    event = [tuple(zip(*tests)) for tests in product(*rows)]
    N = order**(t*(r-1))
    mu = Rat(len(event), N)
    require(len(set(event)) == len(event) and mu == Rat(1, order**t), r, t)
    profiles = {cut: blocks(event, cut) for cut in cuts(r)}
    qmin = min(q for q, a, b in profiles.values())
    for cut, (q, a, b) in profiles.items():
        crossing = sum(bool(set(cut[0]) - {i}) and bool(set(cut[1]) - {i})
                       for i in range(t))
        require(q == order**crossing, cut, q)
    if t == r and isqrt(qmin)**2 == qmin:
        k = isqrt(qmin)
        for q, a, b in profiles.values():
            if q == qmin:
                require(k*a*k*b == len(event) and greedy(k*a, k*b, q, a, b) == k*a*b,
                        "square witness")
        cost = mu*k
        require(cost**(2*r) == mu**(r+1), r, t)
    else:
        cost = mu * min(formula(*p) for p in set(profiles.values()))
    if t == 2:
        require(cost**2 == mu, r, t)
    if (r, t, order) == (4, 4, 2):
        require(cost == Rat(3, 16), "nonsquare example")
    print(f"r={r}, tests={t}, Q={order}: |H|={len(event)}, mu={mu}, "
          f"q_min={qmin}, C={cost}")


def main():
    padding_checks()
    c2 = cyclic(2)
    exhaustive("C2^4", [c2]*4)
    exhaustive("C3^3", [cyclic(3)]*3)
    exhaustive("C2^2*C4", [c2, c2, cyclic(4)])
    exhaustive("S3*C2^2", [symmetric_three(), c2, c2])
    exhaustive("C1*C2*C3*C1", [cyclic(1), c2, cyclic(3), cyclic(1)])
    for r in (3, 4, 5):
        independent_tests(r, 2, 2)
    for r, order in ((3, 2), (4, 2), (4, 4), (5, 2)):
        independent_tests(r, r, order)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("FAIL")
        raise
    print("PASS")
