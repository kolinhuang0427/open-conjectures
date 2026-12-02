---
slug: non-relativizing-depth3-logseries-ord0-r1
title: Quadratic-in-Top-Fan-In Logarithmic Power-Series Vanishing Order Bound for Depth-3 Circuits over C
arena: non-relativizing
rung: Rung 1
status: promoted
updated: "2026-12-02T19:54:39Z"
---

# Conjecture: Quadratic-in-Top-Fan-In Logarithmic Power-Series Vanishing Order Bound for Depth-3 Circuits (`non-relativizing-depth3-logseries-ord0-r1`)

## Formal Definitions

Let $n \ge 1$, $d \ge 1$, and $s \ge 1$ be positive integers.

1. **Logarithmic power series ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) Appendix & `ECCC TR26-217`):**
   For each index $i \in \{1, \dots, n\}$, define the formal power series
   $$P_i(t) \;:=\; -\ln(1 - i t) \;=\; \sum_{k=1}^{\infty} \frac{i^k}{k} t^k \;\in\; \mathbb{Q}[[t]].$$
   For any formal power series $F(t) = \sum_{k=0}^{\infty} c_k t^k \in \mathbb{C}[[t]]$ that is not identically zero, its *vanishing order at $t = 0$* is
   $$\operatorname{ord}_0(F) \;:=\; \min\bigl\{k \in \mathbb{Z}_{\ge 0} : c_k \neq 0\bigr\}.$$

2. **Depth-$3$ arithmetic circuits ($\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$):**
   A polynomial $f \in \mathbb{C}[x_1, \dots, x_n]$ belongs to $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$ if there exist affine linear forms $\ell_{j,k}(x) = b_{j,k} + \sum_{i=1}^n a_{j,k,i} x_i$ with $b_{j,k}, a_{j,k,i} \in \mathbb{C}$ ($1 \le j \le s$, $1 \le k \le d$) such that
   $$f(x_1, \dots, x_n) \;=\; \sum_{j=1}^{s} \prod_{k=1}^{d} \ell_{j,k}(x_1, \dots, x_n).$$
   In particular, $f$ may be non-homogeneous of total degree at most $d$, and allowing constant factors $\ell_{j,k} \equiv 1$ or $\ell_{j,k} \equiv 0$ encompasses all $\Sigma^{[s']}\Pi^{[d']}\Sigma(\mathbb{C})$ circuits with top fan-in $s' \le s$ and formal product degree $d' \le d$. Notice that whenever $f \in \mathbb{C}[x_1, \dots, x_n]$ is nonzero as a formal polynomial, $f(P_1(t), \dots, P_n(t)) \in \mathbb{C}[[t]]$ is also nonzero because $P_1, \dots, P_n$ are algebraically independent over $\mathbb{C}(t)$ ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) Lemma 2.4).

## Main Conjecture Statement

> **Conjecture (`non-relativizing-depth3-logseries-ord0-r1`).** *For all positive integers $n \ge 1$, $d \ge 1$, and $s \ge 1$, and every nonzero polynomial $f \in \Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C}) \setminus \{0\}$ in $\mathbb{C}[x_1, \dots, x_n]$,*
> $$\operatorname{ord}_0\bigl(f(P_1(t), \dots, P_n(t))\bigr) \;\le\; n s^2 d.$$

