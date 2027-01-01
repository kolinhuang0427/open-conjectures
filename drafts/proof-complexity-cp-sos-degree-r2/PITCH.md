---
slug: proof-complexity-cp-sos-degree-r2
title: "Degree of real sum-of-squares refutations of tensor rank equations"
arena: proof-complexity
rung: Rung 2
status: proved-trivial
owner: scout_projections
updated: "2027-01-01T00:33:35Z"
recalibrations: 0
links_to: []
label: null
verify_cmd: ".venv/bin/python -B drafts/proof-complexity-cp-sos-degree-r2/notes/probe.py && .venv/bin/python -B drafts/proof-complexity-cp-sos-degree-r2/notes/detection.py && .venv/bin/python -B drafts/proof-complexity-cp-sos-degree-r2/notes/moments.py"
identifiers: ["tensor rank principle", "CPRank", "real tensor CP rank", "weak rank principle", "sum-of-squares degree", "pseudoexpectation", "duality gap", "tensor flattening", "Kunisky", "Xifan Yu", "Garlík", "Gryaznov", "Tzameret", "2611.05250", "2608.08760", "TR26-133", "TR26-277", "LIPIcs.LICS.2026.49"]
---

# Does an order-$p$ tensor cost $p(r+1)$ degrees to refute?

**Provisionally closed by the scout.** A proposed proof emerged during investigation. The registry status follows the charter's convention for internally settled candidates. Neither correctness nor priority has been independently assessed here. This folder supplies no Gate 2, red-team, audit or publication decision.

## Target and finding

Fix $p\ge2$ independent vector factors per column, $r\ge1$ columns, arbitrary positive dimensions and a prescribed real tensor $A$. The CP rank equations are the scalar entries of
\[
 F=\sum_{a=1}^r x_{a,1}\otimes\cdots\otimes x_{a,p}-A=0.
\]
Use real polynomial identities in the factor coordinates, with no other equations. The target was a uniform lower bound on the maximum degree of the terms in $-1=\sum_i q_i^2+\sum_\nu h_\nu F_\nu$.

The [proposed proof](notes/proof.md) gives a lower bound of $p(r+1)$ for every $A$, attained whenever any matrix flattening has rank greater than $r$. The [additional cutoff argument](notes/moment-cutoff.md) gives a different test for the same equations. A pseudoexpectation is a normalized linear functional through degree $D$ killing the allowed equation multiples and nonnegative on all squares through degree $D$. It exists through $2r+p-1$ for every target. When one mode against the rest has rank greater than $r$, the first failure degree is $2r+p$. Thus, for the order-three diagonal unit tensor of side $r+1$, the two proposed thresholds are $3r+3$ and $2r+3$.

The immediate consequence is a sharp degree bound for a real algebraic proof system expressing that a prescribed set-multilinear form cannot be written as a sum of $r$ products of one linear form per mode. Coefficient comparison gives exactly $F$. The [LICS 2026 paper, Theorem 26 and Corollary 27](https://doi.org/10.4230/LIPIcs.LICS.2026.49) uses tensor rank principles in a route to limits on proving arithmetic circuit lower bounds. That route needs size lower bounds for constant-depth Ideal Proof Systems. No such bound, Boolean transfer, evasion of circuit barriers or separation of complexity classes follows from this degree argument. Determinants already give compact general algebraic certificates for the high-flattening-rank examples.

## Gate 1 and first attacks

[Full receipt](notes/search.md) gives the UTC intervals, source versions, terms, returned counts, internal matches and search limitations. The closest source is [Kunisky and Yu, arXiv:2611.05250v1, Corollary 2.21](https://arxiv.org/abs/2611.05250v1). Their matrix proof was the starting point. For cubic diagonal tensors their tensor corollary excludes degrees only on the square-root scale.

* A determinant on a flattening prevents any higher proposed universal threshold. The same construction with equal factors, bounded factors or extra gate variables would pose a different question.
* A single positive functional cannot reach the proposed lower bound for cubic tensors. The minor descent already rules it out at $2r+3$. The column functional used in the proof is signed. At $p=3,r=1,A_{111}=1$ it takes $(x_{1,1,1}-x_{1,2,1}x_{1,3,1})^2$ to $-2$, writing each coordinate as column, mode, index.
* The key replacement is to test a square at several different degrees and sets of columns. The lower tests are used only on polynomials annihilated by all higher tests. The main risks for review are the fresh-label count in Section 2 and the replacement of a weight component by its reduced representative in equation (7).
* A single lower-degree static identity refutes the first claim. For the second, one could give a positive functional at the proposed failure degree for a target satisfying the one-mode premise, or a rigorous infeasibility certificate one degree below.

## Scout calculations

Run the three commands in order from the repository root.

~~~sh
.venv/bin/python -B drafts/proof-complexity-cp-sos-degree-r2/notes/probe.py
.venv/bin/python -B drafts/proof-complexity-cp-sos-degree-r2/notes/detection.py
.venv/bin/python -B drafts/proof-complexity-cp-sos-degree-r2/notes/moments.py
~~~

* [Descent](notes/probe.py) compared the rank of every disjoint-pair contrast against deletion arrays in eight injection problems, through three slots and eight labels. At $n=h+1<2h$ the pair tests are vacuous. Completing each injection to a permutation and taking its sign gives a nonzero array with zero marginals, checked for $2\le h\le6$ in the detection script. This explains why the proof reserves two labels per singleton. The descent script eliminated coefficients of a generic polynomial in eight selected systems and checked equation (4) as a polynomial identity on the kernel of all higher tests. The $4\times2\times2$ tensor with one-mode rank four at $r=3$ used 118,755 monomials, 163 tests and 158,128 nonzero product updates. The $r=4$ scalar stress test used 50,388 monomials and 1,075 tests. It is satisfiable. The tested configurations use isolated zero columns and a single opposite pair with arbitrary rescalings. They need not exhaust the zero fiber.
* [Detection](notes/detection.py) checked seven fixed weights and dimensions by exact rational elimination, including three-column cancellations. For a $2\times2\times2$ tensor with four labels, no residual factors and two full tensor factors, the homogeneous ideal and evaluation ranks were 228 and 264 in dimension 492. Their computed row spaces were orthogonal. These ranks test a finite case of Section 2 independently of the descent calculation.
* [Moment tests](notes/moments.py) gave rational positive definite Gram matrices for one column and two-term unit targets of orders two through five at the proposed last feasible degree. It checked all allowed scalar equation multiples on a monomial basis, all 102 formal minor identities in the selected dimensions $r=1,2,3$, and the integer comparisons in 6,320 schedules.

These are scouting checks with exact coefficients. They do not certify the proofs in general or serve as the independent verification required for an open conjecture.

Scouting on this candidate ran on 1 January 2027 from 00:18:11 to 00:33:35 UTC (15m24s). This covered the source screen, proof search and exact computations. Literature queries were interleaved with the mathematical work. No idle interval was added.

**Scout verdict** · Close provisionally as internally proved, pending review of the two notes.<br>
**For triage** · Keep out of the open queue. Investigate as a possible side result and reopen only on a specific gap.
