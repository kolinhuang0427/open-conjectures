"""First attack on n=2, started 2026-12-31 21:35:57 UTC.

From the repository root run
.venv/bin/python drafts/proof-complexity-parity-argmax-r2/notes/attack-01.py

Read only the designated definitions, calibration and falsification sections.
This is a finite obstruction search. It does not test general n or issue a
review verdict. All constraints use Booleans with integer cardinalities.

Run evidence, 2026-12-31 21:40:12 to 21:40:20 UTC
------------------------------------------------
Python 3.12.14, Z3 4.16.0. All three Boolean systems returned unsat.
  k    putative wins    maximum holes    permutation graphs
  2         10                6                   8
  3         50               14                  48
  4        226               30                 384

A second enumeration in plain Python found no eligible pattern for k=4
in 184,892 search nodes. This proves the upper bound 225 for (4,2).
It is attained by scoring the two blocks separately. In each block x
take D(x) = product_j(1-2x_j) - 16 product_j(1-x_j). The degree-four
terms cancel and (1-2u)D(x) favors parity exactly when x != 0000.
Summing the two scores thus wins on 15*15 rows.

Two exploratory k=5 Z3 runs returned unknown at 150,000 ms each. The
first used only the constraints in attack(5). The other also ordered
the axis hole indicators at the single-bit indices by bit position
(independent permutations in each block), and included the following
graphs and their transposes. Over all y, take x = y_i a XOR y_j b for
each i<j and disjoint nonzero masks a,b with at most one odd weight.
These are forbidden cubes by the same switch argument. No k=5 claim
follows. The timed searches are omitted from the default reproduction.

Why these tests apply for every k >= 2
---------------------------------------
Write q = 2**k. In a q by q array call the non-winning cells holes. If the
conjecture fails there are at most 2q-2 holes. Each line needs one by the
parity-in-a-fibre obstruction, so at least two rows and at least two columns
have one hole each.

For two different rows a,b and any column bit i, the graph over columns y
that selects row a if y_i=0 and row b otherwise is a forbidden cube. Use
the k column switches and move the whole row difference with switch i.
The column parity changes on every switch, the row parity on at most one,
and a switch other than i toggles the column parity alone. The graph and
the graph with a,b interchanged both need holes. Thus two rows' sets of
hole columns must overlap in the bit values attained at *each* bit i. In
particular the one-hole rows miss a common column. The transpose holds
as well. XOR-translate these two common indices to 0.

Let s,t be the counts of one-hole rows and columns and e = h[0][0].
Row zero has at least t >= 2 holes and column zero at least s >= 2.
Counting by rows gives >= s + 2(q-1-s) + t + e = 2q-2 + t-s + e.
Counting by columns gives >= 2q-2 + s-t + e. Hence e=0, s=t and every
lower bound is attained. Each nonzero row therefore has either its only
hole at column 0, or two holes at distinct nonzero columns whose bitwise
AND is zero by comparison to a one-hole row. Likewise for columns. The
Boolean constraints below encode these conditions.

Finally every graph y = P(x) XOR d for a bit permutation P and any d is
a forbidden cube. Both parities change on each switch. Thus every such
graph must contain a hole. This is only a necessary condition. If SAT,
the printed array would still need strict score comparisons.
"""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations

import z3


def attack(k):
    q = 1 << k
    indices = range(q)
    nonzero = range(1, q)
    solver = z3.SolverFor("QF_FD")
    holes = [[z3.Bool(f"h_{i}_{j}") for j in indices] for i in indices]
    solver.add(z3.Not(holes[0][0]))
    for lines in (holes, list(zip(*holes))):
        solver.add(z3.AtLeast(*lines[0][1:], 2))
        for i in nonzero:
            line = lines[i]
            solver.add(z3.PbEq([(h, 1) for h in line[1:]] + [(line[0], 2)], 2))
            for a, b in combinations(nonzero, 2):
                if a & b:
                    solver.add(z3.Or(z3.Not(line[a]), z3.Not(line[b])))

    graphs = 0
    for perm in permutations(range(k)):
        mapping = [sum(((x >> i) & 1) << perm[i] for i in range(k))
                   for x in indices]
        assert sorted(mapping) == list(indices)
        for shift in indices:
            solver.add(z3.Or([holes[x][mapping[x] ^ shift] for x in indices]))
            graphs += 1

    result = solver.check()
    print(f"k={k} n=2 wins>={(q-1)**2 + 1} holes<={2*q-2} "
          f"permutation graphs={graphs} result={result}")
    if result == z3.sat:
        model = solver.model()
        for line in holes:
            print("".join("#" if z3.is_true(model[h]) else "." for h in line))
    if result != z3.unsat:
        raise SystemExit("The obstruction test did not exclude this size.")


