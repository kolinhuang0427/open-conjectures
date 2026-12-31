# Gate 2 · Distinct factors in products of read-once formulas

**Clear for adversarial review within this search.** No equivalent proposal, proof implying the full inequality or published violating case found. One equality construction has a direct antecedent, and a recent preprint bounds the same kind of divisor under a different read budget. The conclusions below concern [the checking draft](../drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md), updated 2026-12-31 22:52:10 UTC, recalibration 0, SHA-256 `2dd9065fed5a894cbd727f844e457c628dda5d6db68fbb15a9a52b8ae3653643`. Search ran 2026-12-31 23:00–23:08 UTC. This is a bounded screening decision. It establishes neither priority nor mathematical correctness.

## What would count as a match

The threshold is $(R(m,k)+1)$-hardness at the **given origin**, over every field, with $k$ counting distinct normalized factors incident to one variable in one product. Powers may be unbounded. Checking a single nonzero multiple of the full squarefree monomial suffices after restricting to a minimal support. A zero identity, a functional equality on a finite field or a hitting set alone cannot supply the violation or the upper bound.

There is an equivalent coefficient-space test. For a tuple of at most $m$ allowed products $G_a$, let $v_\alpha=([x^\alpha]G_a)_a$. For **every** set $S$, the vectors supported within $S$ (meaning $\operatorname{supp}\alpha\subseteq S$) with $|\operatorname{supp}\alpha|\le R$ must span all vectors indexed within $S$. Otherwise a separating linear functional gives a nonzero restricted sum with no monomial of support at most $R$, dropping zero weights. Conversely, any violating multiple has all its small coefficients zero and some larger coefficient nonzero, separating the spans. Thus low-support concentration after a further generic shift would be insufficient. In testing a stronger theorem, both the origin and the parameter charged for powers matter.

## Closest results and attempted transfers

