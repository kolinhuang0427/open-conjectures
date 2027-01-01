"""Owner search for primitive F3 identities of three rows with full-support factors."""
from collections import Counter
from functools import cache
from itertools import combinations as choose, combinations_with_replacement as cwr, product


def partitions(d):
    return [(d,)] + [(i, d-i) for i in range(1, d//2+1)] if d else [()]


def patterns():
    # Wronskian bound, modulo interchanging the two ordered high rows.
    for D in range(1, 6):
        for a, b in cwr(partitions(D), 2):
            for c in partitions(D-1):
                if sum(h % 3 != 0 for h in a+b+c) >= D+1:
                    yield a, b, c


def offsets(pattern):
    offset = 0
    for row in pattern:
        yield offset, row
        offset += len(row)


def vertices(pattern):
    # A 1 bit means positive slope. Order the excess signs as +1,-1.
    length = sum(map(len, pattern))
    out = []
    for x in range(1 << length):
        a, b, c = [sum(v * ((x >> (offset+r)) & 1) for r, v in enumerate(row))
                   for offset, row in offsets(pattern)]
        if a == c+1 and b == c:
            out.append(x)
    return out


@cache
def edges(n):
    return tuple(choose(range(n), 2))


@cache
def factor(n, slopes, labels):
    """Coefficients encoded by exponents in base six, normalized linear signs."""
    # For n <= 4, the labeled graph is a cograph iff not itself P4.
    if n == 4 and labels.bit_count() == 3:
        degrees = [0]*4
        for e, (u, v) in enumerate(edges(n)):
            if labels >> e & 1:
                degrees[u] += 1
                degrees[v] += 1
        if sorted(degrees) == [1, 1, 2, 2]:
            return None
    out = []
    for mask in range(1 << n):
        if all(labels >> e & 1 for e, (u, v) in enumerate(edges(n))
               if (mask >> u & 1) and (mask >> v & 1)):
            # Contribution of a clique S is (-1)^(|S|-1) times its linear slopes.
            v = (-1)**(1 + (mask & slopes).bit_count()) if mask else 1
            out.append((sum(6**j for j in range(n) if mask >> j & 1), v))
    return tuple(out)


def slots(pattern, xs, ys):
    length = sum(map(len, pattern))
    return tuple((sum(((x >> r) & 1) << j for j, x in enumerate(xs)),
                  sum(((y >> r) & 1) << e for e, y in enumerate(ys)))
                 for r in range(length))


def mult(a, b):
    out = Counter()
    for e1, v1 in a:
        for e2, v2 in b:
            out[e1+e2] += v1*v2
    return tuple((e, v % 3) for e, v in out.items() if v % 3)


@cache
def row_poly(n, row, sigs):
    row_value = ((0, 1),)
    for sig, exponent in zip(sigs, row):
        fs = factor(n, *sig)
        if fs is None:
            return None
        for _ in range(exponent):
            row_value = mult(row_value, fs)
    return row_value


def zero(pattern, xs, ys):
    sigs = slots(pattern, xs, ys)
    out = Counter()
    for offset, row in offsets(pattern):
        value = row_poly(len(xs), row, sigs[offset:offset+len(row)])
        if value is None:
            return False
        for e, v in value:
            out[e] += v
    return all(v % 3 == 0 for v in out.values())


def gcd(pattern, xs, ys):
    sigs = slots(pattern, xs, ys)
    rows = [set(sigs[offset:offset+len(row)]) for offset, row in offsets(pattern)]
    return set.intersection(*rows)


def sub(xs, ys, keep):
    lookup = dict(zip(edges(len(xs)), ys))
    return tuple(xs[j] for j in keep), tuple(lookup[e] for e in choose(keep, 2))


def pair_table(pattern, vs):
    table = {}
    for x, y in product(vs, repeat=2):
        labels = [e for e in range(1 << sum(map(len, pattern)))
                  if zero(pattern, (x, y), (e,))]
        table[x, y] = labels
    return table


def check_extension(pattern, vs, pairs, xs, ys):
    """Constrain the edge colors using one fixed primitive seed and outside vertices."""
    lookup = dict(zip(edges(len(xs)), ys))
    forced = {}
    def record(x, y, z):
        key = tuple(sorted((x, y)))
        if x == y:
            assert z == 0
        assert forced.setdefault(key, z) == z

    for (i, j), e in lookup.items():
        record(xs[i], xs[j], e)
    additions = []
    for x in vs:
        for ex in product(*(pairs[x, y] for y in xs)):
            if not all(zero(pattern, (x, xs[i], xs[j]), (ex[i], ex[j], e))
                       for (i, j), e in lookup.items()):
                continue
            additions.append((x, ex))
            for y, e in zip(xs, ex):
                record(x, y, e)
    compatible = []
    for (x, ex), (y, ey) in cwr(additions, 2):
        for z in pairs[x, y]:
            if all(zero(pattern, (x, y, u), (z, e1, e2)) for u, e1, e2 in zip(xs, ex, ey)):
                record(x, y, z)
                compatible.append((x, y, z))
    print("seed", pattern, xs, ys, "outside types", [a[0] for a in additions],
          "outside pairs", len(compatible))
    return len(compatible)


def main():
    counts = Counter()
    for p in patterns():
        vs = vertices(p)
        if not vs:
            continue
        assert len(vs) <= 4
        pairs = pair_table(p, vs)
        for n in range(1, 5):
            for xs in cwr(vs, n):
                for ys in product(*(pairs[edge] for edge in choose(xs, 2))):
                    counts[n, "possible"] += 1
                    if gcd(p, xs, ys):
                        continue
                    counts[n, "primitive"] += 1
                    if n > 1 and not all(gcd(p, *sub(xs, ys, keep)) for keep in choose(range(n), n-1)):
                        continue
                    counts[n, "minimal"] += 1
                    if zero(p, xs, ys):
                        counts[n, "identity"] += 1
                        counts[n, "pairs"] += check_extension(p, vs, pairs, xs, ys)
    wanted = [(19, 1, 1, 1, 1), (56, 4, 3, 3, 23),
              (359, 119, 88, 2, 12), (6804, 4542, 24, 0, 0)]
    for n in range(1, 5):
        values = tuple(counts[n, k] for k in ("possible", "primitive", "minimal", "identity", "pairs"))
        print("n, possible, primitive, minimal, identity, pairs", n, values)
        assert values == wanted[n-1]


if __name__ == "__main__":
    main()
