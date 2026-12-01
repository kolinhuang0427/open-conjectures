---
slug: proof-complexity-bitphp-advice-ns2-r1
title: Advice-Robust F_2-Nullstellensatz Degree Lower Bound for the Bit Pigeonhole Principle
arena: proof-complexity
rung: Rung 1
status: promoted
updated: 2026-11-29T14:41:30Z
---

# Conjecture: Advice-Robust $\mathbb{F}_2$-Nullstellensatz Degree Lower Bound for $\mathrm{bitPHP}^{2N}_N$ (`proof-complexity-bitphp-advice-ns2-r1`)

## Formal Definitions

Let $\ell \ge 2$ be an integer, set $N := 2^\ell$, let $m := 2N$ be the number of pigeons, and let $n := 2N\ell$ be the number of Boolean variables $u = \{u_{i,t}\}_{i \in [2N],\, t \in [\ell]}$ over $\mathbb{F}_2$. Each $u_i := (u_{i,1}, \dots, u_{i,\ell}) \in \{0,1\}^\ell$ encodes the binary hole index assigned to pigeon $i$.

1. **Bit Pigeonhole Principle ($\mathrm{bitPHP}^{2N}_N$):**
   For each pigeon $i \in [2N]$ and each hole $z = (z_1, \dots, z_\ell) \in \{0,1\}^\ell$, define the multilinear hole-indicator polynomial in $\mathbb{F}_2[u]$:
   $$\chi_{i,z}(u) := \prod_{t \in [\ell] : z_t = 1} u_{i,t} \prod_{t \in [\ell] : z_t = 0} (1 + u_{i,t}).$$
   The polynomial system $\mathrm{bitPHP}^{2N}_N \subset \mathbb{F}_2[u]$ consists of the $\binom{2N}{2} \cdot N$ degree-$2\ell$ collision-falsity polynomials
   $$p_{i,j,z}(u) := \chi_{i,z}(u)\,\chi_{j,z}(u) \qquad \bigl(1 \le i < j \le 2N,\; z \in \{0,1\}^\ell\bigr),$$
   together with the $n$ Boolean axioms $\{u_{i,t}^2 - u_{i,t} : i \in [2N],\, t \in [\ell]\}$ (over $\mathbb{F}_2$, $u_{i,t}^2 - u_{i,t} = u_{i,t}^2 + u_{i,t}$). Note that $\mathrm{bitPHP}^{2N}_N$ has no pigeon-surjectivity or onto-hole axioms, and on $\{0,1\}^n$ every assignment $u$ satisfies $p_{i,j,z}(u) = 1$ for at least one triple $(i, j, z)$.

2. **Width-$w$ Advice DNF and Augmented System ($\mathrm{bitPHP}^{2N}_N \lor B$):**
   A *term* $\rho$ over $u$ is a partial assignment $\rho \in \{0,1,\star\}^n$ with fixed coordinate set $\operatorname{fix}(\rho) := \{k \in [n] : \rho_k \neq \star\}$ and width $|\operatorname{fix}(\rho)|$. Its *term-indicator polynomial* over $\mathbb{F}_2$ is
   $$p_\rho(u) := \prod_{k \in \operatorname{fix}(\rho)} \bigl(u_k + 1 + \rho_k\bigr) \in \mathbb{F}_2[u]$$
   (indexing the variables $u_{i,t}$ by $k \in [n]$), so $\deg(p_\rho) = |\operatorname{fix}(\rho)|$ and on $\{0,1\}^n$ we have $p_\rho(u) = 1 \iff u$ satisfies $\rho$.
   A *width-$w$ advice DNF* $B = \bigvee_{\rho \in \mathcal{T}} \rho$ is a finite disjunction of terms $\rho \in \mathcal{T}$ each of width $|\operatorname{fix}(\rho)| \le w$; it computes the Boolean function $B : \{0,1\}^n \to \{0,1\}$ given by $B(u) = 1 \iff \exists \rho \in \mathcal{T},\; p_\rho(u) = 1$, with uniform satisfaction probability
   $$\Pr_{\bm u \sim \{0,1\}^n}[B(\bm u) = 1] := \frac{|\{u \in \{0,1\}^n : B(u) = 1\}|}{2^n}.$$
   The augmented polynomial system $\mathrm{bitPHP}^{2N}_N \lor B$ consists of all collision polynomials $\{p_{i,j,z}\}_{1 \le i < j \le 2N,\, z \in \{0,1\}^\ell}$, all advice term-indicator polynomials $\{p_\rho\}_{\rho \in \mathcal{T}}$, and the Boolean axioms $\{u_{i,t}^2 - u_{i,t}\}$.

