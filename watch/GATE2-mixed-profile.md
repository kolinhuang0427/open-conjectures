# Gate 2 · Mixed power, tangent and split-product error degree

**Clear for adversarial review on this bounded search.** Between 21:27 and 21:34 UTC on 31 December 2026, I found no prior equivalent proposal, proof or counterexample to the [draft](../drafts/algebraic-gct-mixed-profile-edeg-r2/DRAFT.md). The conjecture section has SHA-256 `2fd9e0589726926424538d3c76f106aa7cdccaa0d86702197fcc16bb717a70a8`, from the heading through the blank line before the next section. The claim bounds **output** degree by $2(k-1)\max(d-2,0)$ through every border point, preserving the three separate summand budgets at all but finitely many parameter values. Each good value may use different factors.

## Closest comparisons

- [Ballico, 2106.00450v1, §1, equation (1) and Theorem 1.1](https://arxiv.org/abs/2106.00450v1) studies precisely the power-plus-tangent join when there are no unrestricted split slots. Its dimension results and decompositions for a general form do not bound the degree of a curve through each exceptional point. [1510.02029v2](https://arxiv.org/abs/1510.02029v2) treats dimensions of secants of tangential Veronese varieties and [0903.2757v2](https://arxiv.org/abs/0903.2757v2) studies split varieties and some secant dimensions, both checked at abstract level.
- [Dutta et al., 2211.07055v3, §3.1, Definition 3.1 and Theorem 3.3](https://arxiv.org/abs/2211.07055v3) allow one arbitrary product and one whose factors span dimension at most $r$. This includes power plus product for $r=1$ and tangent plus product for $r=2$. In the latter case a binary product may have many distinct factors. Their alternatives of exact restricted-binomial membership or small border Waring rank do not force a short curve retaining a repeated factor.
- [Dutta and Lysikov, 2510.13049v1, §3.3, Definition 45 and Theorems 46–47](https://arxiv.org/abs/2510.13049v1) require every nonzero value to work, give interpolation and a general exponential bound. Open question 1 asks for improvements. Questions 4–5 concern Waring rank and branching programs. The proposal attributed to Ikenmeyer at the end of §4.3 pertains to degrees of linear forms in a Waring decomposition. It does not address mixed budgets. [Bik et al., 2305.19866v2, Theorem 1.2](https://arxiv.org/abs/2305.19866v2) give a uniform denominator-order bound at fixed cone and rank, without the claimed rate on the output.
- [Fixed-parameter debordering, 2401.07631v1, Theorem 1](https://arxiv.org/abs/2401.07631v1) and [Shpilka, 2502.03150v1, Theorem 1.1](https://arxiv.org/abs/2502.03150v1) convert border Waring rank to a potentially larger exact rank. [Bhat, Dutta and Shringi, TR26-245, Theorem 1.1 and §8 question 1](https://eccc.weizmann.ac.il/report/2026/245/) give an $s^{O(k^2)}$ branching-program simulation and ask for polynomial size at large fan-in. [Gesmundo, 2304.10570v1, Problem 15](https://arxiv.org/abs/2304.10570v1) asks about family closures. None specifies an output path of bounded degree at the original budgets.
- [2612.39306v2, Corollary 4.1](https://arxiv.org/abs/2612.39306v2) maximizes **border determinantal complexity** at bounded border Chow rank. [Separated borders](https://doi.org/10.1145/3838180) separates consecutive border top fan-ins according to its abstract. Even a strict hierarchy of closed loci allows short curves from each point of one locus into the corresponding image with that same budget.
- [Ganesh, Koiran and Oliveira, 2608.10179v1, Definition 1.3 and Theorem 1.7](https://arxiv.org/abs/2608.10179v1) use the cofinite convention, but the error-degree-one result requires a generic three-tensor with one-regularity and commutativity. Public notes on [two-regular commuting slices](https://github.com/Zer0codestuff/fast-matrix-multiplication/blob/059dcf1c3860417901c71aead700a2cbf45be8f0/results/two-regular-commuting-tuple-debordering-complete-criterion/README.md) and [filtered split algebras](https://github.com/Dugongue/MathProofs/blob/167e9a1b945870c5705344187d6a7951b08c8de8/QuantitativeTensorDegenerationII/FilteredDebordering.md) impose other tensor hypotheses. Their claims do not provide symmetric forms with prescribed summand types.
- An [exponential lower bound for fixed-source tensor degenerations](https://github.com/Zer0codestuff/fast-matrix-multiplication/blob/059dcf1c3860417901c71aead700a2cbf45be8f0/results/exponential-unrestricted-tensor-degeneration-order/README.md) concerns orders of local maps. Its stated output path is itself a line. The abstracts of [Zenodo 24308624](https://doi.org/10.5281/zenodo.24308624), [24418561](https://doi.org/10.5281/zenodo.24418561) and [25152868](https://doi.org/10.5281/zenodo.25152868) compare approximation error to divergence of tensor summands. Large poles can coexist with small output degree, so these are not counterexamples. I did not verify the proofs of the repository or Zenodo claims.

## Internal comparison and search record

[#1](../conjectures/algebraic-gct-waring-edeg-r1/CONJECTURE.md) uses the same cofinite convention with powers only. Its $(k-1)(d-1)$ is tighter for $k>1,d>3$. [#6](../conjectures/algebraic-gct-chow-edeg-r2/CONJECTURE.md) uses only free split slots. Its $k(k-1)\max(d-2,0)$ is weaker for $k>2,d>2$. Neither preserves mixed counts. A power or tangent can be treated as a split product, but an arbitrary new decomposition into split products need not respect the old restrictions. The other normalized hits involved vanishing order and related Waring references in #20, #25, #28 and #32 and zero-error degree in #27.

Ran `.venv/bin/python watch/sweep.py` on the [cached baseline](SWEEPS.md). At 21:33:48 UTC reran `tools.novelty_grep.search` on Markdown and watch leads and a normalized word-prefix scan over 72 text files in #1–32 and drafts `algebraic-gct-mixed-profile-edeg-r2`, `algorithmic-method-monomial-fourier-r2`, `communication-krw-bipartition-cover-r2`, `proof-complexity-parity-argmax-r2` and `rigidity-tensors-weighted-load-r2`, plus the [watch records](sources.tsv) and [42 GitHub snapshots](github.tsv). Exact alternatives were

~~~text
Chow rank|Chow-Veronese|border Waring|tangential variety|product-plus-power|restricted binomial|error degree|deborder|order of degeneration|degeneration order|split form|split product|Waring rank|2211.07055|2510.13049|2502.03150|2608.10179|2304.10570|TR26-245
~~~

Additional arXiv Atom queries prefixed each quoted term with `all:`, maximum 45 per line. Counts were 1, 1, 0, 1, 8, 0, 0, 0, 3 and 1. Crossref Works `query.bibliographic` used the lines verbatim, first 20 titles each. A separate Atom query `all:"Separated borders"` with limit 10 produced two unrelated results. Crossref DOI lookup gave the relevant abstract. Rechecked the cached OpenAlex citing lists for 2211.07055 and 2608.10179, ten and three titles respectively. OpenAlex Works on line 1 and Semantic Scholar citations of `ARXIV:2502.03150` returned HTTP 429.

~~~text
"degeneration order" AND "tensor rank"
"debordering" AND "tensor rank"
"border rank" AND "approximation degree"
"error degree" AND "degeneration"
"secant varieties" AND "tangential variety" AND "Veronese"
"border rank" AND "joins" AND "tangential"
"border" AND "product rank" AND "Chow"
"Chow" AND "border depth"
"debordering" AND "Waring"
"error degree" AND "tensor"
~~~

GitHub code search, first 12 per line, returned 12, 2, 3, a timeout, 4 and 12. Retrying line 4 with limit 20 produced a service error.

~~~text
"error degree" "debordering"
"order of degeneration" "Waring"
"tangential" "Chow rank" "Waring"
"degeneration order" "Chow"
"error degree" "border rank" "Waring"
"error degree" "border rank" "tensor"
~~~

Local cache prefixes are `g2-mixed-` and `g2-wave-`. Only selected items received full-text inspection. Venue and feed coverage is limited to the cached pages, with one cs.DS row missing. Terminology in interpolation and secant geometry, search caps, revisions, private work, social posts and unindexed manuscripts limit the inference. No guarantee of external priority is implied. Refresh at Gate 3 if the draft survives.
