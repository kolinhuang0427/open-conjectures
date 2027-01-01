"""Owner's rational certificate for the small affine ranks in quadratic-projections.md."""
from functools import cache
from math import comb


def p_ceiling(n):
    d = 10**5
    lo, hi = 0, d
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if 2 * (d - mid)**(n - 3) <= d**(n - 3):
            hi = mid
        else:
            lo = mid
    return hi


def check(r, subdivisions):
    # Interval [a/d, b/d]. Every score is a bound on E[minority]/p.
    d = 10**5 * subdivisions
    top = p_ceiling(max(15, r))
    assert 50 * subdivisions * top < 3 * d
    bins = singleton = vertices = 0
    for j in range(subdivisions):
        a, b = j * top, (j + 1) * top
        q = d - b
        target = 3*d*d - 3*a*d + a*a
        denom = 2*(d*d - (4*a*a if r >= 13 else 0))
        # The common denominator for the lower bounds is 2*(r-2)*b*d**(r-1).
        unit = b*d**(r-1)
        scale = 2*(r-2)*unit
        linear = d**r - (d-2*b)**r - 4*q*b*d**(r-2)
        assert linear > 0

        @cache
        def binomial(n):
            return [comb(n, i)*b**i*q**(n-i) for i in range(n+1)]

        for m in range(2*r+2, r*(r+1)//2+3, 2):
            bins += 1
            c = 2*m-r-2
            size = 2*(m//4)
            excess = max((r+2)//3, 3 if m > r+9 else 0)
            low = max(4*r, 2*((c+excess+1)//2))
            # 4*(1-q0**r)/p0 + (T-4r)*q0**(r-1), q0=q/d and p0=b/d.
            budget = target*m*unit - 4*(d**r-q**r)*denom
            high = min(r*size, 4*r + 2*(budget//(2*b*q**(r-1)*denom)))
            if high < low:
                singleton += 1
                continue
            base = (2*q*(m-1) - (d-2*b)*r)*(scale//d)
            points = {low, high}
            points.update(t for t in range(4*r, r*size+1, size-4) if low < t < high)
            for t in sorted(points):
                vertices += 1
                h = min(r-1, (t-4*r)//(size-4))
                mid = t-h*size-4*(r-h-1)
                assert 4 <= mid <= size
                loss = 0
                for i, u in enumerate(binomial(h)):
                    for k, v in enumerate(binomial(r-h-1)):
                        x = 2*size*i+8*k-m
                        loss += u*v*(q*max(0, x) + b*max(0, x+2*mid))
                bound = base + (t-c)*linear - 2*(r-2)*loss
                if bound*denom < target*m*scale:
                    raise ArithmeticError((r, m, j, t))
    return bins, singleton, vertices


if __name__ == "__main__":
    totals = [0, 0, 0]
    for rank in range(5, 50):
        counts = check(rank, 8 if rank <= 16 else 2)
        totals = [x+y for x, y in zip(totals, counts)]
    print("rank, size, probability bins / eliminated by first bound / vertices", *totals)
    print("PASS")
