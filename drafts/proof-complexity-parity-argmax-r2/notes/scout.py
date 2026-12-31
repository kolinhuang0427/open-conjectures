"""Exact scout probes. This is independent of the later checker's verify.py."""
from itertools import product
from math import comb, prod
from random import Random

import z3


def bitstrings(length):
    return list(product(range(2), repeat=length))


def parity(x, k):
    return tuple(sum(x[j:j + k]) % 2 for j in range(0, len(x), k))


def ensure(condition, message):
    if not condition:
        raise RuntimeError(message)


def wins(score, x, k):
    y = parity(x, k)
    return all(score(x, y) > score(x, u) for u in bitstrings(len(y)) if u != y)


def obstruction(k, n, symmetric=0, holes=None):
    """Search for an oversized winning set via exact rational linear inequalities.

    First 'symmetric' blocks can be required to be invariant under independent
    permutations of their bits. Averaging any feasible score over these groups
    preserves all of that set's strict inequalities. Orbit-symmetrized multilinear
    monomials then evaluate as binomial coefficients on block Hamming weights.
    The optional local search allows 'holes' missing from the canonical box.
    """
    outputs = bitstrings(n)
    blocks = [range(k + 1) if i < symmetric else bitstrings(k) for i in range(n)]

    def degree(index):
        return sum(index[:symmetric]) + sum(map(sum, index[symmetric:]))

    def feature(x, index):
        first = prod(comb(w, a) for w, a in zip(x[:symmetric], index[:symmetric]))
        last = prod(int(not a or w) for X, A in zip(x[symmetric:], index[symmetric:])
                    for w, a in zip(X, A))
        return first * last

    def submask(u, j):
        return all(not a or b for a, b in zip(j, u))

    mixed = [(I, J) for I in product(*blocks) for J in outputs
             if 0 < degree(I) and 0 < sum(J) and degree(I) + sum(J) <= k]
    coeff = [z3.Real(f'c{i}') for i in range(len(mixed))]
    # All nonconstant pure-u multilinear monomials span arbitrary offsets up
    # to a common constant, which never affects comparisons.
    b = [z3.Real(f'b{i}') if i else 0 for i in range(len(outputs))]
    offsets = [z3.Sum([c for c, j in zip(b, outputs) if submask(u, j)])
               for u in outputs]
    solver = z3.Solver()
    solver.set(timeout=240000)
    won, box = [], []
    for ix, x in enumerate(product(*blocks)):
        weights = x[:symmetric] + tuple(map(sum, x[symmetric:]))
        mult = prod(comb(k, w) for w in x[:symmetric])
        y = tuple(w % 2 for w in weights)
        active = [(feature(x, I) * c, J) for (I, J), c in zip(mixed, coeff)
                  if feature(x, I)]
        scores = [B + z3.Sum([c for c, J in active if submask(u, J)])
                  for u, B in zip(outputs, offsets)]
        win = z3.Bool(f'w{ix}')
        won.append((win, mult))
        if k not in weights:
            box.append((win, mult))
        # In the unrestricted problem one can complement any subset of x bits
        # and the induced output bits to move a winning input to the origin.
        if ix == 0 and symmetric == 0 and holes is None:
            solver.add(win)
        for u, s in zip(outputs, scores):
            if u != y:
                solver.add(z3.Implies(win, scores[outputs.index(y)] >= 1 + s))
    bound = (2**k - 1)**n
    solver.add(z3.PbGe(won, bound + 1))
    if holes is not None:
        solver.add(z3.PbGe(box, bound - holes))
    result = solver.check()
    tag = f'k={k}, n={n}, symmetric={symmetric}, holes={holes}, target={bound + 1}'
    print(tag, result, flush=True)
    if result == z3.sat:
        raise RuntimeError(str(solver.model()))
    ensure(result == z3.unsat, f'Inconclusive solver result, {solver.reason_unknown()}')


