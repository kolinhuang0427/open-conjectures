---
slug: communication-krw-polyaspect-krw-r1
title: Explicit Polynomial-Aspect Standard-Composition Formula Size Lower Bound
arena: communication-krw
rung: Rung 1
status: promoted
updated: 2026-11-29T07:27:30Z
---

# Conjecture: Explicit Polynomial-Aspect Standard-Composition Formula Size Lower Bound (`communication-krw-polyaspect-krw-r1`)

## Definitions and Notation

1. **De Morgan formulas and leaf complexity $L(h)$**:
   A *De Morgan formula* $\phi$ over variables $x_1, \dots, x_N$ is either a constant leaf $0$ or $1$, or a rooted binary tree whose leaves are labeled by literals $x_i$ or $\neg x_i$ ($i \in [N]$) and whose internal vertices are fan-in-$2$ gates labeled $\wedge$ or $\vee$. Following [Tal14] (`TR14-048`, Claim 5.1) and [Mei23] ([`arXiv:2306.00615v5`](https://arxiv.org/abs/2306.00615), Def. 2), the *leaf size* $L(\phi)$ is $0$ if $\phi$ is a constant and otherwise the number of leaves of $\phi$. For a Boolean function $h \colon \{0,1\}^N \to \{0,1\}$, its *formula complexity* is
   $$L(h) := \min\bigl\{ L(\phi) \;\big|\; \phi \text{ computes } h \bigr\},$$
   so $L(0) = L(1) = 0$, $L(x_i) = 1$, $L(\mathsf{AND}_N) = N$, $L(\mathsf{XOR}_2) = 4$, and $L(\mathsf{XOR}_3) = 10$. The *formula depth* $D(h)$ is the minimum depth of a tree formula computing $h$ (with $D(0)=D(1)=0$ and $D(h) \ge \log_2 L(h)$ for every non-constant $h$).

2. **Three-quarter approximate formula complexity $L_{3/4}(g)$**:
   Following [CKM25] ([`arXiv:2410.10189v3`](https://arxiv.org/abs/2410.10189), Sec. 2.3), for $g \colon \{0,1\}^n \to \{0,1\}$,
   $$L_{3/4}(g) := \min\Bigl\{ L(h) \;\Big|\; h \colon \{0,1\}^n \to \{0,1\},\; \Pr_{y \sim U_n}[h(y) = g(y)] \ge \frac{3}{4} \Bigr\}.$$

3. **$0.49$-balancedness**:
   Following [CKM25] ([`arXiv:2410.10189v3`](https://arxiv.org/abs/2410.10189), Sec. 2.3), $g \colon \{0,1\}^n \to \{0,1\}$ is *$0.49$-balanced* if
   $$0.49 \cdot 2^n \le |g^{-1}(1)| \le 0.51 \cdot 2^n.$$
   Equivalently, $\bigl|\Pr_{y \sim U_n}[g(y)=1] - \tfrac{1}{2}\bigr| \le 0.01$. Because any constant agrees with a $0.49$-balanced $g$ on at most $0.51 < \frac{3}{4}$ of $\{0,1\}^n$, every $0.49$-balanced $g$ satisfies $L_{3/4}(g) \ge 1$.

4. **Standard block composition $f \diamond g$**:
   For $f \colon \{0,1\}^m \to \{0,1\}$ and $g \colon \{0,1\}^n \to \{0,1\}$, their *block composition* $f \diamond g \colon (\{0,1\}^n)^m \to \{0,1\}$ is
   $$(f \diamond g)(X_1, \dots, X_m) := f\bigl(g(X_1), \dots, g(X_m)\bigr), \qquad X_1, \dots, X_m \in \{0,1\}^n.$$

## Formal Conjecture

> **Conjecture (`communication-krw-polyaspect-krw-r1`).**  
> For all integers $m, n \ge 2$ satisfying
> $$\frac{m}{2} \le n \le 2m,$$
> every non-constant Boolean function $f \colon \{0,1\}^m \to \{0,1\}$, and every $0.49$-balanced Boolean function $g \colon \{0,1\}^n \to \{0,1\}$,
> $$L(f \diamond g) \;\ge\; 2^{-(1 - 1/25) m} \, L(f) \, L_{3/4}(g) \;=\; 2^{-0.96\, m} \, L(f) \, L_{3/4}(g).$$

## Context

Combined with Shannon formula-size counting and Tal's shrinkage theorem (`TR14-048` Theorem 1.2 / Lemma 7.1), the square slice $m = n$ yields an explicit polynomial-time function $F_M(w, z, X) = (f_w \diamond g_z \diamond \mathsf{XOR}_r)(X) \in \mathsf{P}$ on $M = 2^{m+1} + r m^2 = \Theta(2^m)$ input bits (with $r = \lceil 2^m / m^2 \rceil$) requiring De Morgan formula size $L(F_M) \ge M^{3 + 1/25 - o(1)}$ and formula depth $D(F_M) \ge (3.04 - o(1)) \log_2 M$, breaking Håstad's 1998 $(3 - o(1)) \log_2 M$ barrier as a calibrated standard-composition stepping stone toward iterated KRW composition and $\mathsf{P} \not\subseteq \mathsf{NC}^1$.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Strong composition with existential inner function ([`arXiv:2306.00615v5`](https://arxiv.org/abs/2306.00615), Theorem 1 / Eq. (2))**: Meir proved $\exists \gamma > 0.04$ such that for every non-constant $f \colon \{0,1\}^m \to \{0,1\}$ and every $n \in \mathbb{N}$, there *exists* $g \colon \{0,1\}^n \to \{0,1\}$ with $\mathsf{CC}(\mathsf{KW}_f \circledast \mathsf{KW}_g) \ge \log_2 L(f) - (1-\gamma)m + n - O(\log(mn))$ in the strictly stronger relation $\mathsf{KW}_f \circledast \mathsf{KW}_g$. That existential, strong-composition, depth-only bound does not yield a formula lower bound for standard $f \diamond g$.
   - **Strong composition with $\mathsf{XOR}_m$ outer function at tiny inner dimension ([`arXiv:2410.10189v3`](https://arxiv.org/abs/2410.10189), Theorem 1)**: Chukhin–Kulikov–Mihajlin proved that for $n = \log_2 m$ and any $0.49$-balanced $g$, protocols for $\mathsf{KW}_{\mathsf{XOR}_m} \circledast \mathsf{KW}_g$ have $\ge (m \log m)^{2 - o(1)} L_{3/4}(g)$ leaves — restricted to strong composition $\circledast$, outer $\mathsf{XOR}_m$, and $m = 2^n$.
   - **Universal outer relation at $m \le n^2$ (`ECCC TR26-348`, Theorem 1.6)** and **standard parity inner composition ([Tal14] `TR14-048`, Lemma 7.1 / [DM18] `TR16-035`, Theorem 1.2)**: $L(f \diamond \mathsf{XOR}_n) = \Theta(L(f) \cdot n^2)$ unconditionally, and $\mathsf{CC}(U_m \diamond \mathsf{KW}_g) \ge m + n - O(\log n)$ for random $g$ when $m \le n^2$.
   - **Low-complexity and parity-outer regimes**: Holds unconditionally whenever $L(f) \le \mathrm{ess}(f)\, 2^{0.96\, m}$ (including every $m \le 170$ via disjoint-block projection), whenever $L_{3/4}(g) \le 2^{0.96\, m}$, and for parity-outer compositions $\mathsf{XOR}_m \diamond g$ via an exact Khrapchenko identity.

2. **Nearest known FALSE regimes (necessity of hypotheses)**:
   - **Exponential aspect ratio $n = 2^{\Theta(m)}$ kills dense-restriction / uniform core KRW (`ECCC TR26-348`, Theorems 1.7–1.8)**: Chukhin–Kulikov–Mihajlin–Smal showed that density-$1/2$ cores fail once $m \le \frac{1}{2}\log_2 n$ (Theorem 1.7), and refuted Dinur–Meir's dense-core conjecture (`DM18` Conj. 9.4) at density $2^{-m+\sigma}$ for $n = 2^{m/2} + m + 1 = 2^{\Theta(m)}$ (Theorem 1.8) via random-formula-approximable $g_m$. Restricting to linear aspect $\frac{m}{2} \le n \le 2m$ avoids this regime while keeping $m = n$ intact.
   - **Role of $0.49$-balancedness**: On unbalanced $g = \mathsf{AND}_n$ ($n \ge 2$), constant $0$ agrees on $1 - 2^{-n} \ge 3/4$ of inputs, collapsing $L_{3/4}(\mathsf{AND}_n) = 0$. Requiring $0.49$-balancedness guarantees $L_{3/4}(g) \ge 1$ for every $n \ge 2$.
   - **Role of $L_{3/4}(g)$ vs. $L(g)$**: Even among $0.49$-balanced functions, $g(y) = y_1 \oplus (y_2 y_3 h(y_4, \dots, y_n))$ with Shannon-hard $h$ satisfies $L_{3/4}(g) = 1 \ll L(g) = \Omega(2^n / \log n)$; replacing $L(g)$ with $L_{3/4}(g)$ discounts random-formula-approximable inner functions without losing the $M^{3.04 - o(1)}$ consequence.
   - **Strong-composition chromatic-number breakdown by $\gamma = 0.64$ ([`arXiv:2306.00615v5`](https://arxiv.org/abs/2306.00615), Proposition 7.1)**: Meir's graph-coloring method cannot reach $\gamma \ge 0.64$ when $m \ge 2n$, motivating $\gamma = \frac{1}{25} = 0.04$.

3. **Open frontier**: All $m > 170$ with $\frac{m}{2} \le n \le 2m$ where $L(f) > 2^{0.96\, m}$ and $L_{3/4}(g) > 2^{0.96\, m}$ hold simultaneously.
