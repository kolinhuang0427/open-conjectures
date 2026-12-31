"""Independent finite checks for weighted-load-r2. Run with the repo's .venv.

Only integer/rational operations and certified rational root isolation.
Finite feasibility certificates do not prove a universal upper bound.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, lcm, prod

from sympy import Matrix, Rational, eye, integer_nthroot, kronecker_product


def check(condition, *data):
    if not condition:
        raise AssertionError(data)


def root(x, k, up=False, scale=10**12):
    """Bracket an exact nonnegative kth root on a rational grid."""
    p = Q(x) * scale**k
    n, _ = integer_nthroot(p.numerator // p.denominator, k)
    if up and n**k < p:
        n += 1
    return Q(n, scale)


@cache
def phi_upper(m, n, flat):
    a = Matrix(m, n, flat)
    poly = (a.T * a).charpoly().as_poly()
    return sum(mult * root(high, 4, True)
               for (_, high), mult in poly.intervals(eps=Rational(1, 10**32)))


def residual(gates, target, m, n, weights):
    """Use independent integer scales for row and column charges.

    If d is a common denominator for the reciprocal weights, the sign
    coordinates give d*(M-E). Add column axes of length sqrt(C_j) with
    row coordinate d*E_ij/sqrt(C_j), then divide column vectors by d.
    """
    d = lcm(*weights)
    inverse = [d // w for w in weights]
    rows = [[t for t, a in enumerate(gates) if any(a[i*n:(i+1)*n])] for i in range(m)]
    cols = [[t for t, a in enumerate(gates) if any(a[j::n])] for j in range(n)]

    def slack(indices, w):
        return sum(w[t] for t in indices)**2 - sum(w[t]**2 for t in indices)

    R = [slack(i, weights) for i in rows]
    C = [slack(j, inverse) for j in cols]
    row_cost, col_cost = [Q(0)] * m, [Q(0)] * n
    for k, bit in enumerate(target):
        i, j = divmod(k, n)
        signs = [(a[k] > 0) - (a[k] < 0) for a in gates if a[k]]
        ell = len(signs)
        check(ell == len(set(rows[i]).intersection(cols[j])), i, j)
        err = bit - sum(signs)
        check(abs(err) <= max(0, ell-1), bit, signs)
        check(R[i]*C[j] >= (d*ell*(ell-1))**2, i, j)
        if err:
            cost = Q((d*err)**2, R[i]*C[j])
            check(4*cost <= 1, err, signs, weights)
            row_cost[i] += cost
            col_cost[j] += cost
    return max(row_cost), max(col_cost)


def exhaustive(m, n, h, u_alphabet, v_alphabet, denominator=1):
    # Group only identical outer products. Zero gates are excluded.
    types = Counter(tuple(x*y for x in a for y in b)
                    for a in product(u_alphabet, repeat=m) if any(a)
                    for b in product(v_alphabet, repeat=n) if any(b))
    valid = tested = classes = 0
    for gates in combinations_with_replacement(types, h):
        raw = factorial(h) * prod(types[a] for a in gates)
        raw //= prod(factorial(c) for c in Counter(gates).values())
        tested += raw
        sums = tuple(map(sum, zip(*gates)))
        if any(x not in (0, denominator) for x in sums):
            continue
        target = tuple(x // denominator for x in sums)
        valid += raw
        classes += 1
        # All grid assignments up to a common rescaling, including permutations.
        for w in product((1, 7), repeat=h):
            if min(w) == 1:
                check(max(residual(gates, target, m, n, w)) <= 1, gates, w)
        sizes = [(sum(any(a[i*n:(i+1)*n]) for i in range(m)),
                  sum(any(a[j::n]) for j in range(n))) for a in gates]
        check(all((x+y)**2 >= 4*x*y for x, y in sizes), sizes)
        # Both optimal charges x*sqrt(y/x) and y/sqrt(y/x) square to xy.
        check(all(x*x*Q(y,x) == y*y/Q(y,x) == x*y for x,y in sizes), sizes)
        volume_lower = sum(root(x*y, 2) for x,y in sizes)
        check(volume_lower >= phi_upper(m, n, target), gates, target)
    check(tested == sum(types.values())**h and valid > 0)
    print(f"{m}x{n}, h={h}, denominator={denominator}: "
          f"{valid}/{tested} ordered circuits Boolean, {classes} outer-product multisets")


def dense():
    check(residual([], (0,)*6, 2, 3, ()) == (0, 0))
    K = 10**70
    for n in (4, 5, 31):
        gates = [(K,)*(n*n), (1-K,)*(n*n)]
        for weights in ((1, 1), (1, K), (K, K-1)):
            cost = residual(gates, (1,)*(n*n), n, n, weights)
            check(cost == (Q(n,4),)*2, cost)
            # The sparse test saturates at 4 and fails at 5. One common
            # direction with lengths w_0 and 1/w_0 still suffices for J.
            check(sum(weights) >= weights[0] and
                  sum(Q(1,w) for w in weights) >= Q(1,weights[0]))
    # Full-rank dense target J-I with huge opposite coefficients on J.
    # Use a common direction and one direction per diagonal singleton,
    # with opposite signs on the singleton. Test nonuniform gate weights.
    n = 31
    pairs = list(product(range(n), repeat=2))
    gates = [(K,)*(n*n), (1-K,)*(n*n)] + [
        tuple(-int(i == j == t) for i,j in pairs) for t in range(n)]
    target = tuple(map(sum, zip(*gates)))
    w = [2**15, 2**15] + [2**t for t in range(n)]
    cost = residual(gates, target, n, n, w)
    check(min(cost) > 1, cost)
    for i,j in pairs:
        check(target[i*n+j] == w[0]*Q(1,w[0]) - (i == j)*w[2+i]*Q(1,w[2+j]))
    for t in w[2:]:
        for a,b,c in ((w[0], w[1], t), (Q(1,w[0]), Q(1,w[1]), Q(1,t))):
            check(a*a+c*c <= (a+b+c)**2)
    print("Empty circuit, four-collision boundary and dense cancellation through 31x31")


def spectral():
    # For 2x2 A, ||A||_*^2=sum(A_ij^2)+2|det A| and
    # Phi(A)^2=||A||_*+2 sqrt(|det A|). Compare by squaring twice.
    def norms(a,b,c,d):
        delta = abs(a*d-b*c)
        return a*a+b*b+c*c+d*d+2*delta, delta

    for a,b,c,d,e,f,g,h in product((-1,0,1), repeat=8):
        s, delta = norms(a*e+b*f, a*g+b*h, c*e+d*f, c*g+d*h)
        diff = norms(a,b,c,d)[0]*norms(e,f,g,h)[0] - s - 4*delta
        check(diff >= 0 and diff**2 >= 16*s*delta)
    # The Boolean Walsh Gram has zero first row/column. Its remaining
    # block is D/4*(I+J), stronger than the D-1 singular-value estimate.
    for s in range(1,7):
        D = 2**s
        B = Matrix(D,D,lambda i,j: (int(i & j).bit_count() % 2))
        H = Matrix.ones(D) - 2*B
        check(H*H.T == D*Matrix.eye(D))
        C = 4*B.T*B
        check(C[0,:].is_zero_matrix and C[:,0].is_zero_matrix)
        check(C[1:,1:] == D*(Matrix.eye(D-1)+Matrix.ones(D-1)))
        if s > 1:
            check(H == kronecker_product(old, Matrix([[1,1],[1,-1]])))
        old = H
    # Disjointness has eigenvalues phi and -1/phi. For every tensor
    # power, pair conjugates by k <-> s-k and check the characteristic
    # polynomial via the Lucas recurrence.
    seed = Matrix([[1,1],[1,0]])
    R = eye(1)
    lucas = [2,1]
    for s in range(1,6):
        R = kronecker_product(R,seed)
        lucas.append(lucas[-1]+lucas[-2])
        poly = R.charpoly().as_poly()
        z = poly.gen
        expect = 1
        for k in range((s+1)//2):
            expect *= (z**2-(-1)**k*lucas[s-2*k]*z+(-1)**s)**comb(s,k)
        if s%2 == 0:
            expect *= (z-(-1)**(s//2))**comb(s,s//2)
        check(poly == expect.as_poly(z), s)
    # (sqrt(phi)+1/sqrt(phi))^2 = sqrt(5)+2 > 4.
    check(2+root(5,2) > 4)
    check(1+root(2,2,True) < Q(5,2))
    print("6561 factor pairs, Walsh s=1..6, disjointness s=1..5")


def dual():
    # Scalar dual p=q=T=1 has eigenvalues 0,2. It witnesses both
    # forbidden variants. For any reciprocal weight use p=w^-2,q=w^2.
    check(2*2 > 1+1 and 2 > 2*Q(1,2)**2)
    for w in (Q(1,2), Q(1), Q(97,3)):
        p,q = w**-2, w**2
        check(p*q == 1 and p*w**2 + q/w**2 == 2)
    # Synthetic infeasible unit budgets for [[1,1],[1,0]], without a
    # circuit. p=q=ones, T=4/9*[[1,2],[2,-1]], use a Schur complement.
    t = Matrix([[4,8],[8,-4]])/9
    check(Matrix.eye(2)-t.T*t == Matrix.eye(2)/81)
    check(2*(t[0,0]+t[0,1]+t[1,0]) > 4)
    print("Scalar tightness and dual certificates for excluded budgets")


def restriction_blocks():
    # Translation by X permutes columns. Count common gates for the
    # entire row X=0 via subspaces of the actual kernel of each Y.
    d = 3
    spaces = {frozenset([0])}
    for x in range(1, 2**d):
        spaces |= {s.union(y ^ x for y in s) for s in spaces}
    check(len(spaces) == 16)
    costs = []
    for rows in product(range(2**d), repeat=d):
        kernel = {x for x in range(2**d)
                  if all((x & r).bit_count() % 2 == 0 for r in rows)}
        gate_dims = [len(s).bit_length()-1 for s in spaces if s <= kernel]
        out = int(len(kernel) == 1)
        check(sum((-1)**j * 2**(j*(j-1)//2) for j in gate_dims) == out)
        error = out - sum((-1)**j for j in gate_dims)
        if error:
            k = len(gate_dims)
            costs.append(Q(error, k*(k-1))**2)
    check(costs == [Q(1,400)]*49 and sum(costs) < 1)
    print("512x512 restriction circuit: all-weight row cost <= 49/400")


def obstruction():
    for d in range(1,33):
        N = 2**(d*d)
        def frames(n,k):
            return prod(2**n-2**i for i in range(k))
        g = frames(d,d)
        row = [Q(frames(d,k),frames(k,k)) for k in range(d+1)]
        check(all(x.denominator == 1 for x in row))
        r = sum(row)
        check(sum(x*(-1)**k*2**(k*(k-1)//2) for k,x in enumerate(row)) == 0)
        check(4*g > N and N <= r**4 <= (4*(d+1))**4*N)
        if d == 11:
            check(r == 8933488744 and (N*r)**6 < 2**330*g**5)
        if d > 4:
            continue
        # Full Fourier transform on all binary d-by-d matrices.
        def invertible(x):
            span = {0}
            for i in range(d):
                v = (x >> (i*d)) & (2**d-1)
                if v in span:
                    return 0
                span |= {a ^ v for a in span}
            return 1
        f = [invertible(i) for i in range(N)]
        a = f.copy()
        for k in range(d*d):
            step = 2**k
            for i in range(N):
                if not i & step:
                    x,y = a[i], a[i+step]
                    a[i],a[i+step] = x+y,x-y
        check(a[0] == g and sum(f) == g)
        check(all(a[i] == (-1)**d*2**(d*(d-1)//2) for i in range(N) if f[i]))
        check(sum(map(abs,a))**2 <= N*N*g <= N*N*r**4)
    print("Binary invertible differences d=1..32, full spectra d=1..4")


def ye_bound():
    # Ye 2612.27217v1 (18.13)-(18.16). Bound the two 40-term sums
    # using rational kth roots. Clear logarithms by exponentiation.
    # A=2^(5R); for tau=a/8, 2^(40 F_tau)=C^40/(L^a B^(8-a)).
    A, L, B = Q(5**10, 2**15*3**3), Q(2*5**5, 3**3), Q(5**5, 2**8*11)
    def power(x, a, b, up):
        return root(x**a, b, up)
    for a, lo in ((3,376), (4,377)):
        for up in (False, True):
            total = 0
            for j in range(20,0,-1):
                v, unext = Q(j,20), Q(j-1,100)
                du = Q(81 if j==20 else 1,100)
                total += du * power(Q(12,11),8-a,8,up)*power(2+power(v,8,a,up),a,8,up)
                total += Q(1,20)*power(Q(1,11)+power(unext,8,8-a,up),8-a,8,up)
            z = total**40 / (L**a * B**(8-a))
            check(A**lo < z**125 < A**(lo+1), a, up)
    print("Ye staircase: 0.376 < F_(3/8)/R < 0.377 < gamma < 0.378")


if __name__ == "__main__":
    try:
        dual()
        dense()
        ternary = (-1, 0, 1)
        exhaustive(2,2,2,range(-2,3),range(-2,3))
        exhaustive(2,2,2,range(-2,3),range(-2,3),2)
        exhaustive(2,3,3,ternary,ternary)
        exhaustive(3,3,2,ternary,ternary)
        exhaustive(2,2,4,ternary,ternary)
        spectral()
        restriction_blocks()
        obstruction()
        ye_bound()
    except Exception:
        print("FAIL")
        raise
    print("PASS")
