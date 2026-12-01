---
slug: algebraic-gct-waring-edeg-r1
title: Quadratic Waring Error-Degree Bound for Border Waring Rank
arena: algebraic-gct
rung: Rung 1
status: promoted
updated: 2026-11-29T05:39:30Z
---

# Conjecture: Quadratic Waring Error-Degree Bound (`algebraic-gct-waring-edeg-r1`)

## Formal Definitions

Work over the complex numbers $\mathbb{C}$. Let $\mathbf{x} = (x_1, \dots, x_n)$ be formal indeterminates ($n \ge 1$), and for each integer $d \ge 1$ let $\mathbb{C}[\mathbf{x}]_d$ denote the $\mathbb{C}$-vector space of homogeneous polynomials of total degree $d$.

1. **Waring rank**: For $g \in \mathbb{C}[\mathbf{x}]_d$, its *Waring rank* (symmetric tensor rank) over $\mathbb{C}$ is
   $$\mathrm{WR}_{\mathbb{C}}(g) := \min\left\{ r \in \mathbb{Z}_{\ge 0} : \exists\, \ell_1, \dots, \ell_r \in \mathbb{C}[\mathbf{x}]_1 \text{ such that } g = \sum_{i=1}^r \ell_i^d \right\},$$
   with the convention $\mathrm{WR}_{\mathbb{C}}(0) = 0$. (Over $\mathbb{C}$, scalar coefficients $c_i \ell_i^d$ are absorbed into $\ell_i$ via $c_i^{1/d}$.)

2. **Border Waring rank**: For $f \in \mathbb{C}[\mathbf{x}]_d$, its *border Waring rank* is
   $$\underline{\mathrm{WR}}(f) := \min\left\{ r \in \mathbb{Z}_{\ge 0} : f \in \overline{\left\{ g \in \mathbb{C}[\mathbf{x}]_d : \mathrm{WR}_{\mathbb{C}}(g) \le r \right\}} \right\},$$
   where the overline denotes the Zariski closure (equivalently, Euclidean closure) in $\mathbb{C}[\mathbf{x}]_d$.

3. **Rank-budgeted Waring error degree**: For $f \in \mathbb{C}[\mathbf{x}]_d$ and any integer rank budget $r \ge \underline{\mathrm{WR}}(f)$ with $r \ge 1$, the *rank-$r$ Waring error degree* of $f$ is
   $$\operatorname{e-deg}_{\mathrm{WR}}(f; r) := \min\left\{ k \in \mathbb{Z}_{\ge 0} : \exists\, f_1, \dots, f_k \in \mathbb{C}[\mathbf{x}]_d \text{ s.t. } \forall_{\text{a.e.}}\varepsilon \in \mathbb{C},\; \mathrm{WR}_{\mathbb{C}}\!\left(f + \sum_{j=1}^k \varepsilon^j f_j\right) \le r \right\},$$
   where "$\forall_{\text{a.e.}} \varepsilon \in \mathbb{C}$" means for all $\varepsilon \in \mathbb{C} \setminus E$ for some finite exceptional subset $E \subset \mathbb{C}$ (and $\min \emptyset := +\infty$). Equivalently, by Chevalley's theorem on $\mathbb{A}^1_{\mathbb{C}}$, $\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le k$ holds if and only if there exist $f_1,\dots,f_k \in \mathbb{C}[\mathbf{x}]_d$ with $\mathrm{WR}_{\overline{\mathbb{C}(\varepsilon)}}\!\bigl(f + \sum_{j=1}^k \varepsilon^j f_j\bigr) \le r$, or equivalently $\mathrm{WR}_{\mathbb{C}}\!\bigl(f + \sum_{j=1}^k \varepsilon^j f_j\bigr) \le r$ for infinitely many $\varepsilon \in \mathbb{C}$. We write $\operatorname{e-deg}_{\mathrm{WR}}(f) := \operatorname{e-deg}_{\mathrm{WR}}(f; \underline{\mathrm{WR}}(f))$ for $f \neq 0$.