* [Internal #23](../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md) charges all occurrences. Its $3m+2k-3$ bound on the number of dividing variables at $m\ge2$ allows 12 versus 8 here at $(3,3)$ and 3,325 versus 3,478 here at $(1024,128)$ on unpowered examples. Applying #23 to expanded powers can make its budget arbitrarily large. Both statements admit the parity and tensor examples in #23. The [new reader's note](../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CALIBRATION.md) credits this same project for the two boundaries. It does not assert the general bound independently.
* Bisht–Gupta–Volkovich [TR23-109](https://eccc.weizmann.ac.il/report/2023/109/download), Definitions 2.1 and 2.35, Theorems 1–3 and 5.6, §§5.3 and 6, Conjecture 6.1. Also checked [FSTTCS 2023](https://doi.org/10.4230/LIPIcs.FSTTCS.2023.9), §4 Conjecture 43 and Appendix B.2 Theorem 57. The conjecture asks for an unspecified monotone bound for powers of single 0-justified ROPs. An irreducible 0-justified ROP such as $(1+x)(1+y)+z$ fails the pair test on $x,y$. Conversely $(1+x)^2(1+y)^3$ has distinct exponents and cannot be a single power of a multilinear base, even at $k=1$. Their three-power result uses the parameter 9 to give 10-hardness. Even substituting the draft's sharper 5-hardness for ordinary three-ROP sums into that transfer would yield 6-hardness, short of the proposed 5-hardness at $(3,1)$. Two-product black-box PIT there covers arbitrary product lengths, but a resultant hitting argument gives no upper bound on the output's coordinate divisors.
* Kaplan–Shpilka [TR26-076](https://eccc.weizmann.ac.il/report/2026/076/download), §§1, 2 and 7, Theorems 1.1–1.2, Definitions 2.2 and 2.37, Observation 2.38, Lemma 7.13. The two-product argument bounds the divisor by $2k$ using the read count with repetitions. It equates two factorizations after deletion. Three or more summands permit additive cancellation. The read-four algorithms assume characteristic zero or at least five and bounded syntactic reads. The [CCC 2026 version](https://doi.org/10.4230/LIPIcs.CCC.2026.25), p. 25:14, Lemma 26, prints the first summand twice in its conclusion. The full report and proof give the intended comparison for nonzero sums.
* **Recent structural comparator.** Muhammed Kurt [Zenodo v1, 3 December 2026](https://doi.org/10.5281/zenodo.24785564), pp. 1–2 Lemma 1 and §3, claims an all-field divisor bound for read-$t$ formulas when all proper rooted subformulas are nonzero at zero. It uses a height-$t$ exponential tower and counts leaves throughout the formula. Already $(1+x)^e-1$ at $(m,k)=(2,1)$ requires at least $e$ reads by its degree. Even if one arranges nonzero constants throughout the tree, this yields no bound uniform in $e$. Theorem 4 gives white-box PIT over the rationals. The [NEXUS-PIT README](https://github.com/xyronio749-ux/nexus-pit) describes a related Lean artifact. No proof replay here.
* **Antecedent for the binary equality case.** [Saxena–Seshadhri, arXiv:0811.3161v1](https://arxiv.org/pdf/0811.3161v1), §2, p. 4, display attributed there to Kayal–Saxena. Set $r=s+1$, substitute $Y_j$ for the first $s$ variables and $Z$ for the last. Its three binary products become $B,H_0,H_1$ exactly. This gives $2s$ dividing variables, equal to the draft bound. Their Lemma 6 iterates **zero** identities of high input rank. Dropping a term requires every retained term to have nonzero constant and the removed term to carry the coordinate factors. The displayed iteration alone does not do this. In its first step, making the common multiplier $S_1$ vanish kills both old terms it multiplies at the origin. If $S_1$ is nonzero at the origin, it adds no coordinate divisor to an old term, while the two new terms share the old multiplier. Thus the claimed rank growth gives no matching growth of a single omitted term with all others units.
* The same paper's Theorem 5 gives a logarithmic **degree** bound on the rank of linear output factors for simple minimal nonzero depth-three circuits. Lemma 14 and Remark 17 use orthogonal matches between lists of linear forms of length $d$. [TR10-011](https://eccc.weizmann.ac.il/report/2010/011/download), §8.1 Theorem 8.14, applies that rank approach directly to squarefree divisibility for products of affine forms. Even there degree can dwarf the distinct-factor budget. General ROP bases need not split into affine forms. [Saxena–Seshadhri, arXiv:1002.0145v2](https://arxiv.org/abs/1002.0145v2), Theorem 5, concerns rank in zero identities. A cofactor after dividing by $P_I$ need not be a linear product.
* For the two-product argument, [Ghorbani et al., arXiv:1810.02296v2](https://arxiv.org/abs/1810.02296v2), Lemmas 3–4, give closely related minimum sizes of balanced set systems. Matching coordinate deletions can produce such balances. Trade volume can count multiplicity, and a relation between three products after deletion does not supply even pairwise matching. No higher-fan-in threshold follows.
* [TR10-011](https://eccc.weizmann.ac.il/report/2010/011/download), §7.1 Theorems 7.1–7.2 and Lemma 7.3, and [TR16-171](https://eccc.weizmann.ac.il/report/2016/171/download), Theorem 4.2 and Corollary 5.2, concern ordinary or univariate-preprocessed ROPs. At two variables a preprocessed ROP has mixed terms from one separable product. Over the rationals $(1+x+y)^3$ has mixed coefficient matrix on degrees 1 and 2 with nonzero determinant, excluding this reduction. [TR24-041](https://eccc.weizmann.ac.il/report/2024/041/download), Theorems 4.7 and 4.9, concerns space-efficient PIT for multilinear read-twice formulas and ordinary sums.
* [TR15-202](https://eccc.weizmann.ac.il/report/2015/202/download), Theorems 1–2, 4–5 and §7 Conjecture 1, covers equality of two products, special bases and specific exact targets. A lower bound for representing $P_n$ itself does not extend automatically to arbitrary nonzero multiples. [Ramya–Rao v1](https://arxiv.org/abs/1512.03607v1), Theorems 2–4, restrict product length and the ROP structure for particular targets or consider sums alone. [Mahajan–Tawari v1](https://arxiv.org/abs/1512.04386v1), Theorem 6, and [their revised statement](https://arxiv.org/abs/1603.02605v1), Theorem 1, concern the near-top elementary symmetric polynomial. [Ghosal–Rao v1](https://arxiv.org/abs/2010.01385v1), Theorem 11, concerns their PRY family. [Dutta–Thankey, COCOON 2026](https://doi.org/10.1007/978-981-92-3309-0_34), abstract only, addresses border representations and closure of ordinary sums. A limiting expression need not meet exact factor tests.
* [Kaplan–Shpilka–Tal v1](https://arxiv.org/abs/2611.07106v1), §7.3 Theorem 7.11 and Table 7, uses a common $d$ with $d+1\ge(r-1)^2$ and a characteristic restriction. [Shpilka–Tal v1](https://arxiv.org/abs/2602.20832v1), Theorem 1.1, uses high common powers of sparse bases. The companion work described in §1.2.1 of the former paper permits unequal powers for other inner classes. That comparison was indirect. [Majchrzak v0.1.0](https://doi.org/10.5281/zenodo.25167752), Theorem B, permits binary matrix powers in one univariate layer per variable. This ordered matrix model gives no unshifted divisor bound for overlapping factors.
* [Garg et al., TR26-084](https://eccc.weizmann.ac.il/report/2026/084/download), Theorem 1.3, bounds rank for simple minimal quadratic-product identities in characteristic zero. [Guo–Wang v5](https://arxiv.org/abs/2504.15143v5), Theorem 1.1 and Corollary 1.2, require a squarefree row after homogenization. [Guo, TR26-168](https://eccc.weizmann.ac.il/report/2026/168/download), Corollary 2.7, removes that restriction for three rows, still with bounded bottom degree and product degrees in the cost. [Guo, TR26-377](https://eccc.weizmann.ac.il/report/2026/377/download), Theorem 1.2, treats constant fan-in and constant bottom degree in characteristic zero. One valid ROP can have unbounded degree. [Kumar–Saraf v1](https://arxiv.org/abs/1504.06213v1), Theorem 1.3, restricts variables per factor and output individual degree. [Jacobian Hits Circuits](https://doi.org/10.1137/130910725), journal abstract and TR23-109 §1.1, requires bounded depth for the constant-occur result.
* [Agrawal–Saha–Saxena v1](https://arxiv.org/abs/1209.2333v1), Theorem 15, and [Agrawal et al. v1](https://arxiv.org/abs/1312.1826v1), Lemma 21, obtain concentration after shifts for partitioned or low-distance models. [Hu–van Melkebeek–Morgan v4](https://arxiv.org/abs/2211.01062v4), Theorems 1.8 and 5.7, cover a multilinear vanishing-ideal test and hitting a single ROP. [Medini–Shpilka v2](https://arxiv.org/abs/2102.05632v2), Theorem 1.22, treats the affine orbit of one ROP. [Yashunsky–Tabalin v1](https://arxiv.org/abs/2608.00081v1), Theorem 1.1, concerns value distributions. None yields the required coefficient spans. [Bhattacharjee et al. v1](https://arxiv.org/abs/2606.27293v1), Theorem 1.6, counts bounded individual degree divisors of sparse inputs and explicitly excludes factors divisible by monomials.

## Search receipt · 31 December 2026 UTC

Local searches ran from 23:00:49, with the expanded repeat at 23:06:09–23:06:42. The final inventory covered 154 readable files across all 32 numbered entries and all eight draft folders, including status notes, rejected attempts and the candidate's own files. The other promoted hits concerned border complexity, formal vanishing orders after a specific substitution, sum-of-squares arguments or proof systems. The seven other drafts below concern degenerations, Boolean Fourier bounds, communication covers, threshold models, determinant curves, parity or real matrix decompositions.

~~~text
algebraic-gct-mixed-profile-edeg-r2
algebraic-gct-rof-distinct-factors-r2
algorithmic-method-monomial-fourier-r2
communication-krw-bipartition-cover-r2
magnification-meta-threshold-load-r2
non-relativizing-border-determinant-logjets-r2
proof-complexity-parity-argmax-r2
rigidity-tensors-weighted-load-r2
~~~

Used `tools.novelty_grep.search` for literal Markdown alternatives through `3313232` including watch leads. Used `watch.sweep` inventory, normalization, record parsing and identifier extraction in read-only mode for the expanded word-boundary alternatives below. Scanned 29,791 records across 163 cached files from the 2026 source list and [GitHub manifest](github.tsv). The [watchlist](WATCHLIST.md) describes the index, venue, feed and repository coverage. Also searched 426 other text snapshots, 65 PDF text extractions and all 29 `scratch/deborder/*.txt` files including 15 primary texts. Counts overlap across formats and sources. Skipped cs.CR, generated watch hits, receipt, inventory and delta, and Python bytecode. The cs.DS list displayed 197 of 198 records. No standing feed was refreshed.

~~~text
read-once|read 1|read 4|read 5|read k|read k times|bounded read|bounded occurrences|read budget|read multiplicity|read count|distinct factors|distinct irreducible factors|factor incidence|factor support|factor multiplicity|multilinear bases|products of multilinear|products of powers|products of rofs|sums of powers|sums of products|sum of products|sums of read-once|power sums
ROF|ROFs|ROP|ROPs|hardness of representation|representation hardness|m-hard|0-justified|justifiability|0-preserved|0-irreducible|irreducibility preserving|justified polynomials|commutator polynomial|dividing variables|coordinate hyperplanes|squarefree monomial|square-free monomial|low-support|low support concentration|bounded support monomial|minimum support monomial|minimal support monomial|rank concentration|vanishing marginals|vanishing projections|subspace polynomials|linearized polynomial|PIT|polynomial identity testing
Kaplan|Shpilka|Volkovich|Minahan|Gupta|Bisht|Mahajan|Sreenivasaiah|Tal|Tawari|TR10-011|TR15-202|TR16-171|TR23-109|TR24-041|TR26-076|TR26-377|1512.04386|1512.03607|2010.01385|1603.02605|2608.00081|2102.05632|2611.07106|2211.01062|3313232
squarefree monomial divisor|read-5 arithmetic formulas|proper subformulas|NEXUS PIT|Kurt|rank of linear factors|linear factors|rank bounds|occur-k|occur-once|factor multiplicities|distinct multiplicative factors|read-once with exponentiation|support concentration|concentration of coefficients|coefficient vectors|low-support rank|vanishing ideal|linearized polynomials|polynomial factorization|sum of powers|subspace polynomial|hitting sets for polynomials
TR26-084|TR26-168|TR26-029|0811.3161|1002.0145|1810.02296|24785564|24785563|2504.15143|2602.20832|1312.1826|1209.2333|1504.06213
~~~

A supplementary substring pass on cached `eccc-2026.html` and `watch-arxiv-references.xml` used the following alternatives, case folded.

~~~text
identity test|read-once formula|sum of powers|sum of products|powered|powers of polynomials|rof |low-support|rank concentration|representation hardness|bounded-read|hitting sets for arithmetic|hit sums|logarithmic di|read-5|powering circuit|power circuits
~~~

### Fresh bibliographic searches

From 23:01:27 UTC. arXiv Atom `search_query` with `max_results=100`, sorted by submitted date descending, returned 25, 4, 16, 4, 4, 4, 14 and 2 records respectively. Screened titles and selected abstracts and full texts. Numeric IDs in the comparisons identify the full text editions.

~~~text
(ti:"read-once" OR ti:"read-4" OR ti:"bounded-read") AND (abs:"identity testing" OR abs:"arithmetic formula" OR abs:"polynomials")
(abs:"rank concentration" OR abs:"low-support" OR abs:"hardness of representation") AND (abs:"PIT" OR abs:"arithmetic circuits" OR abs:"identity testing")
(ti:"powers" OR ti:"products") AND (abs:"ROF" OR abs:"ROPs" OR ti:"identity testing")
(abs:"depth-3" OR abs:"depth-4") AND (abs:"distinct factors" OR abs:"rank bounds" OR abs:"hardness of representation" OR abs:"linear forms") AND abs:"identity testing"
(au:"Bisht" OR au:"Volkovich" OR au:"Kaplan" OR au:"Shpilka" OR au:"Guo") AND (ti:"identity testing" OR ti:"PIT" OR ti:"read once" OR ti:"read-once" OR ti:"sums of powers") AND submittedDate:[202301010000 TO 202612312359]
(all:"read-once" OR all:"read once" OR all:"ROFs" OR all:"bounded-read" OR all:"representation hardness") AND (all:"arithmetic formulas" OR all:"arithmetic formulae" OR all:"products of polynomials" OR all:"Bisht" OR all:"representation hardness" OR all:"hardness of representation") AND cat:cs.CC
(all:"minimum volume" OR all:"minimum support size" OR all:"small volume") AND (all:"trades" OR all:"bitrades")
(all:"differential equations" AND all:"border" AND cat:cs.CC) OR (ti:"identity testing" AND ti:"formulas")
~~~

OpenAlex Works used the following filters, with 10 and 200 records requested respectively. The DOI lookup returned six records, missing the FSTTCS paper. The second filter returned 93 citing records, reviewed by title with targeted follow-up. A subsequent `title.search:Towards Identity Testing for Sums of Products of Read-Once` was rate limited (HTTP 429).

~~~text
doi:10.4230/LIPIcs.FSTTCS.2023.9|10.4230/LIPIcs.CCC.2026.25|10.1007/s00037-015-0105-8|10.1007/s00453-015-0101-z|10.1145/3196836|10.1145/3313232|10.48550/arXiv.2611.07106
cites:W7224055415|W7225376582|W342617856|W2803234806|W2282342427|W2926912675
~~~

For the FSTTCS, CCC and arXiv 2611.07106 DOIs above, requested DataCite `/dois/{doi}` and Semantic Scholar `/graph/v1/paper/DOI:{doi}/citations?fields=title,year,url,externalIds&limit=100`. Semantic Scholar returned 3, 1 and HTTP 404 respectively. One purported citing record predates the target. Its CCC result called 2606.27293 “Technical Report Column” but the linked PDF was about sparse factorization. Citation graphs are incomplete.

Zenodo `/api/records` by IDs 24785563, 25167751, 25687211 and by `q` with size 20 returned 3, 0, 1, 1 and 0 keyword hits. The third ID concerned tensor-train order selection. The two other hits besides Kurt and Majchrzak concern ROABPs. The earlier query `"representation hardness" AND ("formula" OR "formulas")` with size 50 failed with HTTP 400 both with and without `sort=mostrecent`.

~~~text
"read-once" AND "polynomial identity testing"
"squarefree monomial divisor"
"read-k" AND "arithmetic formulas"
"identity testing" AND "read-5"
"hardness of representation"
~~~

Crossref Works `query.bibliographic` with 25 titles and DOIs per line returned 150 rows including repetitions. Also fetched Works by DOIs `10.1006/jcss.1997.1550`, `10.1145/180139.181163`, `10.1137/130910725`. The first two concern interpolation or learning of read-once formulas with exponentiation by title. Neither returned an abstract. I did not verify either text.

~~~text
"read-once" "squarefree monomial" "identity testing"
"bounded-read" "hardness of representation"
"read-once" "factors" "linear forms" "representation"
"read-once" "exponentiation" "interpolating"
"ROFs" "powers" "arithmetic formulas"
"Jacobian Hits Circuits"
~~~

### Public repository searches

GitHub file search with `is:public` appended and a 25-file cap returned no hits on the eight lines below. Sparse code indexing limits this negative result.

~~~text
"read-5" "identity testing"
"hardness of representation" "ROP"
"read-once" "distinct factors" "PIT"
"read-once" "sums of powers" "Shpilka"
"read-once" "m-hard" "formula"
"sum-prod-rof-hor"
"TR23-109" "Bisht"
"TR26-076" "Shpilka"
~~~

GitHub repository search with `in:readme is:public` appended, page 1, limit 35, returned 0, 1, 0, 0, 1, 0, 20 and 5 respectively. Screened selected READMEs including NEXUS-PIT, 12 Tangle Solve problem briefs on general PIT, VP versus VNP, noncommutative PIT, exact matching and IPS, plus Kaemai/AARD, SamuelSchlesinger/algebraic-circuits, 12fn/open-math-progress and paatai/nazarov-problems. The ROF hardness repository hit was this project. Two Clank Lab index hits on sums of products bound Newton polygon vertices for collinear factors.

~~~text
"read-5" "polynomial identity testing"
"hardness of representation" "ROF"
"squarefree monomial divisor"
"read-once" "Bisht" "PIT"
"representation hardness" "identity testing"
"read-once" "distinct factors" "formula"
"read-once" "polynomial identity testing"
"sums of powers" "read-once"
~~~

Independently inspected [cslib-frontier](https://github.com/cslib-community/cslib-frontier/blob/eb6a87d1107c702b36bd0e8997cb6844b43ebf69/CslibFrontier/Computability/Circuit/Arithmetic/HittingSet/ReadOnceFormula/Hardness.lean) for a two-ROP cubic exclusion and [joshlf/pnp](https://github.com/joshlf/pnp/blob/b20e079cf7be3b2b2c3eb708b9ae621c77968c91/PNP/SV15GeneratorAndJustificationCore.lean) for a $3m-2$ exclusion threshold on ordinary sums. Open Math Results [238](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/mahajan-1512.04386-sum-of-rops/PROOF.md) concerns dimensions and four-variable witnesses against ordinary sums. [462](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/shpilka-2010-sum-rof-reconstruction/PROOF.md) concerns reconstruction for two ordinary ROPs. I checked statements without verifying external proofs or running external code.

**Limitations.** This screen used existing watch snapshots plus targeted database and primary-source requests. A database miss, stale cache, alternate vocabulary, restricted full text, preprint revision or unindexed release could change the decision. No comprehensive coverage of all citations, other languages, private or unpublished work, social media, finite geometry or design theory. No general web-search tool was available. A fresh Gate 3 is required before any promotion.
