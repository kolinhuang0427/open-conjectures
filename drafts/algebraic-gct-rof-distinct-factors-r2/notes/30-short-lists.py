"""Owner check of all block-width lists through ten rows."""

from functools import lru_cache
from itertools import combinations_with_replacement


B = 8192


def floor_log_bound(b):
    n, e = 2**B, 0
    while n >= b:
        n //= b
        e += 1
    assert b**e <= 2**B < b**(e+1)
    return e


def ceil_log(n, b):
    v, e = 1, 0
    while v < n:
        v *= b
        e += 1
    return e


@lru_cache(None)
def options(u, b, H):
    answer = []
    for h in range(1, H+1):
        for d in range(2, h+2):
            for t in range(1, d):
                if u > b**(d-t)*(h-d+t+1):
                    continue
                delta = h-d+1
                dp = [0]
                for v in range(1, delta+1):
                    dp.append(max(dp[v-i]+b**(i-int(i<t)) for i in range(1, min(v, d-1)+1)))
                D = min(dp[delta], u-d)
                if u <= b**(d-1)+D:
                    answer.append((d-t, d, b, D))
    return tuple(answer)


@lru_cache(None)
def contribution(g, u, choices):
    return min(max(d-u+g, ceil_log(max(1, 1+g-D), b)) for _, d, b, D in choices)


@lru_cache(None)
def possible(u, widths):
    if not widths:
        return True
    if len(widths) >= u:
        return False
    sets = []
    for j, b in enumerate(widths):
        if j and b == widths[j-1]:
            sets.append(sets[-1])
            continue
        rest = widths[:j] + widths[j+1:]
        # A remaining budget x below len(rest)+1 cannot work.
        H = 0
        for x in range(len(rest)+1, u):
            if possible(x, tuple(min(x, c) for c in rest)):
                H = u-x
                break
        choices = options(u, b, H)
        if not choices:
            return False
        sets.append(choices)
    for j, C in enumerate(sets):
        need = min(r for r, _, _, _ in C)
        if not any(need + sum(contribution(g, u, K) for i, K in enumerate(sets)
                              if i != j) <= g for g in range(need, u)):
            return False
    return True


def main():
    q = [0, 0] + [floor_log_bound(b) for b in range(2, 11)]
    for u in range(2, 11):
        examined = surviving = 0
        margins = []
        for s in range(1, u):
            for w in combinations_with_replacement(range(2, u+1), s):
                examined += 1
                if not possible(u, w):
                    continue
                surviving += 1
                if u < 8 or s <= 3 or w[0] == u:
                    continue
                weight = sum(q[b]+1 for b in w)
                margin = (3*B-weight)*(u-4) - (3*B-(u-1)*q[u])*(s-3)
                assert margin >= 0, (u, w, margin)
                margins.append((margin, w))
        print("rows", u, "lists", examined, "retained", surviving, "tested", len(margins),
              "minimum", min(margins, default=None))
    print("owner small-width checks passed")


if __name__ == "__main__":
    main()