> [!NOTE]
> By allowing the Waring decomposition of $f + \sum_{j=1}^k \varepsilon^j f_j$ at each generic $\varepsilon \in \mathbb{C} \setminus E$ to depend non-rationally on $\varepsilon$ (equivalently, admitting Puiseux/algebraic branches $\ell_i(\varepsilon) \in \overline{\mathbb{C}(\varepsilon)}[\mathbf{x}]_1$ whose sum of $d$-th powers is polynomial in $\varepsilon$), $\operatorname{e-deg}_{\mathrm{WR}}(f; r)$ strictly separates from the *rational linear-form degeneration order* $\underline{\mathrm{ord}}(f)$ and rational curve degree studied in [`arXiv:2510.13049v1`](https://arxiv.org/abs/2510.13049) Sec. 4.3.

## Main Conjecture Statement

> **Conjecture (`algebraic-gct-waring-edeg-r1`)**
>
> For every $n \ge 1$, $d \ge 1$, every nonzero homogeneous polynomial $f \in \mathbb{C}[x_1,\dots,x_n]_d$, and every integer $r \ge \underline{\mathrm{WR}}(f)$ (equivalently, for $r = \underline{\mathrm{WR}}(f) \ge 1$),
> $$\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le (r - 1)(d - 1).$$

*(Note: Since $r_0 \le r$ implies $\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le \operatorname{e-deg}_{\mathrm{WR}}(f; r_0)$ while $(r_0 - 1)(d - 1) \le (r - 1)(d - 1)$, the statement for $r = \underline{\mathrm{WR}}(f)$ and the statement for all $r \ge \underline{\mathrm{WR}}(f)$ are logically equivalent.)*

## Context

By univariate Lagrange interpolation at $\varepsilon = 0$, this quadratic curve-degree bound implies $\mathrm{WR}_{\mathbb{C}}(f) \le ((r-1)(d-1) + 1) r \le r^2 d$, collapsing border depth-3 powering circuits to exact depth-3 powering circuits ($\overline{\Sigma\wedge\Sigma} = \Sigma\wedge\Sigma$, Forbes's conjecture), resolving Dutta–Lysikov ([`arXiv:2510.13049v1`](https://arxiv.org/abs/2510.13049)) Open Question 4, and strictly improving Shpilka's ([`arXiv:2502.03150v1`](https://arxiv.org/abs/2502.03150)) bound $d \cdot r^{10\sqrt{r}}$.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **$d \in \{1, 2\}$ (all $n, r$)**: Linear and quadratic forms have Zariski-closed rank loci ($\mathrm{WR}_{\mathbb{C}} = \underline{\mathrm{WR}}$ via symmetric matrix minors), so $\operatorname{e-deg}_{\mathrm{WR}}(f; r) = 0 \le (r-1)(d-1)$.
   - **$r = 1$ (all $n, d$)**: The Veronese variety $\nu_d(\mathbb{P}^{n-1})$ is closed, so $\mathrm{WR}_{\mathbb{C}}(f) = \underline{\mathrm{WR}}(f) = 1$ and $\operatorname{e-deg}_{\mathrm{WR}}(f; 1) = 0$.
   - **$r = 2$ (all $n, d$)**: Every rank-$2$ border form is either exact rank $2$ ($\operatorname{e-deg}=0$) or $\mathrm{GL}_n$-equivalent to $x^{d-1} y$, which satisfies $\operatorname{e-deg}_{\mathrm{WR}}(x^{d-1} y; 2) = \lceil d/2 \rceil - 1 \le d - 1$.
   - **$r = 3$ (all $n, d$)**: Every $f$ with $\underline{\mathrm{WR}}(f) \le 3$ satisfies $\operatorname{e-deg}_{\mathrm{WR}}(f; 3) \le \lfloor 2(d-1)/3 \rfloor \le 2(d-1)$.
   - **Curvilinear border rank $r$ (all $n, r, d$)**: Every $f$ in the span of a disjoint union of curvilinear $0$-dimensional schemes of total length $r$ satisfies $\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le \lfloor (r-1)d/r \rfloor \le d - 1 \le (r-1)(d-1)$.
   - **Undercomplete $1$-regular symmetric $3$-tensors ($d=3$)**: Ganesh–Koiran–Oliveira ([`arXiv:2608.10179v1`](https://arxiv.org/abs/2608.10179) Thm. 1.7 + Koiran 2020) proves asymmetric tensor error degree $\le 1$ under $3$-genericity and $1$-regularity, giving $\mathrm{WR}_{\mathbb{C}}(f) \le 8r$.
   - **General exponential bound**: Lehmkuhl–Lickteig (1989) yields an exponential bound $(rd)^{O(r)}$.

2. **Nearest known FALSE regimes**:
   - **Degree-independent bounds $\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le c(r)$**: False for every $r \ge 2$, refuted by $f_d = x_1^{d-1} x_2$ ($\underline{\mathrm{WR}}=2$, $\mathrm{WR}_{\mathbb{C}}=d$), which has $\operatorname{e-deg}_{\mathrm{WR}}(x_1^{d-1} x_2; 2) = \lceil d/2 \rceil - 1 = \Omega(d)$.
   - **Sub-half-degree bounds $\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le \lfloor (d-1)/2 \rfloor - 1$**: Already false at $r = 2$, odd $d \ge 3$ ($\operatorname{e-deg}_{\mathrm{WR}}(x_1^{d-1}x_2; 2) = (d-1)/2$).
   - **Zero-order / rational-linear-form truncation**: Reinterpreting $\operatorname{e-deg}_{\mathrm{WR}}$ by requiring rational $\ell_i(\varepsilon) \in \mathbb{C}[\varepsilon][\mathbf{x}]_1$ with $\sum \ell_i^d = f + \varepsilon f_1$ fails already at $r=2, d=3$ ($x_1^2 x_2$) and $r=2, d=4$ ($x_1^3 x_2$).

3. **Open frontier**: All $r \ge 4$ with $d \ge 3$ beyond curvilinear / $1$-regular $d=3$ regimes — in particular, non-curvilinear smoothable schemes of length $r \ge 4$ (such as Gorenstein algebras of Hilbert function $(1, k, 1)$ for $k \ge 2$, $(1, 2, 2, 1)$, $(1, 3, 3, 1)$, iterated multiscale degenerations, and non-$3$-generic or non-$1$-regular symmetric $3$-tensors and $d \ge 4$ forms).
