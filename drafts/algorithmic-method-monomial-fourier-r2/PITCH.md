---
slug: algorithmic-method-monomial-fourier-r2
title: "Sharp weighted Fourier growth from the monomials of a binary polynomial"
arena: algorithmic-method
rung: Rung 2
status: pitched
owner: coordinator
updated: "2026-12-31T21:16:07Z"
recalibrations: 0
links_to: [algorithmic-method-poly6-fourier-r1]
label: null
verify_cmd: ".venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/probe.py"
identifiers: ["Fourier growth", "weighted Fourier mass", "Bohr radius", "binary polynomial", "Błasiok", "Becker", "Slote", "Viola", "2107.10797", "2412.10842", "2609.28839", "TR26-251"]
---

# Can each monomial pay for its own Fourier growth?

Started 2026-12-31 21:13 UTC. This tests the binary component of [#5](../../conjectures/algorithmic-method-poly6-fourier-r1/CONJECTURE.md) independently of the ternary one. No reduction of the full composite-modulus problem to this pitch is asserted.

Let $P(x)=\bigoplus_{A\in\mathcal H}\prod_{i\in A} x_i$ be multilinear over $\mathbb F_2$ on $n\ge1$ bits. Let $F=(-1)^P$ and $\widehat F(S)=2^{-n}\sum_x F(x)(-1)^{\sum_{i\in S} x_i}$. Take any $z_i\in[0,1]$. The proposed bound is
$$
\left[\ \prod_{i\in A}(1+z_i)\le2\quad(A\in\mathcal H)\ \right]
\quad\Longrightarrow\quad
\sum_{S\subseteq[n]}|\widehat F(S)|\prod_{i\in S}z_i\le1.
$$
An empty product is one. The proposed feasible region would be exact for the class of all subpolynomials of a given support. Indeed a single nonempty monomial on $A$ has mass
$1+2^{1-|A|}(\prod_{i\in A}(1+z_i)-2)$.
One violated constraint therefore certifies failure for that class. This is a simultaneous statement about arbitrary overlapping monomials. Multiplication of their phases corresponds to symmetric difference of Fourier sets, where repeated coordinates can disappear and make the new weight **larger** than the product of the old weights.

## Bridge and calibration

For degree at most $d\ge1$ take $z_i=2^{1/d}-1$. The absolute mass at level $k$ is at most $(1-|\widehat F(\varnothing)|)(2^{1/d}-1)^{-k}$ for every $k\ge1$. This would imply Conjecture 7 of Błasiok et al., with $(2^{1/d}-1)^{-1}\le d/\ln 2$. The exponential base is optimal even if one allows a multiplicative constant independent of $k,n$. At any larger radius a degree-$d$ monomial has mass greater than one, and disjoint tensor powers amplify this without bound, contradicting convergence of the geometric series implied by any strictly smaller base.

The nonuniform claim also controls independent input biases $b_i=\mathbb E(-1)^{x_i}$. For $|b_i|\le\eta z_i$ and $0\le\eta\le1$, expansion in characters gives
$|\mathbb E_b F-\mathbb E_0 F|\le\eta(1-|\mathbb E_0 F|)$.
Thus an arbitrarily large monomial on nearly unbiased coordinates need not dilute the allowed biases elsewhere. This yields a test for when a polynomial can distinguish two product distributions. Passing to unrestricted Boolean circuits remains a separate problem.

**Quadratic case.** For the alternating binary polar matrix $B$ of rank $r$, squaring each Fourier coefficient and changing variables to the difference of two inputs shows that $|\widehat F|$ is $2^{-r/2}$ on a coset of $\mathrm{im}\, B$ and zero elsewhere. Indeed averaging over a base point kills differences outside $\ker B$, and $P(h)+P(0)$ is linear on the kernel. Pick a principal nonsingular $r$-minor by taking coordinate vectors forming a basis of the quotient by the radical. Projection to those coordinates is bijective on the coset. The minor has a perfect matching of nonzero entries since non-involutive permutation terms cancel in inverse pairs and the diagonal is zero. Dropping weights on all other coordinates gives at most $2^{-r/2}$ times the product of $(1+z_i)$ on the minor, at most one by the matched monomials. Linear and constant terms are allowed.

**Probe.** The command in the header uses integer Walsh transforms and rational weights. Exhaustive tests on five four-variable weight profiles gave 4,096, 2,048, 512, 16,384 and 32,768 allowed polynomials up to the constant bit, with 17, 13, 13, 1 and 1 equalities. Six seeded batches of 2,000 sparse polynomials on 6, 8 and 10 bits found no violation. The uniform cubic tests used $259921/10^6$ at larger sizes. These probes sample only a small portion of the higher-degree cases.

## Gate 1 · 2026-12-31 21:16 UTC

- Searched all 32 publications and existing draft files with `tools/novelty_grep.py` for `Fourier growth`, `weighted Fourier`, `spectral norm`, `2609.28839`, `TR26-251`, `monomial-wise`, `anisotropic` and `Fourier radius`. #5 allows a quadratic degree loss on binary phases and speaks about uniform levels. #13 concerns matrix rigidity. Neither addresses this feasible region.
- Searched arXiv all fields for `"Fourier growth" "polynomials"`, `"Boolean" "Bohr radius"`, `"Fourier growth of structured"`, `"Fourier growth" "monomials"`, `"anisotropic" "Fourier growth"`, `"weighted" "Fourier growth" "polynomials"`, `"Bohr radius" "hypercube"` and `"Fourier growth" "low-degree"`. Checked ECCC 2026, cached cs.CC, the cached GitHub indexes including openai/math and solved-conjectures, and available venue pages for `Fourier growth`, `low-degree polynomials` and `Bohr radius`. OpenAlex rate-limited the supplementary searches. No coverage claim for unindexed sources, new revisions or other terminology.
- [Błasiok et al. v2](https://arxiv.org/abs/2107.10797v2), Conj. 7 and Thm. 8, ask for an unspecified $O(d)$ base and analyze symmetric polynomials. [Becker et al. v2](https://arxiv.org/abs/2412.10842v2), Thms. 1–2 and §6, give sharp uniform quadratic estimates and explain a barrier for higher degrees. [Chattopadhyay et al. v2](https://arxiv.org/abs/2609.28839v2), Cor. 4.2 and §5, distinguish signed growth from the absolute-level problem. [Lee et al., TR26-251](https://eccc.weizmann.ac.il/report/2026/251/), 14 Oct 2026, Thm. 1.2, gives exponential dependence on degree. [Girish et al. v1](https://arxiv.org/abs/2307.13926v1), §1, constrains communication protocols. None of these results gives the all-degree monomial condition or a counterexample to it.

**Escalate for Rung 2.** Seek a bridge for nonuniform biases and attack overlapping cubic families at boundary prices.
**Stop** on an exact weighted counterexample, an existing equivalent radius theorem or a direct reduction to a known inequality.
