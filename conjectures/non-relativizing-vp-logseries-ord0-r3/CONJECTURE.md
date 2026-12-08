---
slug: non-relativizing-vp-logseries-ord0-r3
title: Quadratic-in-Multiplication-Count, Linear-in-Degree Logarithmic Power-Series Vanishing Order Bound for Arithmetic Circuits
arena: non-relativizing
rung: Rung 3
status: promoted
updated: "2026-12-08T09:23:00Z"
links_to:
  - non-relativizing-depth3-logseries-ord0-r1
  - non-relativizing-abp-logseries-ord0-r2
---

# Quadratic-in-Multiplication-Count, Linear-in-Degree Logarithmic Power-Series Vanishing Order Bound for Arithmetic Circuits

## 1. Formal Statement

For each integer $i \ge 1$, define the formal logarithmic power series
$$P_i(t) := -\ln(1 - i t) = \sum_{k=1}^{\infty} \frac{i^k}{k} t^k \in \mathbb{Q}[[t]],$$
and for any non-zero univariate formal power series $F(t) = \sum_{k=0}^{\infty} c_k t^k \in \mathbb{C}[[t]] \setminus \{0\}$, write
$$\operatorname{ord}_0(F) := \min\{\, k \ge 0 : c_k \ne 0 \,\}$$
for its order of vanishing at $t = 0$.

For integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, define an **$n$-variate multiplication-counted arithmetic circuit** $C$ over $\mathbb{C}$ with $s$ multiplication gates as a straight-line sequence of $s$ multiplication gates $g_1, \dots, g_s$ (an empty sequence when $s = 0$) together with an output affine-linear form $L_{\mathrm{out}}$, where each gate computes $g_m = L_{m,1} \cdot L_{m,2}$ ($1 \le m \le s$) and each $L_{m,1}, L_{m,2}$ (respectively $L_{\mathrm{out}}$) is an explicit $\mathbb{C}$-linear combination of $\{1, x_1, \dots, x_n, g_1, \dots, g_{m-1}\}$ (respectively $\{1, x_1, \dots, x_n, g_1, \dots, g_s\}$). Define the **syntactic formal degree** $\operatorname{fdeg}(u) \in \{-\infty\} \cup \mathbb{Z}_{\ge 0}$ recursively by $\operatorname{fdeg}(0) := -\infty$ for the syntactically zero linear form (all coefficients equal to $0$), $\operatorname{fdeg}(1) := 0$, $\operatorname{fdeg}(x_i) := 1$,
$$\operatorname{fdeg}(L) := \max\bigl(\{0\} \cup \{1 : \text{some } x_i \text{ has non-zero coeff in } L\} \cup \{\operatorname{fdeg}(g_j) : g_j \text{ has non-zero coeff in } L\}\bigr)$$
for any non-zero affine form $L$, $\operatorname{fdeg}(g_m) := -\infty$ (equivalently $0$ inside any non-zero affine form $L$) if either $\operatorname{fdeg}(L_{m,1}) = -\infty$ or $\operatorname{fdeg}(L_{m,2}) = -\infty$ and $\operatorname{fdeg}(g_m) := \operatorname{fdeg}(L_{m,1}) + \operatorname{fdeg}(L_{m,2})$ otherwise, and $\operatorname{fdeg}(C) := \max(0, \operatorname{fdeg}(L_{\mathrm{out}}))$ (so $\operatorname{fdeg}(C) \le 1 \le d$ whenever $s = 0$).

Let $\mathcal{C}_\times(n, s, d; \mathbb{C}) \subset \mathbb{C}[x_1, \dots, x_n] \setminus \{0\}$ denote the class of all **non-zero** $n$-variate polynomials computable by an arithmetic circuit $C$ over $\mathbb{C}$ with at most $s$ multiplication gates and syntactic formal degree $\operatorname{fdeg}(C) \le d$. Because the logarithmic series $P_1(t), \dots, P_n(t)$ are algebraically independent over $\mathbb{C}$ (`[BLMSS26, Lemma 2.3 & Lemma 2.4]`), every $f \in \mathbb{C}[x_1, \dots, x_n] \setminus \{0\}$ satisfies $f(P_1(t), \dots, P_n(t)) \ne 0$, so $\operatorname{ord}_0(f(P_1(t), \dots, P_n(t))) < \infty$ is always well-defined.

