"""Author tests for the local Wronskian estimate. Exact arithmetic over Q."""
from math import comb
from itertools import product

import sympy as sp


def orders(poly, n):
    # Build an independent basis for the derivative space in a monomial basis.
    xy = sp.symbols("x1:"+str(n+1))
    f = sp.Poly(poly(xy), *xy, domain=sp.QQ)
    d = f.total_degree()
    b = list({q for a in f.monoms() for q in product(*(range(i+1) for i in a))})
    b.sort()

    def coords(g):
        return [g.coeff_monomial(a) for a in b]

    def derivative(g, i):
        return g.diff(xy[i])

    fs = [f]
    seen = {f}
    for g in fs:
        for i in range(n):
            u = derivative(g, i)
            if u and u not in seen:
                fs.append(u)
                seen.add(u)
    _, pivots = sp.Matrix(list(map(coords, fs))).T.rref()
    basis = [fs[j] for j in pivots]
    R = len(basis)
    assert basis[0] == f

    def local(i):
        space = basis[:]
        image_ranks = [R]
        while image_ranks[-1]:
            space = ([derivative(g, i) for g in space] if i < n else
                     [sum(derivative(g, j) for j in range(n)) for g in space])
            image_ranks.append(sp.Matrix(list(map(coords, space))).rank())
        gaps = [a-b for a, b in zip(image_ranks, image_ranks[1:])]
        assert all(x >= y for x, y in zip(gaps, gaps[1:]))
        return (R*R-sum(a*a for a in gaps))//2

    costs = [local(i) for i in range(n+1)]
    upper = sum(costs)-(R-1)**2
    assert upper >= 0

    def matrix(w, gs, upto):
        table = {(0,)*n: [1]+[0]*upto}
        logs = [[0]+[sp.expand(a**j)/j for j in range(1, upto+1)] for a in w]

        def get(a):
            if a not in table:
                i = next(j for j in range(n) if a[j])
                row = get(tuple(x-(j==i) for j,x in enumerate(a)))
                table[a] = [sp.expand(sum(row[z-j]*logs[i][j] for j in range(1, z+1)))
                            for z in range(upto+1)]
            return table[a]

        return sp.Matrix([[sp.expand(sum(c*get(a)[j] for a,c in g.terms()))
                           for g in gs] for j in range(upto+1)])

    # In the Wronskian translate P_i(t) to zero, then expand in a
    # displacement multiplied by the common denominator D(t). This replaces
    # i by i D(t)/(1-it) and contributes D(t)^binom(R,2) to the determinant.
    t = sp.Symbol('t')
    D = sp.prod(1-i*t for i in range(1, n+1))
    weights = [sp.cancel(i*D/(1-i*t)) for i in range(1, n+1)]
    M = matrix(weights, basis, R-1)
    unscaled = sp.Poly(M.det(method="domain-ge"), t, domain=sp.QQ)
    assert unscaled
    scale = comb(R, 2)
    for i, c in enumerate(costs[:-1], 1):
        need = scale-c
        if need:
            assert unscaled.rem(sp.Poly((1-i*t)**need, t, domain=sp.QQ)).is_zero
    assert scale*n-unscaled.degree() >= 2*scale-costs[-1]
    values = matrix(list(range(1, n+1)), [f], upper)
    order = next(i for i,v in enumerate(values) if v)
    z = next(a[0] for a,_ in reversed(unscaled.terms()))
    assert order-(R-1) <= z <= upper-(R-1)
    if d == 2:
        h = sp.hessian(f.as_expr(), xy).rank()
        assert R == h+2 and costs[-1] <= 2*h+1
        for i in range(n):
            assert costs[i] <= 2*h+(f.degree(xy[i]) == 2)
    print("n", n, "degree", d, "R", R, "costs", costs, "order", order, "bound", upper)
    return costs, order, upper


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    assert orders(lambda x: 1, 1)[1:] == (0, 0)
    for n in range(1, 5):
        assert orders(lambda x: sum((-1)**i*comb(n, i)*v
                                     for i,v in enumerate(x, 1)), n)[1:] == (n, n)
        orders(lambda x: sum(v*v for v in x), n)
    orders(lambda x: x[0]-x[1], 2)
    orders(lambda x: (x[0]-x[1])**2, 2)
    orders(lambda x: x[0]*x[1]-x[2]*x[3], 4)
    orders(lambda x: x[0]*x[1]+x[2], 3)
    assert orders(lambda x: 450*(x[0]+x[1]-x[2])-837*x[0]*x[1]
                  +864*x[0]*x[2]-27*x[1]*x[2]+16*x[2]**2, 3)[1] == 8
    for n in (1, 2, 3):
        assert orders(lambda x: sp.prod(x), n)[0][:-1] == [4**(n-1)]*n
    orders(lambda x: x[0]**3+x[0]*x[1]-x[1]**3, 2)
    orders(lambda x: (x[0]+x[1]+x[2])**4 + x[2], 3)
