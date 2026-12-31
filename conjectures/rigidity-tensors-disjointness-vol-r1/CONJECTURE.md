---
slug: rigidity-tensors-disjointness-vol-r1
title: Schatten-6/5 Volume Lower Bound for Depth-2 Real Linear Circuits of Boolean Matrices
arena: rigidity-tensors
rung: Rung 1
status: refuted
updated: "2026-12-31T21:12:46Z"
links_to:
  - rigidity-tensors-spiky-rank-r1
---

# Conjecture: Schatten-$6/5$ Volume Lower Bound for Depth-2 Real Linear Circuits of Boolean Matrices (`rigidity-tensors-disjointness-vol-r1`)

> [!WARNING]
> **Refuted on 2026-12-31.** See the [counterexample](CONTESTED.md) and [independent internal audit](AUDIT.md). The original statement and its historical discussion are preserved below.

## Formal Definitions

Let $N \ge 1$ be an integer. All matrices below have entries in $\mathbb{R}$.

1. **Depth-2 Synchronous Real Linear Circuit and Wire Size:**
   Following Alman–Li ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 3.2) and Ye ([`arXiv:2603.15565v2`](https://arxiv.org/abs/2603.15565), Sec. 1.1.1), a *depth-2 synchronous linear circuit* over $\mathbb{R}$ computing $M \in \mathbb{R}^{N \times N}$ is a pair $C = (A, B)$ with $A \in \mathbb{R}^{N \times w}$ and $B \in \mathbb{R}^{w \times N}$ ($w \in \mathbb{Z}_{\ge 0}$) satisfying
   $$M \;=\; A B \;=\; \sum_{k=1}^w A[*, k]\, B[k, *]$$
   (where $A[*, k] \in \mathbb{R}^N$ is the $k$-th column of $A$, $B[k, *] \in \mathbb{R}^{1 \times N}$ is the $k$-th row of $B$, and the empty sum $w = 0$ computes $0_{N \times N}$). Its *wire size* is $\mathrm{S}(C) := \operatorname{nnz}(A) + \operatorname{nnz}(B)$, where $\operatorname{nnz}(\cdot)$ denotes the number of nonzero real entries, and $\mathrm{S}_{\mathbb{R}}(M) := \min_{AB = M} \mathrm{S}(C)$.

2. **Balanced ($1/2$)-Volume ($\mathrm{S}_{\mathbb{R}, 1/2}(M)$):**
   For a depth-2 circuit $C = (A, B)$ with $w$ intermediate nodes, its *$(1/2)$-volume* ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 4.1, $\alpha = 1/2$) is
   $$\rho_C(1/2) \;:=\; \sum_{k=1}^w \sqrt{\operatorname{nnz}(A[*, k]) \cdot \operatorname{nnz}(B[k, *])}.$$
   The *real $(1/2)$-volume complexity* of $M \in \mathbb{R}^{N \times N}$ is
   $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;:=\; \inf\!\left\{ \rho_{(A, B)}(1/2) \;:\; w \in \mathbb{Z}_{\ge 0},\; A \in \mathbb{R}^{N \times w},\; B \in \mathbb{R}^{w \times N},\; A B = M \right\}.$$
   By AM–GM applied termwise, $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le \frac{1}{2} \mathrm{S}_{\mathbb{R}}(M)$, and for every $M \in \mathbb{R}^{N \times N}$ with real spiky rank $\operatorname{spiky}^{\mathbb{R}}(M)$ (or equality/blocky rank $\mathrm{Q}_{\mathbb{R}}(M) = \operatorname{br}^{\mathbb{R}}(M)$), $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le N \cdot \operatorname{spiky}^{\mathbb{R}}(M) \le N \cdot \mathrm{Q}_{\mathbb{R}}(M)$.

3. **Schatten-$p$ Norm ($\|M\|_{S_p}$):**
   For any real $p \ge 1$ and any $M \in \mathbb{R}^{N \times N}$ with singular values $\sigma_1(M) \ge \dots \ge \sigma_N(M) \ge 0$ (the nonnegative square roots of the eigenvalues of $M^T M$), the *Schatten-$p$ norm* of $M$ is
   $$\|M\|_{S_p} \;:=\; \left(\sum_{i=1}^N \sigma_i(M)^p\right)^{1/p}.$$
   In particular, $\|M\|_{S_1} = \|M\|_*$ (nuclear norm), $\|M\|_{S_2} = \|M\|_F$ (Frobenius norm), and for $p = 6/5$, $\|M\|_{S_{6/5}} = \bigl(\sum_{i=1}^N \sigma_i(M)^{6/5}\bigr)^{5/6}$.

## Main Conjecture Statement

> **Conjecture (`rigidity-tensors-disjointness-vol-r1`)**
>
> For every positive integer $N \ge 1$ and every Boolean matrix $M \in \{0, 1\}^{N \times N}$,
> $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;\ge\; \|M\|_{S_{6/5}}.$$

*(Remark on domain hypotheses: Restricting to Boolean $\{0, 1\}^{N \times N}$ matrices—or entrywise-bounded matrices—is necessary, since $c I_N$ has $\mathrm{S}_{\mathbb{R}, 1/2}(c I_N) = N$ and $\|c I_N\|_{S_{6/5}} = |c| N^{5/6} \to \infty$ as $|c| \to \infty$. Note also that both sides of the inequality are strictly invariant under zero-padding $M \mapsto M \oplus 0$, strictly compatible with direct sums via subadditivity of $\|\cdot\|_{S_{6/5}}$, and multiplicative/submultiplicative under Kronecker products $M \mapsto M^{\otimes n}$.)*

## Context

Evaluating this inequality on the Disjointness matrix $R_n = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^{\otimes n}$ yields $\sigma_{\mathbb{R}}(R_1) \ge \sigma_{\mathbb{R}, 1/2}(R_1) \ge \|R_1\|_{S_{6/5}} = (\phi^{6/5} + \phi^{-6/5})^{5/6} > 2.0329 > 2$, which via Alman–Li ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Thm. D.3) and Williams (`ECCC TR24-142`, FOCS 2024, Thm. 2) yields exponential lower bounds $s \ge (1.01645)^n - 1$ for $\mathrm{IP}^{\mathrm{OR}}_n$ and $s \ge (2^{n/3} - 1)/2$ for $\mathrm{IP}^{\bmod 2}_n$ in $\mathsf{SUM} \circ \mathsf{ETHR}$ (as well as $\Omega(2^{n/3}/n)$ lower bounds for $\Sigma \circ \mathrm{LTF}$ and $\Sigma \circ \mathrm{ReLU}$), while bypassing Alman's ([`arXiv:2102.11992v1`](https://arxiv.org/abs/2102.11992)) matrix non-rigidity of $R_n$.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Exponent $p = 2$ (unconditional for all $M \in \{0, 1\}^{N \times N}$)**: Every Boolean matrix $M \in \{0, 1\}^{N \times N}$ and every arbitrary-entry real factorization $M = A B$ satisfies $\rho_{(A, B)}(1/2) \ge \sqrt{\operatorname{nnz}(M)} = \|M\|_{S_2}$ (with equality on every rank-$1$ rectangle $\mathbf{1}_S \mathbf{1}_T^T$). However, $\|R_1\|_{S_2} = \sqrt{3} < 2$.
   - **Rank-$1$ Boolean matrices (exact equality for all $p \ge 1$)**: Every rank-$1$ Boolean matrix $M = \mathbf{1}_S \mathbf{1}_T^T$ satisfies $\mathrm{S}_{\mathbb{R}, 1/2}(M) = \sqrt{|S||T|} = \|M\|_{S_p}$ for every $p \ge 1$, even with arbitrary unbounded real cancellation.
   - **Bounded-entry circuits (unconditional for all $p \ge 1$)**: Any real factorization $M = A B$ with $|A_{ik}|, |B_{kj}| \le 1$ satisfies $\rho_{(A, B)}(1/2) \ge \|M\|_{S_1} \ge \|M\|_{S_p}$ for every $p \ge 1$.

