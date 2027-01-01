"""Finite checks of the powered pencil elimination step. No external dependencies."""
from itertools import combinations, product
from math import comb


def multiply_by_factor(f, t, p):
    # Coefficients in increasing powers of B, suppress homogeneous powers of A.
    return (f[0],) + tuple((f[i] + t*f[i-1]) % p for i in range(1, len(f))) + (t*f[-1] % p,)


def entries(p, d):
    for exp in product(range(d+1), repeat=p):
        if sum(exp) != d:
            continue
        f = (1,)
        for t, count in enumerate(exp):
            for _ in range(count):
                f = multiply_by_factor(f, t, p)
        yield exp, f


def order(f, t, p):
    # Write A = W - t B and then put B=1. Count factors of W.
    d = len(f)-1
    for j in range(d+1):
        if sum(f[i]*comb(d-i, j)*(-t)**(d-i-j) for i in range(d-j+1)) % p:
            return j
    raise ValueError("order requested for zero")


def trial(p, d, size):
    products = list(entries(p, d))
    for exp, polynomial in products:
        assert exp == tuple(order(polynomial, t, p) for t in range(p))
    weights = [w for w in product(range(1, p), repeat=size) if w[0] == 1 and sum(w) % p == 0]
    assert weights
    tested = nonzero = sharp = 0
    for rows in combinations(products, size):
        for w in weights:
            f = tuple(sum(coeff*entry[1][i] for coeff, entry in zip(w, rows)) % p
                      for i in range(d+1))
            tested += 1
            assert f[0] == 0
            if not any(f):
                continue
            nonzero += 1
            orders = tuple(order(f, t, p) for t in range(p))
            assert sum(orders) < d
            groups = [{i for i, (exp, _) in enumerate(rows) if exp[t] > orders[t]}
                      for t in range(p)]
            assert set().union(*groups) == set(range(size))
            killed = max(map(len, groups))
            assert killed >= (size+p-1)//p
            sharp += killed == (size+p-1)//p
    assert nonzero
    print(f"p={p}, degree={d}, rows={size}: examined {tested}, nonzero {nonzero}, "
          f"largest deletion exactly ceiling {sharp}")
    return tested, nonzero, sharp


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    stats = [trial(*args) for args in [(2, 8, 4), (3, 3, 5), (3, 4, 5), (5, 2, 4)]]
    print("Totals", tuple(map(sum, zip(*stats))))
    print("PASS (homogeneous pencil tests)")
