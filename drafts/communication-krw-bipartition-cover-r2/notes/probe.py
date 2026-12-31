"""Check small four-party cylinders and the constants in the proposed cover bound."""


def scan():
    # Each mask on a 2 x 2 x 2 x 2 cube. Take the four maximal projections.
    pairs = []
    for i in range(4):
        bit = 1 << i
        pairs.append([(1 << x) | (1 << (x ^ bit)) for x in range(16) if x & bit == 0])
    counts = [0] * 17
    need_fibres = 0
    for f in range(1, 1 << 16):
        cover = [sum(p for p in rows if p & f) for rows in pairs]
        if f != cover[0] & cover[1] & cover[2] & cover[3]:
            continue
        m = f.bit_count()
        counts[m] += 1
        cost = min(s.bit_count() for s in cover)
        if m <= 8:
            # Single-player row groups can be padded to m cells each.
            if cost**7 > m*16**6:
                need_fibres += 1
            cost = min(cost, 2*m)
        if cost**7 > m*16**6:
            raise ArithmeticError((f, cost))
    print("binary cylinders by cardinality", counts[1:], "total", sum(counts),
          "requiring a second bound", need_fibres)


def sphere():
    # An actual finite obstruction to the old exponent for the enlarged LP.
    q = 72*127**28 + 1
    if pow(7, q-1, q) != 1 or any(pow(7, (q-1)//p, q) == 1 for p in (2, 3, 127)):
        raise ArithmeticError("primality")
    if not (3*42 < 127 and 127**28 <= q):
        raise ArithmeticError("base")
    b = -(-43**28 // (28*42**2+1))
    # [b/(q+1)]^7 / (b/q^3)
    ratio = b**6*q**3 // (q+1)**7
    if ratio <= 1 or not 4*13**7 < 16**7:
        raise ArithmeticError("threshold")
    print("sphere size at least", b, "seventh-power ratio at least", ratio)
    # For the upper estimate on the actual sphere use |B| <= 43^28.
    # cost <= |B|/q <= 2^-u0 and density >= 2^-D0.
    u0 = (q//43**28).bit_length()-1
    D0 = ((q**3-1)//b).bit_length()
    if D0 > u0**2 + 7*u0:
        raise ArithmeticError("new inequality")
    print("u >=", u0, "D <=", D0, "u^2+7u >=", u0**2+7*u0)


if __name__ == "__main__":
    scan()
    sphere()