def box_lines(k, n):
    """Canonical omitted block is 1^k. Input bit translations give every box."""
    winning_count = 0
    for x in bitstrings(n * k):
        y = parity(x, k)
        omitted = [int(all(x[i*k:(i+1)*k])) for i in range(n)]

        def line(u, j):
            h = sum((1 - 2 * u[i]) * ((-1)**y[i] - 2**k * (-1)**k * omitted[i])
                    for i in range(j))
            return j - 1 - h + (2**k + 2) * sum(omitted) >= 0

        for u in bitstrings(n):
            for j in range(n + 1):
                ensure(line(u, j) == (any(omitted) or u[:j] != y[:j]), 'box semantics')
                if j:
                    children = [line(u[:j-1] + (a,) + u[j:], j) for a in (0, 1)]
                    ensure(all(children) == line(u, j-1), 'reduction')
        winning_count += all(line(u, n) == (u != y) for u in bitstrings(n))
    ensure(winning_count == (2**k - 1)**n, 'sharpness')
    print(f'box k={k}, n={n}, rows={winning_count}')


def separations():
    def extended(x, u):
        return -10 * (sum(u) % 2) + sum(u[i] * (2 * x[2*i] - 1) for i in (1, 2))

    rows = [x for x in bitstrings(6) if x[3] == x[5] == 0 and sum(x) % 2 == 0]
    ensure(len(rows) == 8 and all(wins(extended, x, 2) for x in rows), 'strictness')
    signs = [2 * parity(x, 2)[0] - 1 for x in rows]
    features = [(1,) + x + parity(x, 2)[1:] for x in rows]
    ensure(all(sum(t * c for t, c in zip(signs, col)) == 0 for col in zip(*features)),
           'affine orthogonality')
    print('extended-only witness', len(rows))

    def relaxed(x, y):
        a, b, c, d = x
        u, v = y
        return (u * (-1 - 3*a + 3*b + c + d) + v * (-1 + 2*c + 2*d)
                + u*v * (1 + 5*a - 5*b - 2*c - 2*d))

    found = [''.join(map(str, x)) for x in bitstrings(4) if wins(relaxed, x, 2)]
    ensure(len(found) == 10, 'x-degree relaxation')
    print('x-degree alone', *found)


def coupled():
    """Perturb the sharp product score with full output tables and off-diagonal terms."""
    rng = Random(712091)
    for k, n, rounds in [(2, 3, 512), (2, 4, 128), (3, 2, 512)]:
        outputs = bitstrings(n)
        terms = [(I, J) for I in bitstrings(k*n) for J in outputs
                 if 0 < sum(I) and 0 < sum(J) and sum(I) + sum(J) <= k]
        rows = []
        for x in bitstrings(k*n):
            y = parity(x, k)
            d = [(-1)**y[i] - 2**k * (-1)**k * int(all(x[i*k:(i+1)*k]))
                 for i in range(n)]
            base = [sum((1 - 2 * v) * z for v, z in zip(u, d)) for u in outputs]
            active = [[r for r, (I, J) in enumerate(terms)
                       if all(a <= b for a, b in zip(I + J, x + u))] for u in outputs]
            rows.append((outputs.index(y), base, active))
        best = 0
        for _ in range(rounds):
            scale = rng.choice((0, 1, 2, 4, 8))
            table = [rng.randrange(-4, 5) for _ in outputs]
            coeff = [rng.randrange(-3, 4) for _ in terms]
            count = 0
            for y, base, active in rows:
                vals = [scale * c + b + sum(coeff[j] for j in indices)
                        for c, b, indices in zip(base, table, active)]
                count += all(vals[y] > v for i, v in enumerate(vals) if i != y)
            ensure(count <= (2**k - 1)**n, f'counterexample {scale} {table} {coeff}')
            best = max(best, count)
        print(f'coupled k={k}, n={n}, trials={rounds}, best={best}')


if __name__ == '__main__':
    print('Z3', z3.get_version_string(), flush=True)
    separations()
    for pair in [(1, 4), (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)]:
        box_lines(*pair)
    coupled()
    obstruction(2, 2)
    # The stronger forbidden-cube argument covers every winning set in the
    # next two cases, so local and symmetry-only score searches are redundant.
    from cubes import three_blocks, two_blocks
    three_blocks()
    two_blocks()
    print('Scout checks complete')