2. **Nearest known FALSE regimes**:
   - **Every $p < p_{\mathrm{XOR}, \infty} = 1.1527532703678\dots$ (for any constant $c > 0$)**: **REFUTED** by the Möbius-lift family $M_{\mathrm{XOR}_m, 18} := \frac{1}{2}\bigl(J_{18^m} - (J_{18} - 2 I_{18})^{\otimes m}\bigr) \in \{0, 1\}^{18^m \times 18^m}$, which satisfies $\mathrm{S}_{\mathbb{R}, 1/2}(M_{\mathrm{XOR}_m, 18}) \le (2^m - 1) 18^m < 36^m$ while $\|M_{\mathrm{XOR}_m, 18}\|_{S_p} \ge \frac{1}{2}\bigl((16^p + 17\cdot 2^p)^{m/p} - 18^m\bigr) \gg 36^m$ whenever $16^p + 17 \cdot 2^p > 36^p$. At $p = 1.15$, $M_{\mathrm{XOR}_{160}, 16}$ already breaks $c = 1$; at $p = 1$, $M_{\mathrm{XOR}_2, 8}$ ($N = 64$) already breaks $c = 1$ ($196 > 192$).
   - **Independent refutation of $p < 1.0604$ via `AGP23` / Alman (2021) on $\mathrm{IP}^{\bmod 2}_n$**: Using $\sigma_{\mathbb{R}}(H_1) \le 2^{1.443}$ (`AGP23`) and $\sigma_{\mathbb{R}, 1/2}(H_1) \le 2^{1.4466}$ ([`arXiv:2102.11992v1`](https://arxiv.org/abs/2102.11992) Lemma 4.7), whereas $\|\mathrm{IP}^{\bmod 2}_n\|_{S_p} \sim \frac{1}{2} 2^{(1/2 + 1/p)n}$, every $p < \frac{1}{0.943} \approx 1.0604$ is refuted on $\mathrm{IP}^{\bmod 2}_n$.
   - **Direct-sum refutation of nuclear-norm interpolation ($\mathrm{S}_{\mathbb{R}, 1/2}(M) \ge c \cdot \operatorname{rank}(M)^{1-\theta}\|M\|_*^\theta$ and $c \cdot N^{1-\theta}\|M\|_*^\theta$)**: **REFUTED** for every $\theta \in (0, 1]$ and $c > 0$ by full-rank direct sums $M^{(k)}_q \oplus I_r$.
   - **Bridge cutoff above $p^* = 1.244622685989\dots$**: For $p \ge p^*$, $\|R_1\|_{S_p} \le 2$, losing the $\sigma_{\mathbb{R}}(R_1) > 2$ consequence on $R_n$.

3. **Open phase transition**: The critical Schatten exponent $p_{\mathrm{crit}} \in [p_{\mathrm{XOR},\infty}, 2] = [1.152753\dots, 2]$ above which $\mathrm{S}_{\mathbb{R}, 1/2}(M) \ge \|M\|_{S_p}$ holds for all $M \in \{0, 1\}^{N \times N}$ is open. The exponent $p = 6/5 = 1.20$ sits inside the window $(1.152753\dots, 1.244623\dots)$.
