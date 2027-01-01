"""Exact owner calculation for the Tiles example. No SDP solver."""
from itertools import combinations, combinations_with_replacement
from sympy import Matrix, eye, kronecker_product, zeros

e, f, g = eye(3).columnspace()
s = e+f+g
tiles = [(e,e-f), (e-f,g), (g,f-g), (f-g,e), (s,s)]
for j in (0,1):
    assert all(Matrix.hstack(*v).det() for v in combinations([t[j] for t in tiles],3))
U = Matrix.hstack(*(kronecker_product(x,y) for x,y in tiles))
assert (U.T*U).is_diagonal()
P = eye(9)-U*(U.T*U).inv()*U.T
B = Matrix.hstack(*U.T.nullspace())
assert B.rank() == 4 and P == B*(B.T*B).inv()*B.T
pairs = list(combinations(range(3),2))
assert all(P[3*i+j,3*k+l] == P[3*i+l,3*k+j] for (i,k) in pairs for (j,l) in pairs)
print("Flattening rows A =")
print(B.T)
print("Positive definite covariance =")
print((B.T*B).inv())

for transpose in (False,True):
    def row(i,j):
        return B[3*j+i if transpose else 3*i+j,:]

    # Variables z_{a,s} model the product of cofactor entry a and vector entry s.
    R = Matrix([[int(s==k)*row(i,j)[a]-int(s==i)*row(k,j)[a]
                 for a in range(4) for s in range(3)] for i,k in pairs for j in range(3)])
    K = Matrix.hstack(*R.nullspace())
    assert K.cols == 3 and R*K == zeros(9,3)
    # Every symmetric moment matrix with range in ker R is K D K^T.
    def linear_system_entry(a,b,i,j,u,v):
        def cross(o,t):
            return K[3*a+i,o]*K[3*b+j,t] - K[3*a+j,o]*K[3*b+i,t]
        return cross(u,v) + (cross(v,u) if u != v else 0)

    equations = Matrix([[linear_system_entry(a,b,i,j,u,v)
                         for u,v in combinations_with_replacement(range(3),2)]
                        for a,b in combinations(range(4),2) for i,j in pairs])
    pivots = equations.T.rref()[1]
    minor = equations[list(pivots),:].det()
    print("Transpose",transpose,"ranks",R.rank(),equations.rank(),"rows",pivots,"minor",minor)
    assert len(pivots) == 6 and minor
print("PASS")
