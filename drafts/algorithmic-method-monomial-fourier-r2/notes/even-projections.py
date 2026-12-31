"""Check the even-projection Fourier estimate. All comparisons are integral."""
from itertools import product
from math import prod
from random import Random


def walsh(table):
    a = table.copy()
    step = 1
    while step < len(a):
        for offset in range(0, len(a), 2*step):
            for i in range(offset, offset+step):
                a[i], a[i+step] = a[i]+a[i+step], a[i]-a[i+step]
        step *= 2
    return [abs(v) for v in a]


def profile(weights, R, sample=0):
    # z_i=weights[i]/Q, 2^L=R[0]/R[1]. Compute the binary monomial
    # representation from a subset of the allowed monomials instead of
    # assuming parity or rank conditions on the indicator's support.
    Q = 60
    n = len(weights)
    count = 1 << n
    a, b = R
    assert b <= a <= 2*b
    t = prod(Q+w for w in weights)
    u, v = sorted(weights)[:2]
    assert a*Q**n <= b*t and b*t <= a*Q**(n-2)*(Q+u)*(Q+v)
    factors = [prod(w if x >> i & 1 else Q for i, w in enumerate(weights))
               for x in range(count)]
    allowed = [x for x in range(count)
               if b*prod(Q+w if x >> i & 1 else Q for i, w in enumerate(weights))
               <= a*Q**n]
    masks = [sum(1 << y for y in range(count) if x & y == x) for x in allowed]
    rng = Random(12345)
    limit = 1 << len(masks)
    reps = rng.sample(range(limit), sample) if sample else range(limit)
    tight = 0
    for selection in reps:
        mask = 0
        for i, pattern in enumerate(masks):
            if (selection >> i) & 1:
                mask ^= pattern
        if not mask:
            continue
        spec = walsh([(mask >> i) & 1 for i in range(count)])
        bound = mask.bit_count()*a*Q**n
        for shift in range(count):
            lhs = b*sum(f*spec[x ^ shift] for x, f in enumerate(factors))
            assert lhs <= bound, (weights, R, mask, shift)
            tight += lhs == bound
    print(f"z={weights}/60 cap={a}/{b} indicators={len(reps)} "
          f"shifts={count} nonempty equalities={tight}")


def sparse(half, heavy):
    # Minimal even dependence: zero, unit vectors and the all-ones row.
    # If present, the heavy column marks just zero, allowing odd signs.
    n = 2*half
    q = 1 << n
    rows = [q if heavy else 0] + [1 << j for j in range(n)] + [q-1]
    # z_i=1/b for light columns and 1+z_heavy=(1+1/b)^2.
    b = 3*max(1, half-1+heavy)
    assert (b+1)**(n-2+2*heavy) <= 2*b**(n-2+2*heavy)
    table = [int(x in rows) for x in range(q << heavy)]
    spec = walsh(table)
    # Compute the weighted sum at all frequency shifts by a butterfly transform.
    for j in range(n+heavy):
        d, u = (b, 1) if j < n else (b*b, 2*b+1)
        spec = [d*w + u*spec[x ^ (1 << j)] for x, w in enumerate(spec)]
    assert max(spec) <= len(rows)*b**2*(b+1)**(n-2+2*heavy)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    profile([20, 20, 60], (2, 1))
    profile([20, 24, 24, 24], (49, 25))
    profile([4, 5, 10, 42], (119, 60))
    profile([0, 6, 15, 18], (13, 8))
    profile([15]*5, (125, 64), sample=1024)
    profile([10, 10, 10, 10, 10, 14], (7**3*74, 6**3*60), sample=512)
    for h, extra in product(range(1, 9), (0, 1)):
        sparse(h, extra)
    print("16 minimal even dependence tests with and without a heavy column")
    print("PASS")