> **Conjecture (`non-relativizing-vp-logseries-ord0-r3`).**
> For all integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, and every non-zero polynomial $f \in \mathcal{C}_\times(n, s, d; \mathbb{C})$,
> $$\operatorname{ord}_0\bigl(f(P_1(t), \dots, P_n(t))\bigr) \le n(s+1)^2 d.$$

### Immediate Semantic-Degree Corollary

By Strassen homogenization at the multiplication-gate level (`[VSBR83, Fact 1]`), any $n$-variate arithmetic circuit over $\mathbb{C}$ with $s$ multiplication gates computing a non-zero polynomial $f \in \mathbb{C}[x_1, \dots, x_n] \setminus \{0\}$ of **semantic total degree** $\deg(f) \le d$ (regardless of syntactic formal degree) admits an equivalent syntactic-degree circuit $C_{\mathrm{hom}} \in \mathcal{C}_\times(n, s_{\mathrm{hom}}, d; \mathbb{C})$ with
$$s_{\mathrm{hom}} \le s \binom{d}{2}$$
($s_{\mathrm{hom}} = 0$ for $d = 1$, $s_{\mathrm{hom}} \le s$ for $d = 2$). Consequently, the conjecture above immediately implies the semantic-degree bound
$$\operatorname{ord}_0\bigl(f(P_1(t), \dots, P_n(t))\bigr) \le n \Bigl(s\binom{d}{2} + 1\Bigr)^2 d = O(n s^2 d^5)$$
for all $s$-multiplication circuits computing a non-zero polynomial of total degree at most $d$.

---

## 2. Motivation and Structural Consequences

