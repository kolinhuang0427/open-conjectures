# A pairwise obstruction for two-bit blocks

Coordinator experiment, 2026-12-31 22:45–22:59 UTC. This supplements the [switch obstructions](../DRAFT.md). It does not resolve the four-block case.

When $k=2$, write the score as $A(x)+B(u)+x^\top C u$. Strict wins at rows $x,y$ with different targets imply
$$
 (x-y)^\top C(p(x)-p(y))>0
$$
by comparing the two targets in both rows and adding. Fix the joint sign so the first nonzero target difference is positive. Two pairs of wins with the same target difference cannot now have opposite input differences. The [SAT probe](pair-signs.py) uses one Boolean sign per pair of directions and requires that each pair of wins select the correct sign. A consistent selection need not be realized by any common matrix $C$.

Within each block one may assume both coefficients linking its bits to its own parity are nonnegative. Complementing one input bit and the corresponding response bit preserves the problem under translation. It reverses the **other** bit's own-parity coefficient while keeping the complemented bit's own-parity coefficient unchanged. For a pair differing in one bit the previous inequality now directly excludes a negative direction. We can additionally pick a lexicographically least winning indicator under block permutations and within-block bit swaps. These preserve the coefficient normalization.

The search seeks at least $3^n+1$ wins. It uses upper bounds on two-block slices and slices with one block fixed. Fixing both an input block and its response to its true value preserves the allowed form on the remaining blocks and every original win. For $n=2,3,4$ the required smaller cases are covered by the [independent verifier](../CHECK.md). The two-block inequality on the entire domain at $n=2$ makes that run only a mechanical check.

The initial 600-second four-block run began at 22:45:29 UTC. It printed 126,065 clauses and 23,232 variables, then reached the time limit without a solver answer. A cleaned replay with the same clause and variable counts again reached a short cutoff. At three blocks the solver returned unsatisfiable on 9,257 clauses and 2,736 variables. This recovers a known finite case. No four-block bound or witness follows.

To replay with the optional `python-sat==1.9.dev28` package in a disposable path, run the following from the root.

```sh
.venv/bin/python -m pip install --target scratch/parity-tools python-sat==1.9.dev28
PYTHONPATH=scratch/parity-tools .venv/bin/python drafts/proof-complexity-parity-argmax-r2/notes/pair-signs.py 3
PYTHONPATH=scratch/parity-tools timeout 600 .venv/bin/python drafts/proof-complexity-parity-argmax-r2/notes/pair-signs.py 4
```
