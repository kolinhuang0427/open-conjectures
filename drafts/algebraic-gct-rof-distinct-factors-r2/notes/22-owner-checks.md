# First recalibration, owner checks of the numerical function

2027-01-01 UTC. No independent-check credit. The [manuscript](../DRAFT.md) does not rely on the small-profile reduction of 17 for any claim in its formal sections.

## What changed

Conditional on the full table proved in [17](17-envelope.md), the change at any parameter pair is at most **eight** dividing variables. This is attained as a difference between the two numerical formulas. It is not an assertion that the number of variables attainable by polynomial witnesses rose by eight.

Write $z=\log_2 k^2$ and compare each extra profile of 17 with a legal tuple in the old maximum. The diagonal is available in both.

* Binary runs of lengths $h=2,3,4$ are compared with $h$ separate binary copies. Their difference is $\lfloor hz\rfloor-h\lfloor z\rfloor\le h-1$.
* At five rows the profile 333 has score $6+\lfloor(3/\log_2 3)z\rfloor$. It is at most $6+\lfloor2z\rfloor$ since $3^2>2^3$. The old two binary copies give $4+2\lfloor z\rfloor$, a loss of at most three.
* The 233 profile is available directly in the old formula as row budgets 2 and 3. The 2233 profile costs at most one additional variable because the two binary copies may be charged together.
* At 11 rows the profile 444444 scores $12+\lfloor3z\rfloor$, at most eight more than $6+3\lfloor z\rfloor$ from three old binary copies. In fact at $k=11\cdot 2^{72}$ the numerical maxima are 464 and 456. The [tight-profile obstruction](18-tight-profiles.md) makes this particular term conservative for the specific block construction.

All other rows of the table are accounted for. Since $h_b(b)=b-1$, the new maximum cannot be smaller than the old one. The old one already equalled the new diagonal whenever the latter is the largest option.

## Reproduction

Run [22-owner-checks.py](22-owner-checks.py) from the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/22-owner-checks.py
```

The 02:33:57 UTC results were as follows.

* The proof of the formula at fan-in at least 18 was replayed by propagating best prefix scores forward, with integer powers computed by multiplication. The 18 lower-minus-upper gaps for $18\le m\le35$ reproduced the manuscript's array.
* Forward row elimination and direct division by each width, enumerating the empty tuple and every ordered choice of row budgets and widths, gave 54,936 tuples in aggregate for $1\le m\le24$ and the 12 budgets in the script. The maxima agreed with a second procedure based on inverse elimination, binary search for the charge and splitting each budget into two smaller ones. This comparison tested both versions.
* The larger comparison covered 16,608 pairs with $1\le m\le96$ and 173 listed read budgets, including 1 through 128, 243 and 506 and large powers of two. Positive maxima of the change observed by row count were $(4,1),(5,2),(8,2),(9,2),(10,2),(11,8),(12,1),(16,3)$. These are sampled maxima only. The former counterexamples at $m=5$ fit with equality. The $k=506$ test gives 38 against 40. The separate large-fan-in comparison reproduces $3478$ and $3325$ at $(1024,128)$.

No inference about external priority, general validity or adversarial survival follows from these calculations.
