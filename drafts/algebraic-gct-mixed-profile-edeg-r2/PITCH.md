---
slug: algebraic-gct-mixed-profile-edeg-r2
title: "Error degree for sums of powers, tangent forms and split products"
arena: algebraic-gct
rung: Rung 2
status: pitched
owner: scout_algebraic
updated: "2026-12-31T21:15:06Z"
recalibrations: 0
links_to:
  - algebraic-gct-waring-edeg-r1
  - algebraic-gct-chow-edeg-r2
label: null
verify_cmd: ".venv/bin/python drafts/algebraic-gct-mixed-profile-edeg-r2/notes/scout.py"
identifiers:
  - "Chow-Veronese"
  - "border Chow rank"
  - "border Waring rank"
  - "tangential variety"
  - "error degree"
  - "debordering"
  - "restricted binomial"
  - "product-plus-power"
  - "Dutta"
  - "Shpilka"
  - "Bhat"
  - "Ganesh"
  - "2510.13049"
  - "2502.03150"
  - "2608.10179"
  - "2211.07055"
  - "2305.19866"
  - "2304.10570"
  - "TR26-245"
---

# Error degree for sums of powers, tangent forms and split products

Scout started 2026-12-31 21:03 UTC. Slug claimed 21:06 UTC after the initial internal search. All times below are UTC.

## The gap and statement

Fix $n,d,k\ge1$ and a word of length $k$ in the letters $W,T,C$. Over $\mathbb C$ each slot in the sum has the indicated form, with arbitrary homogeneous linear forms (including zero), repetitions allowed.

| Type | Summand | Model |
|---|---|---|
| $W$ | $L^d$ | Waring |
| $T$ | $L^{d-1}M$ | a tangent vector to the power cone, with $M$ at $d=1$ |
| $C$ | $L_1\cdots L_d$ | Chow |

Let $S$ be all such sums. **Conjecture:** Every $f$ in the Zariski closure of $S$ is the value at zero of a polynomial $F(t)$ of output degree at most $2(k-1)\max(d-2,0)$ in $t$ with $F(t)\in S$ for all but finitely many $t\in\mathbb C$. The word stays fixed, and the factors need only exist pointwise. Each slot has its own free variables in coefficient space, with the polynomial variables shared. Demanding polynomial or rational factors in $t$ would change the question.

The $T$ slot allows first derivatives of Waring terms while preserving one product gate. Forgetting the types permits every slot to be split and loses this information. The cubic calibration below uses a fixed tangent slot. This is a proposed inequality for these three natural models, without arbitrary multiplicity partitions.

Interpolation at $2(k-1)\max(d-2,0)+1$ generic points yields that many exact copies of the original word. In particular the all-$C$ word gives exact Chow rank $O(k^2d)$ and homogenization gives polynomial-size exact depth-three circuits from polynomial-size border ones with bounded formal degree. This answers the large-fan-in debordering target in Bhat–Dutta–Shringi §8, question 1. It leaves general circuit lower bounds and the Boolean transfer open.

## Calibration and attack

* At $d=2$ each $W$ contributes symmetric matrix rank at most one, each $T,C$ at most two. Pairing squares realizes the whole corresponding closed rank locus. At $k=1$ all three cones are closed by projectivity.
* The $W+T$ contact $x^{d-2}y^2+x^{d-1}z$ has order $d-2$ in this error-degree convention. The candidate proof uses two contractions of a generically identifiable pair of projective factors. This shows why dependence on $d$ is necessary.
* In five variables the cubic $x^2a+4xup+xv^2-4u^3$ has a $T+C$ arc of degree two. The scout proof excluding a line uses the unique repeated factor of the Hessian determinant, a bound on poles, and split cubic pencils through a cube. Thus the proposed universal coefficient 2 is forced already by one pair, conditional on independent verification of that lower bound. This supplies no evidence for an optimal slope in $k$.
* [A separate calculation](notes/01-unrestricted-partitions.md) kills the first exploratory guess $d-2$ for two arbitrary partitions. The two patterns $(16,14),(17,13)$ in degree 30 force degree at least 34. This does not refute the proposed three-type bound.
* The [exact scout probe](notes/scout.py) checked all six unordered pairs of types using the nine factors $x+i t y+j t^2 z$, $i,j\in\{-1,0,1\}$, at a common cubic base $x^3$. It inspected 49,092 unequal pairs, replacing low-contact arcs by short alternatives for 237 distinct targets indexed by type and contact. It also checked 225 symmetric finite-difference templates through $k=13$, contacts in degrees 3–17, and the Hessian and integer calculations above. The probe does not decide the conjecture or replace independent verification. Seek multiscale collisions at $k\ge3$, or $T+C$ collisions requiring several independent higher moments.

