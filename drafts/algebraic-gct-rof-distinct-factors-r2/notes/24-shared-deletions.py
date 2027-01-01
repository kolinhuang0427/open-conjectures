"""Owner-only exact tests of the shared-factor estimate in 24."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod

# Label entries are ((indices), value). Missing entries stand for zero.
def erase(label, j):
    return tuple((edge, coeff) for edge, coeff in label if j not in edge)


def linear(label, i):
    return dict(label).get((i,), 0)


def projected(row, n, exact=True):
    answer = []
    for j in range(n):
        survivors = [erase(label, j) for label in row if erase(label, j)]
        answer.append(tuple(sorted(survivors if exact else set(survivors))))
    return tuple(answer)


def power_count(values):
    return prod(t**t for t in Counter(values).values())


def check(rows, n, exact=True):
    assert len({projected(row, n, exact) for row in rows}) == 1
    u = len(rows)
    occurrences = Counter(label for row in rows for label in set(row))
    h = max(occurrences.values())
    if h == u or any(not any(linear(label, i) for label in occurrences) for i in range(n)):
        return None
    q = (u-1)//h + 1
    k = max(sum(bool(linear(label, i)) for label in set(row)) for i in range(n) for row in rows)
    # product below is 2^(sum_i N_i(A_i-L)).
    ratio = Fraction(1)
    deficits = []
    for i in range(n):
        X = [label for label in occurrences if linear(label, i)]
        N = len(X)
        A = Fraction(power_count(erase(label, i) for label in X))
        S = 1
        for j in range(n):
            if j == i:
                continue
            proj = [erase(label, j) for label in X]
            assert min(Counter(proj).values()) >= q and len(set(proj)) <= k
            full = power_count(proj)
            S *= full
            A *= Fraction(full, power_count(zip(proj, [linear(label, j) for label in X])))
        assert S*A <= N**(2*N)
        assert S >= q**((n-1)*N)
        ratio *= A/q**N
        if A < q**N:
            deficits.append(i)
        assert k**((n-1)*N)*S >= N**((n-1)*N)
    assert ratio >= 1
    assert k**2 >= q**(n-2)
    return q, h, k, deficits


def triangles(cap):
    # Every pair coefficient lies in {0,2}, nonzero linear coefficients are 1.
    # The 17 labels encode valid ROPs over the rationals.
    labels = []
    for size in (1, 2, 3):
        for S in combinations(range(3), size):
            pairs = tuple(combinations(S, 2))
            for a in product((0, 2), repeat=len(pairs)):
                labels.append(tuple(((i,), 1) for i in S) +
                              tuple((pair, c) for pair, c in zip(pairs, a) if c))
    for exact in (True, False):
        groups = defaultdict(list)
        count = 0
        for d in range(1, 7):
            for row in combinations(labels, d):
                if any(sum(bool(linear(label, i)) for label in row) > cap for i in range(3)):
                    continue
                groups[projected(row, 3, exact)].append(row)
                count += 1
        profiles = Counter()
        for group in groups.values():
            for t in range(2, (len(group) if exact or cap == 2 else min(3, len(group)))+1):
                for rows in combinations(group, t):
                    result = check(rows, 3, exact)
                    if result:
                        profiles[t, *result[:3]] += 1
        print("triangles", cap, "multisets" if exact else "sets", count, len(groups),
              "max group", max(map(len, groups.values())), "profiles", len(profiles),
              "families", sum(profiles.values()), "shared",
              sum(v for (_, _, h, _), v in profiles.items() if h > 1))


def blocks(q, s, singleton=False, slope=10):
    n = 2*s + int(singleton)
    rows = [[] for _ in range(q)]
    for coeffs in product(range(q), repeat=s+int(singleton)):
        label = tuple(((i,), slope) for i in range(2*s))
        if singleton and coeffs[-1]:
            label += (((2*s,), coeffs[-1]),)
        label += tuple(((2*j, 2*j+1), c) for j, c in enumerate(coeffs[:s]) if c)
        rows[sum(coeffs) % q].append(label)
    return rows, n


def families():
    for q in (2, 3, 4, 5):
        for s in (2, 3):
            rows, n = blocks(q, s)
            assert check(rows, n) == (q, 1, q**(s-1), [])
            assert check(rows*3, n) == (q, 3, q**(s-1), [])
            alternate, _ = blocks(q, s, slope=11)
            crossed = [a+b for a in rows for b in alternate]
            assert check(crossed, n) == (q, q, 2*q**(s-1), [])
            rows, n = blocks(q, s, True)
            assert check(rows, n) == (q, 1, q**s, [n-1])
    print("32 structured families passed")


if __name__ == "__main__":
    triangles(2)
    triangles(3)
    families()
    print("owner shared-factor checks passed")
