"""Owner integer certificate for the supplementary large-row argument."""

from fractions import Fraction as Q


B = 10**10
END = 2766
BEGIN = 2667


def log_series(x):
    z = (x-1)/(x+1)
    return 2*sum(z**i/i for i in range(1, 34, 2))


def log_charge(b):
    if not b & (b-1):
        return B//(b.bit_length()-1)
    t = b.bit_length()-1
    small = log_series(Q(b, 2**t))
    l = log_series(Q(2))
    err = Q(1, 3**35)
    low = B*l//(t*l+small+err)
    high = B*(l+err)//(t*(l+err)+small)
    assert low == high
    return int(low)


def length(m, b):
    x, d = 1, 0
    while x < m:
        x *= b
        d += 1
    return d


def critical_widths(m):
    # For each possible drop include the smallest width admitting it.
    y = (15*m+3)//4
    for a in range(2, length(y, 2)+1):
        lo, hi = 1, m
        while hi > lo+1:
            x = (lo+hi)//2
            if x**a >= y:
                hi = x
            else:
                lo = x
        assert (hi-1)**a < y <= hi**a
        yield hi, a


def main():
    q = [0, 0] + [log_charge(b) for b in range(2, END+1)]
    c = [x+1 for x in q]
    P = [[0]*129 for _ in range(128)]
    T = [0, 0]
    for m in range(2, 128):
        for b in range(127, 1, -1):
            P[m][b] = max(P[m][b+1], c[b]+P[m-length(m, b)][b])
        T.append(max(T[-1], P[m][2]))
    print("small cutoff", T[127])
    margins = []
    for m in range(128, END+1):
        branches = list(critical_widths(m))
        score = max(c[b]+T[m-a] for b, a in branches)
        direct = max(c[b]+T[m-length((15*m+3)//4, b)] for b in range(2, m+1))
        assert score == direct
        T.append(max(T[-1], score, (m-1)*c[m]))
        margin = (m-1)*q[m]-score
        if m == BEGIN-1:
            print("preceding margin", margin)
        if m >= BEGIN:
            assert margin > 0
            margins.append((margin, m))
    print("verified interval", BEGIN, END, "minimum gap", min(margins))
    assert length((15*(END+1)+3)//4, 2) <= END+1-BEGIN
    # Numerical comparisons in 29.
    assert Q(11, 4)**13 < Q(15, 4)**10
    assert 7*Q(2, 3) > Q(13, 3)
    assert Q(2**5, 6) > Q(15, 4)
    for rho in range(5):
        for delta in range(rho+1):
            for b in range(2, 9):
                if 4*b**rho >= 15*(rho+1):
                    continue
                assert rho == 0 or b <= 7
                if b**delta >= 4:
                    assert Q(15*128, 4*b**delta)+delta*b**delta <= 128
    assert 3**4+3 < 128 and 2**6+2 < 128
    assert Q(128, 6)/(7*Q(3, 4)) > 4
    assert Q(128, 12)/(7*Q(3, 4)) > 2
    print("owner charge checks passed")


if __name__ == "__main__":
    main()
