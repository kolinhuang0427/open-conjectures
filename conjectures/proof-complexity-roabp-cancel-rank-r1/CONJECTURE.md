---
slug: proof-complexity-roabp-cancel-rank-r1
title: Boolean-Ideal Cancellation Rank for Non-Linear roABP-IPS
arena: proof-complexity
rung: Rung 1
status: promoted
updated: "2026-12-01T22:25:00Z"
links_to:
  - proof-complexity-bitphp-advice-ns2-r1
---

# Conjecture: Boolean-Ideal Cancellation Rank for Non-Linear $\mathrm{roABP}\text{-}\mathsf{IPS}$ (`proof-complexity-roabp-cancel-rank-r1`)

## Formal Definitions

Let $m \ge 1$ be an integer, let $\mathbf{x} = (x_1, \dots, x_m)$ and $\mathbf{y} = (y_1, \dots, y_m)$ be disjoint tuples of $m$ variables each, and let $\beta \in \mathbb{Z}$ satisfy $\beta \ge m + 1$. Define the quadratic polynomial
$$f_{m,\beta}(\mathbf{x}, \mathbf{y}) := \sum_{i=1}^m x_i y_i - \beta \in \mathbb{Q}[\mathbf{x}, \mathbf{y}],$$
and let
$$I_{\mathrm{bool}, m} := \langle x_1^2 - x_1, \dots, x_m^2 - x_m,\; y_1^2 - y_1, \dots, y_m^2 - y_m \rangle \subset \mathbb{Q}[\mathbf{x}, \mathbf{y}]$$
be the Boolean-cube vanishing ideal. For any polynomial $P \in \mathbb{Q}[\mathbf{x}, \mathbf{y}]$, let $\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(P)$ denote its **formal bilinear coefficient matrix rank** across the cut $(\mathbf{x} \mid \mathbf{y})$ (equivalently, the minimum $r \ge 0$ such that $P(\mathbf{x}, \mathbf{y}) = \sum_{s=1}^r A_s(\mathbf{x}) B_s(\mathbf{y})$ identically in $\mathbb{Q}[\mathbf{x}, \mathbf{y}]$).

## Main Conjecture Statement

> **Conjecture (`proof-complexity-roabp-cancel-rank-r1`)**
>
> For every integer $m \ge 1$, every integer $\beta \ge m + 1$, and every pair of polynomials $C_0, Q \in \mathbb{Q}[\mathbf{x}, \mathbf{y}]$ satisfying
> $$C_0 \in I_{\mathrm{bool}, m} \qquad \text{and} \qquad 1 - C_0 = Q \cdot f_{m,\beta} \quad\text{in }\mathbb{Q}[\mathbf{x}, \mathbf{y}],$$
> the formal bilinear coefficient matrix rank satisfies
> $$\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(C_0) \;\ge\; 2^m.$$

*(All quantifiers are finite and exact over $\mathbb{Q}$ with zero hidden constants: the conjecture lower-bounds the formal $(\mathbf{x} \mid \mathbf{y})$-rank of the off-cube Boolean-ideal residue $C_0$, where Boolean evaluation on $\{0, 1\}^{2m}$ vanishes identically.)*

## Context

