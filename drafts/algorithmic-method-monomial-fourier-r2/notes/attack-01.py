"""Independent opening attack. Exhaust all XORs of two affine flats on four bits."""
from itertools import combinations_with_replacement
from math import prod

N = 4
SIZE = 1 << N
S = range(SIZE)
PROFILES = [
    ((1, 12), (3, 13), (1, 3), (2, 5)),
    ((1, 10), (3, 17), (2, 7), (5, 9)),
    ((1, 7), (1, 4), (2, 5), (3, 4)),
    ((1, 9), (1, 5), (1, 2), (4, 5)),
    ((0, 1), (1, 6), (5, 7), (1, 1)),
    ((1, 5), (1, 5), (1, 4), (1, 9)),
]


def flats():
    ans = {0, (1 << SIZE) - 1}
    for a in range(1, SIZE):
        cut = sum(1 << x for x in S if (a & x).bit_count() % 2)
        ans |= {h & k for h in ans for k in (cut, ~cut)}
    return sorted(ans)


def data(mask):
    values = [(mask >> x) & 1 for x in S]
    anf = values.copy()
    for i in range(N):
        for x in S:
            if x & (1 << i):
                anf[x] ^= anf[x ^ (1 << i)]
    spectrum = tuple(abs(sum(v * (-1) ** ((a & x).bit_count())
                             for x, v in enumerate(values))) for a in S)
    return tuple(x for x in S if anf[x]), spectrum


def weights(profile, add):
    return tuple(prod((u + add * v if x & (1 << i) else v)
                      for i, (u, v) in enumerate(profile)) for x in S)


def main():
    spaces = flats()
    assert len(spaces) == 308
    pairs = list(combinations_with_replacement(spaces, 2))
    functions = {a ^ b: None for a, b in pairs}
    tables = {g: data(g) for g in functions}
    print('flats including empty', len(spaces), 'pairs', len(pairs),
          'distinct XORs', len(functions))
    for profile in PROFILES:
        w, c = weights(profile, 0), weights(profile, 1)
        scale = w[0]
        cost = {g: max((c[x] for x in monomials), default=scale)
                for g, (monomials, _) in tables.items()}
        oversize = sum(cost[a ^ b] <= 2 * scale < max(cost[a], cost[b])
                       for a, b in pairs if a != b)
        tested = tight = shifted_tight = 0
        for g, (_, spec) in tables.items():
            if cost[g] > 2 * scale:
                continue
            tested += 1
            p = g.bit_count()
            bound = (cost[g] - scale) * min(p, SIZE - p)
            lhs = sum(spec[x] * w[x] for x in range(1, SIZE))
            if lhs > bound:
                raise AssertionError(('boxed', g, profile, lhs, bound))
            tight += lhs == bound and 0 < p < SIZE
            for a in S:
                shifted = sum(spec[x ^ a] * w[x] for x in S)
                if shifted > cost[g] * p:
                    raise AssertionError(('shifted', g, profile, a, shifted, cost[g] * p))
                shifted_tight += bool(a and 0 < p < SIZE and shifted == cost[g] * p)
        print(profile, 'admissible', tested, 'shifts', tested * SIZE,
              'oversize pairs with nonzero admissible XOR', oversize,
              'nonconstant boxed tight', tight, 'nonconstant nonzero-shift tight', shifted_tight)


if __name__ == '__main__':
    main()
