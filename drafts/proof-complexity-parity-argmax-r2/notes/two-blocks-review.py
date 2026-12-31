"""Independent finite checks for two-blocks.md. Uses only the standard library."""
from itertools import combinations, product


def graphs(k):
    """Yield cell masks with the prescribed alternative response XOR."""
    q = 1 << k
    V = range(q)
    for a in V:
        for i, j in combinations(range(k), 2):
            for b, c in product(V, repeat=2):
                if b & c or (b.bit_count() % 2 and c.bit_count() % 2):
                    continue
                # Empty moves include both the constant and one-switch graphs.
                cells = [(a ^ (b if y >> i & 1 else 0) ^
                          (c if y >> j & 1 else 0), y) for y in V]
                yield sum(1 << (x*q+y) for x, y in cells), 1
                yield sum(1 << (y*q+x) for x, y in cells), 2
        yield sum(1 << ((a ^ y)*q+y) for y in V), 3


def cancellations(k):
    """Evaluate the original 0/1 score basis, including arbitrary offsets."""
    q = 1 << k
    rows = range(q*q)
    parity = [i.bit_count() % 2 for i in range(q)]
    targets = [(parity[x] << 1) | parity[y] for x, y in product(range(q), repeat=2)]
    # For output monomial J, input monomial I=0 includes the pure output term.
    # The pure input terms vanish individually in every row comparison.
    basis = {}
    for flip in (1, 2, 3):
        terms = []
        for J in (1, 2, 3):
            good = sum(1 << r for r in rows if targets[r] & J == J)
            alt = sum(1 << r for r in rows if (targets[r] ^ flip) & J == J)
            for I in rows:
                if I and I.bit_count() + J.bit_count() > k:
                    continue
                coeff = sum(1 << r for r in rows if r & I == I)
                terms.append((good & coeff, alt & coeff))
        basis[flip] = terms
    cases = set(graphs(k))
    for g, flip in cases:
        if g.bit_count() != q or any((g & a).bit_count() != (g & b).bit_count()
                                     for a, b in basis[flip]):
            raise AssertionError(("score cancellation", k, g, flip))
    configs = {g for g, _ in cases}
    print(f"k={k} distinct graphs={len(configs)} graph/flip checks={len(cases)}")
    return configs


def disjoint_pairs(k):
    return [(a, b) for a, b in combinations(range(1, 1 << k), 2) if not a & b]


def residual_arrays(k, configs):
    """Enumerate after normalization and the two-hole count, before graph 3 or 4."""
    q = 1 << k
    V = range(1, q)
    count = 0
    for choices in product([(0,)] + disjoint_pairs(k), repeat=q-2):
        # The full row is necessarily inactive.
        row_holes = choices + ((0,),)
        if row_holes.count((0,)) < 2:
            continue
        cols = [[] for _ in range(q)]
        for x, holes in zip(V, row_holes):
            for y in holes:
                cols[y].append(x)
        if any(c and (len(c) != 2 or c[0] & c[1]) for c in cols[1:]):
            continue
        count += 1
        holes = sum(1 << (x*q+y) for y, c in enumerate(cols) for x in c or [0])
        if holes.bit_count() != 2*q-2 or all(holes & g for g in configs):
            raise AssertionError(("residual array", k, holes))
    print(f"k={k} normalized arrays={count} survivors=0")


def coverage(k):
    """Check all incidences and capacities with t fixed by bit symmetry."""
    q = 1 << k
    e = 1
    U = set(range(q)) if k % 2 else set(range(1, q, 2))
    w = q-1 if k % 2 else q-2
    used = set()
    for r in U:
        b, c = e ^ r, w ^ e ^ r
        if b & c or (b.bit_count() % 2 and c.bit_count() % 2):
            raise AssertionError(("bad moves", k, b, c))
        for tag, row in (("10", e ^ b), ("01", e ^ c)):
            if row not in U or (tag, row) in used:
                raise AssertionError(("duplicate or outside U", k, tag, row))
            used.add((tag, row))
    cap = max(int(a in U) + int(b in U) for a, b in disjoint_pairs(k))
    if (q//2)*cap != len(U) or int(0 in U) >= cap:
        raise AssertionError(("capacity", k, cap))
    print(f"k={k} requirements={len(U)} distinct tagged rows={len(used)} cap={cap}")


def separates(P, Q, bits):
    # Every cross pair from P must differ on at least one membership bit of Q.
    return all(any(bool(i & z) != bool(j & z) for z in Q)
               for i in bits[P[0]] for j in bits[P[1]])


def support_families(k):
    """Enumerate every compatible family on k labelled bits, ignoring input labels."""
    bits = {m: [1 << j for j in range(k) if m >> j & 1] for m in range(1, 1 << k)}
    pairs = disjoint_pairs(k)
    later = {p: set() for p in pairs}
    for P, Q in combinations(pairs, 2):
        if set(P).isdisjoint(Q) and separates(P, Q, bits) and separates(Q, P, bits):
            later[P].add(Q)
    counts = [0] * (k+1)

    def visit(family, candidates, union):
        for P in candidates:
            a, b = P
            if family and not (family[0][0] & a):
                a, b = b, a
            for x, y in family:
                if (x & b or y & a or not
                    ((a & x == a and b & y == y) or (a & x == x and b & y == b))):
                    raise AssertionError(("orientation", k, family, P))
            n = len(family)+1
            new_union = union | a | b
            if 2*n > new_union.bit_count():
                raise AssertionError(("chain length", k, family, P))
            counts[n] += 1
            visit(family + [(a, b)], candidates & later[P], new_union)

    visit([], set(pairs), 0)
    print(f"k={k} compatible families by size 1..{k-1}={counts[1:k]}")


if __name__ == "__main__":
    try:
        for k in range(2, 5):
            configs = cancellations(k)
            if k < 4:
                residual_arrays(k, configs)
        for k in range(3, 11):
            coverage(k)
        for k in range(3, 8):
            support_families(k)
    except Exception:
        print("FAIL")
        raise
    print("PASS")
