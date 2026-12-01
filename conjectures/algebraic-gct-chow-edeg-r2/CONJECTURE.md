---
slug: algebraic-gct-chow-edeg-r2
title: Cubic Chow Error-Degree Bound and Exact Homogeneous Depth-3 Debordering
arena: algebraic-gct
rung: Rung 2
status: promoted
updated: 2026-11-29T20:39:00Z
links_to:
  - algebraic-gct-waring-edeg-r1
---

# Conjecture: Cubic Chow Error-Degree Bound (`algebraic-gct-chow-edeg-r2`)

## Formal Definitions

Work over the complex numbers $\mathbb{C}$. Let $\mathbf{x} = (x_1, \dots, x_n)$ be formal indeterminates ($n \ge 1$), and for each integer $d \ge 1$ let $\mathbb{C}[\mathbf{x}]_d$ denote the $\mathbb{C}$-vector space of homogeneous polynomials of total degree $d$.

1. **Exact Chow rank (homogeneous $\Sigma\Pi\Sigma$ top fan-in)**: For $g \in \mathbb{C}[\mathbf{x}]_d$, its *Chow rank* over $\mathbb{C}$ is
   $$\mathrm{ChowRank}_{\mathbb{C}}(g) := \min\left\{ r \in \mathbb{Z}_{\ge 0} : \exists\, \ell_{i,j} \in \mathbb{C}[\mathbf{x}]_1 \text{ for } i \in [r],\, j \in [d] \text{ such that } g = \sum_{i=1}^r \prod_{j=1}^d \ell_{i,j} \right\},$$
   with the convention $\mathrm{ChowRank}_{\mathbb{C}}(0) = 0$. Equivalently, $\mathrm{ChowRank}_{\mathbb{C}}(g) \le r$ if and only if $g$ is computed by a homogeneous $\Sigma^{[r]}\Pi\Sigma(d)$ depth-$3$ circuit of top fan-in at most $r$ and product degree $d$.

2. **Border Chow rank ($\overline{\Sigma^{[k]}\Pi\Sigma_{\mathrm{hom}}(d)}$)**: Let $\mathrm{Ch}_{n,d} := \{ \prod_{j=1}^d \ell_j : \ell_j \in \mathbb{C}[\mathbf{x}]_1 \} \subset \mathbb{C}[\mathbf{x}]_d$ be the Chow variety (cone of completely reducible forms), and let $\sigma_k(\mathrm{Ch}_{n,d}) := \overline{\{ g \in \mathbb{C}[\mathbf{x}]_d : \mathrm{ChowRank}_{\mathbb{C}}(g) \le k \}}$ be its $k$-secant variety (Zariski closure, equivalently Euclidean closure, in $\mathbb{C}[\mathbf{x}]_d$). The *border Chow rank* of $f \in \mathbb{C}[\mathbf{x}]_d$ is
   $$\underline{\mathrm{ChowRank}}(f) := \min\left\{ k \in \mathbb{Z}_{\ge 0} : f \in \sigma_k(\mathrm{Ch}_{n,d}) \right\}.$$

3. **Rank-budgeted Chow error degree**: For $f \in \mathbb{C}[\mathbf{x}]_d$ and any integer rank budget $k \ge \underline{\mathrm{ChowRank}}(f)$ with $k \ge 1$, the *rank-$k$ Chow error degree* of $f$ is
   $$\operatorname{e-deg}_{\mathrm{Ch}}(f; k) := \min\left\{ e \in \mathbb{Z}_{\ge 0} : \exists\, f_1, \dots, f_e \in \mathbb{C}[\mathbf{x}]_d \text{ s.t. } \forall_{\text{a.e.}} \varepsilon \in \mathbb{C},\; \mathrm{ChowRank}_{\mathbb{C}}\!\left(f + \sum_{j=1}^e \varepsilon^j f_j\right) \le k \right\},$$
   where "$\forall_{\text{a.e.}} \varepsilon \in \mathbb{C}$" means for all $\varepsilon \in \mathbb{C} \setminus E$ for some finite exceptional subset $E \subset \mathbb{C}$ (and $\min \emptyset := +\infty$). Equivalently, by Chevalley's theorem on $\mathbb{A}^1_{\mathbb{C}}$, $\operatorname{e-deg}_{\mathrm{Ch}}(f; k) \le e$ holds if and only if there exist $f_1,\dots,f_e \in \mathbb{C}[\mathbf{x}]_d$ with $\mathrm{ChowRank}_{\overline{\mathbb{C}(\varepsilon)}}\!\bigl(f + \sum_{j=1}^e \varepsilon^j f_j\bigr) \le k$, or equivalently $\mathrm{ChowRank}_{\mathbb{C}}\!\bigl(f + \sum_{j=1}^e \varepsilon^j f_j\bigr) \le k$ for infinitely many $\varepsilon \in \mathbb{C}$. For $f \neq 0$, write $\operatorname{e-deg}_{\mathrm{Ch}}(f) := \operatorname{e-deg}_{\mathrm{Ch}}(f; \underline{\mathrm{ChowRank}}(f))$.

