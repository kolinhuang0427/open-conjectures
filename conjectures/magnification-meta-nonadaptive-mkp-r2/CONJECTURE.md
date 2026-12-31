---
slug: magnification-meta-nonadaptive-mkp-r2
title: Involution-Scaled Independence Bound for Non-Adaptive Permutation-Inversion Conflict Graphs
arena: magnification-meta
rung: Rung 2
status: contested
updated: "2026-12-31T21:18:44Z"
---

# Conjecture: Involution-Scaled Independence Bound for Non-Adaptive Permutation-Inversion Conflict Graphs (`magnification-meta-nonadaptive-mkp-r2`)

> [!IMPORTANT]
> **Under review.** [Open Math Results #336](CONTESTED.md) reports a counterexample. Local review is pending. The original text follows for reference.

## Formal Definitions

Let $N \ge 2$ be an integer, write $[N] := \{0, 1, \dots, N - 1\}$, and let $S_N$ denote the symmetric group of all $N!$ bijections $\pi : [N] \to [N]$.

1. **Non-Adaptive $T$-Query Selector:**
   For an integer $T$ satisfying $1 \le T \le N - 1$, a *non-adaptive $T$-query selector* is a map $\varphi : [N] \to \binom{[N]}{\le T}$ assigning to each target $y \in [N]$ a query subset $\varphi(y) \subseteq [N]$ of cardinality $|\varphi(y)| \le T$.

2. **Inversion Conflict Graph $G_\varphi$ (`GGK24`, `ECCC TR24-054`, `Def. 4.1`):**
   Given a selector $\varphi : [N] \to \binom{[N]}{\le T}$, the *inversion conflict graph* $G_\varphi = (S_N, E_\varphi)$ is the undirected simple graph on vertex set $S_N$ in which two distinct permutations $\pi, \tau \in S_N$ are adjacent ($\{\pi, \tau\} \in E_\varphi$) if and only if there exists a target $y \in [N]$ such that
   $$\pi|_{\varphi(y)} = \tau|_{\varphi(y)} \qquad\text{and}\qquad \pi^{-1}(y) \neq \tau^{-1}(y),$$
   where $\pi|_{\varphi(y)} : \varphi(y) \to [N]$ denotes the restriction of $\pi$ to $\varphi(y)$ (i.e., $\pi(x) = \tau(x)$ for all $x \in \varphi(y)$).
   Equivalently, a subset $\mathcal{B} \subseteq S_N$ is an independent set in $G_\varphi$ (a *$\varphi$-invertible permutation bucket*) if and only if for every $y \in [N]$ there exists a deterministic decoder $R_y$ such that $R_y(\pi|_{\varphi(y)}) = \pi^{-1}(y)$ for all $\pi \in \mathcal{B}$. Let $\alpha(G_\varphi)$ denote the independence number of $G_\varphi$ (the maximum cardinality of an independent set in $G_\varphi$), and define
   $$B_{\mathrm{perm}}(N, T) \;:=\; \max_{\varphi : [N] \to \binom{[N]}{\le T}} \alpha(G_\varphi).$$

3. **Involution Numbers $I_N$:**
   For every integer $N \ge 0$, let $I_N := |\{\pi \in S_N : \pi \circ \pi = \mathrm{id}_{[N]}\}|$ denote the number of involutions in $S_N$ (`OEIS A000085`), given explicitly by $I_0 = I_1 = 1$, $I_N = I_{N-1} + (N - 1) I_{N-2}$ ($N \ge 2$), and
   $$I_N \;=\; \sum_{k=0}^{\lfloor N/2 \rfloor} \frac{N!}{(N - 2k)!\, 2^k\, k!}.$$

## Main Conjecture Statement

> **Conjecture (`magnification-meta-nonadaptive-mkp-r2`, `Rung 2`)**
>
> For every integer $N \ge 2$, every integer $T$ satisfying $1 \le T \le N - 1$, and every non-adaptive $T$-query selector $\varphi : [N] \to \binom{[N]}{\le T}$, the independence number $\alpha(G_\varphi)$ of the inversion conflict graph $G_\varphi$ satisfies the exact integer inequality
> $$2^N \cdot \alpha(G_\varphi)^2 \;\le\; I_N^2 \cdot (T + 1)^N$$
> (equivalently, $\alpha(G_\varphi) \le I_N \cdot \left(\dfrac{T + 1}{2}\right)^{N/2}$, i.e., $B_{\mathrm{perm}}(N, T) \le I_N \cdot \left(\dfrac{T + 1}{2}\right)^{N/2}$).

*(Remark on exactness and parameter calibration: The squared form $2^N \cdot \alpha(G_\varphi)^2 \le I_N^2 \cdot (T + 1)^N$ is an exact integer inequality over $\mathbb{Z}_{>0}$, free of floating-point rounding or hidden asymptotic constants. It holds with exact equality at $T = 1$ for every $N \ge 2$, holds unconditionally at $T = N - 1$ for every $N \ge 2$, is tight in both parameters $(c, \beta) = (1/2, 1/2)$ of $I_N (c(T+1))^{\beta N}$, and strictly separates non-adaptive inversion from $2$-round adaptive inversion for every $N \ge 16$ via the $3$-cycle bucket $\mathcal{C}_3(N)$.)*

## Context

Across all $1 \le T \le N - 1$, this inequality yields the advice lower bound $S_{\mathrm{wna}}(N, T) \ge \frac{N}{2}\log_2\!\left(\frac{2N}{e(T+1)}\right) - (\log_2 e)\sqrt{N}$ for arbitrary (non-guess-and-check) weakly and strongly non-adaptive permutation inverters, extending `GGPS23` (`ECCC TR22-145` Thm. 4.2) and resolving `GGK24` (`ECCC TR24-054`) Open Problem 4.2 up to constants. Via Corrigan-Gibbs–Kogan (`ECCC TR18-182` rev 1 Thm. 6 & Cor. 7), `DKKS21` ([`arXiv:2102.09294v1`](https://arxiv.org/abs/2102.09294) Cor. 10), `GGHPV20` ([`arXiv:1907.08355v3`](https://arxiv.org/abs/1907.08355) Thm. 25–26), and Mazor–Pass (`ECCC TR23-192` rev 1 Lem. A.1), the universal-$T$ statement directly implies Valiant-frontier Boolean circuit lower bounds (super-linear size at $O(\log n)$ depth, common-bits circuits beyond $\sqrt{n}$, super-linear fan-in-2 series-parallel circuits) and non-adaptive generalized black-box `search-MKtP[n]` exponent $\alpha^* = 1$.

The fixed-$T = 2$ specialization $2^N \cdot \alpha(G_\varphi)^2 \le I_N^2 \cdot 3^N$ serves as a tractable testbed underneath the universal-$T$ statement: it does not imply Valiant circuit lower bounds (which require $T = \omega(1)$), but already yields $S_{\mathrm{wna}}(N, 2) \ge \frac{1}{2} N \log_2 N - O(N)$ strictly above the adaptive $2$-query upper bound $S_{\mathrm{adapt}}(N, 2) \le \frac{1}{3} N \log_2 N + O(N)$.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **$T = 1$, all $N \ge 2$**: $B_{\mathrm{perm}}(N, 1) = I_N$ holds with exact equality for every $N \ge 2$ (witnessed by $\varphi_{\mathrm{id}}(y) = \{y\}$ and the involution set $\mathcal{I}_N$).
   - **$T = N - 1$, all $N \ge 2$**: $B_{\mathrm{perm}}(N, N - 1) = N!$, and $2^N (N!)^2 \le I_N^2 N^N$ holds unconditionally for every $N \ge 2$ (with equality at $N = 2$).
   - **Canonical lower-bound bucket families**: Both the identical-query bucket $\varphi(y) = [T]$ (size $N!/(N-T)!$) and the disjoint $(T+1)$-block bucket $\varphi(y) = B(y) \setminus \{y\}$ (size $((T+1)!)^{\lfloor N/(T+1)\rfloor}$) satisfy $2^N |\mathcal{B}|^2 \le I_N^2 (T+1)^N$ unconditionally for all $N \ge 2$ and $1 \le T \le N - 1$.
   - **Small-$N$ exact maxima**: $B_{\mathrm{perm}}(3,2) = 6 \le 7.348$, $B_{\mathrm{perm}}(4,2) = 14 \le 22.500$, $B_{\mathrm{perm}}(5,2) = 38 \le 71.648$, $B_{\mathrm{perm}}(5,3) = 70 \le 147.078$.

2. **Nearest known FALSE regimes**:
   - **Lowering base $c < 1/2$ in $I_N (c(T+1))^{N/2}$**: Immediately **FALSE** at $T = 1$ for every $N \ge 2$, since $B_{\mathrm{perm}}(N, 1) = I_N$.
   - **Lowering exponent $\beta < 1/2$ in $I_N ((T+1)/2)^{\beta N}$**: **FALSE** at $T = N - 1$ for sufficiently large $N$ (e.g., $N = 20$ for $\beta = 0.40$, $N = 135$ for $\beta = 0.45$, $N = 7378$ for $\beta = 0.48$) and on disjoint $(T+1)$-blocks at $T = \lfloor N^\alpha \rfloor$ for $\alpha \in (\frac{1}{2(1-\beta)}, 1)$.
   - **Relaxing non-adaptivity to $2$-round adaptive queries ($T = 2$)**: **FALSE** for every $N \ge 16$: the $2$-query adaptively invertible $3$-cycle bucket $\mathcal{C}_3(N) = \{\pi \in S_N : \pi^3 = \mathrm{id}\}$ already satisfies $|\mathcal{C}_3(16)| = 1{,}191{,}911{,}841 > 1{,}184{,}228{,}105.06 = I_{16}(3/2)^8$ and grows as $N^{(2/3 - o(1))N} \gg N^{(1/2 + o(1))N}$.

3. **Open frontier**: Every $N \ge 6$ and $2 \le T \le N - 2$ (in particular fixed $T = 2$, as well as $T = \Theta(\log N \log\log N)$, $T = N^\varepsilon$, and $T = N^{1/2+\varepsilon}$).
