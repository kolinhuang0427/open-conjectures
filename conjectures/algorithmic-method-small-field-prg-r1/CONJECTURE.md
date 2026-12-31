---
slug: algorithmic-method-small-field-prg-r1
title: Linear-in-Degree Equidistribution of Indecomposable Polynomials Over Finite Fields
arena: algorithmic-method
rung: Rung 1
status: settled-elsewhere
updated: "2026-12-31T21:18:44Z"
links_to:
  - algorithmic-method-poly6-fourier-r1
---

# Conjecture: Linear-in-Degree Equidistribution of Indecomposable Polynomials Over Finite Fields (`algorithmic-method-small-field-prg-r1`)

> [!WARNING]
> **Refuted elsewhere.** [Open Math Results #361](CONTESTED.md) · [Local audit](AUDIT.md). The original text follows for reference.

## Formal Definitions

Let $q = p^r$ ($p$ prime, $r \ge 1$) be a prime power, let $\mathbb{F}_q$ denote the finite field of order $q$, and let $n \ge 1$ and $d \ge 1$ be integers.

1. **Polynomial ring and total degree:**
   Let $\mathbb{F}_q[x_1, \dots, x_n]$ denote the ring of formal polynomials in $n$ indeterminates over $\mathbb{F}_q$. For a nonzero polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$, its *total degree* $\deg(f)$ is the maximum sum of exponents $i_1 + \dots + i_n$ over all monomials $x_1^{i_1} \cdots x_n^{i_n}$ appearing in $f$ with nonzero coefficient.

2. **Indecomposable polynomials (`arXiv:2602.10030v2`, `Definition 2.7`):**
   A non-constant polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ is said to be *decomposable over $\mathbb{F}_q$* if there exist a polynomial $h \in \mathbb{F}_q[x_1, \dots, x_n]$ and a univariate polynomial $g \in \mathbb{F}_q[z]$ with $\deg(g) \ge 2$ such that $f = g \circ h$ (as formal polynomials in $\mathbb{F}_q[x_1, \dots, x_n]$). Otherwise, $f$ is said to be *indecomposable over $\mathbb{F}_q$*.

   *(Equivalent characterizations from [`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030): by `Lemma 2.8` — citing Bodin–Dèbes–Najib 2009 `Theorem 4.2` for $n \ge 2$ — $f$ is indecomposable over $\mathbb{F}_q$ iff $f$ is indecomposable over $\overline{\mathbb{F}_q}$; by `Lemma 2.9` — citing Chèze–Najib 2010 `Lemma 7` — $f$ is indecomposable over $\overline{\mathbb{F}_q}$ iff $f(\mathbf{x}) - t$ is irreducible in $\overline{\mathbb{F}_q(t)}[\mathbf{x}]$, where $t$ is a new formal indeterminate. For $n = 1$, every univariate polynomial of degree $\ge 2$ is decomposable over both $\mathbb{F}_q$ and $\overline{\mathbb{F}_q}$ via $h(x) = x$ and $g = f$, so only degree-$1$ univariate polynomials $a x + b$ ($a \neq 0$) are indecomposable.)*

3. **Output distribution and total variation distance:**
   Let $\mathbf{U}_{\mathbb{F}_q^n}$ and $\mathbf{U}_{\mathbb{F}_q}$ denote the uniform distributions on $\mathbb{F}_q^n$ and $\mathbb{F}_q$, respectively. For any $f \in \mathbb{F}_q[x_1, \dots, x_n]$ and $\alpha \in \mathbb{F}_q$, let $N_\alpha(f) := \bigl|\{\mathbf{x} \in \mathbb{F}_q^n : f(\mathbf{x}) = \alpha\}\bigr|$. The *total variation distance* (statistical distance) between $f(\mathbf{U}_{\mathbb{F}_q^n})$ and $\mathbf{U}_{\mathbb{F}_q}$ is
   $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;:=\; \frac{1}{2} \sum_{\alpha \in \mathbb{F}_q} \left|\Pr_{\mathbf{x} \sim \mathbf{U}_{\mathbb{F}_q^n}}\bigl[f(\mathbf{x}) = \alpha\bigr] - \frac{1}{q}\right| \;=\; \frac{1}{2 q^n} \sum_{\alpha \in \mathbb{F}_q} \bigl|N_\alpha(f) - q^{n-1}\bigr|.$$

## Main Conjecture Statement

> **Conjecture (`algorithmic-method-small-field-prg-r1`)**
>
> For every prime power $q$, every integer $n \ge 1$, every integer $d \ge 1$, and every polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ of total degree at most $d$ that is indecomposable over $\mathbb{F}_q$,
> $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;\le\; \frac{4 \, d}{\sqrt{q}}.$$

*(Note on formal vs. functional degree: whenever $q \le 16 d^2$, the right-hand side satisfies $4 d / \sqrt{q} \ge 1 \ge d_{\mathrm{TV}}$ trivially; in the entire nontrivial regime $q > 16 d^2$, we have $d < \sqrt{q}/4 < q$, so every formal polynomial of degree $\le d$ has individual degrees $< q$ and corresponds bijectively to its evaluation function on $\mathbb{F}_q^n$.)*

## Context

This conjecture sharpens the $O(d^2 / \sqrt{q})$ indecomposable polynomial equidistribution bound of Derksen–Viola (`ECCC TR22-132`, Lemma 12) and Cohen–Goldgraber ([`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030) / `ECCC TR26-016` rev. 1, Lemma 2.10) by a full factor of $d$. Plugging directly into [`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030) Theorem 5.2 lowers the field-size requirement for explicit optimal-seed ($s = O(d \log n + \log q)$) pseudorandom generators fooling $n$-variate degree-$d$ polynomials over $\mathbb{F}_q$ in **arbitrary characteristic** quadratically from $q = \Omega((d \log d)^4 / \varepsilon^2)$ down to $q = \Omega((d \log_2(2d))^2 / \varepsilon^2)$, yields deterministic $(n^d q)^{O(1)}$-time additive $\varepsilon$-approximate counting (`CAPP` / hypersurface zero-density and character-sum estimation) down to $q = \Omega((d \log_2(2d))^2 / \varepsilon^2)$, and gives linear-in-$d$ bias bounds $|\mathbb{E}[h(f(\mathbf{U}_{\mathbb{F}_q^n}))] - \mu_h| \le 8d/\sqrt{q}$ for balanced predicates (including characteristic-$2$ field trace $\operatorname{Tr}_{q \to 2}(f)$). See also the related composite-modulus polynomial Fourier-growth conjecture [`algorithmic-method-poly6-fourier-r1`](../algorithmic-method-poly6-fourier-r1/CONJECTURE.md).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Degree $d = 1$ (all $q, n \ge 1$)**: $d_{\mathrm{TV}}(f(\mathbf{U}_{\mathbb{F}_q^n}), \mathbf{U}_{\mathbb{F}_q}) = 0 < \frac{4}{\sqrt{q}}$.
   - **Degree $d = 2$ (all prime powers $q$ and all $n \ge 1$)**: Every indecomposable quadratic satisfies $d_{\mathrm{TV}}(f(\mathbf{U}_{\mathbb{F}_q^n}), \mathbf{U}_{\mathbb{F}_q}) \le \frac{q - 1}{q^2} < \frac{1}{\sqrt{q}} < \frac{8}{\sqrt{q}}$, with exact equality $\frac{q-1}{q^2}$ achieved by $f(x, y) = xy$.
   - **Artin–Schreier / Hermitian quotient family $y^a - y + x^b$ over $\mathbb{F}_{r^2}$ ($r = p^e, e \ge 1, a = p^k, k \ge 1 \text{ dividing } e, b \ge 2 \text{ dividing } r + 1$)**: Exact closed form gives $d_{\mathrm{TV}} = \frac{(a - 1)(b - 1)}{a \sqrt{q}} < \frac{d}{\sqrt{q}}$ when $p = 2$ or $2b \mid (r + 1)$, and $\frac{a - 1}{a \sqrt{q}}$ otherwise ($d = \max(a, b)$).
   - **Diagonal Fermat family $x_1^d + \dots + x_n^d$ over $\mathbb{F}_{r^2}$ ($d \ge 3, d \mid r + 1, n \ge 2$)**: Exact closed form gives $d_{\mathrm{TV}} \le \frac{d}{\sqrt{q}}$ for all $n \ge 2$ (peaking at $n = 2$ and decaying as $\Theta((d/\sqrt{q})^{n-1})$ for $n \ge 3$).
   - **Separated bivariate $g_1(x) + g_2(y)$ and homogeneous square-free bivariate $x^d P(y/x)$ ($\gcd(d, p) = 1$)**: Unconditional bound $d_{\mathrm{TV}} \le \frac{(d - 1)^{3/2}}{2\sqrt{q}} + O(d/q)$, beating `ECCC TR22-132` Lemma 12's $O(d^2 / \sqrt{q})$ by a factor of $\sqrt{d}$.
   - **General quadratic-in-$d$ bound (`ECCC TR22-132` Lemma 12 / [`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030) Lemma 2.10)**: $d_{\mathrm{TV}}(f(\mathbf{U}_{\mathbb{F}_q^n}), \mathbf{U}_{\mathbb{F}_q}) \le c \cdot d^2 / \sqrt{q}$ holds unconditionally for all indecomposable $f$ (becoming vacuous for $q \le c^2 d^4$).

