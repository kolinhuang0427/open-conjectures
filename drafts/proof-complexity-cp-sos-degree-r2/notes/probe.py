"""Exact scout probes. Run with the shared Python interpreter, no extra packages.

This script checks the descending identity directly by eliminating coefficients
of a generic polynomial. It uses zero configurations of isolated columns and
opposite pairs. It does not implement the proof's reduction modulo tensor ideals.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, perm
from time import monotonic


def add(row, key, value):
    x = row.get(key, 0) + value
    if x:
        row[key] = x
    else:
        row.pop(key, None)


class Elimination:
    """Homogeneous constraints on Q_i. Each pivot is solved in earlier variables."""
    def __init__(self):
        self.pivots = {}

    def reduce(self, row):
        free = {}
        while row:
            i, c = row.popitem()
            if i in self.pivots:
                for k, v in self.pivots[i].items():
                    add(row, k, c * v)
            else:
                add(free, i, c)
        return free

    def impose(self, row):
        new = self.reduce(dict(row))
        if new:
            i = max(new)
            c = new.pop(i)
            self.pivots[i] = {j: -Q(v, c) for j, v in new.items()}


def array_check(h, n):
    """Compare the rank of all pair contrasts to codimension of deletion arrays."""
    labels = tuple(range(n))
    tuples = list(permutations(labels, h))
    ids = {x: i for i, x in enumerate(tuples)}
    deletions, pairs = Elimination(), Elimination()
    for a in permutations(labels, h - 1):
        for j in range(h):
            deletions.impose({ids[a[:j]+(b,)+a[j:]]: 1 for b in labels if b not in a})
    for p in permutations(labels, 2*h):
        if any(p[j] > p[h+j] for j in range(h)):
            continue
        pairs.impose({ids[tuple(p[i+h*s] for i,s in enumerate(bits))]: (-1)**sum(bits)
                      for bits in product((0,1), repeat=h)})
    assert len(deletions.pivots) + len(pairs.pivots) == perm(n, h)
    return len(pairs.pivots)


def union(a,b):
    return tuple(sorted(a+b))


def moments(columns, tensor, var, m):
    """Enumerate every surviving full-column product and its splits."""
    size = len(columns)
    lam, cov = {}, {}
    for amount in range(size + 1):
        for labels in combinations(columns, amount):
            for entries in product(tensor, repeat=amount):
                term = ()
                v = Q(1, perm(size, amount))
                for color, entry in zip(labels, entries):
                    v *= tensor[entry]
                    term += tuple(var[color, j, i] for j,i in enumerate(entry))
                term = tuple(sorted(term))
                if len(term) <= m:
                    lam[term] = v
                for k in range(max(0, len(term)-m), min(m, len(term)) + 1):
                    for left in combinations(term, k):
                        right = tuple(a for a in term if a not in left)
                        add(cov, (left, right), v)
    for a,x in lam.items():
        for b,y in lam.items():
            add(cov, (a,b), -x*y)
    assert lam[()] == 1
    assert all(a and b for a,b in cov)
    assert all(cov[b,a] == v for (a,b),v in cov.items())
    return lam, [(a,b,2*v if a!=b else v) for (a,b),v in cov.items() if a<=b]


def assignments(S, p):
    """Independent variables at each column, one zero mode, or one pair U,-U."""
    for modes in product(range(p),repeat=len(S)):
        yield set(zip(S,modes)), None
    for pair in combinations(S,2):
        other = tuple(i for i in S if i not in pair)
        for modes in product(range(p),repeat=len(other)):
            yield set(zip(other,modes)), pair


def representative(inside, desc, var, p, pair):
    """Exact substitution for opposite rank-one columns with torus rescaling."""
    if not pair:
        return 1, inside
    first,second = pair
    coeff = 1
    word = []
    powers = [0]*p
    for i in inside:
        c, j, k = desc[i]
        if c == second:
            powers[j] += 1
            if j==0:
                coeff *= -1
            i = var[first,j,k]
        word.append(i)
    # The scaling variables have product one. Remove the minimum power
    # and encode nonnegative powers of these variables as negative labels.
    aux = tuple((-(j+1)) for j in range(p) for _ in range(powers[j] - min(powers)))
    return coeff, tuple(sorted(word+list(aux)))


def multiply_images(a,b,p):
    # Negative labels stand for scaling variables with product one.
    word = union(a,b)
    if not word or word[0] >= 0:
        return word
    skip = min(word.count(-i-1) for i in range(p))
    if not skip:
        return word
    rest = list(word)
    for i in range(p):
        for _ in range(skip):
            rest.remove(-i-1)
    return tuple(rest)


def descending(p, dims, r, tensor):
    """For every d and pattern compute the entire covariance form
    [z^(2d)] (Lambda(q^2)-Lambda(q)^2), restricted by all higher tests.
    It must vanish. The upper coefficients of Lambda(q) already vanish
    on that subspace, leaving the square of [z^d] Lambda(q).
    """
    start = monotonic()
    assert len(dims) == p and all(len(x) == p and tensor[x] for x in tensor)
    assert all(0 <= i < dims[j] for x in tensor for j,i in enumerate(x))
    m = (p*(r+1)-1)//2
    desc = [(c,j,i) for c in range(r) for j in range(p) for i in range(dims[j])]
    var = {d:i for i,d in enumerate(desc)}
    N = len(var)
    subs = []
    for s in range(r+1):
        for S in combinations(range(r), s):
            outside = tuple(i for i in range(r) if i not in S)
            lam,cov = moments(outside,tensor,var,m)
            labels = tuple(i for i,(c,j,k) in enumerate(desc) if c in S)
            subs.append((S,labels,lam,cov))
    mons = [w for d in range(m+1) for w in combinations_with_replacement(range(N),d)]
    ids = {w:i for i,w in enumerate(mons)}
    assert len(mons)==comb(N+m,m)
    E = Elimination()
    counts = Counter()
    levels = []
    for d in range(m,-1,-1):
        pending = []
        # Freeze the kernel of strictly larger tests for this entire level.
        saved = {}
        for S, labels, lam, cov in subs:
            if 2*d < p*len(S):
                continue
            for zero, pair in assignments(S,p):
                if d > 0 and not labels:
                    continue
                counts['tests'] += 1
                available = [i for i in labels if desc[i][:2] not in zero]
                cache = {}
                def projected(out,degree):
                    """Coefficients of the outside monomial and z^degree in q."""
                    key = (out,degree)
                    if key in cache:
                        return cache[key]
                    z = {}
                    if 0 <= degree <= m-len(out):
                        for u in combinations_with_replacement(available,degree):
                            idx = ids[union(u,out)]
                            if idx not in saved:
                                saved[idx] = E.reduce({idx:1})
                            if saved[idx]:
                                sign, image = representative(u,desc,var,p,pair)
                                row = z.setdefault(image,{})
                                for j, v in saved[idx].items():
                                    add(row, j, sign*v)
                    z = {key:row for key,row in z.items() if row}
                    cache[key] = z
                    return z

                # Check the covariance exactly in formal image variables
                # and in all independent coefficients of q.
                diff = {}
                for out,out2,c in cov:
                    for a in range(max(0,2*d-m+len(out2)), min(m-len(out),2*d)+1):
                        left = projected(out,a)
                        if not left:
                            continue
                        right = projected(out2,2*d-a)
                        for v,row in left.items():
                            for w,col in right.items():
                                img = multiply_images(v,w,p)
                                for u,b in row.items():
                                    for t,y in col.items():
                                        counts['products'] += 1
                                        add(diff,(img,min(u,t),max(u,t)), c*b*y)
                assert not diff, (p,r,d,S,zero,pair,next(iter(diff.items())))
                # A stronger finite check re-evaluates every higher row.
                for a in range(d,m+1):
                    M = {}
                    for out,x in lam.items():
                        for v,row in projected(out,a).items():
                            total = M.setdefault(v,{})
                            for j,y in row.items():
                                add(total,j,x*y)
                    rows = [row for row in M.values() if row]
                    if a>d:
                        assert not rows
                    elif d==0:
                        assert len(rows)==1 and rows[0].get(ids[()]) == 1
                    else:
                        pending.extend(rows)
        for row in pending:
            E.impose(row)
        levels.append(len(mons)-len(E.pivots))
    print('p',p,'dims',dims,'r',r,'monomials',len(mons),'kernel dimensions',levels,
          dict(counts),'seconds',round(monotonic()-start,2),flush=True)


def main():
    for h,n in [(1,2),(1,5),(2,4),(2,5),(2,6),(3,6),(3,7),(3,8)]:
        print('injection arrays',h,n,'pair rank',array_check(h,n),flush=True)
    # Matrix baseline and cubic/quartic tensor probes.
    descending(2,(3,3),2,{(i,i):1 for i in range(3)})
    descending(3,(2,2,2),1,{(0,0,0):1,(1,1,1):1})
    descending(3,(3,3,3),2,{(i,i,i):1 for i in range(3)})
    descending(3,(3,2,2),2,{(0,0,0):1,(1,1,1):-2,(2,1,0):3,(1,0,0):1,(2,0,1):4})
    descending(4,(3,2,2,1),2,{(0,0,0,0):1,(1,1,1,0):1,(2,0,1,0):-1})
    descending(3,(2,2,1),3,{(0,0,0):1,(1,1,0):1})
    descending(3,(4,2,2),3,{(i,i//2,i%2):1 for i in range(4)})
    descending(3,(1,1,1),4,{(0,0,0):1})


if __name__ == '__main__':
    main()