This conjecture extends two prior logarithmic-series vanishing-order conjectures to general Valiant polynomial-size circuits ($\mathsf{VP}$):
1. [`non-relativizing-depth3-logseries-ord0-r1`](../non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md) bounded $\operatorname{ord}_0(f(P_1, \dots, P_n)) \le n s^2 d$ for depth-$3$ $\Sigma^{[s]}\Pi^{[d]}\Sigma$ circuits.
2. [`non-relativizing-abp-logseries-ord0-r2`](../non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md) bounded $\operatorname{ord}_0(f(P_1, \dots, P_n)) \le n w^2 d$ for commutative algebraic branching programs $\mathrm{ABP}(n, w, d; \mathbb{C})$.
3. **Why $\mathcal{C}_\times(n, s, d; \mathbb{C})$ strictly advances beyond ABPs**: Every $\mathrm{ABP}(n, w, d; \mathbb{C})$ embeds into $\mathcal{C}_\times(n, (d-1)w^2, d; \mathbb{C})$ (syntactic formal degree $\le d$). Conversely, converting a general syntactic-degree-$\le d$ circuit of size $S$ into a commutative ABP via Valiant–Skyum–Berkowitz–Rackoff (`[VSBR83]`) incurs a quasipolynomial width blowup $w = S^{O(\log d)}$, so an ABP-only vanishing-order bound yields only quasipolynomial deterministic PIT for $\mathsf{VP}^{\mathrm{poly}}$. Settling `non-relativizing-vp-logseries-ord0-r3` directly on $\mathcal{C}_\times(n, s, d; \mathbb{C})$ eliminates the depth-reduction overhead and implies:
   - Deterministic $\mathsf{P}$ black-box and white-box PIT for all of $\mathsf{VP}^{\mathrm{poly}}(\mathbb{Q})$ via the explicit hitting set $\mathcal{H}_{n, s, d} := \{(P_{1, \le B}(j), \dots, P_{n, \le B}(j)) : 1 \le j \le B d + 1\} \subset \mathbb{Q}^n$, where $B = n(s+1)^2 d$;
   - Via Kabanets–Impagliazzo (`[KI04]`) downward self-reducibility of the permanent (without polynomial factorization or depth reduction), $\mathrm{Perm} \in \mathsf{VP}^{\mathrm{poly}}(\mathbb{Q}) \implies \mathsf{P}^{\#\mathsf{P}} = \mathsf{PH} = \mathsf{NP} = \mathsf{coNP}$, the non-relativizing disjunction $\mathsf{NEXP} \cap \mathsf{coNEXP} \not\subseteq \mathsf{P}/\mathrm{poly} \;\lor\; \mathrm{Perm} \notin \mathsf{VP}^{\mathrm{poly}}(\mathbb{Q})$, and via Carmosino–Gupta–Volkovich (`ECCC TR26-207 Theorem 4.7 & Corollary 8(1)`), $\widehat{\mathrm{TQBF}} \in \mathsf{VP}^{\mathrm{poly}}(\mathbb{Q}) \implies \mathsf{PSPACE} = \mathsf{NP} = \mathsf{coNP}$;
   - Explicit multilinear polynomial families computable in $\mathsf{DTIME}(2^{O(\sqrt{m})}) \cap \mathsf{DSPACE}(O(m^2))$ (and in $\mathsf{DSPACE}(O(m^2))$ for size $2^{\lfloor m/4 \rfloor}$, $m \ge 85$) outside general $\mathsf{VP}(\mathbb{C})$.

---

## 3. Known Regimes and Unconditionally Refuted Tighter Bounds

The scaling $B(n, s, d) = n(s+1)^2 d$ is calibrated against all proved special cases and two complementary unconditional lower-bound families:

1. **Exact proved base cases**:
   - $s = 0$ (arbitrary $n \ge 1, d \ge 1$): $f$ is affine linear, and $\det([i^k / k]_{1 \le k, i \le n}) = \prod_{j=1}^{n-1} j! \ne 0$, proving $\operatorname{ord}_0 \le n = n(0+1)^2 \cdot 1$ (tight via a rational linear form $\ell_*$).
   - $n = 1$ (arbitrary $s \ge 0, d \ge 1$): $P_1(t) = t + \frac{1}{2}t^2 + \cdots$ has $\operatorname{ord}_0(P_1) = 1$, so $\operatorname{ord}_0(f(P_1)) = \operatorname{ord}_0(f) \le \deg(f) \le d \le (s+1)^2 d$ (tight via $x_1^d$, which takes $s = O(\log d)$ multiplications).
   - $d = 1$ (arbitrary $n \ge 1, s \ge 0$): semantic degree $\le 1$, so $\operatorname{ord}_0 \le n \le n(s+1)^2$ (tight via $\ell_*$).
2. **Lower-Bound Scaling (i) — Linear-$n$, Linear-$d$ via Repeated Squaring**: Letting $\ell_*(x_1, \dots, x_n)$ satisfy $\operatorname{ord}_0(\ell_*(P)) = n$ and squaring $k = \log_2 d$ times gives $\ell_*^{2^k} \in \mathcal{C}_\times(n, \log_2 d, d; \mathbb{Q})$ with exact $\operatorname{ord}_0 = n d$. This unconditionally rules out any $d$-independent parameter-dimension bound $2ns + s^2 - s + n + 1$ (already at $(n=2, s=4, d=16)$: $32 > 31$).
3. **Lower-Bound Scaling (ii) — Quadratic-$s$, Linear-$d$ via Dense Subspace Powering**: Using $s_0 \le n(n+1)$ multiplication gates in the degree-$4$ span $\sum_{j=1}^{M_2} m_j L_j(1, x, m) + L_0(1, x, m)$ (since $M_2 = \binom{n+1}{2}$ degree-$2$ monomials take $\binom{n+1}{2}$ gates and pairing each with a degree-$\le 2$ linear form takes at most $\binom{n+1}{2}$ additional gates, spanning all $\binom{n+3}{4}$ homogeneous degree-$4$ and $\binom{n+4}{4}$ inhomogeneous degree-$\le 4$ monomials with $s_0 \le n(n+1)$), choosing a kernel polynomial $g$ gives $\operatorname{ord}_0(g) \ge \binom{n+3}{4} + 3$ (respectively $\binom{n+4}{4} - 1$), and squaring $k$ times yields $\operatorname{ord}_0(g^{2^k}) = \Omega\bigl((s - \log_2 d)^2 d\bigr)$ for $s \gg n^2$. This unconditionally refutes any linear-in-$s$ bound $n(s+1)d$ (at $d_0=4$ inhomogeneous already for $n \ge 87$ under $s_0 \le n(n+1)$: $2{,}672{,}669 > 2{,}664{,}636$, and even under the conservative count $s_0 \le n(n+2)$ for $n \ge 88$: $2{,}794{,}154 > 2{,}788{,}192$; homogeneous for $n \ge 91$: $3{,}049{,}504 > 3{,}047{,}772$; and at $d_0 = 6$ homogeneous for $n \ge 33$: $s_0 \le 13{,}651$, $2{,}760{,}686 > 2{,}703{,}096$).
4. **Refutation of $n s^2 d$ and Small-Parameter Algebraic Witnesses**: At $(n, s, d) = (2, 1, 2)$, the explicit quadratic over $\mathbb{Q}(\sqrt{6}) \subset \mathbb{R}$,
   $$f_{(2,1,2)}(x_1, x_2) := \bigl((4 + 2\sqrt{6})x_1 + x_2\bigr)\bigl((4 - 2\sqrt{6})x_1 + x_2\bigr) + 24 x_1 - 12 x_2 \in \mathcal{C}_\times(2, 1, 2; \mathbb{R}),$$
   satisfies $f_{(2,1,2)}(P_1(t), P_2(t)) = \frac{2}{15} t^6 + \frac{4}{5} t^7 + O(t^8)$, giving $\operatorname{ord}_0 = 6 > 4 = n s^2 d$ (and $6$ is the unconditional maximum over all bivariate degree-$2$ polynomials over $\mathbb{C}$). Likewise, at $(4, 1, 2)$, an explicit real algebraic quartic point inside $\ker_{\mathbb{Q}}(T_{4,2}[:12])$ yields a quadratic in $\mathcal{C}_\times(4, 1, 2; \mathbb{R})$ with $\operatorname{ord}_0 = 12 = 3n > 8 = n s^2 d$.
5. **Certified Nonlinear Circuit Witnesses**: Exact algebraic verification and outward-rounded exact-rational Krawczyk interval verification over $\mathbb{R}$ and $\mathbb{C}$ certify explicit non-linear DAG witnesses at $(3,1,2)\mapsto 8$ ($\mathbb{R}$), $(4,1,2)\mapsto 11$ ($\mathbb{R}$), $(5,1,2)\mapsto 14$ ($\mathbb{R}$), exact $(4,1,2)\mapsto 12$ ($\mathbb{R}$ via $\mathbb{Q}$ lexicographic Gröbner basis), $(2,2,4)\mapsto 8$ ($\mathbb{C}$), $(3,2,4)\mapsto 15$ ($\mathbb{C}$), $(4,2,4)\mapsto 20$ ($\mathbb{C}$), and $(3,3,4)\mapsto 20$ ($\mathbb{C}$) ($8$ certified real/complex witnesses, all bounded by $\operatorname{affdim} \ll n(s+1)^2 d$), alongside exact rational checks against Paterson–Stockmeyer exponential Taylor polynomials, optimal multi-variable exponential combinations, $3\times 3$ and $4\times 4$ Hankel and $3\times 3$ Vandermonde determinants, cleared-denominator Padé approximants, iterated Newton and Halley reciprocals, Chebyshev compositions, exponential-addition cancellation, and Strassen-homogenized semantic-degree cancellation attacks.

---

## References

- `[BLMSS26]`: Shubham Bhardwaj, Foram Lakhani, Partha Mukhopadhyay, Ramprasad Saptharishi, Pratik Shastri, and Amit Kumar Sinhababu (2026), *Hitting sets From Derivations: Waring Rank and Noncommutative ABPs*, `arXiv:2609.34436v2` (`ECCC TR26-217 rev. 1`; rev. 0 by Bhardwaj and Saptharishi, *Hitting Sets for Polynomials with Small Partial Derivative Spaces*).
- `ECCC TR26-207`: Marco Carmosino, Nikhil Gupta, and Ilya Volkovich (2026), *Towards an Interesting VPSPACE-complete Problem* (`ECCC TR26-207`).
- `[KI04]`: Valentine Kabanets and Russell Impagliazzo (2004), *Derandomizing polynomial identity tests means proving circuit lower bounds*, Computational Complexity 13(1–2), 1–46 (preliminary version in STOC 2003).
- `[VSBR83]`: L. G. Valiant, S. Skyum, S. Berkowitz, and C. Rackoff (1983), *Fast parallel computation of polynomials using few processors*, SIAM Journal on Computing 12(4), 641–644.
