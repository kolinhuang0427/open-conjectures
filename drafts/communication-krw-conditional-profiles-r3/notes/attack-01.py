"""Preliminary selector bounds for (P). No search over unrestricted formulas.

Run with Python 3. All comparisons use integers, including the upward rounding
used for the fixed-occurrence bound. See attack-01.md for definitions.
"""
from fractions import Fraction
from math import comb, isqrt

SCALE = 1 << 30


def parameters(m):
    return (1 << m) // (m*m), 1 << (m//2 - isqrt(m-1) - 1)


def full_tree(m):
    """Discard the entire sample if even one more split might be too large."""
    B, s = parameters(m)
    k = ((B+2) // (s+2)).bit_length() - 1
    # P[K>floor(m/2)] by symmetry. Update the next few binomial terms.
    a = m // 2
    count = comb(m, a)
    tail = (1 << (m-1)) - (0 if m % 2 else count // 2)
    assert a <= k <= m
    for j in range(a+1, k+1):
        count = count * (m-j+1) // j
        tail -= count
    return Fraction(tail, 1 << m)


def adaptive(m):
    """Keep d transcripts regardless of the number of surviving predicates."""
    B, s = parameters(m)
    d = (B-2*m) // (s+2)
    k0 = d.bit_length()
    count = comb(m, k0)
    loss = 0
    for k in range(k0, m+1):
        loss += count * (((1 << k)-d) << (m-k))
        count = count * (m-k) // (k+1)
    return Fraction(loss, 1 << (2*m))


def fixed(m):
    """Concave upper bound for random surviving cost, rounded up."""
    B, s = parameters(m)
    k0 = ((B+2) // (s+2)).bit_length()
    count = comb(m, k0)
    loss = 0
    for k in range(k0, m+1):
        n = ((m-k)*s + 2*m) << k
        d = m * (B-2*k)
        a, b = (n, 4*d) if n <= 2*d else (n-d, n)
        loss += count * ((SCALE*a + b-1) // b)
        count = count * (m-k) // (k+1)
    return Fraction(loss, SCALE << m) + Fraction(3**m, 1 << (2*m))


def guesses(m):
    """E min(1, 2^(t-K)) with K binomial(m, 1/2)."""
    t = m//2 - isqrt(m-1) - 1
    # After k terms, the common denominator is 2^(m + max(0,k-t)).
    total = count = 1
    for k in range(1, m+1):
        count = count * (m-k+1) // k
        total = (total << int(k > t)) + count
    return Fraction(total, 1 << (2*m-t))


def greedy_slots():
    """All flag vectors and slot prefixes through 16 rows, including ties."""
    vectors = witnesses = 0
    for m in range(1, 17):
        for hard in range(1 << m):
            vectors += 1
            k = hard.bit_count()
            left = hard
            last_skip = None
            for v in range(1, m+1):
                eligible = left & ((1 << min(4*v, m)) - 1)
                if eligible:
                    left ^= eligible & -eligible
                else:
                    last_skip = v
                if not left:
                    break
                if k <= v:
                    witnesses += 1
                    j = last_skip
                    assert j is not None and 4*j < m
                    r = (hard & ((1 << (4*j)) - 1)).bit_count()
                    assert r < j and v-j < k <= v
                    assert left.bit_count() == k - r - (v-j)
    assert witnesses
    print(f"greedy: {vectors} flag vectors, {witnesses} last-skip witnesses")


def terminal_tables():
    """Enumerate two-variable AND/OR formulas by increasing leaf count."""
    tables = [{0, 15}, {3, 5, 10, 12}]
    for size in range(2, 5):
        level = set()
        for a in range(1, size):
            for x in tables[a]:
                for y in tables[size-a]:
                    level.update((x & y, x | y))
        tables.append(level.difference(*tables))
    assert list(map(len, tables)) == [2, 4, 8, 0, 2]
    assert sum(i * len(level) for i, level in enumerate(tables)) == 28
    print("terminals: 16 two-bit truth tables, mean leaf count 7/4")


def check_bound(method, lo, hi, permille):
    value, index = max((method(m), m) for m in range(lo, hi+1))
    if lo > 64:
        assert method(lo-1) > Fraction(1, 4)  # Inconclusive bound only.
    assert value < Fraction(permille, 1000) <= Fraction(1, 4)
    print(f"{method.__name__}: {lo}..{hi}, largest bound at m={index}"
          f" and below {permille}/1000")


if __name__ == "__main__":
    check_bound(full_tree, 841, 2303, 246)
    check_bound(adaptive, 677, 840, 243)
    check_bound(fixed, 577, 676, 247)
    check_bound(guesses, 64, 2303, 64)
    terminal_tables()
    greedy_slots()
    assert 2*((1 << 20)+1)*41*10**40 < (1 << 160)
    assert Fraction(246, 1000) + Fraction(1, 256) + Fraction(1, 1 << 52) < Fraction(1, 4)
    assert Fraction(3, 50) + Fraction(1, 32) + Fraction(1, 32) < Fraction(1, 8)
    print("Selector estimates checked. Unrestricted (P) remains untested.")
