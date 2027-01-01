"""Owner's two-block probes, all shifts via integer butterfly sums."""
from fractions import Fraction as Q
from itertools import product


def test(rows, weights, budget):
    n = len(weights)
    spectrum = [0]*(1 << n)
    for x in rows:
        assert not spectrum[x]
        spectrum[x] = 1
    for i in range(n):
        d = 1 << i
        for j in range(1 << n):
            if j & d:
                a,b = spectrum[j-d], spectrum[j]
                spectrum[j-d],spectrum[j] = a+b,a-b
    mass = list(map(abs,spectrum))
    target = budget*len(rows)
    for i,w in enumerate(weights):
        a,b = (w-1).as_integer_ratio()
        target *= b
        d = 1 << i
        for j in range(1 << n):
            if j & d:
                u,v = mass[j-d],mass[j]
                mass[j-d],mass[j] = b*u+a*v,a*u+b*v
    assert max(mass) <= target
    return len(mass),mass.count(target)


def probe(h,heavy):
    size = 2*h+2
    u,v,w = Q(33,32),Q(17,16),Q(35,32)
    threshold = u*w
    weights = [u,v]+[w]*(size-1)+[threshold]*heavy
    budget = v*w**(2*h)*threshold**heavy
    assert budget <= 2 and u*v < threshold <= v*w
    pairs = [x for x in range(1 << size) if not x.bit_count()%2]
    shifts = tight = sets = 0
    for x,y in product(pairs,repeat=2):
        if not (x&y).bit_count()%2:
            continue
        if let_sample(h,x,y):
            continue
        U = list(range(4))
        V = [((x>>i)&1) + 2*((y>>i)&1) + 4*((1<<i) if i<size-1 else (1<<i)-1)
             for i in range(size)]
        masks = range(256) if heavy and h==1 else (0,1,17,107) if heavy else (0,)
        for mask in masks:
            rows = [r+(((mask>>j)&1)<<(size+1)) for j,r in enumerate(U+V)]
            cnt,eq = test(rows,weights,budget)
            shifts += cnt
            tight += eq
            sets += 1
    print(h,heavy,sets,shifts,tight,flush=True)


def let_sample(h,x,y):
    return h == 3 and (11*x+23*y)%17 != 0


if __name__=='__main__':
    for h in range(1,4):
        probe(h,0)
        if h<3:
            probe(h,1)
    print("PASS")
