"""Scout probe only. No optimization over arbitrary real coefficients."""
from fractions import Fraction as F
from itertools import product
from math import prod

# 3-bit ternary gate vectors: use all nonzero +/-1/0 vectors, and vary
# coefficient sizes so a negative gate may cancel a large positive one.
vectors = [v for v in product(range(-1, 2), repeat=3) if any(v)]
gates = {tuple(x*y for x in u for y in v) for u, v in product(vectors, repeat=2)}
supports = {A: ([any(A[3*i:3*i+3]) for i in range(3)],
                [any(A[j::3]) for j in range(3)]) for A in gates}
total = cancelled = tight = 0
for A, B in product(sorted(gates), repeat=2):
    for c in (1, 2):
        M = tuple(c*x+y for x, y in zip(A, B))
        if not any(M) or not set(M) <= {0, 1}:
            continue
        for w in (F(1, 8), F(1), F(8)):
            r = [w*x+y for x, y in zip(supports[A][0], supports[B][0])]
            s = [x/w+y for x, y in zip(supports[A][1], supports[B][1])]
            Z = [m/(r[i]*s[j]) if m else F(0)
                 for (i, j), m in zip(product(range(3), repeat=2), M)]
            # Sufficient primal certificates: use unit vectors on either side.
            row = max(sum(x*x for x in Z[3*i:3*i+3]) for i in range(3))
            col = max(sum(x*x for x in Z[j::3]) for j in range(3))
            # Otherwise use separate coordinates for the two signed supports,
            # with a residual correction in new coordinates.
            if min(row, col) > 1:
                d = [m-x-y for m,x,y in zip(M,A,B)]
                assert all(z == 0 or (abs(z) == 1 and x*y < 0)
                           for z,x,y in zip(d,A,B))
                # On double incidence the two sides have squared slack 2w, 2/w.
                assert all(sum(z*z for z in d[i:i+3]) <= 4 for i in (0,3,6))
            total += 1
            cancelled += any(x*y < 0 for x,y in zip(A,B))
            tight += max(Z) == 1

print(f"3x3 price tests {total}, with cancellation {cancelled}, tight by entry {tight}")
for d in (2, 4, 8, 11, 16, 32, 64):
    N = 2**(d*d)
    g = prod(2**d-2**i for i in range(d))
    b = 2**(d*(d-1)//2)
    spaces = [1]
    for k in range(1,d+1):
        spaces.append(spaces[-1]*(2**(d-k+1)-1)//(2**k-1))
    r = sum(spaces)
    # g*b/N <= gamma2 <= sqrt(N) by unit row factorization.
    assert (g*b)**2 <= N**3 and N <= r**4
    print(d, "rules out exponent 3/2:", (g*b)**2 > N**2*r**3,
          "rules out 6/5 volume:", g**5*b**6 > (N*r)**6)
