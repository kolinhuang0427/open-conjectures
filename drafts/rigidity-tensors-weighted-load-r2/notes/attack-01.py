"""Integer search for a violation on equality gates. See attack-01.md."""
from fractions import Fraction
from itertools import product


def table_coefficients(truth, d):
    """Multilinear coefficients indexed by masks, using Boolean-lattice inversion."""
    a = [(truth >> i) & 1 for i in range(1 << d)]
    for j in range(d):
        for s in range(1 << d):
            if s & (1 << j):
                a[s] -= a[s ^ (1 << j)]
    return a


def subspace_counts(d, q):
    """Row t lists counts of j-subspaces in a fixed t-dimensional space."""
    c = [[1]]
    for t in range(1, d+1):
        prev = c[-1]
        c.append([1] + [prev[j-1] + q**j * prev[j] for j in range(1,t)] + [1])
    return c


def check(name, cases):
    maximum = Fraction(0)
    count = 0
    best = None
    for signature, a, multiplicities in cases:
        count += 1
        k = sum(m for x, m in zip(a, multiplicities, strict=True) if x)
        mass = sum(abs(x)*m for x, m in zip(a, multiplicities, strict=True))
        if mass > k*k:
            raise RuntimeError((name, signature, a, k, mass))
        if k >= 2 and mass > maximum*k*k:
            maximum = Fraction(mass,k*k)
            best = (signature, k, mass)
    print(name, 'count', count, 'max mass/k^2 for k >= 2', maximum, 'at', best)


def all_tables():
    for d in range(1,5):
        for truth in range(1 << (1 << d)):
            yield (d,truth), table_coefficients(truth,d), [1]*(1 << d)


def by_rank(q):
    for d in range(1,13):
        c = subspace_counts(d,q)
        for truth in product(range(2), repeat=d+1):
            a = []
            for t in range(d+1):
                a.append(truth[t]-sum(c[t][j]*a[j] for j in range(t)))
            yield (d,truth), a, c[d]


if __name__ == '__main__':
    check('Boolean tables', all_tables())
    for q in [2,3,4,5,8]:
        check('subspace lattice over F_'+str(q), by_rank(q))
