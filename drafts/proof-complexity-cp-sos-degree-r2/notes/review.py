"""Independent exact spot checks for proof.md and moment-cutoff.md.

Run with python3 review.py [--large]. Standard library only. No owner code.
Monomials are sorted tuples of variable indices. The modular rank tests certify
two matching lower bounds over the reals using integer evaluation points.
Other computations use integers and fractions throughout.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement as multisets
from itertools import permutations, product
from math import factorial, prod
from random import Random

PRIME = 1009


def check(ok, *witness):
    if not ok:
        raise ArithmeticError(witness)


def insert(pivots, row):
    """Incremental sparse row elimination over F_1009."""
    row = {i: x % PRIME for i, x in row.items() if x % PRIME}
    while row:
        lead = min(row)
        if lead not in pivots:
            inv = pow(row[lead], -1, PRIME)
            pivots[lead] = {i: (x * inv) % PRIME for i, x in row.items()}
            return
        scale = row[lead]
        for i, x in pivots[lead].items():
            y = (row.get(i, 0) - scale * x) % PRIME
            if y:
                row[i] = y
            else:
                row.pop(i, None)


def arrays(n, h):
    """Ranks of coordinate-independent arrays and disjoint-pair differences."""
    labels = range(n)
    pos = {a: i for i, a in enumerate(permutations(labels, h))}
    low, alt = {}, {}
    for j in range(h):
        for a in permutations(labels, h - 1):
            insert(low, {pos[a[:j] + (x,) + a[j:]]: 1 for x in labels if x not in a})
    for u in permutations(labels, 2 * h):
        if any(a > b for a, b in zip(u[::2], u[1::2])):
            continue
        insert(alt, {pos[a]: (-1)**sum(x != y for x, y in zip(a, u[::2]))
                     for a in product(*zip(u[::2], u[1::2]))})
    check(len(low) + len(alt) == len(pos), n, h, len(low), len(alt))
    return len(low), len(alt)


def times(*monomials):
    return tuple(sorted(sum(monomials, ())))


def groups(n, a):
    start = a * sum(n)
    for size in n:
        yield range(start, start + size)
        start += size


def basis(n, b, k):
    for full in multisets(range(len(b)), k):
        slots = [multisets(g, int(e) + full.count(a))
                 for a, row in enumerate(b) for g, e in zip(groups(n, a), row)]
        for choice in product(*slots):
            yield sum(choice, ())


def equations(n, r):
    return tuple(zip(*(product(*groups(n, a)) for a in range(r))))


def point(rng, n, b, full):
    """An integer sparse zero. Each block sums to zero, verified separately."""
    u = [0] * (len(b) * sum(n))
    active = set(full)
    free = [a for a, row in enumerate(b) if a not in active and not any(map(int, row))]
    rng.shuffle(free)
    for a, row in enumerate(b):
        if a in active or any(map(int, row)):
            vals = [rng.randint(1, 25) for _ in range(sum(n))]
            if a not in active:
                zero = rng.choice([j for j, e in enumerate(row) if e == '0'])
                for i in list(groups(n, 0))[zero]:
                    vals[i] = 0
            start = a * sum(n)
            u[start:start + sum(n)] = vals
            if a in active:
                scales = [-1]
                if not any(map(int, row)) and full.count(a) >= 2:
                    c = rng.randint(1, 17)
                    scales = [c, -1-c]
                for c in scales:
                    j = free.pop() * sum(n)
                    u[j:j + sum(n)] = [v * (c if i < n[0] else 1)
                                       for i, v in enumerate(vals)]
    return u


def evaluate(mon, u):
    return prod(u[i] for i in mon)


def sparse(n, r, rows, k):
    """Actual degree/weight ideal span versus point evaluations on its zero set."""
    b = rows + ('0' * len(n),) * (r - len(rows))
    t = len(rows) + 2*k
    check(t <= r, n, r, b, k)
    eq = equations(n, r)
    pos = {mon: i for i, mon in enumerate(basis(n, b, k))}
    ideal, values = {}, {}
    if k:
        for h in basis(n, b, k - 1):
            for terms in eq:
                insert(ideal, {pos[times(h, term)]: 1 for term in terms})
    rng = Random(374)
    allocations = list(multisets(range(r), k))
    for step in range(30 * len(pos)):
        if len(ideal) + len(values) == len(pos):
            return len(ideal), len(values), step
        u = point(rng, n, b, allocations[step % len(allocations)])
        used = sum(any(u[i] for g in groups(n, a) for i in g) for a in range(r))
        check(used <= t and all(sum(evaluate(v, u) for v in terms) == 0
                                for terms in eq), 'bad zero', u)
        insert(values, {i: evaluate(mon, u) for mon, i in pos.items()})
    check(False, 'ranks did not match', n, b, k, len(ideal), len(values), len(pos))


def test_ranks(large):
    print('array (n,h): independent-of-one-coordinate span, difference rank')
    for h in (1, 2, 3):
        for n in (2*h, 2*h+1):
            print((n, h), arrays(n, h))
    print('sparse (dimensions,r,nonzero residual rows,k): ideal rank, evaluation rank, trials')
    cases = [
        ((2, 2), 4, (), 2),
        ((2, 2, 2), 4, (), 2),
        ((2, 2, 1), 4, ('100', '001'), 1),
        ((2, 2, 1), 4, ('011', '110'), 1),
        ((2, 1, 1), 6, ('100', '100'), 2),
        ((2, 1, 1), 6, ('011', '011'), 2),
        ((2, 1, 1), 6, (), 3),
        ((1, 1, 1), 7, ('210',), 3),
        ((2, 1, 2, 1), 5, ('1000',), 2),
        ((2, 1, 2, 1), 5, ('0111',), 2),
        ((2, 2, 1), 3, ('120', '012', '101'), 0),
        ((2, 2, 1), 3, (), 0),
    ]
    if large:
        cases.extend([((2, 1, 1), 7, ('210',), 3),
                      ((1, 2, 1, 2), 5, ('0111',), 2)])
    for case in cases:
        print(case, sparse(*case), flush=True)


def nullspace(rows, ncols):
    """Rational column vectors annihilated by all the given rows."""
    pivots = {}
    for row in rows:
        for i, base in sorted(pivots.items()):
            if row[i]:
                row = [x - row[i]*y for x, y in zip(row, base)]
        i = next((j for j, x in enumerate(row) if x), None)
        if i is not None:
            pivots[i] = [Fraction(x, row[i]) for x in row]
    for free in range(ncols):
        if free not in pivots:
            v = [0]*ncols
            v[free] = 1
            for i, base in sorted(pivots.items(), reverse=True):
                v[i] = -sum(x*y for x, y in zip(base, v))
            yield v


def moment(mon, p, r, S, d, u):
    """|C|! times the test M at scalar A=3."""
    a = tuple(i for i in mon if i//p in S)
    if len(a) != d:
        return 0
    c = tuple(i for i in mon if i//p not in S)
    used = sorted({i//p for i in c})
    if c != tuple(j*p+i for j in used for i in range(p)):
        return 0
    return evaluate(a, u) * 3**len(used) * factorial(r-len(S)-len(used))


def grid(p, r, S, size, rows):
    """Scalar zero configurations with last full column minus the others' sum."""
    check(S, 'grid requires nonempty S')
    for vals in product(range(1, size+1), repeat=len(S)-1):
        u = [1]*(p*r)
        for i, value in zip(S, vals):
            u[i*p] = value
        j = S[-1]
        slot = rows[j].index('0') if len(S) == 1 else 0
        u[p*j + slot] = -sum(vals)
        check(sum(prod(u[i*p:i*p+p]) for i in S) == 0, 'nonzero sum', S, u)
        yield u


