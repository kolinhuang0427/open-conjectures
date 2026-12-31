"""Exploratory exact probes for mixed-profile error degree, independent of verify.py.

From repository root run
.venv/bin/python drafts/algebraic-gct-mixed-profile-edeg-r2/notes/scout.py
"""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb, prod
import sympy as S

x, y, z, a, u, p, v, t = S.symbols('x y z a u p v t')
X = (x,u,p,v,a)


def poly_diff(P,Q,q):
    coeff = S.Poly(S.expand(P-Q),t)
    assert all(coeff.nth(i)==0 for i in range(q))
    return S.Poly(S.cancel((P-Q)/t**q),t)


def hess(f):
    return S.hessian(f,X).det(method='berkowitz').expand()


def obstacle():
    C=((x+t*u)**2+t**3*v**2)*(x-2*t*u+t**2*p)
    B=(x-t*u)**2*(x+2*t*u+t**2*p-t**3*a)
    arc=poly_diff(C,B,3)
    f=x**2*a+4*x*u*p+x*v**2-4*u**3
    assert arc.nth(0)==S.expand(f)
    assert arc.nth(1)==S.expand(-2*x*u*a-2*u*v**2)
    assert arc.nth(2)==S.expand(p*v**2+a*u**2) and arc.degree()==2
    assert hess(x*x*u+p*v*a)==-8*x*x*p*v*a
    assert hess(f)/x**5 == 128
    assert S.hessian(4*u*p+v**2,(u,p,v)).rank()==3
    print('T+C cubic: output =',arc.as_expr())
    print('special Hessian det =',hess(f))
    # For nonconstant L, count possible degrees l,c and total pole order Q.
    possible=[]
    for l,c in product(range(1,3),range(6)):
        r=5-2*l-c
        if r<0:
            continue
        for Q in range(1,8):  # Q<=c-1+floor(r/3)<=5
            Z=Q+1-c
            if 0<=3*Z<=r:
                possible.append((l,c,Q,Z))
    assert [row for row in possible if row[2]>=2]==[(1,3,2,0)]
    print('Hessian constraints (l,c,Q,Z) =',possible)


def high_degree():
    for d in range(3,18):
        # W+T, including the ternary lower-bound family.
        c=comb(d,2)
        arc=poly_diff((x+t*y)**d,x**(d-1)*(x+d*t*y-c*t**2*z),2)
        assert S.expand(arc.nth(0)/c-x**(d-2)*y**2-x**(d-1)*z)==0
        assert arc.degree()==d-2
        # T+T with first and second coefficients shared, distinct third jets.
        B=(x+t*y)**(d-1)*(x-(d-1)*t*y+t**2*p+t**3*a)
        odd=poly_diff(B,B.subs(t,-t),3)
        assert all(odd.nth(i)==0 for i in range(1,odd.degree()+1,2))
        assert odd.degree()//2==(d-1)//2
        # T+C through the regular common product x^(d-1) y.
        C=((x+t*p)**2-t*v**2)*(x+t*p)**(d-3)*y
        mixed=poly_diff(C,x**(d-1)*(y-t*a),1)
        assert mixed.degree()<=d-2
        # W+C via cancellation to order two.
        C2=(x+t*y)**(d-1)*(x+t*v)
        W=(x+t*((d-1)*y+v)/d)**d
        assert poly_diff(C2,W,2).degree()==d-2
        # Integer case split for the W+T lower estimate.
        for l,m in product(range(17),repeat=2):
            if l+m==0 or d==3:
                continue
            assert max((d-2)*l-2*m,(d-2)*m-l+1)>=d-2
    print('d=3..17: W+T, W+C, T+T, T+C templates and polar degree estimates checked')


