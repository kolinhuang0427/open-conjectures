---
slug: proof-complexity-segre-moments-r2
title: "Quadratic moment tests on a full-rank tensor section"
arena: proof-complexity
rung: Rung 2
status: refuted
owner: coordinator
updated: "2027-01-01T01:08:21Z"
recalibrations: 0
links_to: []
label: null
verify_cmd: ".venv/bin/python drafts/proof-complexity-segre-moments-r2/notes/tiles.py"
identifiers: ["CP rank", "pseudoexpectation", "Segre quadrics", "tensor rank principle", "unextendible product basis", "Tiles", "Kunisky", "2611.05250", "quant-ph/9808030"]
---

# Do quadratic moments on the row space determine the next degree?

**Early failure during scouting.** The [preceding tensor study](../proof-complexity-cp-sos-degree-r2/PITCH.md) leaves open the behavior at degree $2r+3$ when a three-mode tensor has a flattening of rank exactly $r$. The proposed criterion below fails on a [four-term instance](notes/tiles.md). The [independent review](notes/review.md) confirmed the obstruction. No promotion or later gates are claimed.

For a real $r\times m\times n$ tensor with full row rank when flattened as $A$ on the first mode, consider independent CP factor equations with $r$ summands, unbounded real entries and no other equations. Use the degree and positivity conventions of [the cofactor note](notes/cofactors.md). The tested equivalence was

* a degree-$2r+3$ pseudoexpectation exists if and only if some real symmetric positive definite $C$ of size $r$ makes $A^\top C A$ invariant under the exchange $(jk,lt)\mapsto(lk,jt)$.

This would reduce a proof-complexity threshold involving polynomials through degree $2r+3$ to positive definiteness and linear tests in only $r(r+1)/2$ entries. It would give a criterion for a stronger lower bound than the universal degree $2r+2$ feasibility guarantee, in a restricted real proof system used to study algebraic lower bounds. The implication to general circuit proof size is missing. A conjecture about matrix rank alone cannot cover this obstruction.

The forward direction follows from cofactors and positivity. When $m=r$ and the linear span of slices contains an invertible matrix, the reverse direction follows from simultaneous diagonalization. For general shapes the failure comes from additional exchange equations on moments involving a cofactor and one vector variable. The [rational computation](notes/tiles.py) proves their inconsistency with a required nonzero matrix, even though the first quadratic criterion passes. Reopening requires a different proposed sufficient condition and a genuine complexity consequence.

## What survived

The [static argument](notes/static.md) gives a matching certificate when the quadratic test fails. For an invertible slice combination with two equal full dimensions, it reaches examples of border rank $r$ whose CP rank is greater than $r$.

For $h$ disjoint copies of Tiles with $r=4h$ summands, the quadratic test passes. Yet the first moment failure is at degree $2r+3$, and the [minimum static degree](notes/tiles-exact.md) is exactly $3r+3$. An [independent calculation](notes/tiles-static-review.md) explains why the first choice of squares misses by one degree and checks the proof using distinct summands. The proof and computations are incidental results from the failed equivalence. Priority remains unconfirmed.

## Search and timing

Exploration of the next threshold began at 00:37:57 UTC on 1 January 2027. At 00:41:31 the complementary Tiles projector gave an exact obstruction in the exploratory calculation. The named folder was claimed at 00:41:38 after duplicate screening. The explicit matrix and minors were checked at 00:42:06. This early kill was never a screened pitch.

Internal searches over all publications, drafts and watch leads used `tools/novelty_grep.py` with `tensor rank principle`, `CP rank`, `degree of refutations`, `Segre`, `Nullstellensatz degree`, `Strassen commutation`, `secant ideal`, `tensor secant`, `border rank`, `secant equations`, `2611.05250`, `2608.08760`, `commuting slices`, `matrix pencil`, `Jordan block`, `CPRank`, `Kronecker canonical`, `tensor proof complexity`, `matrix space`, `one-mode`, `flattening rank`, `pseudoexpectation degree`, `Weierstrass`, `simultaneous diagonalization`, `diagonalizable`, `substitution method`, `rank-one basis`, `rank-one span`, `Segre quadrics`, `minors`, `completely entangled`, `unextendible product`, `cofactor`, `Kunisky` and `partial transpose`. The preceding scout's [comparison](../proof-complexity-cp-sos-degree-r2/notes/search.md) covers the high-flattening-rank case, matrix principles and related paper IDs. Existing determinant and Waring drafts concern vanishing orders, and #12 concerns Boolean-ideal cancellation for roABP-IPS. Also checked cached ECCC year pages, cs.CC recent and GitHub Markdown snapshots for `CP rank`, `tensor rank`, `moment matrix`, `unextendible product` and `Segre`.

The [arXiv Atom API](https://export.arxiv.org/api/query) was queried at 00:40:33–00:41:38 UTC with each phrase quoted under `all:`, joined by `AND`, limit 50. Eleven records for “unextendible product bases” with “partial transpose” concern the underlying matrix construction and related entanglement tests. The following returned zero records.

* “tensor rank” paired separately with “pseudoexpectation”, “Nullstellensatz”, “proof complexity”, “polynomial calculus”, “commuting slices”, “duality gap” and “moment matrix”.
* “tensor rank” with each pair of “sum of squares” and “degree”, “Kruskal” and “Nullstellensatz”, or “semidefinite” and “subspace”.
* “unextendible product basis” with “sum of squares”, “Segre” with “pseudoexpectation”, and “rank one” with “tensor rank” and “partial transpose”.

The original Tiles construction was checked directly in [Bennett et al. v2, equation (3)](https://arxiv.org/abs/quant-ph/9808030v2). The searches above do not cover all full texts or establish priority of the degree argument.
