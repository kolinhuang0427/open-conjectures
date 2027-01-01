"""Independent exact checks of note 06. Standard library only, run with python3."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, product


def require(test, witness):
    if not test:
        raise AssertionError(witness)


def thresholds():
    # A feasible tuple has at most one entry for m in {2,3}.
    for m, bound in [(2, 4), (3, 6)]:
        candidates = []
        for b in range(2, m + 1):
            t = 0
            while b ** (t + 1) <= (2 * b) ** (2 * (b - 1)):
                t += 1
            candidates.append(t)
        require(max(candidates) == bound, (m, candidates))
    print("R(2,2)=4, R(3,2)=6")


def hypergraph():
    # A pair can be disconnected iff some cut separating it crosses <=2 edges.
    triples = list(product([0, 1], [2, 3], [4, 5]))
    cuts = []
    for mask in range(1, 32):  # sixth vertex on side zero
        side = [(mask >> i) & 1 for i in range(6)]
        split = sum((side[i] ^ side[j]) << bit
                    for bit, (i, j) in enumerate(combinations(range(6), 2)))
        crosses = [0 < sum(side[i] for i in triple) < 3 for triple in triples]
        cuts.append((split, crosses))
    for size, expected in [(4, (330, 102)), (5, (792, 0))]:
        total = ok = 0
        for edges in combinations_with_replacement(range(8), size):
            total += 1
            covered = 0
            for split, crosses in cuts:
                if sum(crosses[e] for e in edges) <= 2:
                    covered |= split
            ok += covered == (1 << 15) - 1
        require((total, ok) == expected, (size, total, ok))
        print(f"{size} edges: {ok}/{total} separable")


def wronskians():
    # All rows normalized at 0, coefficients (1,b,-1-b) up to common scale.
    # Each univariate factor is 1+a*x. Multiplicities are integer counts.
    for p in (2, 3, 5, 7):
        rows = {(1,) + (0,) * 8: ()}
        for d in range(1, 9):
            for factors in combinations_with_replacement(range(1, p), d):
                if len(set(factors)) > 2:
                    continue
                poly = [1] + [0] * 8
                for a in factors:
                    for i in range(d, 0, -1):
                        poly[i] = (poly[i] + a * poly[i - 1]) % p
                require(tuple(poly) not in rows, (p, factors))
                rows[tuple(poly)] = factors
        active, inactive = Counter(), Counter()
        for A, B in combinations(rows, 2):
            if set(rows[A]).intersection(rows[B]):
                continue
            for b in range(1, p - 1):
                inv = pow(1 + b, -1, p)
                C = tuple((u + b * v) * inv % p for u, v in zip(A, B))
                if C not in rows:
                    continue
                factors = rows[A] + rows[B] + rows[C]
                counts = Counter(factors)
                require(len(counts) == sum(len(set(rows[R])) for R in (A, B, C)),
                        (p, rows[A], rows[B], rows[C]))
                height = max(len(rows[R]) for R in (A, B, C))
                # Compute A'B-AB' coefficient by coefficient.
                W = [0] * 16
                for i, u in enumerate(A):
                    for j, v in enumerate(B):
                        if i + j:
                            W[i+j-1] += (i-j)*u*v
                deg = max((i for i, c in enumerate(W) if c % p), default=-1)
                if any(e % p for e in counts.values()):
                    require(len(factors)-len(counts) <= deg <= len(factors)-height-1,
                            (p, A, B, C, deg))
                    require(height <= 5, (p, A, B, C))
                    active[height] += 1
                else:
                    require(deg == -1, (p, A, B, C, deg))
                    inactive[height] += 1
        # Each unordered identity is found once per choice of the omitted row.
        require(all(n % 3 == 0 for n in (*active.values(), *inactive.values())), p)
        by_height = lambda c: {h: c[h] // 3 for h in sorted(c)}
        print(f"F{p} univariate active {by_height(active)}, inactive {by_height(inactive)}")


# Formal F3 polynomials stored as sorted sparse coefficient tuples.
def norm(d):
    return tuple(sorted((m, c % 3) for m, c in d.items() if c % 3))


def multiply(P, Q):
    terms = Counter()
    for m, a in P:
        for u, b in Q:
            terms[tuple(i+j for i, j in zip(m, u))] += a*b
    return norm(terms)


def identities(polys):
    lookup = {P: i for i, P in enumerate(polys)}
    require(len(lookup) == len(polys), "unexpected equal products")
    for i, j in combinations(range(len(polys)), 2):
        terms = Counter(dict(polys[i]))
        terms.update(dict(polys[j]))
        k = lookup.get(norm({m: -v for m, v in terms.items()}), -1)
        if k > j:
            yield (i, j, k)


@cache
def factors_on(mask):
    # Represent Q-1 by (set of variables as bitmask, coefficient) pairs.
    # Generate every split U+V+c*U*V with disjoint supports and c in {0,2}.
    if mask.bit_count() == 1:
        return {((mask, 1),), ((mask, 2),)}
    factors = set()
    for left in range(1, mask):
        right = left ^ mask
        if left & right or left >= right:
            continue
        for U, V in product(factors_on(left), factors_on(right)):
            factors.add(tuple(sorted(U + V)))
            cross = tuple((i | j, 2*a*b % 3) for i, a in U for j, b in V)
            factors.add(tuple(sorted(U + V + cross)))
    return factors


def expand(f, n):
    return tuple(sorted((tuple((mask >> i) & 1 for i in range(n)), coeff)
                        for mask, coeff in ((0, 1),) + f))


def bivariate():
    bases = sorted(expand(f, 2) for f in factors_on(3))
    require(len(bases) == 8, len(bases))
    products, weights = [], []
    for d in range(6):
        for w in combinations_with_replacement(range(8), d):
            if len(set(w)) > 2:
                continue
            P = (((0, 0), 1),)
            for a in w:
                P = multiply(P, bases[a])
            products.append(P)
            weights.append(Counter(w))
    require(len(products) == 321, len(products))
    reduced, counts = Counter(), Counter()
    for i, j, k in identities(products):
        A, B, C = weights[i], weights[j], weights[k]
        common = A & B & C
        ds = tuple(sorted(((row-common).total() for row in (A, B, C)), reverse=True))
        reduced[ds] += 1
        counts[common.total()] += 1
    require(reduced == Counter({(1,1,0): 78, (2,2,1): 28, (3,3,0): 36}), reduced)
    print("Bivariate products", len(products), "identities", reduced.total(),
          "reduced degrees", dict(reduced), "gcd degrees", dict(counts))
    def linear(a, b, c=0):
        return norm({(0, 0): 1, (1, 0): a, (0, 1): b, (1, 1): c})
    Q = linear(1, 1)
    example = [multiply(Q,Q), multiply(linear(1,-1), linear(-1,1)), linear(1,1,-1)]
    require(all(P in products for P in example) and list(identities(example)) == [(0,1,2)],
            example)


def projections(n):
    # Classify unordered pairs of full factors by their unordered deletions.
    # For n=3 these are pair projections. For n=4 they are triple projections.
    fs = sorted(factors_on((1 << n) - 1))
    require(len(fs) == {3: 64, 4: 832}[n], (n, len(fs)))
    labels = {tuple(term for term in f if term[0].bit_count() <= 2) for f in fs}
    require(len(labels) == len(fs), (n, "pair determination"))
    for f in fs:
        d = dict(f)
        for i, j, k in combinations([1 << h for h in range(n)], 3):
            triangle = all(u in d for u in [i|j, j|k, k|i])
            require(d.get(i|j|k, 0) == triangle * d[i]*d[j]*d[k] % 3, f)
    proj = []
    for i in range(n):
        ids = {q: h for h, q in enumerate(sorted(factors_on(((1 << n)-1) ^ (1 << i))))}
        proj.append([ids[tuple(t for t in f if not t[0] & (1 << i))] for f in fs])
    groups = defaultdict(list)
    for i, j in combinations_with_replacement(range(len(fs)), 2):
        key = tuple((min(row[i],row[j]),max(row[i],row[j])) for row in proj)
        groups[key].append((i, j))
    sizes = Counter(map(len, groups.values()))
    print(f"n={n} factors {len(fs)}, pairs {sum(map(len, groups.values()))}, "
          f"deletion fibers by size {dict(sorted(sizes.items()))}")
    if n == 4:
        require(max(sizes) <= 2, sizes)
        return
    for group in groups.values():
        if len(group) < 3:
            continue
        polys = [multiply(expand(fs[i], n), expand(fs[j], n)) for i,j in group]
        squares = [multiply(P,P) for P in polys]
        for e, family in [(1, polys), (2, squares), (3, [multiply(P,Q) for P,Q in zip(polys,squares)])]:
            require(not list(identities(family)), (group,e))


def boundaries():
    # Repeated rows and empty products are permitted. F3 arithmetic throughout.
    def add(*polys):
        total = Counter()
        for P in polys:
            total.update(dict(P))
        return norm(total)

    x = expand(((1, 1),), 2)
    y = expand(((2, 1),), 2)
    z = expand(((1, 2), (2, 2)), 2)
    require(add(multiply(x, y), z, expand((), 2)) == (((1, 1), 1),), "partial support")

    def L(*pairs):
        f = tuple(sorted([(1 << i, 1) for i in range(4)] + [(ij, 2) for ij in pairs]))
        require(f in factors_on(15), f)
        return expand(f, 4)

    A = multiply(L(), L(3, 12))
    B = multiply(L(3), L(12))
    require(add(A, B, B) == (((1, 1, 1, 1), 2),), "four dividing variables")
    A3, B3 = multiply(A, multiply(A, A)), multiply(B, multiply(B, B))
    require(add(A3, B3, B3) == (((3, 3, 3, 3), 2),), "Frobenius boundary")
    print("Verified partial-support example and four-variable equality for D=2,6")


if __name__ == "__main__":
    try:
        thresholds()
        hypergraph()
        wronskians()
        bivariate()
        projections(3)
        projections(4)
        boundaries()
    except AssertionError:
        print("FAIL")
        raise
    print("PASS")
