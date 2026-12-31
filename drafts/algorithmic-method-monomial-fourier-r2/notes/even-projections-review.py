"""Independent integer checks for the shifted indicator norm. Python 3."""
from itertools import combinations_with_replacement
from math import prod


def truth_spectrum(n, truth):
    """Compute both the monomial support and unnormalized Walsh magnitudes."""
    coeff = [(truth >> j) & 1 for j in range(1 << n)]
    walsh = coeff.copy()
    for i in range(n):
        for j in range(1 << n):
            k = j ^ (1 << i)
            if j < k:
                coeff[k] ^= coeff[j]
                walsh[j], walsh[k] = walsh[j] + walsh[k], walsh[j] - walsh[k]
    return [j for j, bit in enumerate(coeff) if bit], list(map(abs, walsh))


def check(n, truth, numerators, denom, walsh, bound, pairs):
    # Apply each of the n two-point convolution matrices. Coordinate B of
    # the final vector gives denom**n times the shifted unnormalized norm.
    norms = walsh.copy()
    for p, edges in zip(numerators, pairs):
        for x, y in edges:
            u, v = norms[x], norms[y]
            norms[x], norms[y] = denom*u + p*v, denom*v + p*u
    if max(norms) > walsh[0] * bound:
        raise ArithmeticError((truth, numerators, denom, bound, norms))
    rest = norms[0] - walsh[0] * denom**n
    if rest > min(walsh[0], 2**n - walsh[0]) * (bound - denom**n):
        raise ArithmeticError(("bias", truth, numerators, denom, bound))


def cases(n, truths, weights, denom):
    pairs = [[(x, x ^ (1 << i)) for x in range(1 << n) if not (x >> i) & 1]
             for i in range(n)]
    tests = 0
    spectra = [(s, *truth_spectrum(n, s)) for s in truths]
    for nums in weights:
        costs = [prod(denom + p * ((mask >> i) & 1) for i, p in enumerate(nums))
                 for mask in range(1 << n)]
        # The least admissible 2**L (scaled by denom**n) suffices for all
        # larger admissible L. Pair constraints lower-bound L by the largest
        # weight of an (n-2)-subset.
        floor = max(c for j, c in enumerate(costs) if j.bit_count() == n-2)
        if floor > 2 * denom**n:
            continue
        for truth, monomials, walsh in spectra:
            bound = max([floor] + [costs[m] for m in monomials])
            if bound <= 2 * denom**n:
                check(n, truth, nums, denom, walsh, bound, pairs)
                tests += 1
    if tests == 0:
        raise ArithmeticError("empty run")
    print(f"n={n}  admissible instances={tests}  shifts tested={tests * 2**n}")


def circuits(h, p, q):
    # 0, unit vectors and their sum on 2h light columns, and all heavy
    # labellings. Set 1+z_light=p/q and 1+z_heavy=(p/q)**2.
    k = 2*h
    points = [0] + [1 << i for i in range(k)] + [(1 << k) - 1]
    truths = (sum(1 << (x + (((b >> j) & 1) << k))
                  for j, x in enumerate(points)) for b in range(1 << (k+2)))
    cases(k+1, truths, [[q*(p-q)]*k + [p*p-q*q]], q*q)


if __name__ == "__main__":
    for n in range(2, 5):
        weights = combinations_with_replacement([0, 3, 4, 6, 12], n)
        cases(n, range(1 << (1 << n)), weights, 12)
    circuits(2, 19, 16)
    circuits(3, 28, 25)
    print("PASS")