def higher_kernel(p, r, d, rows):
    """The tested space contains the true higher-test kernel in this weight."""
    m = (p*(r+1)-1)//2
    rows = rows + ('0'*p,)*(r-len(rows))
    B = sum(int(e) for row in rows for e in row)
    check(B <= m and all(len(row) == p and '0' in row for row in rows), rows)
    K = (m-B)//p
    mons = [v for k in range(K+1) for v in basis((1,)*p, rows, k)]
    checks = []
    for s in range(1, r+1):
        for S in combinations(range(r), s):
            if any(i not in S and row != '0'*p for i, row in enumerate(rows)):
                continue
            for e in range(d+1, m+1):
                if 2*e < p*s or (e-B) % p:
                    continue
                for u in grid(p, r, S, K+1, rows):
                    checks.append([moment(v, p, r, S, e, u) for v in mons])
    return mons, list(nullspace(checks, len(mons)))


def descend(p, r, s, d, b, c):
    """Check the polarized identity (4) on two whole higher-test kernels."""
    check(2*d >= p*s, 'target not eligible')
    left, L = higher_kernel(p, r, d, b)
    right, R = higher_kernel(p, r, d, c)
    S = tuple(range(s))
    targets = grid(p, r, S, 5, b) if s else [()]
    touched = 0
    for u in targets:
        def M(v, a):
            return moment(v, p, r, S, a, u)
        matrix = [[factorial(r-s)*M(times(x,y), 2*d) - M(x,d)*M(y,d)
                   for y in right] for x in left]
        touched += sum(bool(v) for row in matrix for v in row)
        for a, z in product(L, R):
            test = sum(a[i]*z[j]*v for i, row in enumerate(matrix)
                       for j, v in enumerate(row) if v)
            check(test == 0, 'polarization', p, r, s, d, b, c, a, z, u, test)
    check(touched, 'discrepancy already identically zero', b, c)
    return len(left), len(right), len(L), len(R), touched