3. **$\mathbb{F}_2$-Nullstellensatz Degree:**
   For any unsatisfiable set of polynomials $\mathcal{P} \subset \mathbb{F}_2[u]$ (including $\{u_k^2 - u_k\}$), the *$\mathbb{F}_2$-Nullstellensatz degree* $\deg_{\mathsf{NS}_{\mathbb{F}_2}}(\mathcal{P})$ is the minimum integer $D \ge 0$ such that there exist multiplier polynomials $\{q_p\}_{p \in \mathcal{P}} \subset \mathbb{F}_2[u]$ (finitely many nonzero) satisfying
   $$\sum_{p \in \mathcal{P}} q_p(u)\, p(u) = 1 \quad\text{identically in }\mathbb{F}_2[u] \qquad\text{and}\qquad \max_{p \in \mathcal{P} : q_p \neq 0} \deg(q_p\, p) \le D.$$
   (Equivalently, $1$ lies in the $\mathbb{F}_2$-linear span of multilinearized disjoint-variable products $\{\operatorname{ml}(m \cdot p) : p \in \mathcal{P}_{\mathrm{non\text{-}bool}},\; \operatorname{vars}(m) \cap \operatorname{vars}(p) = \varnothing,\; \deg(m) + \deg(p) \le D\}$ in $\mathbb{F}_2[u]/(u^2 - u)$.)

## Main Conjecture Statement

> **Conjecture (`proof-complexity-bitphp-advice-ns2-r1`)**
>
> For every integer $\ell \ge 2$ (setting $N = 2^\ell$), every integer width bound $w \ge 0$ satisfying $w^3 \le N \ell^3$ (equivalently $w \le \lfloor N^{1/3} \ell \rfloor$), and every width-$w$ DNF $B$ over $\{0,1\}^{2N\ell}$ satisfying
> $$\Pr_{\bm u \sim \{0,1\}^{2N\ell}}[B(\bm u) = 1] \le \frac{1}{3},$$
> the $\mathbb{F}_2$-Nullstellensatz refutation degree of $\mathrm{bitPHP}^{2N}_N \lor B$ satisfies
> $$\deg_{\mathsf{NS}_{\mathbb{F}_2}}\!\bigl(\mathrm{bitPHP}^{2N}_N \lor B\bigr) \;\ge\; \max\!\bigl(2\ell + 1,\; \lceil N^{1/4} \rceil\bigr)$$
> (where $\lceil N^{1/4} \rceil$ is the unique positive integer $D_N$ with $(D_N - 1)^4 < N \le D_N^4$).

*(Remark on parameter calibration: For $\ell \in \{2, \dots, 21\}$, $2\ell + 1 \ge \lceil N^{1/4} \rceil$ gives the finite-$N$ floor $2\ell + 1$, whereas for $\ell \ge 22$ the polynomial bound $\lceil N^{1/4} \rceil$ dominates and strictly exceeds $(\log_2 N)^c$ for every fixed $c \ge 1$. Meanwhile, the width ceiling $w \le \lfloor N^{1/3}\log_2 N \rfloor$ strictly contains every $\operatorname{polylog}(N)$ width regime for sufficiently large $N$ while staying polynomially separated from the $\Theta(\sqrt{N}\log_2 N)$ Birthday-Paradox $\bmod\,4$ collapse regime.)*

## Context

