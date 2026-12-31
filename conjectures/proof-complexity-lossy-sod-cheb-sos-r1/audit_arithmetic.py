"""Independent arithmetic for the external-proof audit of conjecture 19.

Use Python >=3.10 without -O.  No source verifier or third-party imports.
See AUDIT.md for the derivation and domain split.  Fractions and directed
integer bounds only. All reported decimals are rounded upward.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

SCALE = 10**24
PI = 3141592653589793238462643  # floor(pi * SCALE), checked below
PI_LO = F(314159, 100000)
PI_HI = F(31416, 10000)


def up(a, b):
    return -(-a // b)


def ceil(x):
    return up(x.numerator, x.denominator)


def upper_sqrt(x):
    return F(isqrt(ceil(x * SCALE**2)) + 1, SCALE)


def dec(x):
    m, r = divmod(ceil(x * 10**6), 10**6)
    return f"{m}.{r:06d}"


def atan_low(d):
    return sum(F((-1)**i, d**(2*i+1)*(2*i+1)) for i in range(20))


def exp_high(x):
    assert 0 <= x <= 1
    return sum(x**i/factorial(i) for i in range(13)) + F(2, factorial(13))


def sinc_low(x):
    assert 0 <= x <= 1
    return 1 - x*x/6 + x**4/120 - x**6/5040


def check_constants():
    p = 16*atan_low(5) - 4*atan_low(239)
    assert PI < SCALE*(p - F(4, 41*239**41))
    assert SCALE*(p + F(16, 41*5**41)) < PI+1
    assert PI_LO*SCALE < PI < PI+1 < PI_HI*SCALE
    assert exp_high(F(88, 100)) < F(24142, 10000)
    assert F(14142, 10000)**2 < 2
    assert (PI_LO/2 * sinc_low(PI_HI/8))**2 > F(233, 100)
    # Theorem 7, local cardinal functions
    h = [20*k*PI_LO/40*sinc_low(k*PI_HI/40) for k in range(8)]
    assert h[1]**2 > F('2.461') and 403*(1-(PI_HI/40)**2) > 400
    assert h[2]/2 > F('1.564') and h[2]**2 > F('9.78')
    assert h[4]/2 > F('3.09') and h[1]*h[3] > F('7.3')
    assert (3*PI_LO/20*sinc_low(3*PI_HI/20))**2 > 2*F('0.32')**2
    for left, right, v, a, j, T, factor in [
        ('2.461', '400', '1.564', '0.180', 1, 20, '1.10'),
        ('9.78', '201.5', '3.09', '0.084', 2, 20, '1.02'),
        ('32', '32', '16', F(1, 63), 1, 2, '1.02'),
    ]:
        a = F(a)
        assert (4*a*F(v))**2*(1-1/(2*F(left)))*(1-1/(2*F(right))) >= 1
        assert (1-(2*a)**2/6)*(1-(a/T)**2/2-a/(j*PI_LO-a))*F(factor) > 1
    # Small j. For the at most j distinct m in the third band, use m>=7+i.
    for j, target in enumerate(['1.17', '1.18', '1.38', '1.48', '1.55']):
        sig = F(1 if j else '0.5')
        b = sum(1/((1+h[m]**2)*(h[abs(m-j)]*h[m+j]-sig))
                for m in range(1, 5) if j != m)
        b += sum(1/((1+2*m*m)*(2*(m*m-j*j)-sig)) for m in range(5, 8))
        b += F(64, 2*95*1029)
        b += sum(1/((1+2*m*m)*(20*(m-j)-sig)) for m in range(7, 7+j))
        b += 1/(20*(128-sig))
        E = b * (F('1.5') + j*j*PI_HI**2/4)/2
        assert E < F(['0.122', '0.040', '0.300', '0.334', '0.359'][j])
        assert exp_high(E) * F('1' if j==0 else '1.10' if j==1 else '1.02') < F(target)
    H10 = sum(F(1, k) for k in range(1, 11))
    assert sum(F(1, 1+2*m*m) for m in range(1, 5)) + F(1, 9) < F('.640')
    assert F(3,8) + F(1,90) + F(1,20) < F('.437')
    assert F(41,96) + (H10-F(3,2))/20 + F(1,20) < F('.625')
    assert H10/10 - F(3,200) + H10/10 + F(1,20) < F('.625')
    for a, b, c in [('1.02','1.16','.625'),('1.10','1.16','.437'),('1','1.26',F(2,3))]:
        assert F(a)*exp_high(F('.345') + F('1.15')*F(b)*F(c)/2) < F('2.45')
    assert (F(1,17)+(PI_HI**2/6-1)/16)/2 < F('.050')
    assert F('1.02')*exp_high(F('.050') + F('1.02')*PI_HI**2/180) < F('1.20')


def check_last(theta, numerator, s_one=False):
    assert 0 <= theta < 1
    y = upper_sqrt(theta)
    assert y < 1
    bound = numerator / (1-y)**2
    assert 0 <= bound < (1 if s_one else F(88, 100)), (theta, bound)
    return bound


def kappa_ratio(t):
    return F(32,63)*(4+F(3,t)+F(1,t*(4*t+1)))*(3*PI_HI/16+F(1,2*t+1))


# Lower t, lower rho. Each box extends to the preceding rho, or to infinity.
BOXES = [(2,F(32)), (20,F(8)), (80,F(3)), (120,F(2)), (200,F(3,2)),
         (350,F(6,5)), (580,F(21,20)), (700,F(1))]


def tail(t, rho, high):
    """Uniform over t_actual >= t, rho <= rho_actual <= high, and 0 <= s/t_actual <= 1."""
    D = list(map(F, ['1.17', '1.18', '1.38', '1.48', '1.55', '2.45']))
    if t < 20:
        assert rho >= 16
        D = [F('1.20')]*6
        a = F(1)
        tail_sum = 1/(4*rho)
    else:
        a = F('2.33')
        tail_sum = (1/(4*a)+F(8,t))/rho
    Y = [1+rho*a*j*j for j in range(6)]
    R = [1+1/(2*v) for v in Y]
    # sinh(x)/x, with x^2 <= 4/rho <= 4. Successive omitted terms shrink by >=2.
    sinhc = sum((4/rho)**i/factorial(2*i+1) for i in range(10)) + 2*(4/rho)**10/factorial(21)
    P2 = 4*(1+1/(rho*t*t))*sinhc**2
    base = D[0]**2*P2/(2*t) + 2*(1+F(1,t))*P2*(
        sum(D[j]**2*R[j]/Y[j] for j in range(1,5)) + D[5]**2*R[5]*tail_sum)
    extra = (F('4.5')*R[1]+32*R[1]**2)*(1+F(1,t))**2 * D[5]**2*P2/(rho*t)
    worst = peak = F(0)
    for i in range(100):
        b = F(i,100)
        v = 0 if high is None else 4*max(F(0), b-F(2,t))**2/(high+F(4,t*t))
        den = (1+F(v,2)+F(v**2,24))**2
        U = (base+extra)/den
        theta = (1-b)*kappa_ratio(t)*U/(2*rho*t)
        top = F(i+1,100)*F(3,2)*PI_HI**2/252 * U * (1+(1-b)*U/(2*rho*t*t))
        worst = max(worst, check_last(theta, top))
        peak = max(peak, theta)
    print("Tail", t, rho, high, "theta <=", dec(peak), "s*x <=", dec(worst))


def cos_bounds(j, t):
    if j == 0:
        return SCALE, SCALE
    if 2*j == t:
        return 0, 0
    if 3*j == t:
        return SCALE//2, SCALE//2
    if 2*j > t:
        a, b = cos_bounds(t-j, t)
        return -b, -a
    # Evaluate cos(x) directly. Taylor terms through x^32 are alternating
    # and the x^34 term is less than 1/SCALE. Enclose every positive term.
    x = PI*j//t
    y = up((PI+1)*j, t)
    assert y*5 <= 8*SCALE and F(8,5)**34*SCALE < factorial(34)
    a = b = lo = hi = SCALE
    for k in range(1, 17):
        d = SCALE**2*2*k*(2*k-1)
        a = a*x*x//d
        b = up(b*y*y, d)
        lo += -b if k % 2 else a
        hi += -a if k % 2 else b
    return lo-1, hi


def nodes(t, M):
    z = []
    for j in range(t+1):
        a,b = cos_bounds(j,t)
        u, v = [up(M*SCALE - (M-1)*x, 2*SCALE) for x in (a,b)]
        assert u == v and (not z or u > z[-1])
        z.append(u)
    assert z[0] == 1 and z[-1] == M
    return z


def lagrange_sq(z):
    num = prod(z)
    return [F(num, x*prod(x-y for y in z if x!=y))**2 for x in z]


def cheb_int(t, x, den):
    """den^q T_q(x/den), q = 0,...,t."""
    v = [1,x]
    for q in range(2,t+1):
        v.append(2*x*v[-1]-den**2*v[-2])
    return v


def finite(t,n):
    assert n >= 4*t**4+16*t*t and n & (n-1) == 0
    H = n//2
    M = H//(2*t*t)
    z = nodes(t,M)
    c = [H//(2*t*x) for x in z]
    c[0] = H-sum(x*y for x,y in zip(z[1:],c[1:]))
    assert min(c)>=t and 2*c[0]>=H
    ell2 = lagrange_sq(z)
    small = t <= 22
    if small:
        N = 2*t+1
        w = [F(2*comb(2*N,N-i), (64*t*t*i*i-1)*comb(2*N,N)) for i in range(1,N+1,2)]
        alpha = sum(w)
        kap = alpha*sum(a/b for a,b in zip(lagrange_sq([i*i for i in range(1,N,2)]), w))-1
        div = cheb_int(t,M+1,M-1)
        val = [cheb_int(t,M+1-2*x,M-1) for x in z]
    else:
        alpha = PI_HI**2/(252*t*t)
        kap = t*kappa_ratio(t)-1
    # Scale by SCALE before bounding the slope. One unit is 10^-24.
    base = {}
    for q in (range(t+1) if small else [0]):
        W = [ceil(SCALE*a/y * (F(val[j][q],div[q])**2 if small else 1))
             for j,(a,y) in enumerate(zip(ell2,c))]
        for boost in (False,True):
            B = [4*v if boost and 3*x > 2*M else v for v,x in zip(W,z)]
            base[q,boost] = (sum(B), tuple(zip(B,c)))

    def single(b,s):
        """Bound S* for degree t-b and removal budget R."""
        R = 2*t+b-2*s-1
        vmax = 0
        for e in range(min(b,R//t)+1):
            q = b-e
            l = R-e*t
            overall, arr = base[q if small else 0, e==1 and R>=2*t]
            # ceil(v / max(1, y-l)) for each remaining count y
            slope = max((v-1)//(y-l)+1 if y>l else v for v,y in arr)
            out = overall+l*slope
            if not small:
                # cosh(q eta) >= 1 + 2q^2/M + (2/3) q^4/M^2
                out = up(out*(3*M*M)**2, (3*M*M+6*q*q*M+2*q**4)**2)
            vmax = max(vmax,out)
        return F(vmax,SCALE)

    sk = sw = worst = peak = F(0)
    who = 0
    # For larger t use the larger budget at s=1 for each b. Thus the
    # k-bound at s+1 is a w-bound at s, and one suffix maximum suffices.
    for s in range(t,0,-1):
        r = t-s
        if small:
            sw = max((single(b,s) for b in range(s+1,t+1)), default=F(0))
            sk = max(sw,single(s,s))
        else:
            sw = sk
            sk = max(sw,single(s,1))
        theta = r*kap*sw
        top = s*alpha*(n-sum(c))*sk*(1+r*sw)
        bound = check_last(theta,top,s==1)
        peak = max(peak,theta)
        if bound > worst:
            worst,who = bound,s
    return worst,who,peak


def run():
    check_constants()
    assert sum(F(2*comb(6,3-i), (64*i*i-1)*comb(6,3)) for i in (1,3)) == F(1448,60375)
    print("PASS rounding inequalities and t=1 constants")
    high = None
    for t, rho in BOXES:
        tail(t,rho,high)
        high = rho
    assert BOXES[-1][1] == 1 and BOXES[0][0] == 2
    assert all(t < u and a > b for (t,a),(u,b) in zip(BOXES,BOXES[1:]))
    for lo,hi in [(2,23), (23,BOXES[-1][0])]:
        pairs = 0
        worst = peak = F(0)
        for t in range(lo,hi):
            rho = min(r for t0,r in BOXES if t>=t0)
            n = 1 << (4*t**4 + 16*t*t - 1).bit_length()
            while n//(4*t*t) < rho*t*t+4:
                val, s, theta = finite(t,n)
                if val > worst:
                    worst, who = val, (t,n,s)
                peak = max(peak,theta)
                n *= 2
                pairs += 1
        print("Finite", lo, hi-1, pairs, "pairs, theta <=", dec(peak), "s*x <=", dec(worst), "at", who)
    print("PASS conjecture 19 arithmetic audit")


if __name__ == "__main__":
    run()
