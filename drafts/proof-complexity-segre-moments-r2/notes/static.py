"""Check the cost-r+1 pencil identity as an expanded polynomial in the CP variables."""
from sympy import Matrix, eye, zeros, symbols, Poly
from itertools import combinations


def pencil(r, rotation):
    n = zeros(r)
    n[0,1] = 1
    if rotation:
        n[1,0] = -1
    first, second = [], []
    for i in range(r):
        x = Matrix(symbols(f'x{i}_0:{r}'))
        y = Matrix(symbols(f'y{i}_0:{r}'))
        a,b = symbols(f'a{i} b{i}')
        first.append(a*x*y.T)
        second.append(b*x*y.T)
    f = sum(first,zeros(r))-eye(r)
    g = sum(second,zeros(r))-n
    terms = [t[0,0] for t in first]
    sos = sum((x-y)**2 for x,y in combinations(terms,2))
    if rotation:
        sos += r*sum(t[0,1]**2 for t in first)
    # Coefficient matrices multiplying f and g, independently for every scalar equation.
    hf, hg = zeros(r), zeros(r)
    hf[0,0] += f[0,0]+2
    for i,u in enumerate(first):
        # Use only columns 0 and 1 of the discrepancy T_i - S_i N.
        # The row minor of S_i and T_i vanishes.
        col = Matrix([u[0,1],-u[0,0]]+[0]*(r-2))
        d = eye(r)-u
        e = d+f
        outside = sum((second[j]-first[j]*n for j in range(r) if j!=i),zeros(r))
        # Cramer's rule for row 0 of adj(D) Z_i col.
        # Replace the distinguished column first by (g-fN) col.
        minor = d.adjugate()[0,:].T
        hg -= r*minor*col.T
        hf += r*minor*(n*col).T
        # The leftover determinant, with distinguished column outside*col,
        # is zero with E in place of D. Telescope the other columns.
        mat = d.copy()
        mat[:,0] = outside*col
        for j in range(1,r):
            hf[:,j] -= r*mat.adjugate()[j,:].T
            mat[:,j] = e[:,j]
        assert mat.det().expand() == 0
    multipliers = [Poly(h) for h in list(hf)+list(hg) if h!=0]
    assert max(h.total_degree() for h in multipliers) <= 3*r
    identity = sos + 1 + sum(x*y for x,y in zip(list(f)+list(g),list(hf)+list(hg)))
    assert identity.expand() == 0
    print("size",r,"rotation",rotation,"multipliers",len(multipliers),
          "max degree",max(h.total_degree() for h in multipliers))


if __name__=="__main__":
    for r in (2,3):
        pencil(r,False)
        pencil(r,True)
    print("PASS")