def enumerate_four():
    """Second proof for k=4 using only finite set enumeration.

    Let X and Y index nonzero rows and columns with two holes. Both have
    size l=q-1-s <= q-3. Neither contains 1111, since a hole there must
    have a disjoint, nonzero companion. The multigraph on X joining the
    two rows of holes in each residual column is 2-regular, so orienting
    its cycles gives a permutation on X mapping each vertex to a disjoint
    one (including a possible cycle of length two). Similarly for Y.
    Independent permutations of bits and transposition preserve the
    obstruction family. Thus it suffices to enumerate unordered pairs
    of orbit representatives admitting these disjoint permutations.
    """
    perms = [[sum(((x >> i) & 1) << p[i] for i in range(4)) for x in range(16)]
             for p in permutations(range(4))]

    @cache
    def match(rows, columns):
        if not rows:
            return True
        x = max(rows, key=int.bit_count)
        return any(match(rows - {x}, columns - {y})
                   for y in columns if not x & y)

    def representatives(size):
        for indices in combinations(range(1, 15), size):
            if any(tuple(sorted(p[x] for x in indices)) < indices for p in perms):
                continue
            subset = frozenset(indices)
            if match(subset, subset):
                yield subset

    def count_nodes(rows, columns):
        # A diagonal with shift d already hits an axis hole unless both
        # d and P^{-1}(d) lie on the residual indices or at zero.
        graphs = set()
        for p in perms:
            for d in (columns | {0}) & {p[x] for x in rows | {0}}:
                cells = frozenset((x, p[x] ^ d) for x in rows if p[x] ^ d in columns)
                if not cells:
                    return 0
                graphs.add(cells)

        masks = {(x, y): 0 for x in rows for y in columns}
        for number, graph in enumerate(graphs):
            for cell in graph:
                masks[cell] |= 1 << number
        pairs = [(a, b) for a, b in combinations(columns, 2) if not a & b]
        slots = [2] * 16
        used_bits = [0] * 16
        order = sorted(rows, key=lambda x: (-x.bit_count(), x))

        def extend(depth, missing):
            if depth == len(order):
                if not missing:
                    raise AssertionError("A pattern hits every permutation graph")
                return 1
            # Choose a row with fewest remaining pairs. If any graph
            # cannot be hit by ANY available pair, cut the whole branch.
            options = None
            possible = 0
            for j in range(depth, len(order)):
                x = order[j]
                choices = []
                for a, b in pairs:
                    if slots[a] and slots[b] and not x & (used_bits[a] | used_bits[b]):
                        hits = masks[x, a] | masks[x, b]
                        possible |= hits
                        choices.append((a, b, hits))
                if not choices:
                    return 1
                if options is None or len(choices) < len(options):
                    options, chosen = choices, j
            if missing & ~possible:
                return 1
            order[depth], order[chosen] = order[chosen], order[depth]
            x = order[depth]
            nodes = 1
            for a, b, hits in options:
                for y in (a, b):
                    slots[y] -= 1
                    used_bits[y] ^= x
                nodes += extend(depth + 1, missing & ~hits)
                for y in (a, b):
                    slots[y] += 1
                    used_bits[y] ^= x
            order[depth], order[chosen] = order[chosen], order[depth]
            return nodes

        return extend(0, (1 << len(graphs)) - 1)

    total = 0
    for size in range(14):
        reps = list(representatives(size))
        nodes = sum(count_nodes(x, y) for x, y in combinations_with_replacement(reps, 2))
        total += nodes
        print(f"l={size:2d} representatives={len(reps):2d} search nodes={nodes}")
    print(f"Exhausted {total} nodes. No 30-hole pattern for k=4.")


if __name__ == "__main__":
    print("Z3", z3.get_version_string())
    for size in (2, 3, 4):
        attack(size)
    enumerate_four()
