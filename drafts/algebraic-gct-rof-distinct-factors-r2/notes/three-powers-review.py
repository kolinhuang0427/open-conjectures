"""Independent checks of notes/05. Run under Python 3.10+ from any directory."""
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb
from sys import argv


def check(test, *details):
    if not test:
        raise AssertionError(details)


def split_power(d, p):
    s = 1
    while d % p == 0:
        d //= p
        s *= p
    return s, d


def variables(p, coeffs, bound):
    """All nonempty, normalized variable columns passing the one-variable identity."""
    powers = {}
    for d in range(bound + 1):
        for u in (range(1, p) if d else (0,)):
            poly = tuple(comb(d, k) * pow(u, k, p) % p if k <= d else 0
                         for k in range(bound + 1))
            check(poly not in powers, d, u)
            powers[poly] = (d, u)
    a, b, c = coeffs
    inverse = pow(c, -1, p)
    for f, g in product(powers, repeat=2):
        h = tuple(-(a*x+b*y)*inverse % p for x, y in zip(f, g))
        if h not in powers:
            continue
        col = (powers[f], powers[g], powers[h])
        # Scale the variable so that the first nonzero *base* slope is one.
        if next((u for _, u in col if u), 0) != 1:
            continue
        D, second, third = sorted((d for d, _ in col), reverse=True)
        s, ratio = split_power(D, p)
        ok = (len(set(col)) == 1 or
              (D == second and
               ((ratio == 1 and third in (0, D)) or
                (ratio == 2 and third == s and p != 2))))
        check(ok, p, coeffs, col)
        yield col


def multiply(f, g, p):
    # Exponents occupy 3 bits per coordinate. Used only with degrees <= 6.
    result = {}
    for i, a in f.items():
        for j, b in g.items():
            result[i+j] = (result.get(i+j, 0) + a*b) % p
    return {i: a for i, a in result.items() if a}


@cache
def pairs(p, coeffs, first, second):
    """Admissible edge labels by direct bivariate expansion."""
    choices = []
    for (d, u), (e, v) in zip(first, second):
        row = {}
        check(max(d, e) <= 6)
        for t in (range(p) if d == e > 0 else (1,)):
            f = {0: 1}
            if d == e > 0:
                for _ in range(d):
                    f = multiply(f, {0: 1, 1: u, 8: v, 9: t*u*v}, p)
            else:
                for _ in range(d):
                    f = multiply(f, {0: 1, 1: u}, p)
                for _ in range(e):
                    f = multiply(f, {0: 1, 8: v}, p)
            row[t] = tuple(f.get(i + 8*j, 0) for i in range(1, 7) for j in range(1, 7))
        check(len(set(row.values())) == len(row))
        choices.append(row)
    a, b, c = coeffs
    inv = pow(c, -1, p)
    thirds = {poly: t for t, poly in choices[2].items()}
    valid = []
    for i, f in choices[0].items():
        for j, g in choices[1].items():
            h = tuple(-(a*x + b*y)*inv % p for x, y in zip(f, g))
            if h in thirds:
                valid.append((i, j, thirds[h]))
    return tuple(valid)


def local_tests():
    for p in (3, 5, 7, 11):
        uni = bi = common = split = 0
        for b in range(1, p-1):
            c = (1, b, p-1-b)
            uni += len(list(variables(p, c, 40)))
            cols = list(variables(p, c, 6))
            for x, y in combinations_with_replacement(cols, 2):
                labels = pairs(p, c, x, y)
                bi += len(labels)
                for z in (x, y):
                    if len(set(z)) == 1 and split_power(z[0][0], p)[1] > 1:
                        common += len(labels)
                        for t in labels:
                            check(len(set(t)) == 1, p, c, x, y, t)
                # Two different choices for the rows that square a variable.
                # Test before invoking the cancellation of [x_i^2] in note 05.
                sx = {r for r, (d, _) in enumerate(x) if d == 2}
                sy = {r for r, (d, _) in enumerate(y) if d == 2}
                if len(sx) == len(sy) == 2 and sx != sy:
                    split += 1
                    check(not labels, p, c, x, y, labels)
        print(f'F{p} local: columns={uni}, bivariate={bi}, '
              f'common incidences={common}, incompatible square pairs={split}', flush=True)