def jets():
    # Enumerate actual linear factors x+i*t*y+j*t^2*z, i,j in {-1,0,1}.
    # Each entry is a product of three factors, as a polynomial in t.
    factors=[x+i*t*y+j*t**2*z for i,j in product(range(-1,2),repeat=2)]
    bases={
        'W':[r**3 for r in factors],
        'T':[r**2*s for r,s in product(factors,repeat=2)],
        'C':[prod(rs) for rs in combinations_with_replacement(factors,3)]
    }
    coeff={key:[tuple(S.Poly(g,t).nth(i) for i in range(7)) for g in rows]
           for key,rows in bases.items()}
    targets=set()
    count=0
    for L,R in combinations_with_replacement('WTC',2):
        contact=Counter()
        for A,B in product(coeff[L],coeff[R]):
            q=next((i for i in range(1,7) if A[i]!=B[i]),0)
            contact[q]+=1
            if not q: # identical products
                continue
            count+=1
            if q>=4:
                assert 6-q<=2  # original difference divided by t^q suffices
            else:
                targets.add((L,R,q,S.expand(A[q]-B[q])))
        print(L+'+'+R, 'counts by contact 0 (equal),1,...,6 =',
              [contact[i] for i in range(7)])
    for L,R,q,f in sorted(targets,key=str):
        # Replace long raw curves by short alternatives. Each class contains W.
        g=S.Poly(f,x,y,z)
        if q==1 or (q==2 and not g.coeff_monomial(x*y**2)):
            w=S.cancel(f/x**2)
            arc=poly_diff((x+t*w)**3,(x-t*w)**3,1)
            scale=S.Rational(1,6)
        elif q==2:
            # W+T; every non-W class contains T.
            assert (L,R)!=('W','W')
            alpha=g.coeff_monomial(x*y**2)
            beta=g.coeff_monomial(x**2*z)
            scale=alpha/3
            arc=poly_diff((x+t*y)**3,x**2*(x+3*t*y-t**2*beta*z/scale),2)
        else:
            # T+T odd part; for a pure xy z term set the cube coefficient
            # independently via the second jet, using the C class if necessary.
            alpha=g.coeff_monomial(y**3)
            beta=g.coeff_monomial(x*y*z)
            assert 'W' not in (L,R)
            if alpha:
                scale=-alpha/4
                P=(x+t*y)**2*(x-2*t*y+t**2*beta*z/(4*scale))
                arc=poly_diff(P,P.subs(t,-t),3)
            else:
                # xy z = x[(x+t y)(x+t z) - x(x+t(y+z))]/t^2.
                # For T+T use equality x[(x+t(y+z))^2 - ...] corrected
                # by matching the first jets with the simple factor.
                P=(x+t*(y+z))**2*(x-2*t*(y+z))
                Q=(x+t*(y-z))**2*(x-2*t*(y-z))
                arc=poly_diff(P,Q,2)
                scale=-beta/12
        assert S.expand(arc.nth(0)*scale-f)==0 and arc.degree()<=2
    print('Unequal cubic jet pairs:',count,'distinct q<=3 replacement targets:',len(targets))


def many_terms():
    # Filter the qth derivative of T by symmetric finite differences.
    # Test the same k-term identity for each model using dense integer factors.
    number=0
    for d in range(3,13):
        for F in ((x+t*y)**d, (x+t*y)**(d-1)*(z+t*v),
                  (x+t*y)**(d-2)*(z+t*v)*(u+t*p)):
            coeff=S.Poly(F,t)
            for q in range(1,d+1):
                moments=[sum((-1)**(q-j)*comb(q,j)*(2*j-q)**i
                             for j in range(q+1)) for i in range(d+1)]
                assert all(m==0 for m in moments[:q])
                assert moments[q]==2**q*S.factorial(q)
                outdeg=max(i-q for i in range(d+1) if moments[i] and coeff.nth(i)!=0)
                assert outdeg<=2*q*(d-2)
                number+=1
    print('Finite differences k=2..13, d=3..12:',number)


def broader_failure():
    # Two distinct partitions of 30, outside the three models.
    third=[]
    for j in (13,14):
        A=S.sqrt(S.Rational(j,30-j))
        B=-1/A
        c=[S.simplify(sum(comb(30-j,i)*comb(j,k-i)*A**i*B**(k-i)
                          for i in range(k+1))) for k in range(4)]
        assert c[:3]==[1,0,-15] and S.simplify(c[3]-10*(A+B))==0
        third.append(c[3])
    c=S.simplify(third[1]-third[0])
    assert c.is_zero is False
    f=x**27*(c*y**3-30*x*y*u+30*x**2*v)
    derivatives=[S.Poly(S.diff(f,r),x,y,u,v) for r in (x,y,u,v)]
    terms=sorted(set().union(*(g.monoms() for g in derivatives)))
    assert S.Matrix([[g.coeff_monomial(m) for m in terms] for g in derivatives]).rank()==4
    assert min(11*s+1 for s in range(3,100))==34>28
    print('Outside-model d=30 third coefficient:',c,'first derivative rank: 4')


if __name__=='__main__':
    obstacle()
    jets()
    many_terms()
    broader_failure()
    high_degree()
