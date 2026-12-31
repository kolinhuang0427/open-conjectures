"""Exact small circuit tests of the asymmetric invertibility attack.

.venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-asymmetric.py
Each binary matrix is a tuple of integer-encoded columns. The chosen nonuniform
weights are powers of two with exponents in [-3,3]. Both loads are scaled by 8.
"""
from itertools import product
from datetime import datetime,timezone
from time import process_time

def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')

def apply_map(X,v):
    z=0
    for i,u in enumerate(X):
        if v>>i&1: z^=u
    return z

def adjoint_map(X,v):
    return sum(((u&v).bit_count()%2)<<i for i,u in enumerate(X))

def full_rank(X):
    return all(apply_map(X,v) for v in range(1,1<<len(X)))

def bases(d):
    found={frozenset({0}):()}
    for v in range(1,1<<d):
        for S,basis in tuple(found.items()):
            if v not in S: found.setdefault(S|{x^v for x in S},basis+(v,))
    return found

def mu(j):
    return (-1)**j*2**(j*(j-1)//2)

def test(d,b):
    J=bases(d)
    # One unit of the coefficient on each of |mu| distinct pairs.
    used={}
    for W,base in J.items():
        j=len(base)
        pairs=[(A,B) for A in J for B in J if A<=W and B<=W and len(J[A])==j//2
               and len(J[A])+len(J[B])==j and len(A & B)==1]
        assert len(pairs)>=abs(mu(j))
        for pair in pairs[:abs(mu(j))]:
            assert pair not in used
            used[pair]=1 if mu(j)>0 else -1
    assert all(sum(mu(len(J[A])) for A in J if A<=K)==(len(K)==1) for K in J)

    mat=list(product(range(1<<d),repeat=d))
    aux=list(product(range(1<<d),repeat=b))
    invertible=[X for X in mat if full_rank(X)]
    for A in invertible:
        scalar=sum((-1)**sum((a&x).bit_count() for a,x in zip(A,X)) for X in invertible)
        assert scalar==mu(d)
        # Two Walsh rows differ by the row indexed by their XOR.
        for U in aux:
            walsh=sum((-1)**sum((adjoint_map(A,u)&v).bit_count() for u,v in zip(U,V)) for V in aux)
            assert walsh==(0 if any(U) else len(aux))

    r=sum(1<<(b*len(base)) for base in J.values())
    s=len(J)
    labels={}
    def gate(W,R,C):
        key=W,R,C
        return labels.setdefault(key,len(labels))

    rows=[]
    cols=[]
    for X,U in product(mat,aux):
        row={}
        col={}
        for W,base in J.items():
            XV=tuple(apply_map(X,x) for x in base)
            R0=tuple(adjoint_map(U,x) for x in base)
            col[W]=gate(W,R0,XV)
            row[W]={gate(W,R,tuple(t^apply_map(U,a) for t,a in zip(XV,R)))
                    for R in product(range(1<<b),repeat=len(base))}
        assert sum(map(len,row.values()))==r and len(col)==s
        wr={W:sum(1<<(g%7) for g in row[W]) for W in J}
        wc={W:1<<(6-col[W]%7) for W in J}
        assert sum(wr[A]*wr[B] for A,B in used)<=sum(wr.values())**2
        assert sum(wc[A]*wc[B] for A,B in used)<=sum(wc.values())**2
        rows.append((X,U,row))
        cols.append((X,U,col))
    assert set.union(*(row[W] for X,U,row in rows for W in J))=={col[W] for Y,V,col in cols for W in J}
    Iv=set(invertible)
    for X,U,row in rows:
        for Y,V,col in cols:
            M=tuple(x^y^apply_map(U,adjoint_map(V,1<<i)) for i,(x,y) in enumerate(zip(X,Y)))
            hit={W for W in J if col[W] in row[W]}
            assert sum(mu(len(J[W])) for W in hit)==(M in Iv)
            assert sum(c for (A,B),c in used.items() if A in hit and B in hit)==(M in Iv)
    print(now(),'d,b',d,b,'order',len(rows),'counts',r,s,'gates',len(labels),'entries',len(rows)*len(cols))

if __name__=='__main__':
    start=process_time()
    for dimensions in [(1,0),(1,1),(1,2),(2,0),(2,1),(2,2),(2,3),(3,0)]: test(*dimensions)
    print(now(),'completed cpu',round(process_time()-start,2))
