# Gate 2 confirmation for the distinct-factor revision

**Clear within this bounded search.** I found no earlier equivalent statement, theorem implying the full bound or example violating it. The new search identifies a relevant characteristic-zero special case and direct sources for two ingredients of the examples. Neither requires a change to the present conjecture, proof or thresholds. The manuscript already disclaims priority for the examples. I recommend citing Kayal–Saxena directly for the binary identity and the odd-prime rows and crediting Majchrzak for the small-factor regime in any public account.

Reviewed [the draft](../drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md) dated 2026-12-31T23:09:45Z, SHA-256 `89d5464872236992df117e38b98a5984c2f7b38cbd0d8554d0411643519de9f5`. The review ran on 2027-01-01 from 00:50 UTC through 00:57:16 UTC. The search and comparisons below supplement [the first Gate 2 receipt](GATE2-rof-distinct.md). This record covers novelty and openness only. It leaves the draft status and later gates unchanged.

## Version comparison

At 00:50:16–23 UTC I compared the working file with `git diff a046bfc -- drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md`. The file in `a046bfc15b4f7b5e054eb8b29132e5974f2e72dd` hashes to `2dd9065fed5a894cbd727f844e457c628dda5d6db68fbb15a9a52b8ae3653643`, exactly the first screen's input. The 17 additions and two deletions cover the timestamp, six identifier lines, binary attribution, Kurt comparison, two references and review history. The definitions, conjecture, implication argument, thresholds and falsification criterion are unchanged. The [check addendum](../drafts/algebraic-gct-rof-distinct-factors-r2/CHECK.md#addendum-on-the-two-new-source-comparisons) distinguishes its 23:09:06 intermediate copy from the 23:09:45 copy explicitly checked at 23:09:53. The latter hash matches. I did not rerun the numerical checks.

## What the closest hits establish

The test is whether a **nonzero** allowed sum vanishing identically on each hyperplane $x_i=0$ for $i\in I$ must have $|I|\le R(m,k)$. In particular, a nonzero restriction to at most $r$ free coordinates through the origin would force $|I|\le r$. Every dividing index must be among those free. A hitting set using arbitrary points need not supply this restriction. The relevant budget counts distinct normalized bases meeting one variable within one row, regardless of powers.

