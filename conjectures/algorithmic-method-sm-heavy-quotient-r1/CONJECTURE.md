---
slug: algorithmic-method-sm-heavy-quotient-r1
title: Integer Heavy-Split Quotient Closure for Set-Multilinear Modulo-2 Identities
arena: algorithmic-method
rung: Rung 1
status: promoted
updated: 2026-11-29T10:19:00Z
---

# Conjecture: Integer Heavy-Split Quotient Closure (`algorithmic-method-sm-heavy-quotient-r1`)

## Formal Definitions

Let $d \ge 2$ and $m \ge 1$ be integers, and let $X_1, \dots, X_d$ be $d$ pairwise disjoint variable blocks with $|X_j| \le m$ for each $j \in [d] := \{1, \dots, d\}$. Without loss of generality, pad each block so $X_j = \{x_{j,1}, \dots, x_{j,m}\}$.

1. **Set-multilinear polynomial of type $B$**: For a subset $B \subseteq [d]$, a monomial is *set-multilinear of type $B$* if it is a product $\prod_{j \in B} x_{j, u_j}$ taking exactly one variable from each block $X_j$ with $j \in B$, and no other variables (the constant $1$ has type $\varnothing$). Over any commutative ring $R$, a polynomial $P \in R[X_1, \dots, X_d]$ is *set-multilinear of type $B$* if every nonzero monomial appearing in $P$ has type $B$; write $R[X_1, \dots, X_d]_{\mathrm{SM}(B)}$ for the $R$-module of such polynomials, and write $P[u] \in R$ ($u \in [m]^B$) for the coefficient of $\prod_{j \in B} x_{j, u_j}$ in $P$.

2. **Infinity norm (coefficient bit-length) and divisibility**: For $P \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}(B)}$, let
   $$\|P\|_\infty := \max_{u \in [m]^B} |P[u]|, \qquad \|P\|_1 := \sum_{u \in [m]^B} |P[u]|.$$
   Write $2 \mid F$ when $F[u] \in 2\mathbb{Z}$ for every $u \in [m]^d$, in which case $F / 2 \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ is the exact integer quotient polynomial $(F/2)[u] = F[u]/2$.

3. **Heavy split**: A subset $S \subset [d]$ is a *heavy split* of $[d]$ if
   $$\frac{d}{3} < |S| \le \frac{2d}{3}.$$
   Notice that every $d \ge 2$ admits at least one heavy split (since $\lfloor d/3 \rfloor + 1 \le \lfloor 2d/3 \rfloor$), and if $S$ is a heavy split then $1 \le |S|, |[d] \setminus S| \le \lfloor 2d/3 \rfloor$.

4. **Bit-bounded integer heavy-split rank**: For $F \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ and a real bit-budget $L \ge 0$, define the *$L$-bit-bounded integer heavy-split rank* $\operatorname{hr}_{\mathbb{Z}, L}(F)$ to be the minimum integer $r \ge 0$ such that there exist $r$ heavy splits $S_1, \dots, S_r \subset [d]$ ($d/3 < |S_i| \le 2d/3$) and set-multilinear integer factor polynomials $A_i \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}(S_i)}$ and $B_i \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d] \setminus S_i)}$ satisfying
   $$\|A_i\|_\infty \le 2^L, \quad \|B_i\|_\infty \le 2^L \quad (\forall i \in [r]) \qquad\text{and}\qquad F = \sum_{i=1}^r A_i \, B_i \quad\text{in } \mathbb{Z}[X_1, \dots, X_d],$$
   with the convention $\operatorname{hr}_{\mathbb{Z}, L}(0) = 0$ (and $\min \varnothing := +\infty$). Write $\operatorname{hr}_{\mathbb{Z}}(F) := \inf_{L \ge 0} \operatorname{hr}_{\mathbb{Z}, L}(F)$ for the unrestricted integer heavy-split rank, and analogously $\operatorname{hr}_{\mathbb{F}_p}(P)$ (with factors in $\mathbb{F}_p[X_1, \dots, X_d]_{\mathrm{SM}(\cdot)}$) over a finite field $\mathbb{F}_p$. Notice that for any integer $F \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$,
   $$\operatorname{hr}_{\mathbb{Z}}(F) \ge \operatorname{hr}_{\mathbb{F}_p}(F \bmod p) \qquad\text{and}\qquad \operatorname{hr}_{\mathbb{Q}}(F/2) = \operatorname{hr}_{\mathbb{Q}}(F) \le \operatorname{hr}_{\mathbb{Z}}(F).$$

## Main Conjecture Statement

