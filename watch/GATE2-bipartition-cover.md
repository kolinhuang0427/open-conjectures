# Gate 2 · Four-party rectangle covers

**Clear for adversarial review on this bounded search.** I found no equivalent published statement, proof or disproof of the [draft](../drafts/communication-krw-bipartition-cover-r2/DRAFT.md). I checked the version with SHA-256 `c4a4bf88ec2a4f2053ce89a8e038db7f8a3508ff3078475ff7fa96e8b76cf899`. The search started on 31 December 2026 at 22:32 UTC. This receipt makes no claim of external priority.

The test is pointwise fractional coverage of every nonempty four-party cylinder intersection using rectangles of individual density at least $\mu$ on any of seven cuts. With $D=\log_2(1/\mu)$ and $u=\log_2(1/C)$ it requires $D\le u^2+7u$ for every instance. I also looked for conflicts with the two conditional conclusions.

## Comparisons

* [Kelley–Lyu v2, §1 and Theorem 4.1](https://arxiv.org/abs/2505.01587v2) explicitly ask about larger products and generalized rectangles. Their fractional theorem uses three parties, minimum slice size $2^{-O(d)}$ and cost $2^{-\Omega(\sqrt d)}$ for density at most $2^{-d}$. The open question leaves both the four-party density threshold and the finite rate unspecified. A theorem allowing smaller rectangles would need a new argument charging for padding them.
* [#15](../conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) has three parties and a fourth-power inequality. Grouping two parties can turn one of the four tests into a constraint on all three grouped coordinates. [#21](../conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md) proposed a seventh-power inequality at four parties using singleton cuts. [Open Math Results #737, §§2–4](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md) refutes that power. Its dual constraints cover only the four singleton cuts. The draft's new example extends the obstruction to the three balanced cuts, but has $u\ge49$ and $D\le470$, far from refuting $D\le u^2+7u$. The asymptotic obstruction leaves the quadratic coefficient unresolved.
* [#31](../conjectures/communication-krw-ip2-dag-lifting-r2/CONJECTURE.md) studies two-party rectangle and triangle DAGs. Its links to the slice-removal entries introduce no bound on four-party fractional coverage.

### Protocols and separations

A contradiction via the line predicate would follow from covers with $\log_2 N_q<\Phi(2\log_2 q)-\log_2(1+q^{-2})$. Even a leading constant strictly below $\sqrt2$ in units of $\sqrt{\log_2 q}$ would suffice along unbounded primes.

* [Hambardzumyan, Pitassi, Sherif, Shirley and Shraibman v1, §1.3, Theorem 1](https://arxiv.org/abs/2309.06554v1) give ExactlyN an upper bound with exponent $1/\lceil\log_2 k\rceil$. This remains $1/2$ at four players. Their Theorem 10 concerns equality on polynomial progressions. The draft's labels satisfy one linear relation, which does not force a four-term arithmetic progression. [Open Math Results #467, §1, Theorems 2–3](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/chandra-1983-nof-exact-n/PROOF.md) claim a leading improvement for $k\ge127$ and an explicit protocol with an asymptotic advantage for large $k$. These results give no cheaper four-party protocol for the line predicate.
* A direct substitution fails independently of the leading constant. With the ordinary views fixed, a simulated scalar seen by everyone except player $i$ can only depend on block $i$. On varying just the first entries of $s_{12}$ and $v_{12}$ over $a,b\in\{0,1\}$, all other entries zero, the predicate accepts exactly the three corners with $ab=0$. A sum of unary functions that is constant on those three corners is constant on the fourth. This rules out a single such ExactlyN test and conjunctions of them. The draft now records this observation. It leaves open interactive protocols, disjunctions and other uses of the overlapping views.
* [Jaber et al. v2, Corollaries 1.7–1.8](https://arxiv.org/abs/2504.07006v2) prove lower bounds for ExactlyN, including $\Omega(\log\log\log\log N)$ at four players. The [high-dimensional permutation model](https://arxiv.org/abs/1706.02207v3) requires a unique completion on each line. In the draft, fixing three all-zero blocks admits multiple completions in the remaining block, for instance by varying a lone vector with its partner zero.
* [Kelley–Lovett–Meka v2, Theorem 1.1](https://arxiv.org/abs/2308.12451v2) and Kelley–Lyu Theorem 1.3 use equality of **three** pairwise inner products. [Wang–Wang–Wu, TR26-187](https://eccc.weizmann.ac.il/report/2026/187/) and [arXiv v2, Theorem 1.1](https://arxiv.org/abs/2612.17397v2) achieve linear nondeterministic cost for a different family using codes. Thus the general separation already exists. Neither result determines the intermediate cost of this four-label family. [Wang–Wu–Yang v2, Theorems 1.2–1.3](https://arxiv.org/abs/2609.40273v2) separate quantum and randomized protocols for a three-party partial function. [One-way lifting](https://arxiv.org/abs/2609.32542v1) concerns randomized protocols and a different gadget.

### Four-set removal and matchings

* [Vena v1, Theorem 2](https://arxiv.org/abs/1505.02280v1) gives qualitative removal for linear systems over finite abelian groups. [Fox–Lovász–Sauermann v3, Theorems 1.3 and 1.5](https://arxiv.org/abs/1709.04440v3) give polynomial removal and disjoint-cycle bounds over $\mathbb F_p^n$. For $k=4$ their exponent $1+2/c_{p,3}$ depends on $p$. It is stronger as $\mu\to0$ with $p$ fixed and does not yield the draft's uniform bound over all finite abelian groups. [Aaronson v1, Theorem 1.1 and Corollary 1.2](https://arxiv.org/abs/1612.04172v1) connect a hypothesis on three-colored matchings to triangle removal in cyclic groups.
* [Lovász–Sauermann v2, Theorems 1.2–1.3](https://arxiv.org/abs/1804.08837v2) give matching exponential rates for multicolored sum-free sets in powers of a fixed prime-power cyclic group. The constants in the lower estimate depend on the modulus. This supplies no family violating the matching bound as the modulus grows. The [partial attempt at an optimal removal exponent](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/attacks/1709.04440__00/output.md) also uses fixed characteristic. The [rainbow zero-sum manuscript](https://github.com/Toolbloxindex/solved-problems/blob/1f43f2f56d7e04782698f1c5e02177b4b6489d57/research/rainbow-zerosum-k/paper.tex) concerns distinct-row choices in vector spaces over prime fields.
* [Kościuszko v1, Theorems 3–4](https://arxiv.org/abs/2306.08567v1) counts solutions in one set of integers of density $\alpha$. The lower estimate has exponent $\log^7(2/\alpha)$, while the construction gives few solutions on the $\log^2(2/\alpha)$ scale with an unspecified small coefficient. This leaves the proposed coefficient and four independent sets unresolved. [Schoen v1, abstract and Theorem 4](https://arxiv.org/abs/2310.09584v1) treats $x+y+z=3w$ with a saving reported in the abstract at exponent $1/5+o(1)$, below $1/2$. [Elsholtz–Roth v1](https://arxiv.org/abs/2611.40206v1) improve a lower bound for **three-term** progression-free sets. Avoiding three-term progressions alone does not exclude all solutions to the four-variable equation.
* The [transfer note](../drafts/communication-krw-bipartition-cover-r2/notes/transfer.md) treats a restricted family of lifts. A single matching $T$ with $|T|/q>2^{-\Phi(\log_2(q^3/|T|))}$ would already contradict the conjecture. Establishing an integral deletion bound alone would still leave the full fractional covering problem.

## Search record

At 22:36:25 UTC I used `tools.novelty_grep.search` on Markdown and watch leads and `watch.sweep.inventory` with normalized substring matching on all 111 text files across #1–32 and the seven draft folders. These were `algebraic-gct-mixed-profile-edeg-r2`, `algebraic-gct-rof-distinct-factors-r2`, `algorithmic-method-monomial-fourier-r2`, `communication-krw-bipartition-cover-r2`, `non-relativizing-border-determinant-logjets-r2`, `proof-complexity-parity-argmax-r2` and `rigidity-tensors-weighted-load-r2`. Other pitches mentioning bipartitions refer to the current slug. The same phrases were screened as normalized word prefixes against 164 cached source files, including [ECCC, arXiv, proceedings and other sources](sources.tsv) and 54 `gh-*` snapshots, using the watch record parser. I filtered author and abbreviation hits by topic. The cached cs.DS list displayed 197 of 198 entries. Exact alternatives were

~~~text
fractional slice|slice removal|slice-removal|cylinder intersection|generalized rectangle|rectangle cover|rectangle removal|k-party NOF|number-on-forehead|number on forehead|Kelley|Lyu|Behrend|average-free|average free|arithmetic removal|arithmetic triangle|arithmetic matching|multicolored sum-free|multicoloured sum-free|sum-free|ExactlyN|Exactly-N|corners-free|overlapping labels|bipartition|four-set removal|2505.01587|TR26-187|2609.40273|1612.04172|1804.08837|2310.09584|2309.06554|1709.04440|Fox|Sauermann|NOF|Jaber|Exactly N|k-cycle removal|convex equation
~~~

Additional arXiv Atom queries used `all:` on every quoted phrase, sorted by descending submission date with `max_results=60`. The left column gives returned counts. The 213 results contained 175 distinct IDs with versions.

~~~text
11   "cylinder intersections"
 5   "number-on-forehead" AND "nondeterministic"
 1   "ExactlyN"
15   "Exactly-N" AND "communication"
 6   "corners-free" AND "communication"
 5   "slice removal"
 0   "fractional cover" AND "cylinders"
 0   "Behrend" AND "sum-free"
 3   "arithmetic triangle removal"
39   "additive matchings"
 1   "arithmetic k-cycle removal"
 0   "four-colored sum-free"
 0   "average-free" AND "Behrend"
 0   "nontrivial solutions" AND "3w"
 0   "zero-sum" AND "removal lemma"
 0   "number-on-forehead" AND "equality"
 5   "four-party" AND "communication complexity"
 3   "number-on-forehead" AND "discrepancy"
 4   "Roth" AND "removal lemma"
27   "convex equations"
17   "Behrend" AND "convex"
 2   "multicolored sum-free"
 5   "arithmetic removal" AND "groups"
 4   "removal lemma" AND "finite abelian"
 0   "zero sums" AND "multicolored"
 2   "Rankin" AND "corner-free"
 6   "communication" AND "corner-free"
 5   "number-on-forehead" AND "multiparty"
 8   "number-on-forehead" AND "separation"
 3   "Exactly-N" AND "corner"
 0   "quasipolynomial" AND "arithmetic removal"
 1   "four variable" AND "Roth"
 2   "convex equation" AND "Schoen"
 2   "sum-free" AND "Kelley"
31   "Behrend" AND "integer"
~~~

I also requested `id_list=2612.41494,2612.43673,2505.01587,2309.06554,2310.09584,1709.04440,2612.17397,2504.07006,2609.40273,2306.08567,1612.04172,1804.08837&max_results=12`. The two new math.CO title hits concern van der Waerden bounds and sum-free subsets with respect to Schur triples. The targeted arXiv results, supplemental PDFs and Crossref responses are cached by `tools/fetch.py` under `watch/snapshots/g2-bpc-*`.

Crossref Works `query.bibliographic` used each line verbatim, returning 20 title and DOI records per query. Many results were unrelated. OpenAlex Works search on the first line and Semantic Scholar `ARXIV:2505.01587/citations?fields=title,year,externalIds&limit=50` both returned HTTP 429. No fresh forward citation search succeeded through those two services.

~~~text
"generalized rectangles" AND "cylinder intersections"
"fractional slice" AND "removal lemma" AND "Kelley"
"arithmetic removal lemma" AND "abelian groups"
"multicolored sum-free" AND "arithmetic removal"
"convex equations" AND "Behrend" AND "Schoen"
"ExactlyN" AND "number-on-forehead"
"number-on-forehead" AND "optimal separation" AND "randomized"
"corner-free sets" AND "higher dimensions" AND "protocol"
~~~

GitHub connector code search used the following queries on default branches. Counts on the left are limited to 12 per query. I inspected selected files and excerpts, including the [three-player ExactlyN formalization](https://github.com/cslib-community/cslib-frontier/blob/aaa149283eb3dffce3fd8263cbbb2e0e12c9f4ec/CslibFrontier/Computability/Communication/NOF/ExactlyNUpperBound.lean), a [three-dimensional corners proposal](https://github.com/ab0626/Behrend-Construction-for-corner-free-sets/blob/d0edbe148ec4f62ff022e3d02da7d90de6f6bcb2/docs/future_work_3d_corners.md) with only two-dimensional checks, and [Behrend's construction for convex equations](https://github.com/TauCetiProject/TauCeti/blob/20ae8a5501ee5723520886dcce0052971b6901a7/TauCeti/Combinatorics/Additive/LinearEquation/Convex/Basic.lean). The latter gives a lower construction. The generalized-rectangle code match repeats the Kelley–Lyu question.

~~~text
 1   "cylinder intersections" "generalized rectangles"
 3   "fractional slice" "Kelley"
12   "2505.01587" "removal"
12   "ExactlyN" "corners"
12   "number-on-forehead" "Behrend"
12   "arithmetic removal" "sum-free"
 0   "arithmetic matchings" "Behrend"
 1   "four-colored sum-free"
 2   "average-free" "3w" "Behrend"
 5   "TR26-187" "NOF"
12   "nondeterministic" "overlapping" "number-on-forehead"
 8   "x+y+z=3w" "Schoen"
 4   "arithmetic k-cycle removal" "abelian"
11   "convex equations" "Behrend"
 6   "arithmetic removal lemma" "Kelley"
 4   "wrap-corner-free"
 2   "four-player" "Exactly-N"
 0   "four-party" "slice removal"
 1   "cylinder intersection" "fractional cover" "NOF"
~~~

The screen ended at 22:37 UTC. Listings and repository indexes are cached snapshots. Only selected results received full-text checks. Alternate terminology, recent revisions, indirect reductions, unindexed work, social posts and private work could escape the scan. Recheck before promotion if the draft survives.