def test_descent():
    print('descent (p,r,s,d,left,right): two basis sizes, two nullities, raw nonzeros')
    cases = [
        (3, 1, 0, 0, ('100',), ('011',)),
        (4, 1, 0, 0, ('1100',), ('0011',)),
        (3, 3, 0, 0, ('100',), ('011',)),
        (3, 5, 0, 0, ('100',), ('011',)),
        (3, 5, 0, 0, ('100', '010'), ('011', '101')),
        (3, 3, 1, 2, ('100', '100'), ('300', '011')),
        (3, 3, 1, 2, ('300',), ('100',)),
        (3, 5, 2, 3, ('200', '010', '100'), ('200', '010', '011')),
        (4, 4, 1, 2, ('1000', '1000'), ('3000', '0111')),
        (5, 4, 2, 5, ('20000', '11100', '10000'), ('20000', '11100', '01111')),
        (3, 5, 0, 0, (), ()),
    ]
    for case in cases:
        print(case, descend(*case), flush=True)


def through(nvar, degree):
    return [m for d in range(degree+1) for m in multisets(range(nvar), d)]


def psd_rank(rows):
    """Exact Schur complements, pivoting on a sparsest remaining row."""
    rank = 0
    while rows:
        i = min(rows, key=lambda j: len(rows[j]))
        row = rows.pop(i)
        if not row:
            continue
        pivot = row.pop(i, 0)
        check(pivot > 0, 'nonpositive pivot in nonzero row', i, pivot)
        rank += 1
        for j, a in row.items():
            rows[j].pop(i)
            scale = Fraction(a, pivot)
            for k, b in row.items():
                v = rows[j].get(k, 0) - scale*b
                if v:
                    rows[j][k] = v
                else:
                    rows[j].pop(k, None)
    return rank


