"""Author probe. Five poles, cubic, scalar reflection about the endpoint.
For each cap profile and parity, write all possible jet-kernel polynomials
in coordinates F(u,v) = g(u) + v^t M(u) v with u, v triples.
"""
from itertools import combinations_with_replacement as cw, product
from collections import Counter
from math import comb
from pathlib import Path
import subprocess
import tempfile
import os
from functools import lru_cache
from probe import P, kernel

TRIPLES = list(cw(range(3), 3))
PAIRS = list(cw(range(3), 2))
POSITIVES = [{0:1}, {1:1, 4:1, 5:-1}, {2:1, 3:1, 5:-1}]
NEGATIVES = [{1:1, 4:-1}, {2:1, 3:-1}, {5:1}]


def parity_monomials(which):
    if which == 1:
        u,v = POSITIVES,NEGATIVES
    else:
        u,v = NEGATIVES,POSITIVES
    # Coefficients in g use ordinary monomials. Subsequent entries are
    # exactly the upper triangle of 3 symmetric matrices, in u index order.
    return [([u[i], u[j], u[k]],1) for i,j,k in TRIPLES] + [
        ([ui,v[j],v[k]],1 if j == k else 2) for ui in u for j,k in PAIRS]


@lru_cache(None)
def linear_system(which):
    m = parity_monomials(which)
    basis = list(cw(range(6),3))
    rows = {b:[0]*len(m) for b in basis}
    for col,(factors,c) in enumerate(m):
        for i,j,k in product(*factors):
            rows[tuple(sorted((i,j,k)))][col] += c*factors[0][i]*factors[1][j]*factors[2][k]
    assert not kernel(rows.values(),len(m))
    L = 45
    unit = [1]+[0]*L
    logs = [unit] + [[0]+[pow(i,k,P)*pow(k,-1,P)%P for k in range(1,L+1)] for i in range(1,6)]
    jets = [[0]*len(m) for _ in range(L+1)]
    for b,row in rows.items():
        q=unit
        for i in b:
            if i:
                q=[sum(q[j]*logs[i][k-j] for j in range(k))%P for k in range(L+1)]
        for k,x in enumerate(q):
            jets[k] = [(a+x*c)%P for a,c in zip(jets[k],row)]
    return rows,jets


def projected(caps,which,cutoff=None):
    rows,jets = linear_system(which)
    if cutoff is None:
        cutoff = sum(r*(6-r) for r in caps)
    constraints=[val for b,val in rows.items() if any(b.count(i)>r for i,r in enumerate(caps,1))]
    return kernel(constraints+jets[:cutoff+1],28)


def all_cases():
    for which in [1,-1]:
        for caps in product((1,2,3),repeat=5):
            basis=projected(caps,which)
            yield caps,which,basis



def run_cases():
    results=Counter()
    kinds={}
    for caps,which,space in all_cases():
        results[(which,len(space))]+=1
        if space:
            kinds.setdefault(tuple(map(tuple,space)),[]).append(''.join(map(str,caps))+('+' if which>0 else '-'))
    data=[]
    for space,tags in kinds.items():
        data.append(','.join(tags)+' '+str(len(space)))
        data.extend(' '.join(map(str,row)) for row in space)
    notes=Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=notes) as tmp:
        binary=Path(tmp)/'parity-test'
        subprocess.run(['g++','-O3','-std=c++20',str(notes/'parity-minors.cpp'),'-o',str(binary)],
                       env=dict(os.environ,TMPDIR=tmp),check=True)
        output=subprocess.run([str(binary)],input='\n'.join(data)+'\n',text=True,capture_output=True,check=True)
    lines=output.stdout.splitlines()
    assert len(lines)==len(kinds)
    for (space,tags),line in zip(kinds.items(),lines):
        label,k,num,rank=line.split()
        assert label==','.join(tags) and k=='k='+str(len(space))
        D=8+max(len(space)-3,0)
        N=comb(len(space)+D-1,D)
        assert rank==f'rank={N}/{N}', line
    print('Kernel dimensions, 0 through 5')
    for which in [1,-1]:
        print(which,[results[which,k] for k in range(6)])
    print('Distinct bases',len(kinds))
    print('Full ranks',dict(Counter(line.split()[-1] for line in lines)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    run_cases()