> [!NOTE]
> Requiring only $\mathrm{ChowRank}_{\mathbb{C}}\bigl(f + \sum_{j=1}^e \varepsilon^j f_j\bigr) \le k$ pointwise at generic $\varepsilon \in \mathbb{C}$ permits the approximating linear factors $\ell_{i,j}(\varepsilon)$ to depend **algebraically (via Puiseux branches in $\overline{\mathbb{C}(\varepsilon)}$)** rather than rationally on $\varepsilon$. In particular, Puiseux parity compression reduces the error degree by half on tangent-vector curves and cyclotomic factor families relative to polynomial-in-$\varepsilon$ linear forms.

## Main Conjecture Statement

> **Conjecture (`algebraic-gct-chow-edeg-r2`)**
>
> For every $n \ge 1$, $d \ge 1$, every nonzero homogeneous polynomial $f \in \mathbb{C}[x_1,\dots,x_n]_d$, and every integer $k \ge \underline{\mathrm{ChowRank}}(f)$ (equivalently, for $k = \underline{\mathrm{ChowRank}}(f) \ge 1$),
> $$\operatorname{e-deg}_{\mathrm{Ch}}(f; k) \le k(k - 1)\max(d - 2, 0).$$

*(Monotonicity note: $k_0 \le k$ implies $\operatorname{e-deg}_{\mathrm{Ch}}(f; k) \le \operatorname{e-deg}_{\mathrm{Ch}}(f; k_0)$ while $k_0(k_0-1)\max(d-2,0) \le k(k-1)\max(d-2,0)$, so the statement for $k = \underline{\mathrm{ChowRank}}(f)$ and the statement for all $k \ge \underline{\mathrm{ChowRank}}(f)$ are logically equivalent.)*

## Context

