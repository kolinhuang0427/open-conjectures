# Supplementary Gate 1 for the proposed first recalibration

Screen from 02:25:14 to 02:27:07 UTC on 2027-01-01, before drafting a replacement. This supplements the [first pitch receipt](../PITCH.md#gate-1-receipt), [original Gate 2](../../../watch/GATE2-rof-distinct.md) and [supplementary search](../../../watch/GATE2-rof-revision.md). Those earlier searches concerned the old, now [refuted](../REDTEAM.md) bound. The target here is the same all-fields divisibility problem under the new $J(m,k)$ from [17](17-envelope.md), including equivalent formulations by restricted support, slicing at the origin and counting independent coordinate factors. I found no duplication, proof or counterexample to this version in the material screened. This is a bounded result.

## Internal and cached screen

At 02:25:39–45 I used the following 64 alternatives, separated by vertical bars, for `tools.novelty_grep.search` on all Markdown in the two entry trees and `watch/LEADS.md`. I also used the same alternatives with `watch.sweep.normalize` and whole-word matching on every readable file from `watch.sweep.inventory()`, on the normalized identifiers and bodies returned by `watch.sweep.records`, and on the 92 text extracts matching `watch/snapshots/*.txt`.

~~~text
read once formula|read once polynomial|read once arithmetic|sums of powers of read|bounded read|read k formula|read 4 arithmetic|read 5 arithmetic|read k arithmetic|hardness of representation|sums of products of read|sum of products of read|0 justified|zero justified|0 irreducible|distinct irreducible factors|distinct factors|ignoring multiplicity|read budget|low support concentration|support concentration|low support monomial|squarefree divisor|coordinate slices|coordinate hyperplanes|disjoint blocks|logarithmic dependence|logarithmic read|logarithmic rank bound|logarithmic support|tensor closure|elimination order|quaternary columns|ternary blocks|coset products|vanishing moment|Kaplan|Shpilka|Seshadhri|Volkovich|Kurt|Majchrzak|Bisht|Gupta|Minahan|Kayal|Mahajan|Sreenivasaiah|TR26-076|TR23-109|TR16-171|TR10-011|TR15-202|2611.07106|2211.01062|1512.04386|2102.05632|3313232|0811.3161|TR26-377|TR24-041|25538775|24785564|25703538
~~~

The internal scan covered 264 files in the folders of all #1–32 and the eleven draft folders below. The watch scan covered 30,629 records from 168 cached inputs returned by `watch.sweep.sources(inventory,2027)` and `watch/github.tsv`, excluding cs.CR. The cs.DS page displayed 197 of 198 listed rows. No other parser omissions were reported. Many records are just titles, authors or individual lines. The text search supplements this with indexed text, including the cached primary passages cited below.

~~~text
algebraic-gct-mixed-profile-edeg-r2
algebraic-gct-rof-distinct-factors-r2
algorithmic-method-monomial-fourier-r2
communication-krw-bipartition-cover-r2
communication-krw-conditional-profiles-r3
magnification-meta-threshold-load-r2
non-relativizing-border-determinant-logjets-r2
proof-complexity-cp-sos-degree-r2
proof-complexity-parity-argmax-r2
proof-complexity-segre-moments-r2
rigidity-tensors-weighted-load-r2
~~~

The direct internal relative is [#23](../../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md), with the same distinction as before. In that proposal read counts include multiplicity and its threshold grows linearly in the read count. Here arbitrarily high powers of a single factor count once, and growth at fixed top fan-in is logarithmic. $J(3,3)=8$ versus 12 there, and $J(1024,128)=3478$ versus 3325 there by 17. The other hits concern vanishing on structured substitutions, border degree, Boolean formulas, parity, or ordinary uses of the same authors and terminology. The in-folder numerical update is intentional. The original conjecture would be stronger, but it is false at both checked parameter triples. There the new $J$ values are 30 and 36, equal to the numbers of dividing variables.

At 02:27:02–07 I supplemented the phrase test with a normalized substring search on `eccc-2026.html`.

~~~text
product of linear forms|products of linear forms|polynomial identity testing|coordinate slice|read once polynomial|bounded read arithmetic|algebraic rank bound|top fan in
~~~

The eight report matches included TR26-029 and TR26-084 on powering of sparse low-degree bases and on products of quadratics, and TR26-297 and TR26-377 on bounded bottom degree. The listings do not impose the present read bound or furnish a coordinate-divisor cap for arbitrary ROP bases. TR26-173 concerns noncommutative matrix identities, TR26-198 shifted partial derivatives of generic products and TR26-283 sparse affine orbits. TR26-076 is the read-four comparison below.

## Fresh bibliographic queries

Crossref Works `query.bibliographic`, `rows=30`, `select=title,DOI`, 02:25:48–02:26:08 UTC. Each of the ten queries returned 30 entries. I screened the first two entries of each response and title matches to the case-insensitive regular expression `read.once|bounded.read|read.k |identity testing|support concentration|rank bound|coordinate slices|orthogonal array`. No deduplication of the raw results is implied.

~~~text
logarithmic support bound for products of read-once polynomials
coordinate slices distinct factors polynomial identity testing
logarithmic hardness of representation sums of products of read-once
arbitrary powers read-once formulas identity testing
low-support concentration powering bounded-read arithmetic formulas
squarefree divisors bounded-read arithmetic formulas
sum of products read-once formulas ignoring multiplicity
logarithmic rank bound simple depth-three identities
weighted interpolation multiaffine top coefficient minimal support
finite field polynomials vanishing marginal sums orthogonal array
~~~

At 02:26:23–30 UTC, DOI lookups at Crossref Works and Semantic Scholar Graph v1 `paper/DOI:{doi}?fields=title,abstract,openAccessPdf` for the five strings below. All yielded titles. Only the last two yielded abstracts. At 02:26:49–53 I followed the first three DOIs. The first two gave 403 responses. The third gave a Springer abstract.

~~~text
10.1006/jcss.1997.1550
10.1145/180139.181163
10.1007/s00453-015-0101-z
10.1145/3313232
10.1137/090770679
~~~

* The first two titles concern interpolation or learning of arithmetic read-once formulas with exponentiation. Abstracts withheld and publisher requests denied, so their exact scope was not checked. The Springer abstract describes two-product non-black-box PIT, weak hardness for powers of constant-free ROPs and results for a restricted depth-three ROP form. The checked comparison in the manuscript requires a universal bound for arbitrary top fan-in and overlapping normalized factors with nonzero constants.
* [Ramya–Rao](https://doi.org/10.1145/3313232) lower-bound restricted representations of particular target polynomials, including the permanent. [Saxena–Seshadhri](https://doi.org/10.1137/090770679) obtain logarithmic dependence on **degree** in rank bounds for linear factors of simple minimal nonzero depth-three circuits. A variable divisor contributes to that rank. But distinct-factor count need not control degree even for affine factors, and a single valid nonlinear ROP can have unbounded degree. The formal rank comparison does not establish $J$.

## Other nearest statements

* [Bisht–Gupta–Volkovich](https://eccc.weizmann.ac.il/report/2023/109/), Theorems 1–2 and §6 Conjecture 6.1, give PIT for two products and for three powers, then ask for a fan-in-only support bound for powers. [Kaplan–Shpilka](https://eccc.weizmann.ac.il/report/2026/076/) Theorems 1.1–1.2 and Lemma 7.13 charge occurrences including repetitions. [Kaplan–Shpilka–Tal](https://arxiv.org/abs/2611.07106v1) Theorem 7.11 and Table 7 use a common large exponent and a characteristic hypothesis. The recalibration preserves all model distinctions in the first receipt.
* Rechecked the [reviewed comparisons](revision-sources.md) with cached text, including the characteristic-zero coordinate-slice argument of [Majchrzak](https://doi.org/10.5281/zenodo.25538775) Theorem 1 and Corollary 5. Its bound is $w(m-1)$ for factors on at most $w$ variables and implies the new conjecture whenever $w(m-1)\le J(m,k)$. A single dense affine factor allows $w=n$ even at $k=1$. The sharpness example with $1\pm X$ and $1\pm Y$ lacks the required linear coefficients when $X,Y$ are products of several variables.
* The rank and specialization papers of [Pinckard](https://doi.org/10.5281/zenodo.25306400), [Le](https://doi.org/10.5281/zenodo.25584946) and [Peng–Wu](https://doi.org/10.5281/zenodo.25703538) identified in the earlier revision screen concern linear forms, bounded-degree factors in characteristic zero, or moving the section for bounded-degree factors, respectively. Kayal–Saxena [§2.1, Lemmas 2.3–2.4](https://doi.org/10.1007/s00037-007-0226-9) directly supply identities used for prime-field examples. Their products exhibit rank growth under a different parameter. The existing attribution and [secondary review](revision-sources.md) should be retained for the new calibration. I found no claim of a universal rule using the width-dependent row elimination of 17.

This search does not cover all synonyms or papers, inaccessible full text, private work, unindexed preprints, or social media. No fresh OpenAlex requests due to the outstanding rate limit. No independent priority review is inferred. The corrected version still requires an independent check, Gate 2 and all later gates.
