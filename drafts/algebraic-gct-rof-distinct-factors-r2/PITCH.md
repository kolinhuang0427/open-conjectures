---
slug: algebraic-gct-rof-distinct-factors-r2
title: "Logarithmic dependence on distinct factors in sums of products of read-once formulas"
arena: algebraic-gct
rung: Rung 2
status: pitched
owner: scout_deborder
updated: "2026-12-31T22:31:45Z"
recalibrations: 0
links_to:
  - algebraic-gct-sum-prod-rof-hor-r2
label: null
verify_cmd: ".venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/scout.py"
identifiers:
  - "read-once formulas"
  - "read-once polynomials"
  - "sums of products of read-once"
  - "sums of powers"
  - "hardness of representation"
  - "0-justified"
  - "0-irreducible"
  - "distinct factors"
  - "low-support concentration"
  - "linearized polynomial"
  - "Shpilka"
  - "Kaplan"
  - "Tal"
  - "Bisht"
  - "Gupta"
  - "Volkovich"
  - "Minahan"
  - "Mahajan"
  - "TR10-011"
  - "TR15-202"
  - "TR16-171"
  - "TR23-109"
  - "TR24-041"
  - "TR26-076"
  - "TR26-377"
  - "1512.04386"
  - "1512.03607"
  - "2010.01385"
  - "1603.02605"
  - "2608.00081"
  - "2102.05632"
  - "2611.07106"
  - "2211.01062"
---

# Logarithmic dependence on distinct factors in sums of products of read-once formulas

Scout started 2026-12-31 22:13:56 UTC. Claimed at 22:18 UTC after internal searches.

## Proposed inequality

Fix any field $K$, positive integers $m,k,n$ and variables $x_1,\ldots,x_n$. A read-once polynomial (ROP) is computed by an arithmetic formula using field constants, addition and multiplication, each variable labelling at most one leaf. A **valid factor** is a nonconstant ROP $Q$ with $Q(0)=1$, $[x_i]Q\ne0$ for every variable it depends on, and
$$[x_i x_j]Q\ne([x_i]Q)([x_j]Q)$$
for distinct variables it depends on. This forces irreducibility by multilinearity and remains true on setting any variables to zero, allowing 1 as the constant result.

