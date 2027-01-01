"""Owner calculations for 25, with exact integers throughout."""


def cap(b, h, d):
    return b**(d-1)*(h-d+2)


def J(m, k):
    table = [0]*(m+1)
    for rows in range(2, m+1):
        for a in range(2, rows+1):
            for b in range(2, a+1):
                x, t = a, 0
                while x > 1:
                    x, t = x*(b-1)//b, t+1
                v, top = 0, (b*k)**(2*t)
                while top >= b:
                    v, top = v+1, top//b
                table[rows] = max(table[rows], v+table[rows//a])
    return table[m]


def steps(b, u):
    counts = [u]
    while u > 1:
        t, p = 0, 1
        while p < u:
            p, t = b*p, t+1
        u -= t
        counts.append(u)
    return counts


def main():
    tests = 0
    for b in range(2, 16):
        for h in range(1, 33):
            for d in range(2, h+2):
                assert b*h <= cap(b, h, d) <= b**h
                for e in range(2, d):
                    tests += 1
                    assert b*cap(b, h-(d-e), e) <= cap(b, h, d)
    print("monotonicity and rank drops", tests)
    assert J(7, 64) == 37 and steps(2, 7) == [7, 4, 2, 1]
    print("m=7 k=64", J(7, 64), "vs", (len(steps(2, 7))-1)*14)
    for b in (2, 3, 4, 5, 6, 7):
        k = b**20
        for m in range(2, 101):
            if (len(steps(b, m))-1)*42 > J(m, k):
                print(b, "sampled first uniform-width overshoot", m, steps(b, m))
                break
        else:
            print(b, "no overshoot through 100")
    print("owner row-removal arithmetic checks passed")


if __name__ == "__main__":
    main()