* **A special case in a recent preprint.** Filip Majchrzak, [Sharp Coordinate Slices for Products of Few-Variable Factors](https://doi.org/10.5281/zenodo.25538775), v1.0, 22 December 2026, §1 Theorem 1 p. 1 and §2 Corollary 5 p. 3, `watch/snapshots/rof-rev-25538775.pdf`. Over a characteristic-zero field, if each factor uses at most $w$ coordinates, the theorem preserves all relations among row ratios on a slice through any point where all factors are regular and nonzero with at most $w$ times the transcendence degree many free coordinates. At the origin the draft's factors are all 1. Include powers directly and apply the corollary to the weighted sum. A nonzero sum has a nonzero slice with at most $w(m-1)$ free coordinates. Thus the proposed bound follows when $w(m-1)\le R(m,k)$, in particular for $w\le2$ since $R(m,k)\ge 2(m-1)$. The one-row case has nonzero constant. There is no control of $w$ by $k$ here. Even $1+\sum_{i=1}^n x_i$ is valid at $k=1$. The corollary's sharpness example uses $1\pm X$ and $1\pm Y$ with $X,Y$ products of disjoint variable blocks. At block size above one the necessary linear coefficients vanish. Those factors therefore fail the draft’s validity conditions.
* **Prime-field antecedents.** [Kayal–Saxena, computational complexity 16 (2007), 115–138](https://doi.org/10.1007/s00037-007-0226-9), §2.1 Lemmas 2.3–2.4, statements on pp. 119–120, `watch/snapshots/rof-rev-ks07.pdf`. Set their $m=s$, $x_j=Y_j$, $y=Z$. The binary display is $H_0+B+H_1=0$. The revised citation [Saxena–Seshadhri, arXiv:0811.3161v1](https://arxiv.org/abs/0811.3161v1), §2 p. 4, `scratch/gate2-rof/0811.3161v1.pdf`, lists these as $B,H_0,H_1$ and credits the source. Omitting $B$ gives $2s$ coordinate divisors at equality. Their Theorem 5 p. 3 bounds the rank of linear output factors of simple minimal depth-three circuits in terms of the degree. Neither linear splitting nor a degree cap follows here. For odd primes, Kayal–Saxena already give the exact $H_t$ rows in $\sum_t H_t=0$. This single-copy identity vanishes. The draft instead sums products from $p-1$ disjoint copies, extracting the degree-$(p-1)$ coefficient and obtaining a nonzero example. Neither source states the proposed upper bound.
* **Powers versus leaf count.** [Muhammed Kurt, v1, 3 December 2026](https://doi.org/10.5281/zenodo.24785564), §2 Lemma 1 pp. 1–2 and §3 pp. 2–4, `scratch/gate2-rof/zen24785563-NEXUS-PIT-Read5-preprint-v1.pdf`. With every proper rooted subformula nonzero at the origin, the stated any-field divisor bound grows as a tower in the total leaf count per label. In $(1+x)^e-1$ that count is at least $e$ by individual degree over every field, despite $(m,k)=(2,1)$. This agrees with the revision. The [NEXUS-PIT README](https://github.com/xyronio749-ux/nexus-pit/blob/main/README.md) at blob `5623f497380269be32ee3f3b8534ca21e3f1ed11` describes a formalization for that read model. No external proof replay.
* **Subspace polynomial.** [Peng–Wu, v2.0.1, 28 December 2026](https://doi.org/10.5281/zenodo.25703538), §9 p. 19 and §1 Theorem 1 p. 2, `watch/snapshots/rof-rev-25703538.pdf`. Their additive $L_V$ recurrence over the prime field gives the same ingredient as the draft's coset calculation. Their three-term example is a zero identity of high factor rank. The PIT theorem moves the section, with bounded factor degree and product degree entering the query count. It gives no prescribed-origin support bound.
* **Other recently deposited results.** [Pinckard, 16 December 2026, record 25306400](https://doi.org/10.5281/zenodo.25306400), §4 Theorems 1–2 pp. 7, 9 and §6 Theorem 4 pp. 13–14, `watch/snapshots/rof-rev-25306400.pdf`, treats degree-$d$ products of linear forms. The squarefree comparison needs several disjoint monomials with split cofactors and pairwise degree conditions. A single arbitrary multiple of $P_I$ need not have that form. [Le, 24 December 2026, record 25584946](https://doi.org/10.5281/zenodo.25584946), §1 Theorem 1.1 p. 2, `watch/snapshots/rof-rev-25584946.pdf`, bounds rank in simple minimal zero identities with bounded factor degree in characteristic zero. The draft permits nonlinear bases of arbitrary degree. [Majchrzak, v0.1.0, 13 December 2026](https://doi.org/10.5281/zenodo.25169497), §2 and the unnumbered theorem in §3 pp. 2–3, `watch/snapshots/rof-rev-25169497.pdf`, tests rational matrix products using reachable coefficient-space dimensions. The algorithm does not require these spaces to be spanned by low-support coefficients.
* **Other PIT comparisons.** [Agrawal et al. v1](https://arxiv.org/abs/1111.0582v1), p. 4 Definition 1 and Theorems 1.2–1.3, `watch/snapshots/rof-rev-1111.0582v1.pdf`, allow power-product gates but charge occurrences across sparse leaves, depth, size and a characteristic condition. [Dutta–Dwivedi–Saxena v1](https://arxiv.org/abs/2304.11325v1), p. 4 Theorem 1.2, `watch/snapshots/rof-rev-2304.11325v1.pdf`, treat sums of univariates or bounded bottom degree. [Saxena–Seshadhri v1](https://arxiv.org/abs/1011.3234v1), p. 3 Theorem 2, `watch/snapshots/rof-rev-1011.3234v1.pdf`, reduce variables by linear maps on depth-three circuits. [Koiran–Skomra v5](https://arxiv.org/abs/1912.02021v5), §6 p. 27 Theorem 35, `watch/snapshots/rof-rev-1912.02021v5.pdf`, hit common powers of independent complex linear forms. None supplies the coordinate-slice conclusion at the required budget.

## Internal coverage and standing sources

At 00:51:22–30 and 00:55:19–29 UTC, I used `watch.sweep.inventory` and `records` in read-only mode and scanned 228 then 232 readable files in [all 32 numbered folders](../README.md) and all ten draft folders below, plus [watch leads](LEADS.md). Bytecode and transient binaries were skipped. The only close internal statement remains [#23](../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md). It charges repetitions and caps the count at $3m+2k-3$ for $m\ge2$. On the common unpowered domain its cap is 12 against 8 at $(3,3)$ and 3325 against 3478 at $(1024,128)$. Its calibration credits the same project. Other hits concern Boolean read-once formulas, border error degree, determinant substitutions, shared surnames or inventory cross-references.

~~~text
algebraic-gct-mixed-profile-edeg-r2
algebraic-gct-rof-distinct-factors-r2
algorithmic-method-monomial-fourier-r2
communication-krw-bipartition-cover-r2
magnification-meta-threshold-load-r2
non-relativizing-border-determinant-logjets-r2
proof-complexity-cp-sos-degree-r2
proof-complexity-parity-argmax-r2
proof-complexity-segre-moments-r2
rigidity-tensors-weighted-load-r2
~~~

The [standing watch](WATCHLIST.md) snapshots of 00:44:06 and 00:53:44 supplied 30,409 then 30,411 records across 165 files including 55 GitHub files. Both scans gave the same 235 matching records, 62 from GitHub. The added records were legacy references. I omitted cs.CR. The cs.DS recent list showed 197 of 198 items. I also searched 501 other readable files from the cache and the earlier `scratch/deborder` and `scratch/gate2-rof` text collections. Generated watch baselines, inventories, deltas, hits, receipts and my own new cache were excluded from this extra pass. Files and hits overlap. No standing feed was refreshed by me.

The close standing hits remain [TR23-109](https://eccc.weizmann.ac.il/report/2023/109/download), §6 Conjecture 6.1 p. 33, an unspecified monotone bound on single powers of 0-justified ROPs, and [TR26-076](https://eccc.weizmann.ac.il/report/2026/076/download), §7 Lemma 7.13, two rows with repetitions charged. Mixed exponents within a product and three-way additive cancellation respectively escape these approaches. The earlier Gate 2 receipt details the other overlap, including Open Math Results 238 and 462 on ordinary ROP sums.


## Search details

The internal and watch pass used case-folded words with punctuation and whitespace normalized by `watch.sweep.normalize`. The following literal alternatives include the entire revised identifier list.

~~~text
read-once formulas|read-once polynomials|sums of products of read-once|sums of powers|hardness of representation|0-justified|0-irreducible|distinct factors
low-support concentration|linearized polynomial|Shpilka|Kaplan|Tal|Bisht|Gupta|Volkovich
Minahan|Mahajan|Saxena|Seshadhri|Kayal|Muhammed Kurt|0811.3161|10.5281/zenodo.24785564
TR10-011|TR15-202|TR16-171|TR23-109|TR24-041|TR26-076|TR26-377|1512.04386
1512.03607|2010.01385|1603.02605|2608.00081|2102.05632|2611.07106|2211.01062|Logarithmic dependence on distinct factors
rof-distinct-factors|NEXUS-PIT|24785563|24785564|0811.3161|Kurt|read-once|read 5
read-k|bounded read|ROP|ROPs|ROF|ROFs|power gates|sums of products
exponentiation gates|arbitrary powers|squarefree monomial|square-free monomial|monomial divisor|representation hardness|distinct irreducible factors|distinct linear factors
multiplicity independent|coordinate divisor|justified ROP|0-preserved|rank concentration|low support|minimum support|dividing variables
support size|rank bounds|depth-3 identities|linear factors|identity testing|PIT|hitting sets|powering gates
ordinary powers|individual degree|sum of powers|sum of products of read-once
~~~

Times below are UTC request starts on 2027-01-01. The second column gives returned rows, with 429 marking a rate limit. Counts include overlap. Successful bibliographic API responses are cached as `watch/snapshots/rof-rev-*` with the prefixes below.

arXiv Atom (`ax`) used `search_query`, 100 results maximum and descending submission date.

~~~text
00:50:55  38 (abs:"read-once" OR abs:"read once" OR abs:"read-k" OR abs:"bounded-read") AND (abs:"arithmetic" OR abs:"algebraic" OR abs:"multilinear" OR abs:"PIT") AND cat:cs.CC
00:50:59  12 (au:"Saxena" OR au:"Seshadhri" OR au:"Kayal") AND (abs:"depth-3" OR abs:"depth three" OR abs:"depth-4" OR abs:"rank bounds" OR abs:"low-support")
00:51:02   9 (all:"sum of powers" OR all:"sums of powers" OR all:"powering gates" OR all:"distinct factors" OR all:"powers of polynomials") AND (all:"identity testing" OR all:"arithmetic circuit" OR all:"algebraic circuit" OR all:"hitting sets")
00:51:07  19 (all:"rank concentration" OR all:"low-support" OR all:"hardness of representation" OR all:"monomial support" OR all:"linear factors") AND cat:cs.CC
00:51:11  14 (ti:"identity testing" OR ti:"hitting sets" OR ti:"arithmetic formulas") AND submittedDate:[202609010000 TO 202612312359]
00:51:15   1 (all:"read-5" OR all:"read-five" OR all:"power gates" OR all:"exponentiation gates" OR all:"unbounded powers") AND (all:"formula" OR all:"circuits") AND cat:cs.CC
~~~

Crossref Works (`cr`) used `query.bibliographic`, selecting DOI and title, 20 rows each.

~~~text
00:51:08  20 "An Almost Optimal Rank Bound for Depth-3 Identities"
00:51:11  20 "Kayal" "Saxena" "Polynomial Identity Testing for Depth 3 Circuits"
00:51:13  20 "polynomial identity testing" "read-5" "Kurt"
00:51:15  20 "sums of products" "read-once polynomials" "powers"
00:51:17  20 "squarefree monomial" "polynomial identity testing" "divisor"
~~~

OpenAlex Works (`oa`) used the first three lines as filters with caps 10, 200 and 10. The other four were `search` requests for up to 100 results. The first lookup missed FSTTCS. The other two IDs gave the cited-by query. The 00:52 requests were rate limited.

~~~text
00:50:55   2 doi:10.48550/arXiv.0811.3161|10.5281/zenodo.24785564|10.4230/LIPIcs.FSTTCS.2023.9
00:50:55  30 cites:W1583225858|W7242416221
00:52:52 429 doi:10.1007/s00037-007-0226-9|10.1109/ccc.2006.34|10.1007/s00037-015-0097-4|10.5281/zenodo.25703538|10.5281/zenodo.25306400
00:52:55 429 "read-once polynomials" AND "identity testing"
00:52:57 429 "read-once formulas" AND "sums of powers"
00:52:59 429 "squarefree monomial" AND "identity testing"
00:53:01 429 "hardness of representation" AND "read-once"
~~~

Zenodo records (`ze`) used `q` and size 25. For lines 7–13 a size-50 attempt at 00:52:52–00:53:01 gave HTTP 400. Line 14 is page 2 for line 7. Also queried `/api/records/{id}/versions/latest` on 24785564, 25703538, 25306400, 25169497, 25538775 and 25584946. All returned the requested version ID.

~~~text
00:50:55   0 "NEXUS-PIT"
00:50:58   1 "read-5" AND "polynomial"
00:51:00   0 "read-once" AND "arithmetic formulas"
00:51:02   2 "read-k" AND "identity testing"
00:51:04   0 "read-once polynomials"
00:51:07   1 "Saxena" AND "depth-3"
00:53:09  25 "polynomial identity testing"
00:53:11   1 "arithmetic formulas" AND "read"
00:53:12   0 "bounded-read" AND "PIT"
00:53:14   0 "subspace polynomial" AND "depth"
00:53:15   0 "factor rank" AND "identity testing"
00:53:18   0 "rank bounds" AND "sums of products"
00:53:19   0 "low support" AND "identity testing"
00:54:13   3 "polynomial identity testing"
00:54:15   2 "coordinate slices" AND "products"
00:54:17   1 "few-variable" AND "factors"
00:54:20  12 "identity testing" AND "powers"
00:54:23   6 "read-once" AND "products"
00:54:25  18 "Majchrzak" AND "identity testing"
00:54:27   1 "Kurt" AND "identity testing"
00:54:30   0 "polynomial identities" AND "factor span"
~~~

GitHub repository search at 00:52:00–03 was limited to 25 results on the first page. The second group used default-branch file search at 00:53:15–26, up to 20 results per query.

~~~text
1	"NEXUS-PIT" "identity testing" in:readme is:public
0	"read-k" "identity testing" "arithmetic formulas" in:readme is:public
0	"squarefree monomial" "read-5" in:readme is:public
0	"read-once polynomials" "powers" in:readme is:public
0	"depth-3 identities" "Seshadhri" in:readme is:public
0	"distinct factors" "read-once formulas" in:readme is:public
0	"hardness of representation" "polynomial identity" in:readme is:public
0	"representation hardness" "read-once" in:readme is:public

0	"24785564" "read-5"
6	"read-once polynomials" "identity testing"
5	"sum of products" "ROP" "Volkovich"
2	"squarefree monomial" "read-k"
0	"low-support concentration" "ROP"
5	"0811.3161" "rank bound"
0	"representation_hardness_set"
1	"distinct factor" "read-once formulas"
~~~

The repository hit was NEXUS-PIT. Selected file hits included [joshlf/pnp](https://github.com/joshlf/pnp/blob/b20e079cf7be3b2b2c3eb708b9ae621c77968c91/PNP/SaxenaDiagonalDualityPITCore.lean) on disjoint factors and ordinary formulas, a [quadratic rank note](https://github.com/j15marti/pvsnp/blob/695d79c72e195b6d9240396b5b92fe958f79f5a9/research/three_spine_agents/A3_residual_algebra/2026-12-12_180651Z_one_sided_rank_negative_identity.md) citing the rank paper, two mirrors of a permanent lower-bound chapter with a squarefree count and a read-$k$ determinant reference, and a text about tensor completion. The other results included bibliographies and data files. The [Artin–Schreier census](https://doi.org/10.5281/zenodo.25223793), v1.0.0, Zenodo description only, tests high-rank zero identities and a corrupted example. A nonzero perturbation by itself gives no coordinate-divisor count, and the description gave no qualifying witness.

Semantic Scholar Graph v1 used `/paper/{key}/citations?fields=title,year,url,externalIds&limit=100`. At 00:50:56–00:51:00 the first two keys gave 58 rows and HTTP 404 respectively. At 00:53:09–23 I requested `/paper/{key}?fields=title,year,externalIds,openAccessPdf,citationCount` on the remaining five keys. The first and third yielded the journal version of Kayal–Saxena and a multilinear bounded-read paper. Their citations calls returned 100 and 15 rows. At 00:54:13 adding `&offset=100` for Kayal–Saxena returned 14 more. The other three metadata requests returned HTTP 404.

~~~text
ARXIV:0811.3161
DOI:10.5281/zenodo.24785564
DOI:10.1007/s00037-007-0226-9
DOI:10.1109/ccc.2006.34
DOI:10.1007/s00037-015-0097-4
DOI:10.5281/zenodo.25703538
DOI:10.5281/zenodo.25306400
~~~

**Limits.** I screened indexed titles and selected abstracts, excerpts and primary passages. Citation indexes are incomplete. The new comparisons record what the papers state. I did not certify external proofs or run external Lean code. No general web or X search, private work, exhaustive full-text coverage or comprehensive search across languages. This cannot guarantee priority or openness. A fresh Gate 3 remains necessary before promotion.