> **Conjecture (`algorithmic-method-sm-heavy-quotient-r1`)**
>
> For every degree $d \ge 2$, every block size $m \ge 1$, every integer $r \ge 1$, every real bit-bound $L \ge 0$, and every set-multilinear integer polynomial $F \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ satisfying
> $$\operatorname{hr}_{\mathbb{Z}, L}(F) \le r \qquad\text{and}\qquad 2 \mid F,$$
> the integer quotient $Q := F / 2 \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ satisfies
> $$\operatorname{hr}_{\mathbb{Z}, L'}(F / 2) \le 2^d \, r^5, \qquad\text{where}\qquad L' := 2^{d + 4} \, r^2 \bigl(L + \log_2(2 m r) + 1\bigr).$$

*(Remark on circuit and general-prime extensions: Every $\varnothing$-reduced $s$-gate syntactically set-multilinear circuit $\Phi$ over $\mathbb{F}_2$ of type $[d]$ lifts canonically to $\Phi_{\mathbb{Z}}$ with $\operatorname{hr}_{\mathbb{Z}, (s+1)^2}(f_{\Phi, \mathbb{Z}}) \le s$ via `Lemma 8.4` of [`arXiv:2611.07972v1`](https://arxiv.org/abs/2611.07972), so the pure $(r,d,L)$ statement above directly captures all $\operatorname{SM}$-circuit identities over $\mathbb{F}_2$. An analogous conjecture over a fixed prime $p \ge 3$ replaces $2 \mid F$ with $p \mid F$ and $F/2$ with $F/p$.)*

## Context

Granting this structural quotient closure yields an $\mathsf{NTIME}[2^{4d+14} s^{18} m^{d - \lceil d/6 \rceil} \log^2(2m)]$ algorithm for constant-degree syntactically set-multilinear $\mathsf{PIT}_{\mathbb{F}_2}$ (by guessing the quotient $Q = f_{\Phi,\mathbb{Z}}/2$ and certifying $\|f_{\Phi,\mathbb{Z}} - 2Q\|_2^2 = 0$ over $\mathbb{Z}$ via [`arXiv:2611.07972v1`](https://arxiv.org/abs/2611.07972) Lemma 8.5), which via Williams's algorithmic-method pipeline implies the non-relativizing, non-naturalizing, non-algebrizing win–win lower bound $\mathsf{NE} \not\subseteq \mathsf{SIZE}[2^n/(2n)] \vee \mathsf{VP}_{\mathbb{F}_2} \neq \mathsf{VNP}_{\mathbb{F}_2}$ (and hence $\mathsf{VP}_{\mathbb{Z}} \neq \mathsf{VNP}_{\mathbb{Z}}$).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **$d \in \{2, 3\}$ (all $m, r, L$)**: Exact 1-to-1 preservation holds: $\operatorname{hr}_{\mathbb{Z}, L'}(F/2) \le r \le 2^d r^5$ unconditionally (via Smith Normal Form at $d=2$ and $\mathrm{GL}_m(\mathbb{Z})^3$-equivariant Hermite/Bézout projector decomposition at $d=3$).
   - **$r = 1$ (all $d, m, L$)**: By Gauss's lemma on polynomial content, $2 \mid (A_1 B_1)$ implies $2 \mid A_1$ or $2 \mid B_1$, so $\operatorname{hr}_{\mathbb{Z}, L}(F/2) \le 1 \le 2^d$.
   - **$r = 2$ (all $d, m, L$)**: Parity-splitting $A_t = a_t + 2 A'_t$, $B_t = b_t + 2 B'_t$ forces $a_1 b_1 \equiv a_2 b_2 \pmod 2$ on $[m]^d$, hence $a_1 b_1 = a_2 b_2$ identically over $\mathbb{Z}$, giving $\operatorname{hr}_{\mathbb{Z}, L}(F/2) \le 5 \le 2^d \cdot 2^5$.
   - **$d = 4$, modulo $2$ (all $m, r, L$)**: The quotient $Q \bmod 2$ unconditionally satisfies $\operatorname{hr}_{\mathbb{F}_2}(Q \bmod 2) \le \lfloor r^5/16 \rfloor + r^2 + 4r \le 2^4 r^5$, independent of the block size $m$.
   - **Reduction of arbitrary $L$ to $L = 0$**: Writing $G_t = g_t + 2 G'_t$, $H_t = h_t + 2 H'_t$ ($g_t, h_t$ binary) reduces any $(r, d, L)$ instance to $F_0 = \sum_{t=1}^r g_t h_t$ ($L_0 = 0$) plus at most $2r$ integer heavy-split terms of bit-length $\le L$.

2. **Nearest known FALSE regimes (boundary separations)**:
   - **Naive 1-to-1 preservation $\operatorname{hr}_{\mathbb{Z}}(F/2) \le \operatorname{hr}_{\mathbb{Z}}(F)$**: **FALSE** already at $d = 4, m = 3, r = 3, L = 0$. The $K_4$ non-equality tensor $F = M_{12}M_{34} + M_{13}M_{24} + M_{14}M_{23}$ ($M = J_3 - I_3$) has $\operatorname{hr}_{\mathbb{Z}, 0}(F) \le 3$ and $2 \mid F$, yet $Q = F/2 \in \{0,1\}^{81}$ has $\mathbb{F}_2$-flattening ranks $(6, 6, 6)$ and satisfies $\operatorname{hr}_{\mathbb{Z}}(Q) = \operatorname{hr}_{\mathbb{F}_2}(Q \bmod 2) = 5 > 3$.
   - **Single-cut rank preservation**: Even when $\operatorname{hr}_{\mathbb{Z}}(F/2)$ remains $O(1)$, individual two-party flattening ranks can grow polynomially in $m$ (e.g., $d=6, m=8, r=4$ via the $3 \times 3$ Grassmann–Plücker relation over $\mathbb{F}_2^3$).
   - **Removing heavy splits (fixed-cut rank)**: On a fixed cut $(12 \mid 34)$, $\operatorname{hr}_{\mathbb{Z}}$ of $K_4(m=3)$ rises to $6$, and a sum of $m$ rank-1 terms across $(13 \mid 24)$ has $(12 \mid 34)$ flattening rank $m$.

3. **Open frontier**: Every $(d, r)$ with $d \ge 4$, $r \ge 3$, and unbounded $m \ge 3$ over $\mathbb{Z}$ — specifically: (i) upgrading the $d = 4$ mod-$2$ bound to full integer rank $\operatorname{hr}_{\mathbb{Z}, L'}(F/2)$ across multi-bit carries, and (ii) extending $m$-independent polynomial-in-$r$ closure to $d \ge 5$ where mixed heavy splits ($|S| = \lfloor 2d/3 \rfloor$ vs. $\lceil d/3 \rceil + 1$) interact.