Take a nonzero sum of at most $m$ products
$$F=\sum_{a=1}^{m'} c_a\prod_{Q\in S_a}Q^{e_{a,Q}},\qquad
1\le m'\le m,\quad c_a\in K^\times.$$
The $S_a$ are finite sets of valid factors, possibly empty, and the $e_{a,Q}$ arbitrary positive integers. For every $a$ and every variable, at most $k$ **distinct** members of $S_a$ depend on it. Each factor counts once even at large multiplicity.

Define $T(b,k)=\lfloor2(b-1)\log_b(bk)\rfloor$ for integers $b\ge2$. Define
$$R(m,k)=\max\left\{\sum_{j=1}^d T(b_j,k):d\in\mathbb Z_{\ge0},\quad b_j\in\mathbb Z_{\ge2},\quad\prod_{j=1}^d b_j\le m\right\}.$$
The empty tuple gives 0. The maximum is finite since $d\le\lfloor\log_2m\rfloor$. It uses exact integer comparisons $b^t\le(bk)^{2(b-1)}$ and a recursion over $b\le m$. For every $m\ge32$, $R(m,k)=T(m,k)$ by [convexity](notes/04-tensor-and-interpolation.md).

**Conjecture.** For every $I\subseteq[n]$ with $\prod_{i\in I}x_i\mid F$, one has $|I|\le R(m,k)$.

One witness with more dividing variables refutes it. Check by exact expansion, verifying $F\ne0$ and $F|_{x_i=0}=0$ for each proposed variable. The core unresolved case begins at $m=3$ with arbitrary overlaps or powers. The integer formula preserves all the necessary disjoint products of the motivating interpolation bounds. It need not be optimal between the equality families.

## Consequence for identity testing

Given black-box access to a polynomial of total degree at most $D\ge1$, a sum of at most $m$ products of arbitrary ROPs, suppose that in each product each variable meets at most $k$ distinct irreducible factors up to scalars. The conjecture gives a deterministic hitting set of size at most
$$(nD+1)^{2(1+\min(n,R(m,k)))}.$$
This uses field operations and black-box evaluations over a field with enough elements or an accessible extension. It works over all characteristics with no promise on the relative powers. For fixed $m,k$ it gives polynomial size, including **arbitrary powers of ROFs at fixed top fan-in** since each ROP's irreducible factors have disjoint variables. For fixed $m$ and unbounded product length with each product of degree at most $D$, take $k=D$ to get $(nD+1)^{O_m(1+\log D)}$. This is quasipolynomial for polynomially bounded degree. The same approach on a difference doubles $m$ and gives an interpolating set.

To see this, remove zero summands and factor every nonconstant ROP in the representation for the existence argument. [Bisht–Gupta–Volkovich, TR23-109](https://eccc.weizmann.ac.il/report/2023/109/), Fact 3.2 and Corollary 3.7, give closure under factors and differentiation, and a factorization of every pair commutator as a product of ROPs. The commutators on essential pairs of an irreducible factor are nonzero by Fact 2.20. Choose distinct field elements $a_i$ and Lagrange basis polynomials $L_i$ on them. By [Minahan–Volkovich, TR16-171, §4 Theorem 4.2](https://eccc.weizmann.ac.il/report/2016/171/), also TR23-109 Fact 3.11, $G_1(y,z)=(z L_i(y))_{i=1}^n$ hits each nonzero ROP as a formal identity. Thus at a formal shift $G_1(y,z)$ all factors, their essential first derivatives and all essential pair commutators are simultaneously nonzero over the rational function field. Dividing each shifted factor by its value at zero gives valid factors there.

The shifted sum is nonzero. Keep a monomial of inclusion-minimal support $I$ and set all other variables to zero. The resulting nonzero sum is divisible by $\prod_{i\in I}x_i$. Restricted factors remain valid or become 1, and merging coincident factors never increases $k$. Hence $|I|\le R(m,k)$. A sum of $|I|$ fresh copies of $G_1$ realizes all vectors on those coordinates by choosing the corresponding $y$ values. Thus composing with $1+\min(n,R(m,k))$ copies including the shift is formally nonzero. The degree bound on the output polynomial gives individual degree at most $nD$ in each seed variable, proving the grid claim. No factorization oracle is needed. This advances restricted PIT on the route to general circuit PIT and the Kabanets–Impagliazzo disjunction. The general circuit step and the Boolean separation remain open.

## Why these parameters

* [Pairwise coprime products with identical deletions](notes/01-entropy.md) admit a proposed entropy proof of $r\le2\log_m(mk)$. Encode each normalized factor by its degree-one and degree-two coefficients. Unique factorization makes most deletion fibers have at least $m$ members. An entropy count paying separately for variables absent from factors controls the exceptional fibers. This gives the whole $m=2$ case after removing the gcd. A separate splitting argument there gives the sharper $2+2\lfloor\log_2 k\rfloor$.
* [The unpowered $k=1$ case](notes/02-odd-variables.md) has a proposed sharp proof by selecting a leaf without a leaf sibling in an odd-size tree. Reciprocal coefficients exclude a group of $m-1$ identical offsets that would break induction. Both these proposed proofs require independent review.
* [An equality family](notes/03-calibration.md) takes $m=q$ a prime power, $k=q^{s-1}$. A finite-field subspace polynomial produces $q$ products $A+tB$ with $2s$ dividing variables in $B$. Interpolating on $q-1$ disjoint blocks reaches $2s(q-1)$ dividing variables. This attains $R$ at every $q\ge32$ and at $q=2,3$. It refutes the preliminary guess $2(m-1)+2\lfloor\log_2m\rfloor\lfloor\log_2 k\rfloor$ already at $(3,3)$.
* [Tensoring](notes/04-tensor-and-interpolation.md) two copies of the $(2,8)$ example kills the second guess $T(4,8)=15$ by producing 16 dividing variables. The proposed $R$ is the least nondecreasing function dominating $T$ and closed under addition of the bounds when multiplying fan-ins on disjoint blocks. At $(4,8)$ it equals 16.
* [Exact probes](notes/scout.py) checked 19 finite-field subspace polynomials including $\mathbb F_4$, 8,128 budget calculations and 42 equality parameters. In a ternary full-support family with two factors per summand they tested all 5,130 distinct triples compatible with the pair projections on four variables. The resulting finite lemma rules out every larger violation in that family, subject to review. A further 3,658 parameter checks on unequal affine interpolation blocks left two possible label profiles, both ruled out by the combinatorial argument in [these notes](notes/04-tensor-and-interpolation.md). None checks arbitrary sums. Attack cancellations on three or more terms where no factorization survives the additive relation, especially with unequal exponents in small characteristic.

## Gate 1 receipt

Bounded search on 2026-12-31 UTC, from 22:13:56 through 22:30:30. No equivalent proposal, proof or counterexample located for the final $R$ statement. The supporting lemmas are scout arguments awaiting review, with no claim of priority.

### Internal and watch records

Before claiming, I searched all Markdown via `tools/novelty_grep.py` for the following alternatives.

~~~text
read-once|read-k|hardness of representation|ROF|read once|Kaplan|Shpilka|Volkovich|Minahan|Bisht|TR26-076|TR23-109|2611.07106|TR16-171|2211.01062|2102.05632|TR10-011|TR15-202|1512.04386|3313232|Shearer|read multiplicity|read budget
~~~

At 22:30:21 reran `tools.novelty_grep.search` on Markdown and watch leads. Also normalized text using `watch.sweep` across 107 files in 39 folders and 25,413 cached watch records from its 2026 source list and `watch/github.tsv`, skipping cs.CR. One cs.DS listing row was missing. The alternatives were

~~~text
read-once arithmetic|read-once formula|read-once polynomial|read k formulas|bounded read formulas|read 4 arithmetic|hardness of representation|ROF|low-support concentration|0-justified|0-irreducible|Shpilka|Kaplan|Volkovich|Bisht|Minahan|Tawari|Mahajan|Sreenivasaiah|TR26-076|TR23-109|TR16-171|TR10-011|TR15-202|2611.07106|2211.01062|1512.04386|2102.05632|3313232|linearized polynomial|read multiplicity|distinct factors|read budget|sum of products of read-once|Shearer|Ramya|2010.01385|1512.03607|1603.02605|2608.00081|TR26-377|TR24-041|tensor closure|interpolation blocks|logarithmic dependence
~~~

* Checked all entries #1–32. [#23](../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md) charges multiplicity and proposes $r\le3m+2k-3$ for $m\ge2$. Here $k$ ignores powers and the dependence on $k$ for fixed $m$ is logarithmic. For instance at $(3,3)$ the new bound is 8 versus 12 there. The inequalities are numerically incomparable across all parameters. At $(1024,128)$ this proposal allows 3,478 versus 3,325 in #23. The connection is the broadened PIT result and improvement for unbounded reads at fixed top fan-in. A [ternary witness](notes/03-calibration.md) corrects #23's small-field commentary without refuting its conjecture.
* The other internal matches involved Waring error degree, vanishing on particular curves and parity covers. Checked drafts `algebraic-gct-mixed-profile-edeg-r2`, `algorithmic-method-monomial-fourier-r2`, `communication-krw-bipartition-cover-r2`, `non-relativizing-border-determinant-logjets-r2`, `proof-complexity-parity-argmax-r2`, `rigidity-tensors-weighted-load-r2` and this folder. Boolean Fourier mass on read-once formulas, order of border determinant pencils and cofinite arcs of split forms give no bound on dividing variables in formal sums of products.

### External queries

The first group ran as Crossref Works `query.bibliographic` with 25 titles per line, OpenAlex Works search with 40 per line, and arXiv export search with each quoted phrase prefixed by `all:`, newest 60. Crossref returned all 12 pages. OpenAlex returned HTTP 429 throughout. The first two arXiv searches returned no results and the other ten returned 429.

~~~text
"read-once formulas" AND "hardness of representation"
"read-once" AND "sum of products" AND "identity testing"
"read-once" AND "sums of powers" AND "identity testing"
"read-once polynomials" AND "lower bound"
"read-k formulas" AND "identity testing"
"read-5" AND "identity testing"
"support" AND "polynomial identity testing" AND "depth-3"
"bounded-read" AND "identity testing"
"hardness of representation" AND "multilinear"
"read-once" AND "irreducibility preserving"
"sum of read-once" AND "formulas"
"trade" AND "vanishing marginals"
~~~

The following arXiv export searches used newest 55 for lines 1–8 and relevance order, limit 80, for lines 9–10. Lines 1, 9 and 10 returned 12, 5 and 12 entries. Lines 2–8 returned 429. Crossref DOI lookups for `10.1145/3313232`, `10.1007/s00037-015-0105-8`, `10.1016/j.tcs.2017.10.019` and `10.1007/s00453-015-0101-z` gave metadata and only the first gave an abstract.

~~~text
all:"read-once" AND all:"polynomial identity testing"
all:"read-once" AND all:"sums of powers"
all:"read-once polynomials"
all:"read-k formulas"
all:"hardness of representation" AND cat:cs.CC
all:"bounded read" AND all:"polynomial identity testing"
all:"products of read-once"
au:"Volkovich" AND all:"read-once"
all:"read-once polynomials"
all:"read-once formulas" AND cat:cs.CC
~~~

GitHub code search returned 12, 1, 8, 6, 0, 2, 12, 1, 0, 4, 2, 0, 0, 0, 0, 7, 1 and 0 matches respectively at a cap of 12 per line.

~~~text
"hardness of representation" "read-once"
"read-once" "irreducibility-preserving"
"sum of products" "read-once formulas"
"read-4 arithmetic"
"sum of powers" "read-once polynomials"
"Kaplan" "Shpilka" "bounded-read"
"Conjecture 6.1" "read-once"
"TR26-076" "read-4"
"read-once" "0-justified"
"read-once" "3k" "hardness of representation"
"2k - 1" "read-once" "Shpilka"
"2k−1" "read-once" "Volkovich"
"sum of products" "ROPs" "hardness of representation"
"Shpilka" "linearized" "read-once formulas"
"read-once" "ECCC TR23-109"
"products of read-once" "PIT"
"zero-justified" "read-once"
"0-justified" "ROFs"
~~~

### Closest comparisons

* [Bisht–Gupta–Volkovich, TR23-109, §§1.2, 5.2–6](https://eccc.weizmann.ac.il/report/2023/109/), Theorems 1–2, 5.6 and Conjecture 6.1. They hit two arbitrary products and three powered ROPs. They ask whether some monotone function of fan-in suffices for arbitrary powers of 0-justified ROPs. Their condition on base ROPs can be weaker than the factorwise preservation used here. They do not give a numerical logarithmic tradeoff for products with arbitrary overlaps. The first open question of §6 asks for efficient PIT for three or more products, where the present proposal gives quasipolynomial size with bounded product degrees at fixed fan-in.
* [Kaplan–Shpilka, TR26-076, §§1, 2.2, 7](https://eccc.weizmann.ac.il/report/2026/076/), Theorems 1.1–1.2 and Lemma 7.13. Their two-product lemma gives $2k+1$ hardness with repetitions counted. Their read-four algorithms operate under a characteristic restriction and bound total syntactic reads. Neither establishes additive cancellation control at arbitrary fan-in and multiplicities. [Kaplan–Shpilka–Tal, 2611.07106v1, §7.3, Theorem 7.11 and Table 7](https://arxiv.org/abs/2611.07106v1) use a common large exponent $d$ satisfying $d+1\ge(r-1)^2$ and sufficiently large characteristic for the ROP hitting result. These hypotheses and the representation differ from the proposed all-characteristic polynomial-size consequence at bounded $m,k$.
* [Shpilka–Volkovich, TR10-011, §7.1, Theorems 7.1–2](https://eccc.weizmann.ac.il/report/2010/011/) give the $n/3$ bound for sums of ROPs and preprocessed ROPs. [Minahan–Volkovich, TR16-171, §5, Corollary 5.2](https://eccc.weizmann.ac.il/report/2016/171/) hit sums of preprocessed formulas. Preprocessing replaces individual variables by univariates. It does not address arbitrary powers of interacting factors. [Mahajan–Rao–Sreenivasaiah, TR15-202, §5 Theorem 5 and §7](https://eccc.weizmann.ac.il/report/2015/202/) bound powers of a special depth-three class representing the exact full monomial over infinite fields. Their Conjecture 1 addresses an elementary symmetric polynomial.
* [Guo, TR26-377, §1 Theorem 1.2](https://eccc.weizmann.ac.il/report/2026/377/) hits sums of products of bounded-degree factors with fixed top fan-in over characteristic zero. Here a single factor can have degree $n$. [TR24-041, Theorems 4.7, 4.9](https://eccc.weizmann.ac.il/report/2024/041/) addresses space bounds for read-twice and sum-of-ROF inputs. [Hu–van Melkebeek–Morgan, 2211.01062v4, §§1, 5, Theorems 1.8, 5.7](https://arxiv.org/abs/2211.01062v4) study vanishing ideals and hitting single ROPs. [Medini–Shpilka, 2102.05632v2, Theorem 1.22](https://arxiv.org/abs/2102.05632v2) handle affine images of a single ROP. A hitting result for a particular generator alone would not imply the formal divisibility bound.
* [Ramya–Rao, 1512.03607v1, Theorems 2–4](https://arxiv.org/abs/1512.03607v1) give lower bounds for particular targets under structural restrictions on the product terms or for sums alone. The [journal abstract](https://doi.org/10.1145/3313232) likewise concerns the permanent and a particular polynomial in VP. [Mahajan–Tawari, 1512.04386v1, Theorem 6](https://arxiv.org/abs/1512.04386v1) and [1603.02605v1, Theorem 1](https://arxiv.org/abs/1603.02605v1) treat a near-top elementary symmetric polynomial. [Ghosal–Rao, 2010.01385v1, Theorem 11](https://arxiv.org/abs/2010.01385v1) lower-bound sums for a particular family. [Yashunsky–Tabalin, 2608.00081v1, Theorem 1.1](https://arxiv.org/abs/2608.00081v1) study value distributions on uniform inputs. None gives the universal bound on coordinate factors.
* Screened the statements in [cslib-frontier](https://github.com/cslib-community/cslib-frontier/blob/eb6a87d1107c702b36bd0e8997cb6844b43ebf69/CslibFrontier/Computability/Circuit/Arithmetic/HittingSet/ReadOnceFormula/Hardness.lean) for the two-ROP cubic and [joshlf/pnp](https://github.com/joshlf/pnp/blob/b20e079cf7be3b2b2c3eb708b9ae621c77968c91/PNP/SV15GeneratorAndJustificationCore.lean) for a $3k-2$ threshold for ordinary ROPs. The [open-math-results entries on sums](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/mahajan-1512.04386-sum-of-rops/PROOF.md) and [reconstruction](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/shpilka-2010-sum-rof-reconstruction/PROOF.md) concern ordinary ROP sums. No external code or proof in those repositories was independently validated.

This is a bounded screen limited by cached records, rate limits, indexing delays, selected full-text inspection and the query caps. It does not cover all citations, terminology in incidence geometry or finite-field design theory, private work, social media, or later revisions. No external priority review has occurred.

**Scout verdict — advance for triage.** Exact equality grids and the polynomial-size PIT consequence for arbitrary powers justify a draft if the boundary proofs withstand checking.
**Triage verdict — pending.** Prioritize coupled three-term cancellations, and independently audit the two proposed boundary proofs.
