"""Finite checks of the owner's auxiliary reductions, not an independent checker."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def separable(active):
    """Dropping two differently labeled deletions can separate each vertex pair."""
    pairs = set(combinations(range(6), 2))
    for omit in combinations(range(len(active)), 2):
        blocks = [{i} for i in range(6)]
        for idx, links in enumerate(active):
            if idx in omit:
                continue
            for edge in links:
                joined = set().union(*(blocks[v] for v in edge))
                for v in joined:
                    blocks[v] = joined
        pairs = {(u, v) for u, v in pairs if v in blocks[u]}
    return not pairs


def hgraph():
    triples = [((a, 2+b, 4+c),) for a, b, c in product(range(2), repeat=3)]
    cases = [(4, 0, 102), (5, 0, 0), (4, 1, 0), (4, 2, 0)]
    for q, h, wanted in cases:
        all_sets = list(combinations_with_replacement(triples, q))
        # In each of h good deletions both marked rows lose the distinction.
        merging = (((0, 1), (2, 3)),) * h
        n = sum(separable(edges + merging) for edges in all_sets)
        print("bad, merging, separable, total:", q, h, n, len(all_sets))
        assert n == wanted


def partitions(d):
    if d == 0:
        return [()]
    return [(d,)] + [(i, d-i) for i in range(1, d//2+1)]


def wronskian(p):
    """Candidate slot-exponent profiles, unordered high pair."""
    def nonzero(i):
        return bool(i % p) if p else bool(i)

    result = Counter()
    for D in range(1, 7):
        for a, b in combinations_with_replacement(partitions(D), 2):
            for d in range(D+1):
                for c in partitions(d):
                    slots = a+b+c
                    live = sum(map(nonzero, slots))
                    if D <= live - 1 - (not nonzero(D-d)):
                        result[D] += 1
                        assert D <= 5 and (p != 2 or D <= 4)
                        if p >= 5:
                            assert live == len(slots)
    counts = [result[i] for i in range(1, 7)]
    print("characteristic, degree profile counts:", p, counts)
    return counts


def add(a, b, weight=1):
    result = Counter(a)
    for x, y in b.items():
        result[x] += y*weight
    return {x: y for x, y in result.items() if y}


def mul(a, b):
    result = Counter()
    for x, y in a.items():
        for u, v in b.items():
            result[tuple(sorted(x+u))] += y*v
    return {x: y for x, y in result.items() if y}


def strong_witness():
    def q(a, b):
        return add(mul({(): 1, (1,): 1, (2,): 1, (1, 2): a},
                       {(): 1, (3,): 1, (4,): 1, (3, 4): b}), {(5,): 1})

    diff = add(mul(q(0, 0), q(1, 1)), mul(q(0, 1), q(1, 0)), -1)
    assert diff == {(1, 2, 3, 4, 5): 1}
    print("integer strong witness:", diff)


if __name__ == "__main__":
    hgraph()
    assert wronskian(0) == [2, 10, 11, 25, 12, 0]
    assert wronskian(2) == [2, 6, 3, 5, 0, 0]
    assert wronskian(3) == [2, 10, 5, 8, 2, 0]
    assert wronskian(5) == wronskian(7)
    strong_witness()
