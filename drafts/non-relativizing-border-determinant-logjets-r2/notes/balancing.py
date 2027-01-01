"""Author tests of the circuit corollary. All examples are over integers."""
from functools import lru_cache
from itertools import product
from math import isqrt
from random import Random


# Each input is ('x', linear coefficient at the chosen point, constant).
# Binary operation records use indices of earlier nodes.
def truncated(gates, d):
    values = []
    for op, a, b in gates:
        if op == "x":
            v = [b, a]+[0]*(d-1)
        elif op == "+":
            v = [u+w for u, w in zip(values[a], values[b])]
        else:
            assert op == "*"
            v = [sum(values[a][j]*values[b][e-j] for j in range(e+1))
                 for e in range(d+1)]
        values.append(v)
    return values


def homogeneous(gates, d):
    nodes = []
    polys = []
    const = []

    def put(e, op, *args):
        nodes.append((e, op, args))
        return len(nodes)-1

    for op, a, b in gates:
        if op == "x":
            const.append(b)
            row = [None]+[put(e, "leaf", a if e == 1 else 0) for e in range(1, d+1)]
        elif op == "+":
            const.append(const[a]+const[b])
            row = [None]+[put(e, "+", (polys[a][e], 1), (polys[b][e], 1))
                          for e in range(1, d+1)]
        else:
            assert op == "*"
            const.append(const[a]*const[b])
            row = [None]
            for e in range(1, d+1):
                top = put(e, "+", (polys[b][e], const[a]), (polys[a][e], const[b]))
                for j in range(1, e):
                    first, second = polys[a][j], polys[b][e-j]
                    # Choose the larger child. Equal degrees use the left one.
                    if j < e-j:
                        first, second = second, first
                    term = put(e, "*", first, second)
                    top = put(e, "+", (top, 1), (term, 1))
                row.append(top)
        polys.append(row)
    return nodes, polys, const


# Return pairs (value, number of leaves of the unshared expansion).
def check(gates, d, all_pairs=False):
    nodes, polys, c = homogeneous(gates, d)
    raw = truncated(gates, d)
    assert len(nodes) <= 8*len(gates)*(d+1)**2
    H = max(1, len(nodes))
    val = []
    weights = []
    output_edges = []
    degree = []
    for i, (e, op, args) in enumerate(nodes):
        degree.append(e)
        if op == "leaf":
            val.append(args[0])
            output_edges.append([])
            if e != 1:
                assert args[0] == 0
        if op == "+":
            val.append(sum(val[index]*weight for index, weight in args))
            output_edges.append(args)
        if op == "*":
            heavy, light = args
            assert degree[light] <= degree[heavy] < e
            val.append(val[heavy]*val[light])
            output_edges.append([(heavy, val[light])])
            weights.append((i, heavy, light))

    @lru_cache(None)
    def path_sum(u, v):
        if u < v:
            return 0
        if u == v:
            return 1
        return sum(w*path_sum(a, v) for a, w in output_edges[u])

    @lru_cache(None)
    def balanced(u, v=None):
        a = degree[u]
        if v is None:
            check_value = val[u]
            if a == 1:
                return check_value, 1
            delta = a
            k = a//2
        else:
            delta = a-degree[v]
            check_value = path_sum(u, v)
            if delta <= 0:
                return check_value, 1
            k = (a+degree[v])//2
        total = leaves = 0
        for g, h, ell in weights:
            if not (a >= degree[g] > k >= degree[h]):
                continue
            if v is not None and degree[h] < degree[v]:
                continue
            q, qsize = balanced(u, g)
            f, fsize = balanced(ell)
            r, rsize = balanced(h, v)
            total += q*f*r
            leaves += qsize+fsize+rsize
        assert check_value == total
        leaves = max(1, leaves)
        # A gap of one can include H distinct descents of weight one.
        # Its value is a single linear form and can be merged.
        if v is not None and delta == 1:
            leaves = 1
        assert leaves <= (5*H**2)**(delta.bit_length()-1)
        return total, leaves

    for j, vector in enumerate(raw):
        assert vector[0] == c[j]
        for e in range(1, d+1):
            assert vector[e] == balanced(polys[j][e])[0]
    if all_pairs:
        for a, b in product(range(H), repeat=2):
            balanced(a, b)
    leaf_count = 1+sum(balanced(polys[-1][e])[1] for e in range(1, d+1))
    assert leaf_count <= (d+1)*(5*H**2)**(d.bit_length()-1)


def examples():
    yield [("x", 0, 4)]
    yield [("x", -2, 1), ("*", 0, 0), ("+", 1, 1), ("*", 2, 2)]
    yield [("x", 2, -2), ("x", 1, 1), ("x", -1, -1),
           ("*", 0, 1), ("*", 2, 0), ("+", 3, 4)]
    yield [("x", 1, 0)]+[("*", j, j) for j in range(6)]
    yield [("x", 2, 0), ("x", -3, 0)]+[("*", j, 0) for j in range(1, 9)]
    # Nonhomogeneous, high syntactic degree, exact cancellation of high terms.
    yield [("x", -2, 1), ("x", 0, -1), ("*", 0, 0), ("*", 2, 2),
           ("*", 3, 3), ("*", 4, 1), ("+", 4, 5), ("+", 6, 0)]
    random = Random(917)
    for _ in range(12):
        ops = [("x", random.randrange(-3, 4), random.randrange(-2, 3)) for _ in range(3)]
        for j in range(3, 11):
            ops.append((random.choice(("+", "*")), random.randrange(j), random.randrange(j)))
        yield ops


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    tested = 0
    for case in examples():
        for d in (1, 2, 3, 4, 5, 7, 8):
            check(case, d, all_pairs=d <= 3)
            tested += 1
    for n in range(2, 128):
        q = 2**n
        m = isqrt((q-2)//n)
        assert n*m*m+1 < q <= n*(m+1)**2+1
    print(f"Checked {tested} integer examples of the homogeneous conversion and path cuts.")