Within the public-coin Random-Oracle (`Romantica`) proof-complexity framework of Fleming et al. ([`arXiv:2611.05308v1`](https://arxiv.org/abs/2611.05308), Sec. 5.1) and the `GKRS19` characterization of $\mathsf{PPA}$ by $\mathsf{NS}_{\mathbb{F}_2}$, this advice-robust degree lower bound implies the Random-Oracle $\mathsf{TFNP}$ separation $\mathsf{PWPP} \not\subseteq_{\mathrm{ROM}} \mathsf{PPA}$ under public-coin reductions (both in the black-box decision-tree ROM and the cryptographic oracle-circuit ROM), and isolates the uniform-input algebraic core of the Razborov–Smolensky / `BIK+96` program toward $\mathsf{AC}^0[2]$-Frege lower bounds.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Zero-advice baseline ($B = \varnothing$, all $\ell \ge 2$)**: By Pang ([`arXiv:2610.00837v2`](https://arxiv.org/abs/2610.00837), Sec. 6) and Mikša–Nordström (`MN15`), an affine substitution into a bounded-degree bipartite boundary expander $\mathrm{FPHP}(G)$ gives $\deg_{\mathsf{NS}_{\mathbb{F}_2}}(\mathrm{bitPHP}^{2N}_N) \ge \deg_{\mathsf{PC}_{\mathbb{F}_2}}(\mathrm{bitPHP}^{2N}_N) = \Omega(N)$. (This substitution breaks immediately under the width-$\ell$ advice DNF $B_0(u) = \bigvee_{v \in N_G(1)} [u_1 = v]$, which has $\Pr[B_0 = 1] = O(1/N) \ll 1/3$.)
   - **Small-$N$ exact values**: Without advice, $\deg_{\mathsf{NS}_{\mathbb{F}_2}}(\mathrm{bitPHP}^m_4) = 6$ for $m \in \{5,6,7,8\}$ and $\deg_{\mathsf{NS}_{\mathbb{F}_2}}(\mathrm{bitPHP}^9_8) \ge 9$.

2. **Tightness witness at $N = 4$ (Advice drops $6 \to 5$, hitting $2\ell + 1 = 5$ with equality)**:
   - For $N = 4$ ($\ell = 2$, $w_{\max} = \lfloor 4^{1/3}\cdot 2 \rfloor = 3$), the 2-term width-3 DNF
     $$B_{\mathrm{sym}} := \bigl(\neg u_{1,2} \land u_{2,2} \land u_{3,2}\bigr) \;\lor\; \bigl(\neg u_{2,2} \land \neg u_{3,2} \land u_{5,2}\bigr)$$
     has $\Pr[B_{\mathrm{sym}} = 1] = 1/4 \le 1/3$ and drops $\deg_{\mathsf{NS}_{\mathbb{F}_2}}(\mathrm{bitPHP}^m_4 \lor B_{\mathrm{sym}})$ from $6$ down to $5 = 2\ell + 1$ for $m \in \{5,6,7,8\}$. Thus $\ge 6$ at $N = 4$ is false, making $\ge 2\ell + 1 = 5$ tight at $N = 4$.

3. **Nearest known FALSE regimes**:
   - **Width $w \ge C\sqrt{N}\log_2 N$ (Birthday-Paradox $\bmod\,4$ Collapse)**: Taking $k = 4$ (for $N=4$) and $k = \lceil \sqrt{2\pi N} \rceil$ (for $N \ge 8$) pigeons $S = [k]$ and $B(u) := \mathbf{1}\bigl[\sum_{1 \le i < j \le k} [u_i = u_j] \equiv 0 \pmod 4\bigr]$ gives a width-$k\ell = O(\sqrt{N}\log_2 N)$ DNF with $\Pr[B = 1] < 1/3$ for every $N = 2^\ell$ ($\ell \ge 2$) such that $\deg_{\mathsf{NS}_{\mathbb{F}_2}}(\mathrm{bitPHP}^{2N}_N \lor B) \le \max(4\ell, k\ell) = O(\sqrt{N}\log_2 N)$, refuting any $\Omega(N)$ bound once $w = \Theta(\sqrt{N}\log_2 N)$.
   - **Raising probability threshold $\Pr[B=1] \to 1 - 1/N$**: Admits $B = \bigvee_{z \in \{0,1\}^\ell} \bigvee_{w \neq z} ([u_1=z] \land [u_2=w])$ of width $2\ell$, leaving only $u_1 = u_2$ (degree $2\ell$).
   - **Unary encodings**: Unary algebraic $\mathrm{onto\text{-}FPHP}^{2N+1}_{2N}$ has $\mathsf{NS}_{\mathbb{F}_2}$ degree $1$, and unary CNF $\mathrm{PHP}^3_2$ has degree $4$.

4. **Open frontier**: Every advice width $w \le \lfloor N^{1/3}\log_2 N \rfloor$ (and in particular $w = \operatorname{polylog}(N)$) with $\Pr[B = 1] \le 1/3$ for growing $\ell \to \infty$.
