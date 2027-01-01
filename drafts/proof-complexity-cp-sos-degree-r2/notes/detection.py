"""Check the detection lemma by comparing two exact rational ranks.

This uses all selected supports with a fixed monomial weight. It computes
the span of multiples of the tensor equations and independently the span
of polynomial evaluations on opposite pairs and three-column cancellations.
"""
from itertools import combinations_with_replacement as cw, product, permutations
from math import comb
from probe import Elimination, add, union


def powers(k,r):
    for word in cw(range(r), k):
        yield tuple(word.count(i) for i in range(r))


def pack(n,r,base,k):
    """Return all monomials in a homogeneous weight, grouped by column minima."""
    b = base + [(0,)*len(n)]*(r-len(base))
    assert all(min(v)==0 for v in b)
    for counts in powers(k,r):
        blocks = (cw([(i,j,x) for x in range(d)], b[i][j]+counts[i])
                  for i in range(r) for j,d in enumerate(n))
        yield counts, [sum(w,()) for w in product(*blocks)]


def check(n,r,base,k):
    l = len(base)
    assert r>=l+2*k
    cols = range(r)
    families = dict(pack(n,r,base,k))
    ids = {w:i for i,w in enumerate(w for ws in families.values() for w in ws)}
    # All degree-k consequences in this weight.
    ideal = Elimination()
    entries = list(product(*(range(d) for d in n)))
    if k:
        for _,monomials in pack(n,r,base,k-1):
            for w in monomials:
                for entry in entries:
                    ideal.impose({ids[union(w,tuple((i,j,u) for j,u in enumerate(entry)))]:1
                                  for i in cols})
    # Every evaluation family uses independent representatives. Each
    # repeated outside column is paired with two copies v, -1-v.
    evaluations = Elimination()
    seen = set()
    for chosen in families:
        active = [i for i,c in enumerate(chosen) if c]
        avail = tuple(i for i in cols if i>=l and not chosen[i])
        num = sum(1+(i>=l and chosen[i]>1) for i in active)
        for picks in permutations(avail,num):
            it = iter(picks)
            groups = []
            for i in active:
                a = next(it)
                if i>=l and chosen[i]>1:
                    group = tuple(sorted((i,a,next(it))))
                elif i>=l:
                    group = tuple(sorted((i,a)))
                else:
                    group = (i,a)
                groups.append((group,chosen[i]))
            pattern = tuple(sorted(groups))
            if pattern in seen:
                continue
            seen.add(pattern)
            image = {}
            for group,_ in groups:
                for label in group:
                    image[label]=group[0]
            # Inactive base columns have one missing vector set to
            # zero. Every monomial therefore uses only the shown groups
            # for complete tensor factors, while retaining its base.
            rows = {}
            for nums,ws in families.items():
                if any(c and i not in image for i,c in enumerate(nums)):
                    continue
                if any(sum(nums[i] for i in group)!=amount for group,amount in groups):
                    continue
                sign = (-1)**sum(nums[group[-1]] for group,_ in groups)
                vals = [(nums[group[1]],nums[group[2]]) for group,_ in groups if len(group)==3]
                for v in product(*(range(y+1) for _,y in vals)):
                    factor = sign
                    for j,(_,y) in zip(v,vals):
                        factor *= comb(y,j)
                    exps = tuple(x+j for (x,_),j in zip(vals,v))
                    for w in ws:
                        word = tuple(sorted((image.get(i,i),j,x) for i,j,x in w))
                        row = rows.setdefault((word,exps),{})
                        add(row,ids[w],factor)
            for row in rows.values():
                evaluations.impose(row)
    # Verify the computed evaluation rows kill every ideal multiple
    # by checking the two row-echelon bases directly.
    for i,q in ideal.pivots.items():
        for j,v in evaluations.pivots.items():
            dot = int(i==j)-v.get(i,0)-q.get(j,0)
            dot += sum(c*v.get(u,0) for u,c in q.items())
            assert not dot
    total = len(ideal.pivots)+len(evaluations.pivots)
    print('dims',n,'r',r,'base',base,'k',k,'families',len(seen),
          'ideal',len(ideal.pivots),'evaluation',len(evaluations.pivots),
          'ambient',len(ids),flush=True)
    assert total == len(ids)


def short_boards():
    # With n=h+1<2h the contrasts are vacuous. The sign of the
    # completed permutation gives a nonzero vector with zero margins.
    for h in range(2,7):
        n = h+1
        margins = {}
        for row in permutations(range(n),h):
            missing = (set(range(n))-set(row)).pop()
            full = row+(missing,)
            sign = (-1)**sum(x>y for i,x in enumerate(full) for y in full[i+1:])
            for j in range(h):
                add(margins,(j,row[:j]+row[j+1:]),sign)
        assert n<2*h and not margins
    print('short injection arrays: 5 nonzero zero-margin examples')


if __name__ == '__main__':
    short_boards()
    check((2,2,2),2,[],1)
    check((2,2,2),4,[],2)
    check((2,2,2),5,[],2)
    check((2,2,2),4,[(1,0,0),(0,1,1)],1)
    check((2,2,1),5,[(2,0,1)],2)
    check((2,1,1),6,[],3)
    check((1,2,1,2),4,[],2)