## Gate 1 receipt

Bounded search from 2026-12-31 21:03 to 21:15 UTC. Result **no duplicate, proof or disproof located for the proposed bound**. This is a provisional screening result with the limits below.

### Internal

Ran §Files' preclaim grep and then the following literal search over all 32 entries, all drafts and watch leads. At the final internal check the three other claimed folders were `algorithmic-method-monomial-fourier-r2`, `proof-complexity-parity-argmax-r2` and `rigidity-tensors-weighted-load-r2`. None contributed a match.

```sh
.venv/bin/python tools/novelty_grep.py "Chow" "Waring" "deborder" "tangential variety" "split form" "error degree" "error-degree" "product-plus-power" "Segre-Veronese" "coincident root" "multiple root" "2510.13049" "2502.03150" "2608.10179" "2211.07055" "2305.19866" "2304.10570" "2512.13805" "TR26-245"
```

* [#1](../../conjectures/algebraic-gct-waring-edeg-r1/CONJECTURE.md) fixes the all-$W$ word and proposes $(k-1)(d-1)$. Its numerical inequality is tighter at $d>3$. Neither its statement nor its proof of the conditional consequence handles mixed slots.
* [#6](../../conjectures/algebraic-gct-chow-edeg-r2/CONJECTURE.md) permits all slots to be split and uses $k(k-1)\max(d-2,0)$. Our all-$C$ bound improves the dependence on $k$ for $k>2$. Allowing free split slots cannot force the same numbers of powers or tangent forms.
* The ROF representation problem in #23 and the matches under `non-relativizing-{abp-logseries-ord0-r2,border-vp-charp-shift-ord0-r3,maj-torus-sym-r2,vp-charp-shift-ord0-r3,vp-logseries-ord0-r3}` concern divisibility, vanishing orders or Boolean approximation, not prescribed slots in an interpolating curve.

### External queries

The numbered API snapshots are under `watch/snapshots/` locally. They may reflect an older index. The following are the literal query strings in file-number order.

* arXiv export API, `mixed-profile-arxiv-{0..6}.xml`, sort by submission date descending, at most 45 per query.
```
all:debordering
all:"Chow rank"
all:"error degree" AND all:"border rank"
all:"product-plus-power"
all:"Chow-Veronese"
all:"border Waring rank"
all:"mixed" AND all:"Waring" AND all:"secant"
```
* OpenAlex Works search, `mixed-profile-openalex-{0..19}.json`, first 40 titles per query. Query 5 exceeded 40.
```
"Chow-Veronese" "border rank"
"debordering" "Chow rank"
"error degree" "Waring rank"
"debordering" "depth-3 circuits"
"error degree" "border rank"
"secant" "tangential variety" "Veronese" "join"
"split rank" "border rank"
"Waring rank" "border Waring rank"
"debordering" "product-plus-power"
"Chow-Veronese" "secant varieties"
"tangential" "Chow" "debordering"
"Chow" "error degree" "Waring"
"product-plus-power" "border Waring"
"Chow rank" "tangential variety"
"polynomial" "error degree" "debordering"
"order" "debordering" "Chow-Veronese"
"asymptotic" "error degree" "Chow rank"
"tangential" "debordering" "Waring rank"
"debordering" "product rank"
"border rank" "cubic" "split rank" "tangential"
```
* GitHub code search (first 6 results for the five targeted queries, first 10–12 for exploratory searches).
```
"debordering" "Chow rank"
"error degree" "Waring rank"
"error degree" "Chow rank"
"tangential" "debordering" "Waring"
"tangent" "product-plus-power" "Chow"
"Segre-Veronese" "error degree"
"tensor rank" "debordering"
"border Waring rank"
"tensor error degree"
"border rank" "error degree"
"border rank" "debordering" "Segre"
"border rank" "rank gap" smoothable
"Segre-Veronese" "debordering"
```
* Also searched the existing ECCC 2026 listing, arXiv category listings and GitHub watch snapshots with
```sh
grep -nEi 'Chow rank|Chow.Veronese|border Waring|Waring rank|error.degree|product.plus.power|debordering|tangential variety' watch/snapshots/{ax-*-all.html,eccc-2026.html,gh-*.md,gh-*.txt}
```

### Near misses

Primary PDFs checked against headers and numbered statements.

1. [Dutta–Lysikov, 2510.13049v1](https://arxiv.org/abs/2510.13049v1), §3.3 Definition 45, Theorems 46–47, question 1, §§4.3–4.4 questions 4–5. They discuss general interpolation and exponential bounds with every nonzero parameter good, and ask for rank or branching-program improvements. They do not give this mixed tuple of slots or the proposed rate.
2. [Bhat–Dutta–Shringi, TR26-245](https://eccc.weizmann.ac.il/report/2026/245/), published October 11, 2026, §1.1.1 Theorem 1.1 and §8 question 1. The $s^{O(k^2)}$ ABP simulation of border depth-three circuits gives no same-model output arc.
3. [Dutta–Gesmundo–Ikenmeyer–Jindal–Lysikov, 2211.07055v3](https://arxiv.org/abs/2211.07055v3), §1 Theorem 1.3 and §3.1 Definition 3.1 and Theorem 3.3. Their restricted binomial model covers $W+C$ and contains $T+C$ in its rank-two restriction. Their alternative is exact restricted-binomial membership or a bound on border Waring rank. Neither alternative requires an arc preserving the smaller slot types.
4. [Shpilka, 2502.03150v1](https://arxiv.org/abs/2502.03150v1), §1 Theorem 1.1. The exact Waring bound $d\,r^{10\sqrt r}$ is superpolynomial in the border rank and gives no prescribed arc.
5. [Ganesh–Koiran–Oliveira, 2608.10179v1](https://arxiv.org/abs/2608.10179v1), §1 Definition 1.3 and Theorem 1.7. Their cofinite convention matches ours, but their degree-one conclusion uses genericity, regularity and commutativity for ordinary three-tensors.
6. [Bik–Draisma–Eggermont–Snowden, 2305.19866v2](https://arxiv.org/abs/2305.19866v2), §1.1 Theorem 1.2, gives an ineffective uniform bound on denominator order at fixed rank and fixed cone. [Gesmundo, 2304.10570v1](https://arxiv.org/abs/2304.10570v1), §3.1 Problem 15, asks for class equality, without an error-degree rate. [Chiantini–Gesmundo–Marziali, 2512.13805v1](https://arxiv.org/abs/2512.13805v1), §1 Theorem 1.1, studies exact Waring decompositions of special binomials.

Additional leads were screened only at the abstract or index level. [Zenodo 25808505](https://zenodo.org/records/25808505) concerns secant dimensions and [25152868](https://zenodo.org/records/25152868) concerns pole growth of simple-tensor summands. [Dugongue/MathProofs](https://github.com/Dugongue/MathProofs/tree/main/QuantitativeTensorDegenerationII) describes split smoothings, filtered algebra families and sparse-source restrictions. These quantities and sources differ from the cofinite output degree with free linear forms. [2612.39306v2](https://arxiv.org/abs/2612.39306v2) measures border determinantal complexity and [2509.10450v1](https://arxiv.org/abs/2509.10450v1) gives algorithms on exact Chow inputs.

This check did not exhaust citations, unindexed preprints, non-English or private material, repositories beyond the search caps, public social posts or results published after the snapshots. No external priority review has occurred.

**Scout verdict — advance to drafting.** The nonlinear pole-count obstruction fixes the uniform factor, and the conditional depth-three simulation has a direct proof.
**Triage verdict — authorized by coordinator.** Keep the uniform three-type statement and have an independent checker probe the cubic obstruction before red-team review.
