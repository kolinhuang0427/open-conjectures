"""Additional obstructions for the size-three parity test, author only."""
from parity import *
from itertools import combinations
from math import prod

def minor_rows(space):
    # Flatten u -> M(u), choosing the 6 upper triangular entries.
    # Write each cubic minor with coordinates full monomial exponents as
    # nondecreasing triples of indices.
    k=len(space)
    mon=list(cw(range(k),3))
    index={m:i for i,m in enumerate(mon)}
    for i,j,l in combinations(range(6),3):
        row=[0]*len(mon)
        for a,b,c in product(range(k),repeat=3):
            X,Y,Z=space[a],space[b],space[c]
            t=(X[10+i]*(Y[16+j]*Z[22+l]-Y[16+l]*Z[22+j])
               -X[10+j]*(Y[16+i]*Z[22+l]-Y[16+l]*Z[22+i])
               +X[10+l]*(Y[16+i]*Z[22+j]-Y[16+j]*Z[22+i]))
            row[index[tuple(sorted((a,b,c)))]]+=t
        yield [v % P for v in row]


def full_minor(space,extra=0):
    k=len(space)
    mon=list(cw(range(k),3))
    out= {m:i for i,m in enumerate(cw(range(k),3+extra))}
    def rows():
        for values in minor_rows(space):
            for a in cw(range(k),extra):
                v=[0]*len(out)
                for t,b in zip(values,mon):
                    v[out[tuple(sorted(a+b))]]=t
                yield v
    return not kernel(rows(),len(out))


def kinds():
    groups={}
    for caps,which,space in all_cases():
        if space:
            groups.setdefault(tuple(map(tuple,space)),[]).append(''.join(map(str,caps))+('+' if which>0 else '-'))
    return groups


def multiply_mat(a,b):
    return [[sum(x*y for x,y in zip(row,col))%P for col in zip(*b)] for row in a]


def sum_mat(*terms):
    # Each term is (scalar,matrix).
    return [[sum(c*a[i][j] for c,a in terms)%P for j in range(15)] for i in range(15)]


def poly_mul(a,b):
    return [sum_mat(*[(1,multiply_mat(a[i],b[k-i]))
                for i in range(len(a)) if 0<=k-i<len(b)]) for k in range(len(a)+len(b)-1)]


def chart_discriminant(space):
    assert len(space)==5
    # Restrict to the standard chart t_0 = 1. The twenty leading
    # monomials use only t_1,...,t_4. Chart validity and the normal
    # form relations follow from the same nonsingular block.
    mon=list(cw(range(5),3))
    hi=[m for m in mon if m[0]!=0]
    lo=[m for m in mon if m[0]==0]
    assert len(hi)==20 and len(lo)==15
    R=[[v[mon.index(m)] for m in hi+lo] for v in minor_rows(space)]
    for i in range(20):
        j=next(j for j in range(i,20) if R[j][i])
        R[i],R[j]=R[j],R[i]
        scale=pow(R[i][i],-1,P)
        R[i]=[x*scale%P for x in R[i]]
        for j in range(20):
            if i!=j:
                R[j]=[(x-y*R[j][i])%P for x,y in zip(R[j],R[i])]
    unit=[[int(i==j) for i in range(15)] for j in range(15)]
    reduction=dict(zip(lo,unit))
    reduction.update({m:[-x%P for x in row[20:]] for m,row in zip(hi,R)})
    # Evaluation at a solution would be a simultaneous right eigenvector.
    X=[[reduction[tuple(sorted((i,)+m[1:]))] for m in lo] for i in range(5)]
    assert X[0]==unit
    # Test the line u=(1,z,0). A repeated ternary linear factor forces
    # a repeated factor on every binary restriction (or zero restriction).
    L=[[sum_mat(*[(s[10+6*i+j],x) for s,x in zip(space,X)]) for i in range(2)]
       for j in range(6)]
    a,b,c,d,e,f=L
    det_terms=[(1,a,d,f),(-1,a,e,e),(-1,b,b,f),(2,b,c,e),(-1,c,c,d)]
    coeffs=[(s,poly_mul(poly_mul(x,y),z)) for s,x,y,z in det_terms]
    A,B,C,D=[sum_mat(*[(s,m[i]) for s,m in coeffs]) for i in range(4)]
    discr=[(1,B,B,C,C),(-4,A,C,C,C),(-4,B,B,B,D),(-27,A,A,D,D),(18,A,B,C,D)]
    H=sum_mat(*[(s,multiply_mat(multiply_mat(x,y),multiply_mat(z,w)))
                  for s,x,y,z,w in discr])
    return not kernel(H,15)


def line_power(a,b):
    # Columns of the cubic restriction, in increasing power of z.
    result=[]
    for i,j,k in TRIPLES:
        result.append((a[i]*a[j]*a[k]%P,
                       (b[i]*a[j]*a[k]+a[i]*b[j]*a[k]+a[i]*a[j]*b[k])%P,
                       (a[i]*b[j]*b[k]+b[i]*a[j]*b[k]+b[i]*b[j]*a[k])%P,
                       b[i]*b[j]*b[k]%P))
    return result


def repeated_g_nullity(space,degree):
    import random
    rng=random.Random(236751)
    k=len(space)
    pts=[(1,)+tuple(m.count(i) for i in range(1,k)) for m in cw(range(k),degree)]
    rows=[]
    for r in pts:
        rows.append([sum(a*b for a,b in zip(r,c))%P for c in zip(*space[:])][:10])
    mults=[[prod(pt[i] for i in m)%P for pt in pts]
           for m in cw(range(k),degree-4)]
    def constraints():
        for _ in range(32):
            a,b=([rng.randrange(P) for _ in range(3)] for j in range(2))
            cols=list(zip(*line_power(a,b)))
            v=[]
            for row in rows:
                x,y,z,w=[sum(i*j for i,j in zip(row,col))%P for col in cols]
                v.append((y*y*z*z-4*x*z**3-4*y**3*w-27*x*x*w*w+18*x*y*z*w)%P)
            for mult in mults:
                yield [(x*y)%P for x,y in zip(v,mult)]
    return len(kernel(constraints(),len(pts)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    checked=Counter()
    for s,tags in kinds().items():
        k=len(s)
        assert chart_discriminant(s) if k==5 else full_minor(s), tags
        assert repeated_g_nullity(s,6 if k==5 else 5)==0, tags
        checked[k]+=1
    print("Excluded both exceptions for modular kernel dimensions 1 through 5.")
    print([checked[k] for k in range(1,6)])
