---
slug: non-relativizing-border-determinant-logjets-r2
title: "Logarithmic vanishing order for border determinants with prescribed coefficient ranks"
arena: non-relativizing
rung: Rung 2
status: checking
owner: scout_structural
updated: "2027-01-01T02:37:49Z"
recalibrations: 0
links_to:
  - non-relativizing-abp-logseries-ord0-r2
  - non-relativizing-depth3-logseries-ord0-r1
  - non-relativizing-vp-logseries-ord0-r3
label: null
verify_cmd: ".venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/probe.py"
identifiers: ["2609.34436", "TR26-035", "TR26-377", "2612.39306", "2305.09973", "2610.31922", "Cayley hyperdeterminant", "border determinantal complexity", "rank-one symbolic determinant", "read-once determinant", "logarithmic vanishing order", "coefficient ranks", "Shamsuddin"]
---

# How long can a small border determinant vanish?

Scout start 2026-12-31 22:13:57 UTC. Final scout check 2026-12-31T22:29:01Z. This is an unproved Rung 2 proposal. Its main claim concerns the prescribed logarithmic curve from [#20](../../conjectures/non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md). It charges each variable by the dimension of the variety of allowed coefficient matrices. Rank one costs $2m-1$ and an unrestricted matrix costs $m^2$.

**[Manuscript submitted for independent checking](DRAFT.md).** See the [author ledger](notes/author-log.md) and [continuation notes](notes/continuation.md) for the subsequent proof work, numerical checks and unresolved cases. The initial pitch and Gate 1 screen below retain their original scope.

## Candidate

Let $m,n\ge1$ be integers and $r=(r_1,\ldots,r_n)\in\{0,\ldots,m\}^n$. Let $X_{m,r}$ be the Zariski closure, in the **full** coefficient space $\mathbb C[x_1,\ldots,x_n]_{\le m}$, of the polynomials
$$
\det\left(A_0+\sum_{i=1}^n x_i A_i\right),\qquad
A_i\in\mathbb C^{m\times m},\qquad
\operatorname{rank}A_i\le r_i\quad(1\le i\le n).
$$
The caps apply before taking closure. There is no cap on $A_0$. All coefficients, including the constant term, participate in the limit. No restriction is made on the approximation order.

Set
$$
P_i(t)=-\log(1-it)=\sum_{j\ge1}\frac{i^j t^j}{j},
\qquad B=B(m,r)=\sum_i r_i(2m-r_i).
$$
Here $i$ is an integer index. A jet of order $j$ below means the linear functional $f\mapsto [t^j]f(P)$. The order of a nonzero series is its first nonzero coefficient index starting at zero. The $P_i$ are algebraically independent over $\mathbb C$. Analytic continuation around $1/i$ translates just the $i$th logarithm by a nonzero constant. Repeating these loops turns any polynomial relation into vanishing on a translate of a Cartesian product of infinite sets, forcing the polynomial to vanish.

> **Conjecture.** Every $0\ne f\in X_{m,r}$ satisfies $\operatorname{ord}_0 f(P_1,\ldots,P_n)\le B(m,r)$.

**Direct falsification.** Give a nonzero point of $X_{m,r}$ killing all the jets of orders $0$ through $B$ inclusive. This is finite polynomial feasibility for each profile. Parameterize $A_i=U_iV_i$ with inner dimension $r_i$, taking zero for $r_i=0$. Eliminate all matrix entries from the graph of the determinant coefficient map to get equations for its closure. Nonzeroness is imposed by making one chosen coefficient invertible. All equations are rational, so if there is a complex counterexample, some algebraic-number counterexample exists by the weak Nullstellensatz.

## Implications

1. **Deterministic black-box PIT.** Truncate the $P_i$ to degree $B$, writing $G_i$. For a nonzero member $f$, the conjecture implies $f(G)\ne0$, since its coefficients through $B$ agree with $f(P)$. Total degree is at most $m$, so the values $G(j)$ for $j=0,\ldots,mB$ hit every nonzero member. For $B=0$ this gives the origin and the class consists of constants. For all profiles $B\le nm^2$, and common denominator $B!$ shows polynomial bit length and construction time in $n,m$. In the black-box model this counts evaluation queries and the work to produce their inputs. For a rational input pencil, exact matrix determinant evaluation also has polynomial bit complexity by clearing denominators and bounding minors.
2. **All commutative ABPs, including their coefficient limits.** For a DAG with $v\ge2$ vertices in topological order and distinct source and sink, let $A$ be its strictly upper triangular adjacency matrix of affine labels. The source-to-sink entry of $(I-A)^{-1}=\sum_{j=0}^{v-1} A^j$ is the ABP polynomial. Since $\det(I-A)=1$, the cofactor formula gives a size $v-1$ pencil, with a possible sign absorbed into a row. Pad smaller pencils by an identity block. The dense cap therefore gives order at most $n(v-1)^2$ even in the closure. The unlayered corollary of #20 gives $nv^2d$ for length at most $d$ on exact programs. On long, narrow layered programs #20's $nw^2d$ may be stronger. The numerical estimates are incomparable.
3. **An explicit exponential lower bound.** For each $n\ge2$ put $m=\lfloor\sqrt{(2^n-2)/n}\rfloor$. Form the jet matrix through order $nm^2$ on all $2^n$ squarefree monomials. It has fewer rows than columns. Use reduced row echelon form with monomials $x_S$ ordered by increasing $\sum_{i\in S}2^{i-1}$, set the first free variable to one and all others to zero, and clear denominators by their least common multiple. The resulting nonzero integer multilinear polynomial has border determinantal complexity greater than $m$ by the conjecture, and needs more than $m+1$ ABP vertices even in the border model. Construction takes $2^{O(n)}$ bit time. Compute each column by at most $n$ truncated series multiplications modulo $t^{L+1}$ with $L=nm^2$. The common denominator $(L!)^n$ clears all entries. The sums of products have at most $(L+1)^n$ terms with total exponent at most $L$, giving scaled entry bit sizes polynomial in $n,L$. Fraction-free elimination and minor bounds keep the total cost polynomial in $2^n$. This argument uses jets directly and avoids an extra factor $m$ from point evaluation.

The milestone is characteristic-zero black-box PIT for the border of VBP and a quantitative lower bound against that class. Extending this approach to arbitrary small circuits with polynomial formal degree would target VP PIT as in [#25](../../conjectures/non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md). A polynomial simulation of general circuits by these pencils does not follow. Neither the constructed family's membership in VNP nor a Boolean separation follows here. In particular, there is no deduction of $P\ne NP$.

## Why this scale

**Uniform constant one is necessary even for each fixed positive cap.** Fix $m$ and $1\le s\le m$. A matrix of rank at most $s$ varies in dimension $d_s=s(2m-s)$, as seen on the chart with a nonsingular $s$-by-$s$ block where the opposite block is determined by its Schur complement. The chart is dense by the outer-factor parameterization. In $n=m^2+N$ variables take
$$
f=\det\left(I+Y+\sum_{i=1}^N x_i A_i\right)
$$
with $Y$ a generic matrix of $m^2$ distinct variables and each $A_i$ of rank at most $s$. The $Y$ coefficients have rank one. The constant coefficient is one. The coefficient of $x_i$ is $\operatorname{tr} A_i$ and the coefficient of $x_iY_{ab}$ is $\delta_{ab}\operatorname{tr} A_i-(A_i)_{ba}$. These coefficients recover every $A_i$. The projectivized border cone thus has dimension at least $N d_s$. It is a projective variety since the affine closure is a cone, by row scaling. Imposing the first $Nd_s$ jet equations leaves a projective point by the projective dimension theorem. Hence some member has order at least $Nd_s$ while $B=(m^2+N)d_s$ for uniform caps. Letting $N$ grow excludes every uniform factor strictly below one. Conversely the projective dimension is at most $B$, since on a dense locus one may normalize $A_0$ to the identity by left multiplication. This preserves the rank caps and only rescales the polynomial. Dimension alone cannot prove that this particular jet subspace misses the variety.

**Size two comes within two orders for every $n\ge3$.** With all caps two, let $\rho(t)=-t/(1-nt)$. Then $P_i(\rho(t))=P_{n-i}(t)-P_n(t)$ with $P_0=0$. On the span of $1,x_1,\ldots,x_n$ this defines an involution with eigenspace dimensions $a,b\ge2$ and $a+b=n+1$. For example use $x_i-x_n/2$ for $1\le i<n$, which are permuted by reflection, together with $1$ and $x_n$. Take a sum of quadratic forms of rank at most two on the two eigenspaces, one on each. They give invariant forms of rank at most four, hence actual size-two determinants over $\mathbb C$. Their affine cone has dimension $(2a-1)+(2b-1)=2n$ by the symmetric rank-two dimension formula, also obtained by factoring into two linear forms up to reciprocal scaling. The coordinate $z=t/(1-nt/2)$ converts $\rho$ into $z\mapsto-z$. All odd jets vanish. The first $2n-1$ even jets therefore have a common projective zero, forcing order at least $4n-2=B-2$. The proposed bound excludes a jump to $4n+2$ within this invariant family. The finite checks also exclude orders above $4n-2$ on the entire dense size-two class for $n=3,4,5,6$, giving exact maxima $10,14,18,22$ in these cases.

**Other comparisons.** With $k$ active variables, a nonzero affine form on them has order at most $k$ by the Vandermonde determinant on the active indices. This is sharp for $m=1$. A product of $m$ affine forms thus has order at most $km\le B$ when it depends only on those variables. For one active variable the individual degree bound $r_i$ suffices. For general $m$ the span of all derivatives is at most $\sum_j\binom mj^2=\binom{2m}m$ by expansion in minors, a closed rank bound also valid for limits. The derivative-space theorem below consequently gives a generally exponential estimate. At $m=2$ the [quadratic Wronskian calculation](notes/wronskian.md) gives $2hk+b-h^2$ for quadratic-part rank $1\le h\le4$ and $b$ caps equal to two, leaving a gap at $h=4$.

**Finite checks.** The [scout code](notes/probe.py) and [elimination helper](notes/eliminate.cpp) excluded violations in 3,144 profiles. These cover every profile for $(m,n)=(2,7),(4,3)$ and 832 profiles for $(3,5)$ with a zero cap or at least three caps equal to one. Linear rank sufficed for 2,438. The rest used fifth minors, including 40 cubic cases needing an extra square constraint on the Cayley hyperdeterminant. A mixed-cap quadratic with order eight beats the ambient projective dimension seven. The [certificate derivations](notes/certificates.md) explain why these modular tests work over $\mathbb C$. These are scout calculations, pending independent verification.

## Barriers and failure modes

The conjecture uses coefficient-space geometry, nilpotent ABP adjacency and characteristic-zero logarithms. Arbitrary oracle gates do not preserve these representations. The proof route requires identities of formal polynomials beyond their Boolean evaluation tables, and gives no simulation of low-degree extensions of arbitrary oracle gates. It makes no assertion of overcoming relativization or algebrization for a Boolean separation. The hardness construction selects one specially defined kernel vector. Its vanishing property lies in a proper linear subspace, with no largeness argument for a constructive Boolean natural property. There is no appeal to occurrence obstructions or a transfer of results on the permanent. Exact PIT alone cannot exclude a new kernel point on the boundary. A plausible failure is a high-order determinant degeneration aligned with the even jets under the reflection above. The first dense cubic case left open in this scan has $n=5$, $B=45$ and 56 ambient monomials, leaving at least ten parameters after imposing jets through 45.

## Gate 1 · 2026-12-31 UTC

**Internal check.** From 22:14 through 22:26 I searched all 32 publication folders and every other current draft, including notes and closed work. The other drafts at the last pass were `algebraic-gct-mixed-profile-edeg-r2`, `algebraic-gct-rof-distinct-factors-r2`, `algorithmic-method-monomial-fourier-r2`, `communication-krw-bipartition-cover-r2`, `proof-complexity-parity-argmax-r2` and `rigidity-tensors-weighted-load-r2`. The exact final Markdown search via `tools/novelty_grep.py` also covers `watch/LEADS.md`. The second pattern was checked case-insensitively in the Python, C++ and log files.

```sh
.venv/bin/python tools/novelty_grep.py 'vanishing order' 'logarithmic jet' 'logarithmic power series' 'logseries' 'rank profile' 'rank-sensitive' 'read-once determinant' 'symbolic determinant' 'determinantal complexity' 'principal minor assignment' '2609.34436' '2612.39306' 'TR26-035' 'TR26-377' '2305.09973' '2610.31922' 'Cayley hyperdeterminant' 'Gurjar' 'Thierauf' '1309.5668' '2211.01062'
grep -Eli 'determinantal complexity|vanishing order|symbolic determinant|read.once determinant|rank.one restriction|logseries|logarithmic jet|Shamsuddin|2609\.34436|TR26-035|TR26-377|2612\.39306|2610\.31922|2305\.09973' $(find conjectures drafts -type f \( -name '*.py' -o -name '*.log' -o -name '*.cpp' \))
```

[#17](../../conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md) treats sums of products. #20 handles exact layered ABPs and #25 charges multiplication gates and formal degree for exact circuits. Neither converting a pencil to a circuit nor applying their exact bounds to an approximating family preserves the rank sum or controls a jump at the limit. #28 and #32 use another series in positive characteristic, with #32 also taking a border. #23 and the mixed-profile draft concern representation by read-once formulas and degree of approximation errors. #11 concerns a Boolean matrix and predicate replacement over finite fields. These rank notions impose no such condition on the variable matrices in a commutative affine pencil.

**Watched sources.** I read `watch/LEADS.md`, `watch/SWEEPS.md`, cached TR26-377 and the cached OpenAlex citation lookup for 2609.34436 (zero indexed citing papers there). The targeted snapshot scan at 22:26 was

```sh
grep -inE 'determinantal complexity|read.once determinant|symbolic determinant|rank.one restriction|vanishing order|logarithmic power series|Shamsuddin|hitting sets from derivations|principal minor assignment' watch/snapshots/{ax-*-all.html,eccc-2026.html,gh-*.md,gh-*.txt,watch-venue-*,watch-CC-journal,watch-left-cs,watch-arxiv-references.xml}
```

An earlier text scan also included `identity testing`, `linear matroid intersection`, `Wronskian` across cached `ax-*`, `gh-*`, `watch-*` and ECCC listings, stripping HTML and sampling at most eight contexts per file. The watch represents dated snapshots, with the coverage limits in [the sweep log](../../watch/SWEEPS.md).

**External searches.** From 22:15:23–22:16:03, and retrying rate-limited arXiv queries at 22:18 and 22:24, I used the following phrase groups. For Crossref `works` each line was `query.bibliographic` with ten DOI/title results. For arXiv `export.arxiv.org/api/query` each line was joined by `AND` with `all:` before each quoted phrase and a cap of 30 results. The first eleven arXiv groups succeeded, returning 0, 0, 2, 0, 1, 3, 2, 1, 0, 0, 0 entries. The last three arXiv groups returned HTTP 429. OpenAlex `works` searches of the quoted groups joined by `AND`, first 30, all returned HTTP 429. Those failed searches provide no negative evidence.

```text
"determinantal complexity" "vanishing order"
"symbolic determinant" "hitting set"
"read-once determinant" "identity testing"
"logarithmic power series" "branching programs"
"Hitting Sets From Derivations"
"border determinantal complexity" "multiplicity"
"rank-one restriction" "identity testing"
"Wronskian" "algebraic branching programs"
"Shamsuddin" "hitting sets"
"principal minor assignment" "hitting"
"vanishing order" "polynomial identity testing"
"border" "algebraic branching programs" "hitting sets"
"affine pencil" "vanishing order"
"matrix pencil" "logarithmic series"
```

At 22:21 the GitHub file search covered the default branch, first eight paths per query. This was a discovery pass at the path and reference level.

```text
"determinantal complexity" "vanishing order"
"read-once determinant" "hitting set"
"Shamsuddin" "hitting set"
"logarithmic power series" "ABP"
"2609.34436" "determinant"
"vanishing order" "symbolic determinant"
"border determinantal" "polynomial identity testing"
"logarithmic jet" "determinant"
```

### Closest results examined

1. [Bhardwaj, Lakhani, Mukhopadhyay, Saptharishi, Shastri and Sinhababu, arXiv:2609.34436v2](https://arxiv.org/abs/2609.34436v2), Lemmas 2.3–2.4, Theorems 4.1 and A.6. For the same logarithms up to signs, §4 gives nonvanishing modulo $t^{nR^2+R}$ in terms of derivative dimension $R$. Appendix A detects noncommutative ABPs by matrices. On $x_1\cdots x_m$, a diagonal determinant with rank-one coefficient matrices, $R=2^m$. The commutative scalar substitution and its rank sum do not follow.
2. [Chatterjee, Ghosh, Gurjar and Raj, arXiv:2305.09973v1](https://arxiv.org/abs/2305.09973v1), §1 Theorem 1.1. Rank-one approximations admit exact rank-one representations, with size $n+m$ in the stated affine case and $m$ for homogeneous inputs. That theorem neither controls these vanishing orders nor addresses arbitrary mixed caps. I used this preprint for the precise comparison. The journal index also lists [the 2026 article](https://doi.org/10.1007/s00037-026-00298-7).
3. [Aravind et al., TR26-035](https://eccc.weizmann.ac.il/report/2026/035/), Theorem 1.1, Remark 4.1 and §4.5. The read-once determinant learning and principal minor assignment results use randomized polynomial or deterministic quasipolynomial resources. Their hitting sets need not be Taylor truncations on this curve. [Chatterjee et al., arXiv:2610.31922v2](https://arxiv.org/abs/2610.31922v2), §1.2 Theorem 1.5, use a finite-field Vandermonde substitution for special partition-matroid inputs. Neither supplies the present logarithmic bound.
4. [Guo, TR26-377, 16 December 2026](https://eccc.weizmann.ac.il/report/2026/377/), Theorem 1.2 and §1.1. Its logarithmic differentials certify faithful specializations for depth four with fixed top fan-in and bottom degree. Those maps differ from a single logarithmic curve on an unbounded determinant family.
5. [Lempers, arXiv:2612.39306v2](https://arxiv.org/abs/2612.39306v2), §1 Theorems 1.1–1.2. The full coefficient closure convention matches. Exact border determinant sizes for disjoint products and matching cubics give no order estimates for arbitrary members of these closures.
6. [Forbes, Saptharishi and Shpilka, arXiv:1309.5668v1](https://arxiv.org/abs/1309.5668v1), §1.2 Theorems 1–3, address oblivious branching programs and diagonal circuits. [Hu, van Melkebeek and Morgan, arXiv:2211.01062v4](https://arxiv.org/abs/2211.01062v4), Theorems 1.3, 1.8 and 1.9, concern rational-function generators, their vanishing ideals and restricted ROABPs. The generator and accepted circuit families differ.
7. At the index level, [OpenAI Math family 108](https://github.com/openai/math/blob/main/CONTENTS.md#L2688-L2697) and [Ying Xie's repository](https://github.com/yxie2/complexity-frontiers) announce lower bounds for the permanent. [Families 116 and 379](https://github.com/openai/math/blob/main/CONTENTS.md) report noncommutative formula identity testing and arithmetic hierarchy separations, including degree-component border lower bounds. The summaries do not give the rank-sensitive contact estimate or the prescribed commutative hitting set. I have not audited these announcements. No novelty is claimed for the Kabanets–Impagliazzo disjunction or for separating VP from VNP.

This bounded screen found no duplicate or resolution. It did not exhaust journal revisions, citing literature, conference discussions, social posts, non-English sources, private work or results after the snapshots. No independent check, Gate 2, red-team review or audit has occurred.

**Scout verdict — advance for triage.** The leading constant is forced in each uniform rank regime, and the border ABP hitting set has a direct proof.
**[Triage approved drafting](notes/triage.md).** The dense cubic case and high-order boundary degenerations remain the main tests.
