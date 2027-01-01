"""Owner arithmetic and tensor checks for 26."""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product


def D(x, b):
    return x*(b-1)//b


@lru_cache(None)
def rest(x, widths):
    if x <= 0:
        return False
    for i, b in enumerate(widths):
        if not rest(D(x, b), widths[:i]+widths[i+1:]):
            return False
    return True


def passes(widths):
    need = []
    for i, b in enumerate(widths):
        tail = widths[:i]+widths[i+1:]
        if not rest(D(7, b), tail):
            if b > 3 or not rest(D(7, b)+1, tail):
                return False
            need.append(b)
    if len(widths) >= 3 and need.count(2) >= 2:
        return False
    if len(widths) >= 4 and need.count(3) >= 2:
        return all(b == 7 for b in widths[2:]) and widths[:2] == (3, 3)
    return True


def integer_logs(bits):
    result = {}
    for b in range(2, 8):
        y, q = 2**bits, 0
        while y >= b:
            y, q = y//b, q+1
        assert b**q <= 2**bits < b**(q+1)
        result[b] = q
    return result


def profiles():
    candidates = ((2, 2), (2, 3, 3), (3,)*3, (4,)*4, (5,)*5, (7,)*6)
    extras = ((2, 7, 7, 7), (3, 7, 7, 7, 7), (3, 3, 7, 7),
              (3, 4, 4, 4), (4, 7, 7, 7, 7))
    logs = integer_logs(8192)
    def dominates(upper, actual):
        return len(upper) >= len(actual) and all(a <= b for a, b in zip(upper, actual))
    count = accepted = extra_used = 0
    for s in range(1, 7):
        for widths in combinations_with_replacement(range(2, 8), s):
            count += 1
            if not passes(widths):
                continue
            accepted += 1
            if not any(dominates(c, widths) for c in candidates):
                assert any(dominates(c, widths) for c in extras), widths
                extra_used += 1
    gaps = [6*logs[7] - sum(logs[b]+1 for b in widths) for widths in extras]
    assert min(gaps) > 0
    print("profiles", count, "accepted", accepted, "using extras", extra_used)
    print("integer logs", logs, "gaps", gaps)


def rank(rows, p):
    pivots = {}
    for row in rows:
        x = [v % p for v in row]
        for i in range(len(x)):
            c = x[i]
            if not c:
                continue
            if i not in pivots:
                pivots[i] = [v*pow(c, -1, p) % p for v in x]
                break
            x = [(a-c*b) % p for a, b in zip(x, pivots[i])]
    return len(pivots)


def tensor():
    p = 7
    rows = range(p)
    A = [(1, i, i*i) for i in rows]
    square = [[a*b for a in A[i] for b in A[i]] for i in rows]
    assert rank(A, p) == 3 and rank(square, p) == 5
    for subset in combinations(rows, 5):
        assert rank([square[i] for i in subset], p) == 5
    for powers in product(range(3), range(3), range(2), range(2)):
        value = sum(i**sum(powers) for i in rows) % p
        assert value == (6 if powers == (2, 2, 1, 1) else 0)
    print("abstract tensor with dimensions 3,3,2,2 checked over F7")


if __name__ == "__main__":
    profiles()
    tensor()
    print("owner seven-row checks passed")
