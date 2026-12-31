"""Independent integer checks for the two-layer side results. Uses only Python 3."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def check(test, detail):
    if not test:
        raise AssertionError(detail)


def blocky(rows):
    # Row supports, represented by bits, must be equal or disjoint.
    return all(x == y or not x & y for x, y in combinations(rows, 2))


def test_exact(scale):
    # Store each entry times scale. Enumerate possible pairs of length-three rows.
    values = range(-4, 5)
    rows = list(product(values, repeat=3))
    support = {x: sum(1 << j for j, t in enumerate(x) if t) for x in rows}

    def same_layer(x, y):
        # For overlapping rows the supports agree and the rows are proportional.
        if not support[x] & support[y]:
            return True
        i = next(j for j, t in enumerate(x) if t)
        return (support[x] == support[y] and
                all(a * y[i] == b * x[i] for a, b in zip(x, y)))

    compatible = {x: {y for y in rows if same_layer(x, y)} for x in rows}
    cells = [(a, b) for a in values for b in values if a + b in (0, scale)]
    legal = {x: set() for x in rows}
    for triple in product(cells, repeat=3):
        x, y = zip(*triple)
        legal[x].add(y)
    # Enumerate triples sorted up to simultaneous row permutation.
    adj = {(x, y): {(u, v) for u in compatible[x] for v in compatible[y] & legal[u]
                    if (x, y) <= (u, v)} for x in rows for y in legal[x]}
    count = Counter()
    witness = None
    for r, next_rows in adj.items():
        for s in next_rows:
            for t in next_rows & adj[s]:
                triple = r, s, t
                weight = (0, 1, 3, 6)[len(set(triple))]
                count["tested"] += weight
                a, b = zip(*triple)
                overlap = [support[x] & support[y] for x, y in triple]
                check(blocky(overlap), triple)
                x = sum(a, ())
                y = sum(b, ())
                p = [int(v > 0) for v in x]
                q = [int(v > 0) for v in y]
                target = [(u + v) // scale for u, v in zip(x, y)]

                def mask(z):
                    return tuple(z[3*i] + 2*z[3*i+1] + 4*z[3*i+2] for i in range(3))

                def excess():
                    return [u + v - m for u, v, m in zip(p, q, target)]

                if not blocky(mask(excess())):
                    count["raw excess fails"] += weight
                    if witness is None:
                        witness = a, b
                revised = False
                for cols in set(overlap) - {0}:
                    indices = [3*i+j for i in range(3) if overlap[i] == cols
                               for j in range(3) if cols & (1 << j)]
                    if len({x[k] for k in indices}) > 1 and len({y[k] for k in indices}) > 1:
                        revised = True
                        # Singly covered cells already have the correct signs.
                        for k in indices:
                            p[k], q[k] = 1, 0
                if revised:
                    count["both vary"] += weight
                d = excess()
                check(set(d) <= {0, 1} and all(blocky(mask(z)) for z in (p, q, d)), triple)
    expected = {2: (1003024, 596016, 0), 3: (794379, 469680, 4320)}
    check((count["tested"], count["both vary"], count["raw excess fails"]) == expected[scale], count)
    print(f"3x3 ordered exact pairs, denominator {scale}", dict(count))
    print("First raw-excess obstruction, scaled entries", witness)


def test_fields():
    for p in (2, 3, 5, 7):
        # In 2x2 the only additional constraint for a blocky support
        # is that a full support have zero determinant.
        layers = [z for z in product(range(p), repeat=4)
                  if z.count(0) >= 2 or (0 not in z and (z[0]*z[3]-z[1]*z[2]) % p == 0)]
        for x, y in product(layers, repeat=2):
            m = [int((u + v) % p != 0) for u, v in zip(x, y)]
            both = [int(u != 0 and v != 0) for u, v in zip(x, y)]
            cancel = [d * (1 - e) for d, e in zip(both, m)]
            check(sum(both) != 3 and sum(cancel) != 3, (p, x, y))
            check(all((u != 0) + (v != 0) - d - c == e
                      for u, v, d, c, e in zip(x, y, both, cancel, m)), (p, x, y))
        print(f"F_{p} 2x2 ordered pairs", len(layers)**2)


def splits(rows):
    # All exact two-colour partitions. The recursion prunes rows violating
    # the blocky condition in either colour. Colours remain distinguished.
    def extend(i, left, right):
        if i == len(rows):
            return 1
        count = 0
        x = rows[i]
        while True:
            y = rows[i] ^ x
            if all(x == z or not x & z for z in left) and all(y == z or not y & z for z in right):
                count += extend(i+1, left + (x,), right + (y,))
            if x == 0:
                return count
            x = (x - 1) & rows[i]
    return extend(0, (), ())


def test_witness():
    for n, trimmed in [(n, False) for n in range(3, 8)] + [(5, True)]:
        vertices = list(product((0, 1), range(n)))
        if trimmed:
            vertices = vertices[:n+1]
        rows = []
        for a, i in vertices:
            vals = [(a == b) - (-1)**(a+b)*(i == j) for b, j in vertices]
            check(all(v == ((i == j) ^ (a == b)) for v, (b, j) in zip(vals, vertices)), vals)
            rows.append(sum(v << j for j, v in enumerate(vals)))
        full = (1 << len(vertices)) - 1
        # A blocky superset must identify any two overlapping rows.
        forced = rows.copy()
        for _ in rows:
            for i, j in combinations(range(len(rows)), 2):
                if forced[i] & forced[j]:
                    forced[i] = forced[j] = forced[i] | forced[j]
        check(all(r == full for r in forced), rows)
        check(not blocky(rows) and not blocky([full ^ r for r in rows]), rows)
        counts = splits([r & ((1 << n)-1) for r in rows[:n]]), splits(rows)
        check((counts == (0, 0)) if n >= 5 else min(counts) > 0, (n, counts))
        print(f"n={n} size={len(rows)} disjoint partitions (restriction, full)", counts)


def test_support_spectrum():
    # Verify each eigenvector directly without numerical singular values.
    for q in range(1, 7):
        points = list(product(range(1, q+1), repeat=3))
        neighbours = [[j for j, (u, v, w) in enumerate(points)
                       if w*(a == u) != c*(b == v)] for a, b, c in points]
        basis = [[1]*q] + [[int(i == j) - int(i == q) for i in range(1, q+1)]
                           for j in range(1, q)]
        nuclear = 0
        for i, j, k in product(range(q), repeat=3):
            vec = [basis[i][a-1]*basis[j][b-1]*basis[k][c-1] for a, b, c in points]
            ev = -1 if k else (q*q*((i == 0) + (j == 0)) - q - 1)
            check(all(sum(vec[l] for l in row) == ev*v for v, row in zip(vec, neighbours)),
                  (q, i, j, k))
            nuclear += abs(ev)
        check(nuclear == 4*q**3 - 4*q*q - 2*q + 2, q)
        print(f"q={q} normalized support nuclear norm", Fraction(nuclear, q**3))


def test_incidence():
    for q in (*range(1, 9), 100, 101):
        # Group lines through each point, recording ordered pairs of distinct
        # lines. For large q, sum degree counts via slope intervals.
        q2 = q*q
        degrees = Counter()
        for x in range(1, q+1):
            for y in range(1, 2*q2+1):
                lo = max(1, -((q2-y)//x))
                hi = min(q, (y-1)//x)
                degrees[max(0, hi-lo+1)] += 1
        check(sum(degrees.values()) == 2*q**3 and max(degrees) <= q, q)
        total = sum(d*f for d, f in degrees.items())
        fourth = q**5 + sum(d*(d-1)*f for d, f in degrees.items())
        check(total == q**4 and fourth < 2*q**5, q)
        if q >= 100:
            check(total**3 > 25 * (2*q**6) * fourth, q)
        if q <= 8:
            rows = [{(x, a*x+b) for x in range(1, q+1)}
                    for a, b in product(range(1, q+1), range(1, q2+1))]
            check(all(len(r) == q and max(y for _, y in r) <= 2*q2 for r in rows), q)
            check(sum(len(r & s)**2 for r, s in product(rows, repeat=2)) == fourth, q)
        print(f"q={q} incidence moments", total, fourth)


if __name__ == "__main__":
    try:
        test_fields()
        test_witness()
        test_support_spectrum()
        test_incidence()
        test_exact(2)
        test_exact(3)
    except AssertionError as exc:
        print("FAIL", exc)
        raise
    print("PASS")
