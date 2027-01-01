"""Independent exact checks of the four-party coset rounding bound."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import isqrt, prod


def check(ok, *context):
    if not ok:
        raise AssertionError(context)


def corrected(num, den, M):
    # num / den < M^(3/8) + 1/2. All tested ratios are at least one.
    check(num >= den > 0 and M >= 1)
    return (2 * num - den) ** 8 < (2 * den) ** 8 * M**3


def ceiling(a, b):
    return (a + b - 1) // b


def table(name):
    # Identity is always the first element.
    if name == "S3":
        perms = list(permutations(range(3)))
        return [[perms.index(tuple(p[i] for i in q)) for q in perms] for p in perms]
    return [[(i + j) % name for j in range(name)] for i in range(name)]


def subgroups(mult):
    """Extend each generating set by one representative per left coset."""
    trivial = frozenset([0])
    known = {trivial}
    todo = [(trivial, ())]
    while todo:
        H, gens = todo.pop()
        yield H
        remaining = set(range(len(mult))) - H
        while remaining:
            g = min(remaining)
            remaining.difference_update(mult[g][h] for h in H)
            generators = gens + (g,)
            S = set(H)
            frontier = [mult[g][h] for h in H]
            while frontier:
                h = frontier.pop()
                if h not in S:
                    S.add(h)
                    frontier.extend(mult[a][h] for a in generators)
            K = frozenset(S)
            if K not in known:
                known.add(K)
                todo.append((K, generators))


def cuts(points):
    for I in [(i,) for i in range(4)] + [(0, j) for j in (1, 2, 3)]:
        J = tuple(i for i in range(4) if i not in I)
        sides = []
        for indices in (I, J):
            labels = {}
            ids = [labels.setdefault(tuple(x[i] for i in indices), len(labels)) for x in points]
            sides.append((ids, len(labels)))
        yield tuple(sides)


def direct_cost(F, X, Y):
    # For fixed row subset and column count, use the highest column degrees.
    # Their mean is nonincreasing in the count, so use the smallest legal t.
    if X[1] > Y[1]:
        X, Y = Y, X
    rows, u = X
    cols, v = Y
    neighbors = [0] * v
    for j in F:
        neighbors[cols[j]] |= 1 << rows[j]
    p, r = u * v, len(F)
    for A in range(1, 1 << u):
        s = A.bit_count()
        t = ceiling(len(F), s)
        if t <= v:
            degrees = ((A & B).bit_count() for B in neighbors)
            hits = sum(sorted(degrees, reverse=True)[:t])
            if p * hits > r * s * t:
                p, r = s * t, hits
    return Fraction(p, r)


def small_products(names):
    factors = list(map(table, names))
    G = list(product(*(range(len(T)) for T in factors)))
    idx = {x: i for i, x in enumerate(G)}
    mult = [[idx[tuple(T[a][b] for T, a, b in zip(factors, x, y))] for y in G] for x in G]
    splits = list(cuts(G))
    nsub = ncyl = ncos = nonnormal = 0
    for H in subgroups(mult):
        nsub += 1
        hull = set(range(len(G)))
        for _, (cols, _) in splits[:4]:
            projected = {cols[j] for j in H}
            hull.intersection_update(j for j, c in enumerate(cols) if c in projected)
        if hull != H:
            continue
        ncyl += 1
        M = len(G) // len(H)
        reference = None
        remaining = set(range(len(G)))
        while remaining:
            g = min(remaining)
            F = frozenset(mult[g][h] for h in H)
            remaining.difference_update(F)
            ncos += 1
            nonnormal += F != {mult[h][g] for h in H}
            ratios = [direct_cost(F, *cut) for cut in splits]
            best = min(ratios)
            check(corrected(best.numerator, best.denominator, M), names, H, g, ratios)
            if reference is None:
                reference = ratios
            check(ratios == reference, names, H, g)
    print(names, "subgroups, cylinder subgroups, cylinder left cosets, gH!=Hg:",
          nsub, ncyl, ncos, nonnormal)


def arithmetic():
    # Superset of all possible (d,N) up to 64, including nonfactorable N.
    profiles = residues = cubes = 0
    exceptional = []
    for d in range(1, 65):
        for N in range(1, d**3 + 1):
            if d*d*(d-1) < N < d**3:
                continue
            profiles += 1
            k = isqrt(N)
            M = d * N
            if corrected(k + (k*k != N), 1, M):
                continue
            if N == d**3:
                cubes += 1
            else:
                exceptional.append((d, N))
            check(k*k < N < k*(k+1), d, N)
            # Only q_* > k^2 needs checking. On the selected cut q divides
            # N and exceeds N/2, so q=N. Test the smallest b in each class
            # mod k. The excess over N/k only decreases with b in that class.
            B = ceiling((k*k+1)**3, M)
            check(B > 4*k, d, N, B)
            for b in range(B, B+k):
                residues += 1
                t = ceiling(N*b, k)
                check(k*b <= t <= N*b and corrected(t, b, M), d, N, b, t)
    print("profiles, hard cubes, rounding residues:", profiles, cubes, residues)
    print("hard noncubes under the relaxed chain bound:", exceptional)
    possible = [(d, N) for d, N in exceptional
                if any(a*b*c == N for a, b, c in product(range(1, d+1), repeat=3))]
    print("of these, admitting a chain starting with d:", possible)
    # Negative controls for a missing chain bound or missing column padding.
    check(7**3 == 18*19+1 and not corrected(19, 1, 7*342))
    check(not corrected(5, 1, 54) and corrected(729, 162, 54))


def independent_tests(orders):
    # Enumerate solutions only. A test uses two free entries and their
    # negative sum. Each party sees one entry from each other test.
    triples = [[(a, b, (-a-b) % m) for a in range(m) for b in range(m)] for m in orders]
    positions = [[(i, j-(j>i)) for i in range(4) if i != j] for j in range(4)]
    points = [tuple(tuple(z[i][k] for i, k in side) for side in positions)
              for z in product(*triples)]
    M = prod(orders)
    check(len(set(points)) == len(points) == M*M)
    costs = []
    for i, ((rows, u), (cols, v)) in enumerate(cuts(points)):
        if i >= 4:
            check(u*v == M**3)  # both projections full, hence q=M
            continue
        # One neighbor per projected column, equally many columns per row.
        b, = set(Counter(rows).values())
        check(u == M // orders[i] and v == M*M and b*u == v)
        # Enumerate every row count. At the least legal t one can hit
        # min(sb,t) columns by choosing neighbors first.
        best = min(Fraction(s*t, min(s*b, t))
                   for s in range(1, u+1) for t in [ceiling(v, s)])
        costs.append(best)
    cost = min(costs)
    check(cost**2 <= M and corrected(cost.numerator, cost.denominator, M))
    print(orders, "singleton optima divided by mu:", *costs)


def sharpness():
    # Compare the singleton floor at s=floor(sqrt(q)) against the
    # integer ceiling, and check convergence via a rational lower bound.
    for n in range(1, 200000, 2):
        Q = n*n + 1
        q = Q**3
        L = (2*n**3 + 3*n + 1) // 2
        check(L*(L-1) < q < L*L and L <= Q*Q, n)
        check(4*q - (2*L-1)**2 == 3*n*n + 4, n)
        check(corrected(L, 1, Q**4), n)
        check((n*(2*L-1)+2)**2 > 4*n*n*q, n)  # gap > 1/2 - 1/n
    print("odd n through", n, "verified")


if __name__ == "__main__":
    try:
        for names in [(1, 1, 1, 1), (1, 2, 3, 4), (2, 2, 2, 2),
                      (2, 2, 2, 4), (2, 2, 3, "S3")]:
            small_products(names)
        arithmetic()
        for orders in [(1, 1, 2, 2), (2, 2, 2, 2), (2, 3, 3, 3),
                       (3, 3, 3, 3), (2, 3, 4, 5), (4, 4, 4, 4)]:
            independent_tests(orders)
        sharpness()
    except Exception:
        print("FAIL")
        raise
    print("PASS")