2. **Nearest known FALSE regimes**:
   - **Any sublinear-in-$d$ bound $o(d/\sqrt{q})$ or any constant $c < 1$ in $\frac{c d}{\sqrt{q}}$**: **FALSE** for every $n \ge 2$. Over $\mathbb{F}_{r^2}$ ($d \ge 3$, $d \mid r + 1$), the essential-$n$-variable indecomposable polynomial $(x_1 + x_3 + \dots + x_n)^d + x_2^d$ achieves exact $d_{\mathrm{TV}} = \frac{(d - 1)(q - 1)((d - 2)\sqrt{q} + d - 1)}{d q^2} = (1 - \frac{3}{d} + \frac{2}{d^2})\frac{d}{\sqrt{q}} + O(\frac{d}{q})$, already reaching $d_{\mathrm{TV}}\sqrt{q}/d = 0.96437$ at $r = 389, q = 151{,}321, d = 78$ inside $q > 16 d^2$.
   - **Any $O(\mathrm{poly}(d)/q)$ decay for general indecomposable $n \ge 3$ polynomials**: **FALSE** by the same cylindrical Fermat family $(x_1 + x_3 + \dots + x_n)^d + x_2^d$.
   - **Any bound beating $q = (d - 1)^2$**: **FALSE** for every $n \ge 2$. At $d = r + 1 = \sqrt{q} + 1$, the smooth indecomposable norm-sum $\sum_{i=1}^n x_i^{r+1}$ over $\mathbb{F}_{r^2}$ maps into $\mathbb{F}_r$ and achieves exact $d_{\mathrm{TV}} = 1 - \frac{1}{\sqrt{q}} = \frac{d - 2}{\sqrt{q}}$.
   - **Dropping indecomposability**: **FALSE** even at $d = 2$: $(x_1 + \dots + x_n)^2$ over odd $\mathbb{F}_q$ has $d_{\mathrm{TV}} = \frac{q - 1}{2q} \to \frac{1}{2}$.

3. **Open frontier**: All indecomposable polynomials $f \in \mathbb{F}_q[x_1, \dots, x_n]$ of degree $d \ge 3$ in the genuinely nontrivial intermediate window $16 d^2 < q \lesssim d^4$ (where $4d/\sqrt{q} < 1$ while $d^2/\sqrt{q} \ge 1$), especially non-Fermat homogeneous curves $x^d P(y/x)$ (with dispersed character-sum phases across the $\sqrt{d}$ Cauchy–Schwarz gap), non-homogeneous / non-separated bivariate curves, wildly ramified characteristic-$p$ polynomials ($p \mid d$), and singular $n \ge 3$ hypersurfaces.
