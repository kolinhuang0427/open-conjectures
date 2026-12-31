# Gate 2 · Weighted Fourier growth from individual monomials

**Clear for adversarial review on the bounded search below.** I found no proposal, proof or counterexample covering the full [draft](../drafts/algorithmic-method-monomial-fourier-r2/DRAFT.md) between 21:27 and 21:32 UTC on 31 December 2026. The checked conjecture section has SHA-256 `7769943ff5adce1480f974a6bbac420654765b882290dfaefcd0752a504565cd`, from the heading through the blank line before the next section. The proposed advance is sufficiency of $\prod_{i\in A}(1+z_i)\le2$ on each **actual** binary monomial for the entire weighted absolute Fourier sum to be at most one, including the constant. Several parts of the motivation already appear in public work.

## Close matches in public manuscripts

- [*Sharp weighted Fourier radius for arbitrary quadratic slice multiplexers*, theorem and slice inequality](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/research/weil-crypto-208-quadratic-slice-multiplexer-sharp-noise.md) claims the exact threshold when fixing one set of controls $C$ always leaves degree at most two. Its test multiplies **all** control factors by the two largest remaining factors. It also gives the draft's form of tail-versus-mean estimate on a quadratic slice with this largest-pair budget. This covers the class allowing every monomial with at most two variables outside $C$. A sparse family may allow much larger weights. For the three cubic supports $123,345,561$ on six variables at $z_i=2^{1/3}-1$, the draft tests three factors at a time. No single control meets every support, so the cited criterion needs at least four factors and fails. This distinguishes the hypotheses without asserting a violation of either conclusion.
- The same repository treats a [common AND times a quadratic](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/research/euclid-crypto208-anchored-quadratic-sharp-weighted-noise.md), [weighted affine support at fixed rank](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/research/weil-crypto208-weighted-quadratic-fourier-active-support-radius.md) and [uniform quadratic extrema](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/research/nemenyi-crypto-note-208-sharp-quadratic-noisy-norm.md). The latter two exploit flat affine spectra, which fail already for the three-bit AND.
- [*Fourier growth of polynomials, from stability conditions*, Note 000208, introduction, lines 13–30](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000208-polynomial-fourier-growth/tex/intro.tex#L13-L30) states the uniform norm bound at $1/(11d^2)$ for Boolean functions of degree at most $d\ge2$ over any field. It gives the AND obstruction $2^{1/d}-1$ and tensor-power equivalence, and mentions the conjectured **order** $1/d$. This leaves both the exact uniform sufficiency and heterogeneous monomial test open in that source. The field-valued representation of a Boolean output does not cover arbitrary complex sixth-root phases in #5.
- [Tomás Correia, manuscript dated 16 December 2026, Theorems 1–3](https://github.com/Toolbloxindex/solved-problems/blob/1f43f2f56d7e04782698f1c5e02177b4b6489d57/research/fourier-growth-f2-polynomials/paper.tex#L76-L102) states $L_1\le d(1-|\mu|)$, the uniform series estimate at $1/B_d$ for $B_d=6.731\cdot2^{d-3}-1$ when $d\ge3$, and bounds with block symmetry. The first follows also by taking the linear term of the draft's refinement at equal weights. The cubic base $5.731$ exceeds the conjectured $(2^{1/3}-1)^{-1}$. The [tensor argument and lower witness](https://github.com/Toolbloxindex/solved-problems/blob/1f43f2f56d7e04782698f1c5e02177b4b6489d57/research/fourier-growth-f2-polynomials/paper.tex#L169-L178) are prior work.

These are comparisons with the authors' statements. I did not run external code or certify the manuscripts.

## Other comparisons

- [Defant, Mastyło and Pérez, 1707.09186v1, Definitions 1.1–1.2 and Theorem 2.1](https://arxiv.org/abs/1707.09186v1) give exactly $2^{1/N}-1$ for the class of all real functions on $N$ bits, after sup-norm normalization. This gives the uniform $d=N$ case. It may be much smaller than the desired radius for $d\ll N$. Their homogeneous Fourier degree differs from degree over $\mathbb F_2$.
- [Błasiok et al., 2107.10797v2, §1, Conjecture 7 and Theorem 8](https://arxiv.org/abs/2107.10797v2) ask for a base of order $d$ and prove bounds under symmetry. [Becker et al., 2412.10842v2, Theorem 1](https://arxiv.org/abs/2412.10842v2) cover uniform quadratics. Their Lemma 5 as printed fails on $(a,b,1+a,1+b)$, an affine plane with four weight-two vectors. Theorem 1 has a separate induction proof. The draft does not require the finer prefactor in Theorem 2.
- [Chattopadhyay et al., 2609.28839v2, Corollary 4.2 and §5](https://arxiv.org/abs/2609.28839v2) allow signed cancellation at a level. [Lee et al., TR26-251, Theorem 1.2 and Corollary 1.3](https://eccc.weizmann.ac.il/report/2026/251/) have exponential dependence on degree and a common coin bias. [Agrawal, 1906.03743v2, Corollary 2.3](https://arxiv.org/abs/1906.03743v2) gives a first-level estimate from a coin theorem with closure conditions. None supplies this region for arbitrary reused input variables.
- [#5](../conjectures/algorithmic-method-poly6-fourier-r1/CONJECTURE.md) concerns common level weights and a quadratic degree base on all mod-6 phases. It specializes to binary phases without the desired linear dependence. #10 concerns generators over small fields and #13 spectral norms of matrices. The GitHub watch hit on weighted Fourier degree for product-law approximation concerns approximation in $\ell_1$, a different quantity from the weighted absolute spectrum of a binary phase.

## Search record

Ran `.venv/bin/python watch/sweep.py` against the [cached baseline](SWEEPS.md). At 21:32:03 UTC reran `tools.novelty_grep.search` on Markdown and leads and normalized word-prefix matching across all 70 text files in #1–32 and drafts `algebraic-gct-mixed-profile-edeg-r2`, `algorithmic-method-monomial-fourier-r2`, `communication-krw-bipartition-cover-r2`, `proof-complexity-parity-argmax-r2` and `rigidity-tensors-weighted-load-r2`, plus the [watch records](sources.tsv) and [42 GitHub snapshots](github.tsv). Exact alternatives were

~~~text
weighted Fourier|Bohr radius|Boolean radius|Fourier growth|absolute Fourier|bias-sensitive|spectral norm|quadratic polynomials|coin problem|binary polynomial|Fourier level|parity of AND|Błasiok|Slote|2412.10842|2107.10797|TR26-251|2609.28839
~~~

arXiv Atom queries prefixed each quoted term with `all:`, maximum 45 per line. Counts were 0, 1, 0, 0, 1, 1, 0, 3, 0 and 0. Crossref Works `query.bibliographic` used these lines verbatim, first 20 titles each. OpenAlex Works on line 1 and Semantic Scholar citations of `ARXIV:2412.10842` returned HTTP 429. The latter service returned zero for `ARXIV:2107.10797`, so citation coverage is unreliable.

~~~text
"Fourier growth" AND "binary polynomials"
"Fourier growth" AND "coin problem"
"Fourier growth" AND "quadratic polynomials"
"Fourier growth" AND "polynomials over"
"Bohr radius" AND "Boolean cube"
"Boolean radius"
"absolute Fourier" AND "low degree" AND "polynomial"
"Fourier growth" AND "read-once"
"weighted Fourier" AND "Boolean functions"
"Bohr radius" AND "multiaffine"
~~~

GitHub code search, first 12 for lines 1–6, first 20 for lines 7–13, then first 35 per line within `eliottcassidy2000/math` for lines 14–18. Counts were 4, 12, 12, 12, 4, 10, 1, 0, 0, 20, 3, 20, 4, 15, 1, 1, 2 and 3.

~~~text
"Fourier growth" "quadratic polynomials"
"Bohr radius" "Boolean cube"
"Fourier growth" "coin problem"
"Fourier growth" "monomials" "polynomials"
"Boolean radius" "Walsh"
"absolute Fourier" "binary polynomials"
"noisy norm" "monomials" "Fourier growth"
"noisy Fourier norm" "retention" "degree"
"monomial" "Boolean radius" "cubic"
"monomial" "weighted" "000208"
"Fourier growth" "absolute" "stability conditions"
"Fourier growth" "noisy" "degree" "cubic"
"polynomial Fourier growth" "radius" "sharp"
"weighted Fourier" "quadratic"
"monomial" "Fourier radius"
"retention" "quadratic" "multiplexer"
"weighted noise" "quadratic"
"noisy norm" "polynomial"
~~~

Local cache prefixes are `g2-mono-` and `g2-wave-`. Most hits were screened by title, path or abstract. Listing gaps include one cs.DS row. Search caps, terminology, revisions, private work, social posts and unindexed manuscripts remain limitations. Refresh at Gate 3. No guarantee of external priority is implied.