Via constant-term extraction in the axiom variable $y_{\mathrm{ax}}$ (with zero dependence on $\deg_{y_{\mathrm{ax}}}$) and a read-2 oblivious ABP block partition (`AFSV16`, [`arXiv:1511.07136`](https://arxiv.org/abs/1511.07136), $r = 10$ partition), the conjecture implies:

> **Corollary.** *For every integer $n \ge 10$, put $\beta := \binom{2n}{2} + 1$, let $\mathbf{x} = (x_1, \dots, x_{2n})$ and $\mathbf{t} = (t_{i,j})_{1 \le i < j \le 2n}$, and define $F_n(\mathbf{x}, \mathbf{t}) := \sum_{1 \le i < j \le 2n} t_{i,j} x_i x_j - \beta \in \mathbb{Q}[\mathbf{x}, \mathbf{t}]$. Then every arbitrary-order $\mathrm{roABP}\text{-}\mathsf{IPS}$ refutation $C(\mathbf{x}, \mathbf{t}, y_{\mathrm{ax}}, \mathbf{z}_{\mathbf{x}}, \mathbf{z}_{\mathbf{t}})$ of $\{F_n = 0\} \cup \{x_r^2 - x_r = 0\} \cup \{t_{i,j}^2 - t_{i,j} = 0\}$ over $\mathbb{Q}$ — with **no** restriction on $y_{\mathrm{ax}}$-degree, $\mathbf{z}$-degree, or variable ordering $\pi$ — has width*
> $$w \;\ge\; 2^{n / 110}.$$

This resolves the non-linear $\mathrm{roABP}\text{-}\mathsf{IPS}$ hardness problem for an explicit $\mathrm{roABP}$-computable quadratic axiom over $\mathbb{Q}$, extending Behera–Limaye–Ramanathan–Srinivasan ([`arXiv:2506.16397v1`](https://arxiv.org/abs/2506.16397), `thm:lbd-roabp`) and Chatterjee–Ghosal–Mukhopadhyay–Sinhababu ([`arXiv:2507.09515v2`](https://arxiv.org/abs/2507.09515), `thm:sum-roabp-ips-lb`) beyond the $\mathsf{IPS}_{\mathrm{LIN}}$ / $\mathsf{IPS}_{\mathrm{LIN}'}$ linear-in-$y_{\mathrm{ax}}$ fragment, and bypassing `FSTW21` ([`arXiv:1606.05050`](https://arxiv.org/abs/1606.05050), Corollary 7.3) non-$\mathrm{roABP}$ placeholder-axiom limitations. See also the Arena 5 finite-field Nullstellensatz conjecture [`proof-complexity-bitphp-advice-ns2-r1`](../proof-complexity-bitphp-advice-ns2-r1/CONJECTURE.md).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Exact $m = 1$ ($\beta \ge 2$)**: $\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(C_0) \ge 2 = 2^1$ unconditionally over $\mathbb{C}$, achieved tightly by $C_0 = \frac{x_1 y_1 (x_1 y_1 - 1)}{\beta(\beta - 1)}$.
   - **Boolean-projection rank decomposition**: For every $m \ge 1$ and $C_0 \in I_{\mathrm{bool}, m}$, $\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(C_0) \ge \operatorname{rk}(E_{\mathbf{x}} C_0) + \operatorname{rk}(C_0 E_{\mathbf{y}}^T)$ (where $E_{\mathbf{x}}, E_{\mathbf{y}}$ evaluate on $\{0, 1\}^m$).
   - **Exact diagonal support obstruction ($P(x_1 y_1, \dots, x_m y_m)$)**: At $\beta = m + 1$, every diagonal $P(\mathbf{z}) \in \langle \mathbf{z}^2 - \mathbf{z} \rangle$ with $(\sum_{i=1}^m z_i - (m+1)) \mid (1 - P(\mathbf{z}))$ satisfies $\max\text{-supp}(P) \ge \lceil m/2 \rceil$ unconditionally (ruling out $\deg_{\mathbf{z}}(P) \le m$ and certifying minimum diagonal rank $6$ at $m = 2$, $\deg_{\mathbf{z}} \le 4$), while 2-part diagonal split constructions attain exact ranks $2, 6, 18, 40, 110$ for $m = 1 \dots 5$ ($\beta = m + 1$).
   - **Exact $m = 2$ non-diagonal rational family & low-degree certifications**: For all $\beta \ge 3$, an explicit symmetric 2-orbit rational witness achieves exact rank $5 > 4 = 2^2$ (strictly exceeding the projection floor $2 + 2 = 4$ via $I_{\mathbf{x}} \otimes I_{\mathbf{y}}$ cross-terms and beating the optimal diagonal $6$, multilinear quotient $7$, and univariate Lagrange interpolant $9$), while quotient degrees $d_Q \le 3$ are infeasible and $10 \times 10$ ($\deg_{\mathbf{x}}, \deg_{\mathbf{y}} \le 3$) has row support $\ge 6$ and symmetric 6-orbit rank $\ge 4$ over $\mathbb{C}$.

2. **Nearest known FALSE / collapse regimes** *(showing every hypothesis is essential)*:
   - **Boolean-cube evaluation rank collapses to $1$ ($D = m + 1$) and $\le 2$ ($D = m$)**: Writing $1 - C_0 = \sum_{k=1}^D C_k f_{m,\beta}^k$ and working on $\{0, 1\}^{2m}$ (where $C_0 \equiv 0$), the univariate Lagrange interpolant $P(y) := 1 - \prod_{a=0}^m (1 - y / (a - \beta))$ of degree $D = m + 1$ has constant (rank-$1$) coefficients $C_k \equiv \alpha_k$, and $(1 - x_1 y_1) P_0(f_{m,\beta}) + x_1 y_1 P_1(f_{m,\beta}) \equiv 1$ at $D = m$ achieves $\operatorname{eval\_rk}(C_k) \le 2$. Hence `HLT24`/`EGLT25`-style functional evaluation rank cannot prove this bound.
   - **One-sided Boolean restriction collapses to rank $1$, and any finite evaluation grid collapses to rank $2$**: Restricting only $\mathbf{y} \in \{0, 1\}^m$ admits the exact rank-$1$ polynomial $g(\mathbf{x}) := 1 - h(\mathbf{x})\prod_{\mathbf{b} \in \{0,1\}^m \setminus \{\mathbf{0}\}} (\mathbf{x}\cdot\mathbf{b} - \beta) \in \langle \mathbf{x}^2 - \mathbf{x} \rangle$; for any finite grids $X, Y \subset \mathbb{Q}^m$, $1 - (1 - g_X(\mathbf{x}))(1 - h_Y(\mathbf{y}))$ has rank $2$, vanishes on $\{0, 1\}^m \times \{0, 1\}^m$, and equals $1$ on $(X \times Y) \setminus (\{0, 1\}^m \times \{0, 1\}^m)$.
   - **Small-characteristic finite-field collapse ($\operatorname{char}(\mathbb{F}) = p = O(1)$)**: Over any field $\mathbb{F}$ of fixed characteristic $p > 0$ with $\beta \in \mathbb{F} \setminus \mathbb{F}_p$ (e.g., $\mathbb{F}_{p^2} \setminus \mathbb{F}_p$), Freshman's Dream collapses $\prod_{v \in \mathbb{F}_p} (1 - f_{m,\beta}/(v - \beta))$ to
     $$C_0 = \frac{1}{\beta^p - \beta} \sum_{i=1}^m (x_i^p y_i^p - x_i y_i) \in I_{\mathrm{bool}, m},$$
     of exact formal bilinear rank $2m \le \binom{m+p}{p} < 2^m$ (e.g., $6, 8, 10, 14$ at $m = 3, 4, 5, 7$). Avoiding this collapse in positive characteristic requires weighted coefficients $\alpha_{i,j} \in \mathbb{F}_{p^k}$ and $|\mathbb{F}_{p^k}| > 2^{2n}$ (`BLRS25`).
   - **Variable-ordering sensitivity (why $\mathbf{t}$ variables are essential)**: For unweighted $f_{m,\beta}(\mathbf{x}, \mathbf{y})$ in the interleaved order $x_1 < z_{x_1} < y_1 < z_{y_1} < \dots < x_m < z_{x_m} < y_m < z_{y_m}$, one can reduce $(x_k y_k)^2 - x_k y_k = z_{x_k} y_k^2 + x_k z_{y_k}$ inside each block to obtain a $\operatorname{poly}(m)$-width non-linear $\mathrm{roABP}\text{-}\mathsf{IPS}$ refutation of $f_{m,\beta}$.

3. **Open frontier**:
   - **Unconstrained high-degree asymmetric off-cube cancellations ($m \ge 2$) & exact minimum rank at $m = 3, 4$**: Bounded degree-truncated searches ($d_H \le 6$ at $m = 2$ for $r \le 4$; $d_H \le 5$ at $m = 3$ for $r \le 15$) found no rank-$< 2^m$ witness, leaving open the exact minimum rank at $m = 3$ (bounded above by $18$) and whether non-diagonal cancellation can improve asymptotically beyond diagonal 2-part splits ($(27/4)^{m/2} \approx 2.598^m$).
   - **General-$\beta$ diagonal support extension**: Extending the unconditional $\max\text{-supp}(P) \ge \lceil m/2 \rceil$ obstruction from $\beta = m + 1$ to arbitrary $\beta \in \mathbb{Q} \setminus \{0, \dots, m\}$, yielding an unconditional $2^{\lfloor m/4 \rfloor}$ diagonal rank lower bound.
   - **Finite-field $\alpha$-weighted formulation**: Calibrating $f(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^m \alpha_i x_i y_i - \beta$ over $\mathbb{F}_{p^{2k}}$ ($p^k > 2^{2n}$, $\alpha_i \in \mathbb{F}_{p^k}$, $\beta \in \mathbb{F}_{p^{2k}} \setminus \mathbb{F}_{p^k}$) matching `BLRS25` (`thm:roabp-lbd-any-order-positive-char`).