@cache
def trees(p, size):
    """Every full-support ROP with constant and linear coefficients one.

    Keys are edge labels. Values hold every coefficient, indexed by support mask.
    Generate by every root partition and gate parameter, checking duplicates.
    """
    if size == 1:
        return {(): (1, 1)}
    result = {}
    nmask = 1 << size
    for left in range(1, nmask-1, 2):
        sides = [tuple(i for i in range(size) if left >> i & 1 == bit) for bit in (1, 0)]
        slots = [[sum(((m >> i) & 1) << j for j, i in enumerate(side))
                  for m in range(nmask)] for side in sides]
        for f, g, t in product(*(trees(p, len(side)).values() for side in sides), range(p)):
            h = tuple(f[i]*g[j]*(t if i and j else 1) % p
                      for i, j in zip(*slots))
            key = tuple(h[(1 << i) | (1 << j)] for i, j in combinations(range(size), 2))
            check(result.setdefault(key, h) == h, p, key, h)
    for h in result.values():
        for deriv in range(nmask):
            for i in range(size):
                bit = 1 << i
                if deriv & bit:
                    continue
                if any(v and m & (deriv | bit) == deriv | bit for m, v in enumerate(h)):
                    check(h[deriv] and h[deriv | bit], p, h, deriv, i)
    return result


@cache
def row_family(p, degs):
    # The product of all bases of a fixed degree is itself a ROP.
    groups = tuple((d, tuple(i for i, k in enumerate(degs) if d == k))
                   for d in sorted(set(degs) - {0}))
    edges = tuple(combinations(range(len(degs)), 2))
    sets = [[0] * p for _ in edges]
    rows = []
    for choice in product(*(trees(p, len(vs)).items() for _, vs in groups)):
        lookup = {}
        for (d, vs), (labels, _) in zip(groups, choice):
            lookup.update(zip(combinations(vs, 2), labels))
        for edge, groups_by_label in zip(edges, sets):
            groups_by_label[lookup.get(edge, 1)] |= 1 << len(rows)
        rows.append(tuple((d, vs, tree) for (d, vs), (_, tree) in zip(groups, choice)))
    return rows, sets


def expand(p, parts, slopes, weight):
    f = {0: weight}
    for d, vs, tree in parts:
        g = {}
        for mask, a in enumerate(tree):
            exp = 0
            for j, i in enumerate(vs):
                if mask >> j & 1:
                    a *= slopes[i]
                    exp += 1 << (3*i)
            if a % p:
                g[exp] = a % p
        for _ in range(d):
            f = multiply(f, g, p)
    return f


