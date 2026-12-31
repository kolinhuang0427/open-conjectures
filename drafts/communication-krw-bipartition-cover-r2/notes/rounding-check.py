"""Supplement to coset-review.md. Check the integer steps of the four-party refinement.

This enumerates possible numerical chain factors, not subgroups. If none
of the four indices attains the maximal projection index d, start the chain
with the maximal-index projection instead. The other factors are <= d.
"""
from math import isqrt
from itertools import combinations_with_replacement


def main():
    total = rounding = 0
    for a, b, c, d in combinations_with_replacement(range(1, 61), 4):
        N = a*b*c
        M = N*d
        k = isqrt(N)
        assert N <= d**3 and (N == d**3 or N <= d*d*(d-1))
        total += 1
        if N == k*k or (2*k+1)**8 <= 256*M**3:
            continue
        rounding += 1
        assert k >= 2 and N <= k*k+k-1
        assert (k*k+1)**3 >= 4*k*M
        # Worst-case q=N, rounding charge 1/(4k).
        assert (4*N+1-2*k)**8 <= M**3*(4*k)**8
    for n in range(1, 20000, 2):
        Q = n*n+1
        L = n**3+(3*n+1)//2
        q = Q**3
        assert L*(L-1) < q < L*L and Q*Q >= L
        assert 4*q-(2*L-1)**2 == 3*n*n+4
    print("integer profiles", total, "rounding regime", rounding, "odd examples", 10000)
    print("PASS")


if __name__ == "__main__":
    main()
