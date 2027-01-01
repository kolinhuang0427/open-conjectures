"""Finite checks of the deletion and three-group arguments in 15."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product


def check_deletions(n):
    # Low bits indicate variables. Upper bits are the edges whose pair label is 0.
    # These are the commutator edges of normalized strong binary ROPs.
    full = (1 << n) - 1
    vars_ = [1 << i for i in range(n)]
    pairs = {(a, b): 1 << (n+i) for i, (a,b) in enumerate(combinations(vars_, 2))}
    pairs.update({(b, a): e for (a, b), e in list(pairs.items())})
    masks = {s: s | sum(e for (a, b), e in pairs.items() if a < b and a & s and b & s)
             for s in range(1 << n)}
    keep = [masks[full ^ a] for a in vars_]

    @cache
    def polys(s):
        if not s & (s-1):
            return {s}
        bit = s & -s
        out = set()
        left = (s-1) & s
        while left:
            if left & bit:
                right = s ^ left
                cross = masks[s] ^ masks[left] ^ masks[right]
                for u, v in product(polys(left), polys(right)):
                    out.add(u | v)
                    out.add(u | v | cross)
            left = (left-1) & s
        return out

    @cache
    def components(g):
        result = []
        todo = g & full
        while todo:
            seen = 0
            fringe = todo & -todo
            while fringe:
                b = fringe & -fringe
                todo ^= b
                seen |= b
                fringe ^= b
                for a in vars_:
                    if todo & a and g & pairs[a,b]:
                        fringe |= a
            result.append(g & masks[seen])
        return tuple(result)

    @cache
    def divisors(g):
        ds = [0]
        for h in components(g):
            ds.extend([x | h for x in ds])
        return frozenset(ds)

    all_p = set().union(*(polys(s) for s in range(1 << n)))
    irreducibles = [p for p in all_p if len(components(p)) == 1]
    first = defaultdict(list)
    for p in irreducibles:
        first[p & keep[0]].append(p)
    hits = bad = 0
    for q in all_p:
        cand = [p for s in divisors(q & keep[0]) for p in first[s]]
        for mask in keep[1:]:
            choices = divisors(q & mask)
            cand = [p for p in cand if (p & mask) in choices]
            if not cand:
                break
        hits += len(cand)
        bad += sum(p not in components(q) for p in cand)
    print("n, strong Q, irreducible P, deletion pairs, bad:", n, len(all_p), len(irreducibles), hits, bad,
          flush=True)
    if n >= 6:
        assert bad == 0


def check_triangle(d, modulus):
    # Polynomial basis over the binary field, modulus supplied including the top bit.
    def mul(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a & (1 << d):
                a ^= modulus
        return result

    nonzero = range(1, 1 << d)
    inv = {a: next(b for b in nonzero if mul(a,b) == 1) for a in nonzero}
    count = 0
    for t, colors in product(combinations(nonzero, 3), product((0, 1), repeat=3)):
        c_labels, d_labels = [], []
        for (a,b), color in zip(combinations(t, 2), colors):
            c_labels.append(a ^ b if color else 0)
            d_labels.append(inv[a] ^ inv[b] if not color else 0)
        assert max(len(set(c_labels)), len(set(d_labels))) == 3
        count += 1
    print("field size, triangles ruled out:", 1 << d, count)


if __name__ == "__main__":
    for n in range(3, 8):
        check_deletions(n)
    for d, modulus in [(2, 7), (3, 11), (4, 19), (5, 37)]:
        check_triangle(d, modulus)