def test_profile(p, c, profile):
    """Join on bivariate projections and selected triple coefficients, then expand."""
    constraints = [(k, pairs(p, c, x, y)) for k, (x, y) in enumerate(combinations(profile, 2))]
    if any(not opts for _, opts in constraints):
        return 0, 0
    size = len(profile)
    edges = tuple(combinations(range(size), 2))
    if '--pairs-only' in argv:
        constraints.sort(key=lambda pair: len(pair[1]))
    else:
        constraints.sort(key=lambda pair: (len(pair[1]), edges[pair[0]][1]))
    rows = tuple(zip(*profile))
    families, indices = zip(*(row_family(p, tuple(d for d, _ in row)) for row in rows))
    slopes = tuple(tuple(u for _, u in row) for row in rows)
    options = [tuple(tuple(indices[r][k][t] for r, t in enumerate(triple))
                     for triple in triples) for k, triples in constraints]
    # A completed triangle fixes the three-variable restriction in each row,
    # by the finite tree uniqueness check. Test one mixed coefficient on it.
    tests = [[] for _ in options]
    if size > 3 and '--pairs-only' not in argv:
        order = {edges[key]: i for i, (key, _) in enumerate(constraints)}
        for tri in combinations(range(size), 3):
            finish = max(order[e] for e in combinations(tri, 2))
            tests[finish].append(sum(max(d for d, _ in profile[i]) << (3*i) for i in tri))

    @cache
    def polynomial(r, idx):
        return expand(p, families[r][idx], slopes[r], c[r])

    count = hits = 0

    def walk(k, a, b, d):
        nonlocal count, hits
        if k == len(options):
            masks = (a, b, d)
            check(all(m.bit_count() == 1 for m in masks), profile, masks)
            count += 1
            total = {}
            for r, mask in enumerate(masks):
                for key, value in polynomial(r, mask.bit_length()-1).items():
                    total[key] = (total.get(key, 0) + value) % p
            if any(total.values()) and all(all((key >> (3*i)) & 7 for i in range(size))
                                           for key, value in total.items() if value):
                check(size <= 4, p, c, profile, masks, total)
                hits += 1
            return
        for x, y, z in options[k]:
            if not (a & x and b & y and d & z):
                continue
            left, mid, right = a & x, b & y, d & z
            for key in tests[k]:
                if (polynomial(0, left.bit_length()-1).get(key, 0) +
                    polynomial(1, mid.bit_length()-1).get(key, 0) +
                    polynomial(2, right.bit_length()-1).get(key, 0)) % p:
                    break
            else:
                walk(k+1, left, mid, right)

    walk(0, *((1 << len(fam))-1 for fam in families))
    polynomial.cache_clear()
    return count, hits


def search(p, n, upper, require_squares):
    # For F3 and F5 each nonzero scalar triple summing to zero is a
    # multiple of a permutation of (1,1,-2).
    c = (1, 1, p-2)
    cols = list(variables(p, c, upper))
    cases = joined = hits = 0
    for profile in combinations_with_replacement(cols, n):
        if require_squares and not any(sorted(d for d, _ in col) == [1, 2, 2]
                                       for col in profile):
            continue
        cases += 1
        j, h = test_profile(p, c, profile)
        joined += j
        hits += h
    if n == 4 and not require_squares:
        check(hits, p, n)
    print(f'F{p} n={n}, max={upper}, squares={require_squares}: '
          f'profiles={cases}, joined={joined}, full-support hits={hits}', flush=True)


def characteristic_two():
    # The two-row sharp case over F2, followed by a mixed-power example
    # over the imperfect field F2(t). Encode t,x,y,u,v as five 4-bit slots.
    t, x, y, u, v = (1 << (4*i) for i in range(5))

    def times(*factors):
        result = {0}
        for part in factors:
            new = set()
            for i, j in product(result, part):
                new ^= {i+j}
            result = new
        return result

    check(times({0, x}, {0, y}) ^ {0, x, y} == {x+y})
    total = set()
    for a, b, c in [(set(), set(), {0, 4*t}), ({0}, {0}, {4*t}), ({2*t}, {t}, {0})]:
        first = {0, t+x, y} ^ times(a, {x+y})
        second = {0, u, t+v} ^ times(b, {u+v})
        total ^= times(c, first, first, second, second, second, second)
    check(total == {j*t + 2*x + 2*y + 4*u + 4*v for j in (4, 8)}, total)
    print('F2 two-row and F2(t) mixed Frobenius witnesses checked', flush=True)


def main():
    characteristic_two()
    for p in (2, 3, 5):
        print(f'F{p} normalized trees on 5 variables: {len(trees(p, 5))}', flush=True)
    local_tests()
    search(3, 4, 1, False)
    search(3, 5, 3, False)
    for n in (3, 4, 5):
        search(5, n, 2, True)
    print('PASS')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        print('FAIL', flush=True)
        raise
