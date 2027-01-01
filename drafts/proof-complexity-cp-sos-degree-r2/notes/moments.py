"""Finite scout checks of the proposed cutoff. No numerical SDP solver."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod
from sympy import Matrix, symbols, expand


def gram(p, variance):
    # One column of binary mode vectors, target the two-term diagonal.
    # Perturb centered independent Gaussian moments only in degree p.
    D = p+1
    mode_words = {tuple(2*j+i for j,i in enumerate(bits)): int(len(set(bits))==1)
                  for bits in product((0,1), repeat=p)}

    def moment(word):
        if word in mode_words:
            return mode_words[word]
        counts = Counter(word)
        if any(x % 2 for x in counts.values()):
            return 0
        return variance**(len(word)//2) * prod(prod(range(1,x,2)) for x in counts.values())

    words = [word for degree in range(D//2+1)
             for word in combinations_with_replacement(range(2*p),degree)]
    assert moment(())==1
    multipliers = [()] + [(j,) for j in range(2*p)]
    for term,a in mode_words.items():
        for h in multipliers:
            assert moment(tuple(sorted(term+h)))==a*moment(h)
    M = [[Fraction(moment(tuple(sorted(u+v)))) for v in words] for u in words]
    for i,row in enumerate(M):
        assert row[i] > 0, (p,variance,i)
        for j in range(i+1,len(M)):
            if M[j][i]:
                coeff = M[j][i]/row[i]
                for k in range(i+1,len(M)):
                    M[j][k] -= coeff*row[k]
    print('r=1 p=',p,'D=',D,'Gram dimension',len(M),'equations',len(mode_words)*len(multipliers))


def minors(r):
    # B represents the degree-(p-1) factor. Check the identity before
    # substituting its entries, so it remains valid after specialization.
    X = Matrix(r+1,r,symbols('x:'+str(r*(r+1))))
    B = Matrix(r,r+1,symbols('b:'+str(r*(r+1))))
    count=0
    for t in range(r+1):
        for I in combinations(range(r+1),t):
            for i in set(range(r+1))-set(I):
                rows = I+(i,)
                for J in combinations(range(r),t):
                    delta = X.extract(I,J).det()
                    err = sum((-1)**(u+t) * X.extract(rows[:u]+rows[u+1:],J).det()
                              * ((X[z,:]*B[:,i])[0]-int(i==z)) for u,z in enumerate(rows))
                    bigger = sum(X.extract(rows,J+(k,)).det()*B[k,i] for k in range(r) if k not in J)
                    assert expand(delta+err-bigger)==0
                    count+=1
    print('r=',r,'formal minor identities',count)


def bounds():
    count = 0
    for r in range(1,81):
        for p in range(2,81):
            low = 2*r+p-1
            high = low+1
            m = high//2
            assert p*(r+1)-high==(p-2)*r
            for d in range(low//2+1):
                assert low-p-2*d <= p*(r-min(d,r))-1
                for k in range(d//p+1):
                    l = min(r,d-p*k)
                    assert l+2*k <= min(r,d)
            for t in range(r+1):
                assert 2*t+p<=high
                if t<r:
                    assert t+1<=m-1
                    assert t+p-1<=2*m-1-(t+1)
            count+=1
    print('degree schedules',count)


if __name__ == '__main__':
    for p in (2,3,4,5):
        gram(p,4)
    for r in (1,2,3):
        minors(r)
    bounds()