This conjecture advances [`algebraic-gct-waring-edeg-r1`](../algebraic-gct-waring-edeg-r1/CONJECTURE.md) from border depth-$3$ powering circuits ($\overline{\Sigma\wedge\Sigma}$) to general border depth-$3$ circuits ($\overline{\Sigma\Pi\Sigma}$). Via univariate Lagrange interpolation and $x_0^D$-homogenization, it implies:
1. **Homogeneous Chow debordering**: $\mathrm{ChowRank}_{\mathbb{C}}(f) \le \bigl(k(k-1)\max(d-2, 0) + 1\bigr)k \le k^3 d$ for every $f \in \sigma_k(\mathrm{Ch}_{n,d})$.
2. **General non-homogeneous depth-$3$ debordering**: $\overline{\Sigma^{[k]}\Pi\Sigma(s)} \subseteq \Sigma^{[k^3 s]}\Pi\Sigma(s)$ (explicit formula/circuit size $O(n k^3 s^2)$), improving Bhat–Dutta–Shringi (`ECCC TR26-245` Thm. 1.1: $\overline{\Sigma^{[k]}\Pi\Sigma}(s) \subseteq \mathrm{ABP}(s^{O(k^2)})$) for growing $k$, collapsing $\overline{\Sigma\Pi\Sigma} = \Sigma\Pi\Sigma \subseteq \mathsf{VF} \subseteq \mathsf{VBP}$, resolving `ECCC TR26-245` Sec. 8 Open Question 1 and Dutta–Lysikov ([`arXiv:2510.13049v1`](https://arxiv.org/abs/2510.13049) Open Question 5), and transferring exact depth-$3$ lower bounds (`SW01`, `KST16`) to $\overline{\Sigma\Pi\Sigma}$.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **$k = 1$ (all $n, d \ge 1$)**: The Chow variety $\mathrm{Ch}_{n,d} \subset \mathbb{C}[\mathbf{x}]_d$ is Zariski-closed, so $\mathrm{ChowRank}_{\mathbb{C}}(f) = 1 \iff \underline{\mathrm{ChowRank}}(f) = 1$ and $\operatorname{e-deg}_{\mathrm{Ch}}(f; 1) = 0$.
   - **$d = 1$ (all $n, k \ge 1$)**: Every nonzero linear form has $\mathrm{ChowRank}_{\mathbb{C}}(f) = 1$ and $\operatorname{e-deg}_{\mathrm{Ch}}(f; k) = 0$.
   - **$d = 2$ (all $n, k \ge 1$)**: Every homogeneous quadric $Q$ with symmetric Gram matrix $A_Q$ satisfies $\mathrm{ChowRank}_{\mathbb{C}}(Q) = \lceil \operatorname{rank}(A_Q)/2 \rceil$ and $\{Q : \operatorname{rank}(A_Q) \le 2k\}$ is Zariski-closed, so $\operatorname{e-deg}_{\mathrm{Ch}}(Q; k) = 0$.
   - **$n \le 2$ binary forms (all $d, k \ge 1$)**: Over $\mathbb{C}$, every $f \in \mathbb{C}[x_1, x_2]_d$ splits completely into $d$ linear factors, so $\mathrm{ChowRank}_{\mathbb{C}}(f) = 1$ and $\operatorname{e-deg}_{\mathrm{Ch}}(f; k) = 0$.
   - **Universal tangent-vector curves at $k = 2$ (all $n, d \ge 1$)**: Every first-order tangent vector $f_{\mathrm{tan}} = \sum_{j=1}^d v_j \prod_{i \neq j} u_i$ to $\mathrm{Ch}_{n,d}$ satisfies $\underline{\mathrm{ChowRank}}(f_{\mathrm{tan}}) \le 2$ and $\operatorname{e-deg}_{\mathrm{Ch}}(f_{\mathrm{tan}}; 2) \le \lfloor (d-1)/2 \rfloor \le 2(d-2)$ (with exact equality $\operatorname{e-deg}_{\mathrm{Ch}}(f_{\mathrm{tan},3}; 2) = 1$ at $d = 3$).
   - **Root-of-unity elementary symmetric families $f_{d,q} = x^{d-q} e_q(y_1,\dots,y_d)$ ($k = q+1$)**: Satisfies $\underline{\mathrm{ChowRank}}(f_{d,q}) \le q+1$, $\mathrm{ChowRank}_{\mathbb{C}}(f_{d,q}) \le d+1$, and $\operatorname{e-deg}_{\mathrm{Ch}}(f_{d,q}; q+1) \le \lfloor (d-q)/(q+1) \rfloor$.
   - **High-rank quadric-core families $H_{k,d} = x_1^{d-2} Q_{k(d-1)}$ ($k \ge 2, d \ge 3$)**: Satisfies $\underline{\mathrm{ChowRank}}(H_{k,d}) \le k$ (and $= k$ for $d \ge k$), $\mathrm{ChowRank}_{\mathbb{C}}(H_{k,d}) = \lceil k(d-1)/2 \rceil$, and $\lfloor (d-2)/2 \rfloor \le \operatorname{e-deg}_{\mathrm{Ch}}(H_{k,d}; k) \le d - 2$.
   - **General exponential baseline**: Effective Nullstellensatz / quantifier elimination over $\mathbb{C}[\varepsilon]$ gives only exponential bounds $(kd)^{O(knd)}$ on $\operatorname{e-deg}_{\mathrm{Ch}}(f; k)$; no $\operatorname{poly}(k, d)$ bound is known unconditionally for any $k \ge 2$ and general $d \ge 3$.

2. **Nearest known FALSE regimes**:
   - **Degree-independent bounds $\operatorname{e-deg}_{\mathrm{Ch}}(f; k) \le c(k)$**: **FALSE** for every fixed $k \ge 2$, refuted by $H_{k,d} = x_1^{d-2} Q_{k(d-1)}$ with $\operatorname{e-deg}_{\mathrm{Ch}}(H_{k,d}; k) \ge \lfloor (d-2)/2 \rfloor = \Omega(d)$.
   - **Zero-order closedness $\operatorname{e-deg}_{\mathrm{Ch}}(f; k) = 0$**: **FALSE** already at $k = 2, d = 3$ (e.g., $f_{2,3} = x_1(x_1 x_6 + x_2 x_5 + x_3 x_4)$ and $f_{\mathrm{tan},3} = y_1 x_2 x_3 + y_2 x_1 x_3 + y_3 x_1 x_2$, each having $\underline{\mathrm{ChowRank}} = 2 < 3 = \mathrm{ChowRank}_{\mathbb{C}}$).
   - **Degree-unbounded non-homogeneous debordering**: Dropping the degree/size bound $s$ in $\overline{\Sigma^{[k]}\Pi\Sigma(s)}$ makes debordering **FALSE** by Kumar ([`arXiv:1804.03303v1`](https://arxiv.org/abs/1804.03303)), since $\overline{\Sigma^{[2]}\Pi\Sigma}$ with unbounded formal degree approximates every polynomial while $\sum_{i=1}^3 x_i y_i \notin \Sigma^{[2]}\Pi\Sigma$.

3. **Open frontier**: All general $k \ge 2, d \ge 3$ border Chow degenerations beyond shared-$x_1$-factor limits ([`arXiv:2211.07055v3`](https://arxiv.org/abs/2211.07055) Thms. 3.3 & 3.8) — in particular, $k \ge 2$ limits with distinct linear bases, Kumar-embedded wild/non-smoothable forms at $k = 2$, and determining whether the sharp $k$-dependence is $\Theta(k d)$ or $\Theta(k^2 d)$.