*(All quantifiers are integer-exact with zero hidden constants. Equivalently, under $(x_i, t) \mapsto (-x_i, -t)$, the exact same inequality holds with $P_i(t)$ replaced by $\ln(1 + i t)$ as in [`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) Theorem 1.1.)*

## Context

In [`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) (`ECCC TR26-217`), Bhardwaj, Lakhani, Mukhopadhyay, Saptharishi, Shastri, and Sinhababu prove via Shamsuddin's derivation $D = t \prod_{j=1}^n (1 - j t) \frac{d}{dt}$ and a Wronskian rank bound that any nonzero polynomial $f \in \mathbb{C}[x_1, \dots, x_n]$ whose all-order partial derivatives span a space of dimension $\dim \partial^{=*}(f) \le r$ satisfies $\operatorname{ord}_0(f(P_1, \dots, P_n)) \le n r^2 + r$, and that homogeneous noncommutative algebraic branching programs of size $s$ satisfy $\operatorname{ord}_0(\Psi(f)) \le n s^2 + s$ (improved in Appendix A to $s - 1 + \binom{s}{2}(n-1)$). That immediately yields polynomial hitting sets for depth-$3$ *powering* circuits $\Sigma^{[s]}\wedge^{[d]}\Sigma$ (where $r \le s d + 1$, giving $\operatorname{ord}_0 \le O(n s^2 d^2)$), but completely breaks down for general depth-$3$ $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$ circuits because a single product $\prod_{k=1}^d \ell_k(x)$ of distinct linear forms has $\dim \partial^{=*}(f) = 2^d$.

Proving the polynomial vanishing bound $\operatorname{ord}_0(f(P_1, \dots, P_n)) \le n s^2 d$ for unrestricted $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$ circuits produces a deterministic $\operatorname{poly}(n, d, s)$-size rational hitting set $\mathcal{H}_{n,d,s} = \{ (G_1(\alpha), \dots, G_n(\alpha)) : 1 \le \alpha \le n s^2 d^2 + 1 \} \subset \mathbb{Q}^n$, where $G_i(\alpha) = \sum_{k=1}^{n s^2 d} \frac{(i \alpha)^k}{k}$. Combined with prime-modulus streaming evaluation via Carmosino–Gupta–Volkovich (`ECCC TR26-207`), this targets super-polynomial lower bounds $\mathsf{TP} \notin \Sigma\Pi\Sigma^{\mathrm{poly}}(\mathbb{Q})$ for general depth-$3$ circuits over $\mathbb{Q}$ (beyond the quadratic Shpilka–Wigderson `[SW01]` barrier), and via depth-$3$ chasm (`GKKS13` / [`arXiv:1304.5777`](https://arxiv.org/abs/1304.5777)) together with Kabanets–Impagliazzo (`KI04`), places $\mathsf{VP}^{\mathrm{poly}}$ identity testing in nondeterministic quasipolynomial time $\mathrm{NTIME}(2^{O(\log^4 N)})$, yielding the non-relativizing separation $\mathsf{NEXP} \not\subseteq \mathsf{P}/\mathrm{poly} \;\lor\; \mathrm{Perm} \notin \mathsf{VP}^{\mathrm{poly}}$.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes:**
   - **Top fan-in $s = 1$ (exact sharpness for all $n, d \ge 1$):** The Vandermonde-logarithmic matrix $V_{k,i} = i^k / k$ ($1 \le k, i \le n$) has determinant $\prod_{j=1}^{n-1} j! \neq 0$, so every nonzero affine form $\ell(x) = b + \sum_{i=1}^n a_i x_i$ satisfies $\operatorname{ord}_0(\ell(P)) \le n$, hence $\operatorname{ord}_0(\prod_{k=1}^d \ell_k(P)) \le n d = n \cdot 1^2 \cdot d$. Equality holds tightly via $\ell_*(x) := \sum_{i=1}^n (-1)^i \binom{n}{i} x_i$, which satisfies $\ell_*(P) = (-1)^n (n-1)! t^n + O(t^{n+1})$, so $\ell_*(x)^d$ achieves $\operatorname{ord}_0 = n d$.
   - **Univariate $n = 1$ (all $s, d \ge 1$):** Any $f \in \Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$ in $x_1$ is a nonzero polynomial of degree $\le d$, and $\operatorname{ord}_0(P_1) = 1$, so $\operatorname{ord}_0(f(P_1)) \le d \le s^2 d$.
   - **Degree $d = 1$ (all $n, s \ge 1$):** Any sum of affine linear forms is a single affine linear form, so $\operatorname{ord}_0(f(P)) \le n \le n s^2$.
   - **Homogeneous bivariate $n = 2$ (all $s, d \ge 1$ over $\mathbb{C}$):** Every nonzero homogeneous binary form $f(x_1, x_2)$ of degree $d$ factors completely over $\mathbb{C}$ into $d$ linear forms ($s_{\mathrm{eff}} = 1$), giving $\operatorname{ord}_0(f(P_1, P_2)) \le 2 d$.
   - **Quadratic lower bound at $d = 2$ (all $s \ge 1$):** For $n = 2s - 1$, every inhomogeneous quadratic polynomial over $\mathbb{C}$ decomposes into at most $s$ products of $2$ affine forms, while $\dim \mathbb{C}[x]_{\le 2} = \binom{2s+1}{2} = s(2s+1)$, giving explicit rational polynomials in $\Sigma^{[s]}\Pi^{[2]}\Sigma(\mathbb{C})$ with $\operatorname{ord}_0 \ge s(2s+1) = \Omega(n s d)$ (verified exactly over $\mathbb{Q}$: $10$ at $s=2, n=3$; $22$ at $s=3, n=5$; $38$ at $s=4, n=7$).

2. **Nearest known FALSE candidate bounds:**
   - **Single-product bound $\operatorname{ord}_0 \le n d$:** **FALSE** for all $s \ge 2$ (already at $d = 2, n = 3, s = 2$: $\operatorname{ord}_0 = 10 > 6$).
   - **Naive linear bound $\operatorname{ord}_0 \le n s d$:** **FALSE** even over $\mathbb{R}$ and over $\mathbb{C}$, refuted at four triples: $(n=3, d=3, s=2)$ achieves $\operatorname{ord}_0 = 19 > 18$ over both $\mathbb{R}$ (`65`-digit err $8.45 \times 10^{-57}$) and $\mathbb{C}$ (`80`-digit err $6.33 \times 10^{-71}$); $(n=4, d=3, s=2)$ achieves $\operatorname{ord}_0 = 25 > 24$ over $\mathbb{C}$ (`80`-digit err $1.66 \times 10^{-78}$); $(n=2, d=5, s=2)$ achieves $\operatorname{ord}_0 = 22 > 20$; $(n=2, d=6, s=2)$ achieves $\operatorname{ord}_0 = 26 > 24$.
   - **Projective-dimension bound $\operatorname{ord}_0 \le n s d + s - 1$:** **FALSE** because of Taylor-matrix rank drops near $\binom{n+d}{n}$: $(n=2, d=5, s=2)$ achieves $\operatorname{ord}_0 = 22 > 21$ (`65`-digit err $1.53 \times 10^{-63}$, max $|t^{0..21}| \le 4.88 \times 10^{-57}$), and $(n=2, d=6, s=2)$ achieves $\operatorname{ord}_0 = 26 > 25$ (`65`-digit err $1.59 \times 10^{-62}$, max $|t^{0..25}| \le 4.72 \times 10^{-54}$).

3. **Open frontier:**
   Proving or refuting $\operatorname{ord}_0 \le n s^2 d$ already at $s = 2$ for general $(n, d)$ (e.g., $n \ge 2, d \ge 3$ where $\binom{n+d}{n} \gg n s^2 d$ and standard Shamsuddin–Wronskian elimination fails due to Riccati nonlinearity of $D(1/\ell) = -D(\ell)/\ell^2$). Key test targets are checking whether exact $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$ intersections $V \cap L_K$ or border-adjacent families for $s \in \{2, 3, 4\}$ can ever exceed $(n+1) s d$ or approach $n s^2 d$, and checking whether exact algebraic/Padé cancellation identities in $(P_1, \dots, P_n)$ can amplify vanishing order quadratically in $s$.
