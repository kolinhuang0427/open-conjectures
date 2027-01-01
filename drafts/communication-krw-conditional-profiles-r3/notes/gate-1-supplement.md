# Supplemental Gate 1 for weighted average error

**Author screening by `draft_profiles`, 1 January 2027, 02:48:36–02:53:54 UTC.** The [scout receipt](../PITCH.md#gate-1--2027-01-01-utc) includes the exact historical references and the first searches. This supplement checks alternate statements requested in [triage](triage.md). It carries no drafting time or independent review credit.

## Equivalent questions screened

Write $b=g^m(X)$, $N=2^m$, $s=2^{\lfloor m/2\rfloor-\lceil\sqrt m\rceil}$ and $B=\lfloor N/m^2\rfloor$. For each $f$ on labels and $0\le w\le1$, compare

$$
\min_{L(h)\le B}\mathbb E_b[w(b)\mathbf1_{h(b)\ne f(b)}]
\quad\text{and}\quad
\min_{L(H)\le sA(g)}\mathbb E_X[w(b)\mathbf1_{H(X)\ne f(b)}].
$$

The first minimum may exceed the second by **at most $1/8$**. This is the dual of the proposed $1/4$ profile distance by writing every test as $w(-1)^f$. The approximating $h$ can depend on $f,w$. Equivalent views are

* subprobability measures $\lambda_b\le1/N$, with mass $\lambda_b$ spread uniformly on the raw fiber, and additive loss $1/8$
* every probability distribution $\pi$ on labels with conditional uniform fibers, with additive loss $N\|\pi\|_\infty/8$. In one direction take $w=\pi/\|\pi\|_\infty$. In the other normalize $w$ by its sum, treating zero separately. The loss after restoring the weight scale is $\|w\|_\infty/8\le1/8$.
* the same bound on maximum weighted agreement, since both error costs use the same total mass. Predictors may be randomized subject to the size bound on each draw. Linear objectives attain their optimum on deterministic formulas.

The unrestricted uniform case $w=1$ deserves screening too. Rounding a signed test to independent signs gives the relaxation in [the opening examination](attack-01.md#novelty-risk), with additional sign loss $\sqrt{2\ln(16m)}/m$. It does not certify the exact constant. A statement proving the uniform comparison with sufficient slack would still be a threat. Even the uniform case would give the iterative lower bound.

## Closest comparisons

* **A balanced inner function and an arbitrary Boolean combiner already occur together.** [Healy, Vadhan and Viola, TR04-087 original report, §3, Lemmas 3.2, 3.5 and 3.7](https://eccc.weizmann.ac.il/report/2004/087/download) give a version of O’Donnell's expected-bias method. Lemma 3.5 starts with hardness against circuits of size $S$ and a function $C$ on $k$ bits. Its target circuit scale is $\Omega(S^{1/3}/\log(1/\delta))-\operatorname{size}(C)$ at hardness $\delta$. The comparison is with expected bias after randomizing the inner function. Lemma 3.2's hybrid likewise spends a factor in the starting size. Here one assumes hardness only against formulas, increases the permitted size exponentially in $k$, and compares against the best outer formula of a prescribed size, even for arbitrary weighted errors. Neither the circuit premise nor an expansion to this larger budget follows from their theorem. This comparison uses their text of the lemma, not a verification of the original O’Donnell paper.
* [Shimizu and Yasunaga, TR26-038 original report, §§2.2, 3.1–3.2, Definition 2.8 and Theorems 2.11, 3.2 and 3.4](https://eccc.weizmann.ac.il/report/2026/038/download) give nonuniform indistinguishability and direct-product or field-sum guarantees at reduced circuit sizes. Recovering the entire word can be difficult while predicting one Boolean function of it is easy. Conversely a field-sum lower bound covers a particular aggregator. [Li and Vasudevan, TR25-087 original report, Theorems 4.1 and 5.1](https://eccc.weizmann.ac.il/report/2025/087/download) use sums of integer or real outputs on independent samples. None of these results compares both prediction errors for *every* outer table and label weighting. [Shaltiel and Viola, TR07-130 original report, Theorems 1.3, 1.4 and 1.6](https://eccc.weizmann.ac.il/report/2007/130/download) constrain decoding reductions. The proposed inequality requires no recovery algorithm making queries to the predictor.
* [Komargodski and Raz, TR12-062 original report, Theorem 3.1](https://eccc.weizmann.ac.il/report/2012/062/download) and [Komargodski, Raz and Tal, TR13-058 original report, Theorem 1.1](https://eccc.weizmann.ac.il/report/2013/058/download) give average-case formula lower bounds for particular explicit functions, with polynomial size scales. [Dinur and Meir, TR16-035 revision 2, Definition 8.1 and Theorem 1.3 in §8.1](https://eccc.weizmann.ac.il/report/2016/035/revision/2/download) transfer a uniform average-case outer bound to parity inner with additive error $2^{-m}$ and a subexponential factor in the size estimate. Parity is a genuine overlap, with an alternative projection argument in [Tal, TR14-048 revision 1, proof of Lemma 7.1](https://eccc.weizmann.ac.il/report/2014/048/revision/1/download). Neither asserts the transfer for arbitrary balanced $g$.
* [Chukhin, Kulikov and Mihajlin, arXiv:2410.10189v3, Theorem 3, §2.3](https://arxiv.org/abs/2410.10189v3) use $A(g)$ with a strong KW relation, XOR outer and inner width $\log_2m$. A raw formula may err and need not solve that relation. [Chukhin et al., arXiv:2611.36230v1, Theorems 1.6–1.8, §6.5](https://arxiv.org/abs/2611.36230v1) address a universal relation and common hard subsets. Neither a uniform dense subset for all restrictions nor a row-separable predictor is required here. The ordinary-composition quantifier matters also for the monotone and semi-monotone lifting results in [de Rezende et al., arXiv:2007.02740v3, §§3–4](https://arxiv.org/abs/2007.02740v3).
* **Exact-cost threat.** [Public note 152 at a9d52cd5, opening theorem and corollary](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000152-tight-krw-conjecture-false/tex/intro.tex) claims a near-free exact composition for every outer function on selected inner functions. Its stated inner condition is nonconstancy. Applying this to defeat the weighted conjecture via a hard outer would require balance and a sufficiently small $L(g)/A(g)$, as in the scout receipt. Even a hardness estimate for a distribution on specially generated inputs does not give the required uniform $A(g)$. The [elementary example, opening theorem](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000152-tight-krw-conjecture-false/tex/elementary.tex) uses self-composition with outer size polynomial in the common width, by restricting the composition to representatives. That outer function fits $B$ for large widths. The specific upper bound on the composite there is itself polynomial, so its profile lies in the hull. This checks the scope of the stated results only.
* Internal [#2](../../../conjectures/communication-krw-polyaspect-krw-r1/CONJECTURE.md) controls exact leaf size for comparable widths. The support-tree entry uses a restricted formula model. The bipartition draft concerns four-party covers. The weighted-load draft concerns Boolean matrices. None gives either of the weighted prediction comparisons.

## Search record

1. At 02:49:21 UTC the internal literal pass with `tools/novelty_grep.py` covered all 181 Markdown files in `conjectures/` and `drafts/`, plus `watch/LEADS.md`. At 02:52:17 the same terms were searched case-insensitively in the 108 other files excluding bytecode caches. This includes all 32 numbered entries and the eleven drafts for mixed profile, ROF distinct factors, monomial Fourier, bipartition cover, the present candidate, threshold load, border determinant log jets, CP–SoS degree, parity argmax, Segre moments and weighted load.

```text
KRW
Karchmer
weighted error
weighting
average case
average-case
formula complexity
approximate formula
conditional expectation
formula size
formula composition
formula shrinkage
nonuniform direct product
non-uniform direct product
distributional formula
weak KRW
hardness amplification
direct product theorem
approximate KRW
predicate prediction
De Morgan
2612.41222
2611.36230
TR26-348
2410.10189
2012.02210
TR14-048
TR16-035
2306.00615
Tight Forms of the KRW Conjecture
```

2. 02:49:07–02:51:03 UTC. arXiv API with each quoted term under `all:`, 100 results per query. Crossref `query.title` with the same text stripped of quotes and AND operators, 20 results per query. The combined searches yielded 13 distinct arXiv records and 414 distinct Crossref DOIs, including irrelevant senses of KRW and formula. Titles and selected abstracts were used to identify leads.

```text
"KRW" AND "weighted"
"KRW" AND "distributional"
"KRW" AND "average case"
"approximate KRW"
"KRW" AND "direct product"
"Karchmer" AND "distributional"
"Karchmer" AND "direct product" AND "formula"
"composition conjecture" AND "average-case"
"composition conjecture" AND "approximation" AND "Karchmer"
"weighted error" AND "formula size"
"distributional formula size"
"approximate formula complexity"
"direct product" AND "De Morgan formulas"
"direct product" AND "formula size"
"direct product" AND "formula lower bounds"
"nonuniform" AND "direct product" AND "composition"
"nonuniform" AND "hardness amplification"
"non-uniform" AND "direct product theorem"
"hardness amplification" AND "formula size"
"correlation" AND "formula composition" AND "hardness"
"average-case hardness" AND "formula size"
"hard-core" AND "function composition" AND "hardness"
"conditional expectations" AND "Karchmer"
"weighted" AND "formula lower bounds" AND "composition"
"average-case" AND "formula complexity" AND "hardness"
"nonuniform direct product"
"distributional complexity" AND "formula size"
"average case" AND "formula composition"
"hardness amplification" AND "KRW"
"composition theorem" AND "De Morgan" AND "correlation"
"approximate composition" AND "formula size"
```

3. GitHub code search on default branches at 02:49 UTC. Each line records the exact query and the number of files returned, capped at 12. Also searched `"tight-krw-conjecture-false:sec:elem"` within `anthropics/crypto-notes`, four results at 02:49:55. Screened paths and selected excerpts, with direct retrieval of the cited exact-cost note.

```text
"KRW conjecture" "weighted error"  [0]
"KRW" "distributional" "composition" "Karchmer"  [12]
"KRW" "average case" "hardness"  [12]
"Karchmer" "formula size" "direct product"  [12]
"approximate KRW"  [12]
"distributional formula size"  [0]
"approximate formula complexity" "Karchmer"  [0]
"KRW" "nonuniform" "approximation"  [12]
"De Morgan formulas" "hardness amplification" "composition"  [12]
"De Morgan formulas" "weighted error"  [0]
"KRW" "average-case" "formulas"  [12]
"nonuniform direct product" "formulas"  [0]
"direct product" "approximate formula size"  [0]
"tight-krw-conjecture-false"  [12]
```

4. At 02:49–02:50 UTC the cached watch scan included 691 local non-image, non-PDF files, including derived metadata, HTML, plain text, XML and indexes. That is a file count, not an independent source count. The scan included ECCC 2026–27, cs.CC, venue listings, Left to Solve, Open Math Results, OpenAI Math, Zollicoff, Formal Conjectures and other watch sources. Applied the following case-insensitive regular expressions to whitespace-normalized, tag-stripped text, screening selected hits.

```text
\bKRW\b
Karchmer
formula (?:size|complexity|composition|shrinkage)
distributional formula
approximate formula
weighted error
hardness amplification
direct product theorem
non.?uniform direct product
De Morgan formulas?
(?:composition|formula).{0,80}(?:average.case|approximate|distributional)
(?:average.case|approximate|distributional).{0,80}(?:composition|formulas?)
```

Additional ECCC year indexes for 2001–14 and 2024–25 were checked at 02:50–02:52 for titles matching variants of `average.case|hardness amplification|formula size|KRW|composition conjecture|direct product`. Read the selected reports above. Checked [arXiv:2609.00633, abstract](https://arxiv.org/abs/2609.00633) from a GitHub lead. It concerns infinite KW games and Borel sets.

This pass found no statement matching or settling the proposed bound. It is bounded by query terminology, API results, cached coverage and version dates. It excludes a complete citation crawl, private sources and exhaustive checks of claims in external proofs. The original O’Donnell article was unavailable from attempted CMU and Elsevier locations. OpenAlex was omitted under an active rate limit.
