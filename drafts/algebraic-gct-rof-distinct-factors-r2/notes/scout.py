"""Small exact probes by scout. Run from repo root using .venv/bin/python."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache


def f3_correction():
    # Q_t = 1+x+y+txy. Coefficients listed in order 1,x,y,xy.
    values = [(1,1,1,t) for t in range(3)]
    # For t=1 the product of two linear factors has precisely these coefficients.
    assert values[1] == tuple(a*b for a in (1,1) for b in (1,1))
    assert all((values[t][-1] - 1) % 3 for t in (0,2))
    coeff = tuple(-sum(v[i]*v[j] for v in values)%3 for i,j in product(range(4),repeat=2))
    assert coeff == (0,)*15 + (1,)
    print("F3 coefficients of -sum_t Q_t(x1,x2) Q_t(x3,x4)", coeff)


def affine_test(q,s):
    # Work first in the polynomial ring F_q[Z,Y_1,...,Y_s].
    # q is prime here except GF(4)=F_2[w]/(w^2+w+1) in the basis (1,w).
    assert q in (2,3,4,5,7,11)
    def add(x,y): return (x^y) if q==4 else (x+y)%q
    def mul(x,y):
        if q!=4: return (x*y)%q
        z=(y if x&1 else 0) ^ (y<<1 if x&2 else 0)
        return z^7 if z&4 else z
    def neg(x): return x if q==4 else (-x)%q
    def power(x,n):
        z=1
        for _ in range(n): z=mul(z,x)
        return z
    def plus(xs):
        y=0
        for x in xs: y=add(y,x)
        return y
    assert all(power(x,q-1)==1 for x in range(1,q))
    # Moment for the coefficient picking out the product on q-1 disjoint blocks
    assert [neg(plus(power(t,e) for t in range(q))) for e in range(q)] == [0]*(q-1)+[1]
    K=q**(s-1)
    zero=(0,)*(s+1)
    def expand(rows):
        P={zero:1}
        for row in rows:
            D=defaultdict(int)
            for i,a in enumerate(row):
                if not a: continue
                for key,b in P.items():
                    z=key[:i]+(key[i]+1,)+key[i+1:]
                    D[z]=add(D[z],mul(a,b))
            P={k:v for k,v in D.items() if v}
        return P
    rows=[[] for _ in range(q)]
    for a in product(range(q),repeat=s):
        rows[plus(a)].append(a)
    A=expand((1,)+a for a in rows[0])
    B=expand((0,)+a for a in rows[1])
    assert B and all(key[0]==0 and all(i>0 for i in key[1:]) for key in B)
    for t in range(q):
        assert len(rows[t])==K
        P=expand((1,)+a for a in rows[t])
        for key in P.keys()|A.keys()|B.keys():
            assert P.get(key,0)==add(A.get(key,0),mul(t,B.get(key,0)))
    r=2*s*(q-1)
    assert q**r == (q*K)**(2*(q-1))
    assert r < 3*q+2*K-2
    return len(B)


@lru_cache(None)
def valid(n,composite):
    # F3. All linear coefficients one. For a nonempty cut the recurrence
    # 1+U+V+cUV joins two zero-constant subexpressions on disjoint variables.
    # c=1 at the product root of two disjoint components, c!=1 within a factor.
    if n==1: return {(1,1)}
    answer=set(valid(n,False)) if composite else set()
    for L in range(1,1<<(n-1)):
        R=(1<<n)-1-L
        def compress(x,m):
            return sum(((x>>j)&1)<<k for k,j in enumerate(i for i in range(n) if m>>i&1))
        cells=[(compress(x,L),compress(x,R),bool(x&L and x&R)) for x in range(1<<n)]
        for A in valid(L.bit_count(),composite):
            for B in valid(R.bit_count(),composite):
                for c in ((1,) if composite else (0,2)):
                    answer.add(tuple(A[a]*B[b]*(c if cross else 1)%3 for a,b,cross in cells))
    return answer


def one_factor(n):
    edges=[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
    table={tuple(f[ij] for ij in edges): f for f in valid(n,True)}
    assert len(table)==len(valid(n,True))
    forced=proper=nonzero=0
    for a,b in combinations_with_replacement(table,2):
        h=table.get(tuple((-x-y)%3 for x,y in zip(a,b)))
        if h is None: continue
        forced+=1
        A,B=table[a],table[b]
        if all((A[j]+B[j]+h[j])%3==0 for j in range(1<<n) if j.bit_count()>=3 and j+1<1<<n):
            proper+=1
            if (A[-1]+B[-1]+h[-1])%3:
                nonzero+=1
    print("One read, F3, n, profiles, forced third, proper cancellation, nonzero",n,len(table),forced,proper,nonzero)
    assert nonzero=={4:54,5:0}[n]


def two_factor(n):
    # Products of two valid full-support irreducible ROPs with all linear
    # coefficients one. Group by the multisets of factors on each pair.
    factors=sorted(valid(n,False))
    edges=[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
    polys=defaultdict(list)
    enc=[sum(3**i for i in range(n) if z>>i&1) for z in range(2**n)]
    def multiply(A,B):
        c=[0]*3**n
        for i,x in enumerate(A):
            if x:
                for j,y in enumerate(B):
                    c[enc[i]+enc[j]]+=x*y
        return tuple(v%3 for v in c)
    for A,B in combinations_with_replacement(factors,2):
        profile=tuple(A[i]+B[i] for i in edges) # integer sum distinguishes {0,0}, {0,2}, {2,2}
        polys[profile].append(multiply(A,B))
    pair_states=[(u+v,u*v%3) for u,v in combinations_with_replacement([0,2],2)]
    for state in combinations_with_replacement(pair_states,3):
        if all(sum(key[j] for key in state)%3==0 for j in range(2)):
            assert len(set(state))==1
    proper=[i for i in range(3**n) if any((i//3**j)%3==0 for j in range(n))]
    examined=local=allzero=0
    for family in polys.values():
        assert len(set(family))==len(family)
        # If two summands coincide and their sum with the third vanishes in
        # F3, the third coincides too. Test all distinct triples for exact
        # identities. Also count those only vanishing on proper restrictions.
        for a,b,c in combinations(family,3):
            examined+=1
            if all((a[i]+b[i]+c[i])%3==0 for i in proper):
                local+=1
                allzero+=all((x+y+z)%3==0 for x,y,z in zip(a,b,c))
    print("Two full factors, F3, n, factors, profiles, distinct triples, proper cancellation, zero", n,len(factors),len(polys),examined,local,allzero)
    assert allzero==0


@lru_cache(None)
def basic(b,k):
    # largest r satisfying b^r <= (bk)^(2(b-1))
    x=(b*k)**(2*(b-1))
    r=0
    while x>=b:
        x//=b
        r+=1
    return r

@lru_cache(None)
def budget(m,k):
    return max((basic(b,k)+budget(m//b,k) for b in range(2,m+1)),default=0)

def budgets():
    assert budget(4,8)==16 and basic(4,8)==15
    assert budget(3,3)==8
    assert basic(1024,128)==3478>3*1024+2*128-3
    checks=0
    for k in range(1,65):
        for m in range(2,129):
            R=budget(m,k)
            if m>=32: assert R==basic(m,k)
            if k==1: assert R==2*(m-1)
            if m==2: assert R==basic(m,k)
            for b in range(2,m//2+1): assert R>=budget(b,k)+budget(m//b,k)
            checks+=1
    for a,h in ((2,2),(3,6),(4,44)):
        assert budget(2**a,2**h)==2*a*(h+1)
    print('Budget closure checks',checks)
    for q in (2,3,32,37,41,49):
        for s in range(1,8):
            assert budget(q,q**(s-1))==2*s*(q-1)
    print('Equality grid checks',42)
    print('Budgets for (m,k,R)',[(m,k,budget(m,k)) for m,k in [(3,2),(3,3),(4,8),(6,8),(8,8),(8,64),(16,2**44),(32,32),(37,37**2)]])


def overflow(k,mmax):
    @lru_cache(None)
    def weight(b):
        x=(b*k)**2
        r=0
        while x>=b: x//=b; r+=1
        return r
    @lru_cache(None)
    def high(m,start):
        if m<2:return 0
        return max(weight(b)+high(m-(m+b-1)//b,b) for b in range(start,max(m,start)+1))
    out=[]
    def descend(m,start,cap,mmax,bs):
        if cap<0:
            out.append((mmax,bs))
            return
        if high(m,start)<=cap:return
        for b in range(start,mmax+1):
            descend(m-(m+b-1)//b,b,cap-weight(b),mmax,bs+(b,))
    for m in range(2,mmax+1):descend(m,2,budget(m,k),m,())
    return out

def affine_block_attack():
    observed=set()
    test_values=list(range(1,65))+[2**i for i in range(7,61)]
    for k in test_values: observed.update(overflow(k,32))
    print("Affine block bound checks",len(test_values)*31,"exceptional label profiles",sorted(observed))
    assert observed=={(7,(4,5,5,5,5)),(11,(4,4,4,4,4,4))}


if __name__=="__main__":
    f3_correction()
    cases=[(q,s) for q,r in [(2,5),(3,4),(4,3),(5,3),(7,2),(11,2)] for s in range(1,r+1)]
    print("Finite field affine checks (q,s,terms of B)",[(q,s,affine_test(q,s)) for q,s in cases])
    one_factor(4)
    one_factor(5)
    for n in (2,3,4):
        two_factor(n)
    budgets()
    affine_block_attack()