def zero_moment(n, r, mon):
    """Unnormalized moments of explicit real zeros of H, for r=1 or 2."""
    # Each column omits a mode, summed over choices. Remaining coordinates
    # are independent uniform draws from {-3,-1,1,3}.
    powers = Counter(mon)
    base = 0
    if all(e % 2 == 0 for e in powers.values()):
        base = prod(sum(not any(i in powers for i in g) for g in groups(n, a))
                    for a in range(r))
        base *= prod((1+3**e)//2 for e in powers.values())
    if r == 1:
        return base
    # Add all pairs of opposite coordinate tensors. The two vector tuples
    # share independent random signs by mode and differ in the last mode.
    pair = 1
    for g in groups(n, 0):
        indices = [i % sum(n) for i in mon if i % sum(n) in g]
        if len(indices) % 2 or len(set(indices)) > 1:
            return base
        if not indices:
            pair *= len(g)
    return base + pair*(-1)**sum(i >= 2*sum(n)-n[-1] for i in mon)


def cutoff(p, r):
    """Build E explicitly at 2r+p-1 for a mode flattening of rank r+1."""
    n = (r+1, r+1) + (1,)*(p-2)
    D = 2*r+p-1
    nv = r*sum(n)
    eq = equations(n, r)
    diagonal = eq[::r+2]
    # r! Lambda plus corrections supported on degrees 2d in selected columns.
    base = Counter({(): factorial(r)})
    for level in range(1, r+1):
        for cols in combinations(range(r), level):
            for terms in product(diagonal, repeat=level):
                base[times(*(row[a] for row, a in zip(terms, cols)))] = factorial(r-level)
    if r == 2:
        # The degree-two correction uses one coordinate unit vector and
        # Lambda on the other column.
        for i in range(nv):
            base[(i, i)] += 100
            for row in diagonal:
                base[times((i, i), row[1 - i//sum(n)])] += 100

    @cache
    def E(mon):
        value = base[mon]
        if len(mon) % 2 == 0 and len(mon) >= 2*r:
            d = len(mon)//2
            value += 10**(2*d*d) * zero_moment(n, r, mon)
        return value

    check(E(()) > 0, 'normalization')
    checks = 0
    for h in through(nv, D-p):
        for row in eq:
            check(sum(E(times(h, v)) for v in row) == (row in diagonal)*E(h),
                  'equation', p, r, h, row)
            checks += 1
    mons = through(nv, D//2)
    rows = {i: {j: val for j, y in enumerate(mons) if (val := E(times(x,y)))}
            for i, x in enumerate(mons)}
    rank = psd_rank(rows)
    check(D//2 <= p and len(mons)-rank == len(eq)*(D//2 == p),
          'unexpected Gram nullity', p, r, len(mons), rank)
    return checks, len(mons), rank


def test_cutoffs():
    print('cutoff (p,r): equation multiples, matrix size, PSD rank')
    for p, r in [(p, 1) for p in range(2, 7)] + [(2, 2), (3, 2)]:
        print((p, r), cutoff(p, r), flush=True)


def signed_orders(t):
    for perm in permutations(range(t)):
        inv = sum(a > b for i, a in enumerate(perm) for b in perm[i+1:])
        yield perm, (-1)**inv


def minor_identities(p, r):
    """Coefficientwise telescoping and minors for the identity flattening."""
    n = (r+1, r+1) + (1,)*(p-2)
    eq = equations(n, r)
    rows = range(r+1)

    def entry(i, j, subtract):
        terms = [(m, 1) for m in eq[i*(r+1)+j]]
        if subtract and i == j:
            terms.append(((), -1))
        return terms

    # Det(H) - det(I), using columns of I before the changed column.
    rhs = Counter()
    for j in rows:
        for perm, sign in signed_orders(r+1):
            if any(perm[i] != i for i in range(j)):
                continue
            factors = [entry(perm[c], c, c == j) for c in range(j, r+1)]
            for terms in product(*factors):
                mon = times(*(x for x, _ in terms))
                rhs[mon] += sign*prod(y for _, y in terms)
    result = {k: v for k, v in rhs.items() if v}
    check(result == {(): -1} and max(map(len, rhs)) == p*(r+1), 'det', p, r, result)

    def delta(I, J):
        ans = Counter()
        for perm, sign in signed_orders(len(I)):
            mon = tuple(sorted(a*sum(n) + I[i] for a, i in zip(J, perm)))
            ans[mon] += sign
        return {x: y for x, y in ans.items() if y}

    total = 0
    for t in range(r+1):
        for I, J in product(combinations(rows, t), combinations(range(r), t)):
            for i in rows:
                if i in I:
                    continue
                ext = I + (i,)
                diff = Counter(delta(I, J))
                for k in range(r):
                    enlarged = delta(ext, J + (k,))
                    check(bool(enlarged) == (k not in J), 'repeated column')
                    B = eq[i][k][1:]  # row zero, column i, mode one removed
                    for mon, sign in enlarged.items():
                        diff[times(mon, B)] -= sign
                for j, row in enumerate(ext):
                    cofactor = delta(ext[:j] + ext[j+1:], J)
                    for mon, sign in cofactor.items():
                        for term, coeff in entry(row, i, True):
                            diff[times(mon, term)] += sign*coeff*(-1)**(j+t)
                check(not any(diff.values()), 'minor', p, r, I, J, i)
                total += 1
    return total


def arithmetic():
    """Degree bookkeeping stress, including odd degrees and equality cases."""
    pairs = skew = boundary = 0
    for p, r in product(range(2, 10), range(1, 9)):
        D = p*(r+1)-1
        m = D//2
        cutoff_m = (2*r+p-1)//2
        next_m = (2*r+p)//2
        for t in range(r):
            check(t+1 <= next_m-1 and t+p-1 <= 2*next_m-1-(t+1), 'Cauchy', p, r, t)
        for d in range(cutoff_m+1):
            for k in range(d//p+1):
                ell = min(r, d-p*k)
                check(ell+2*k <= min(d, r), 'support cutoff', p, r, d, k)
        for s in range(r+1):
            for d in range((p*s+1)//2, m+1):
                check(D-p-2*d <= p*(r-s)-1, 'equation', p, r, s, d)
                for ell in range(r-s+1):
                    for B in range(ell, (p-1)*ell+1):
                        C = p*ell-B
                        for a in range(max(0, 2*d-m+C), min(2*d, m-B)+1):
                            other = 2*d-a
                            for k in range(int(B == 0), (m-a-B)//p+1):
                                for j in range(int(C == 0), (m-other-C)//p+1):
                                    x, y = a+B+p*k, other+C+p*j
                                    t, u = ell+2*k, ell+2*j
                                    pairs += 1
                                    skew += B != C
                                    boundary += 2*(x-d) == p*t
                                    check(2*(x+y-2*d) == p*(t+u), 'balance')
                                    for i, size in ((x,t), (y,u)):
                                        if 2*(i-d) >= p*size:
                                            check(d < i <= m and size <= r-s and
                                                  2*i >= p*(s+size) and
                                                  m-i-p <= p*(r-s-size)-1,
                                                  'eligibility', p, r, s, d, i, size)
    return pairs, skew, boundary


if __name__ == '__main__':
    args = ArgumentParser(description=__doc__)
    args.add_argument('--large', action='store_true', help='include two larger sparse ranks')
    test_ranks(args.parse_args().large)
    test_descent()
    test_cutoffs()
    count = sum(minor_identities(p, r) for p, r in product(range(2, 7), range(1, 4)))
    print('15 determinant certificates, minor substitutions:', count)
    print('paired budgets, unequal B, equality in (6):', arithmetic())
    print('PASS — independent finite checks only')
