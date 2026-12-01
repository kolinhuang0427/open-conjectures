---
slug: rigidity-tensors-spiky-rank-r1
title: Quadratic Gamma-2 Factorization-Norm Ceiling for Real Spiky Rank of Boolean Matrices
arena: rigidity-tensors
rung: Rung 1
status: promoted
updated: 2026-12-01T04:49:15Z
links_to:
  - rigidity-tensors-disjointness-vol-r1
---

# Conjecture: Quadratic $\gamma_2$-Factorization-Norm Ceiling for Real Spiky Rank of Boolean Matrices (`rigidity-tensors-spiky-rank-r1`)

## Formal Definitions

Let $N \ge 1$ be an integer, and let $[N] := \{1, \dots, N\}$. All matrices below have entries in $\mathbb{R}$ unless explicitly noted otherwise.

1. **Blocky Matrix:**
   A matrix $B \in \{0, 1\}^{N \times N}$ is *blocky* if there exist an integer $k \ge 0$, pairwise disjoint subsets $S_1, \dots, S_k \subseteq [N]$, and pairwise disjoint subsets $T_1, \dots, T_k \subseteq [N]$ such that
   $$B[i, j] \;=\; \begin{cases} 1 & \text{if } (i, j) \in \bigcup_{\ell=1}^k (S_\ell \times T_\ell), \\ 0 & \text{otherwise.} \end{cases}$$
   (The zero matrix $0_{N \times N}$ is blocky with $k = 0$. Equivalently, $B \in \{0, 1\}^{N \times N}$ is blocky if and only if no $2 \times 2$ submatrix of $B$ contains exactly three $1$s and one $0$.)

2. **Real Spiky Matrix and Real Spiky Rank ($\operatorname{spiky}^{\mathbb{R}}(M)$):**
   Following Hambardzumyan–Myasnikov–Riazanov–Shirley–Shraibman ([`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503) / `ECCC TR26-030`, Sec. 2), a matrix $S \in \mathbb{R}^{N \times N}$ is *spiky* (has spiky rank at most $1$) if there exist a blocky matrix $B \in \{0, 1\}^{N \times N}$ and vectors $u, v \in \mathbb{R}^N$ such that
   $$S \;=\; B \circ (u v^T), \qquad\text{i.e.,}\qquad S[i, j] \;=\; B[i, j]\, u_i v_j \quad \forall (i, j) \in [N]^2.$$
   (Equivalently, up to row and column permutations, $S$ is block-diagonal with each diagonal block having real rank at most $1$ and all off-diagonal blocks identically $0$.)
   For any matrix $M \in \mathbb{R}^{N \times N}$, its *real spiky rank* $\operatorname{spiky}^{\mathbb{R}}(M)$ is the minimum integer $r \ge 0$ such that there exist spiky matrices $S_1, \dots, S_r \in \mathbb{R}^{N \times N}$ with $M = \sum_{t=1}^r S_t$ (with the convention $\operatorname{spiky}^{\mathbb{R}}(0_{N \times N}) = 0$).
   For comparison, its *real blocky rank* $\operatorname{br}^{\mathbb{R}}(M)$ is the minimum integer $r \ge 0$ such that $M = \sum_{t=1}^r \alpha_t B_t$ with $\alpha_t \in \mathbb{R}$ and each $B_t$ blocky; clearly $\operatorname{spiky}^{\mathbb{R}}(M) \le \operatorname{br}^{\mathbb{R}}(M)$ and $\operatorname{spiky}^{\mathbb{R}}(M) \le \operatorname{rank}_{\mathbb{R}}(M)$.

3. **Factorization Norm ($\gamma_2(M)$):**
   For any matrix $M \in \mathbb{R}^{N \times N}$, its *$\gamma_2$-norm* (also called the max-norm or $\ell_1 \to \ell_\infty$ factorization norm) is
   $$\gamma_2(M) \;:=\; \inf\!\left\{ \|U\|_{2 \to \infty}\, \|V\|_{2 \to \infty} \;:\; d \in \mathbb{Z}_{\ge 1},\; U, V \in \mathbb{R}^{N \times d},\; U V^T = M \right\},$$
   where $\|U\|_{2 \to \infty} := \max_{i \in [N]} \left(\sum_{s=1}^d U_{i, s}^2\right)^{1/2}$ is the maximum Euclidean norm of a row of $U$. Note that for every $M \in \mathbb{R}^{N \times N}$, $\gamma_2(M) \ge \|M\|_* / N$, where $\|M\|_* = \sum_{k=1}^N \sigma_k(M)$ is the nuclear (trace) norm of $M$.

## Main Conjecture Statement

> **Conjecture (`rigidity-tensors-spiky-rank-r1`)**
>
> For every positive integer $N \ge 1$ and every Boolean matrix $M \in \{0, 1\}^{N \times N}$,
> $$\gamma_2(M) \;\le\; \operatorname{spiky}^{\mathbb{R}}(M)^2$$
> (equivalently, $\operatorname{spiky}^{\mathbb{R}}(M) \ge \sqrt{\gamma_2(M)}$).

*(Remark on domain hypotheses: Restricting to Boolean $\{0, 1\}^{N \times N}$ matrices—or equivalently entrywise-bounded matrices—is necessary, because the diagonal matrix $D_N = \operatorname{diag}(1, 2, \dots, N) \in \mathbb{R}^{N \times N}$ has $\operatorname{spiky}^{\mathbb{R}}(D_N) = 1$ and $\gamma_2(D_N) = N$. The conjecture does not apply to approximate $\gamma_{2, \varepsilon}$ or sign spiky rank $\operatorname{spiky}_\pm$, which are separated from exact $\operatorname{spiky}^{\mathbb{R}}$ on $\mathrm{HD}_1^n$ in [`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503), Sec. 1.2.5.)*

## Context

This global spectral ceiling implies $\operatorname{spiky}^{\mathbb{R}}(\mathrm{IP}_n) \ge \Omega(2^{n/4}) = \Omega(N^{1/4})$ and $\operatorname{spiky}^{\mathbb{R}}(\mathrm{Disj}_n) \ge (\sqrt{5}/2)^{n/2} \approx 2^{0.08048 n}$ (resolving Open Problems 1.5 and 1.11 of [`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503)), and via [`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503) Proposition 5.3 yields exponential depth-2 $\Sigma \circ \mathrm{ReLU}$ and $\Sigma \circ \mathrm{LTF}$ circuit lower bounds $s \ge \Omega(2^{n/4}/n)$ for explicit $\mathrm{IP}_n \in \mathsf{P}$ on $2n$ input bits. See also the related depth-2 volume conjecture [`rigidity-tensors-disjointness-vol-r1`](../rigidity-tensors-disjointness-vol-r1/CONJECTURE.md).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **$r = 0$ and $r = 1$ (exact equality)**: Every $M \in \{0, 1\}^{N \times N}$ with $\operatorname{spiky}^{\mathbb{R}}(M) \le 1$ is blocky and satisfies $\gamma_2(M) = \operatorname{spiky}^{\mathbb{R}}(M) = \operatorname{spiky}^{\mathbb{R}}(M)^2$.
   - **$\operatorname{br}^{\mathbb{R}}(M) \le 2$ (tight bound $2$)**: Every $M \in \{0, 1\}^{N \times N}$ with $\operatorname{br}^{\mathbb{R}}(M) \le 2$ satisfies $\gamma_2(M) \le 2 < 2^2 = 4$, tight as $N \to \infty$ via $M = J_N - I_N$ ($\gamma_2(J_N - I_N) = 2 - 2/N$).
   - **$\operatorname{spiky}^{\mathbb{R}}(M) \le 2$**: Every $M \in \{0, 1\}^{N \times N}$ with $\operatorname{spiky}^{\mathbb{R}}(M) \le 2$ satisfies $\gamma_2(M) \le 3 + \sqrt{5/3} \approx 4.29099$.
   - **Ordinary real rank $r = \operatorname{rank}_{\mathbb{R}}(M)$**: By John's ellipsoid theorem, $\gamma_2(M) \le \sqrt{\operatorname{rank}_{\mathbb{R}}(M)}$.
   - **Known general upper bound**: Combining [`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503) Theorem 1.13 ($\operatorname{br}^{\mathbb{R}}(M) \le r^{O(r)}$) with Hambardzumyan–Hatami–Hatami (`ECCC TR21-066`, Prop. 3.1: $\|\cdot\|_{\gamma_2} \le 2^{2\,\operatorname{br}^{\mathbb{R}}(M)}$) yields only the doubly exponential bound $\gamma_2(M) \le 2^{r^{O(r)}}$.

2. **Nearest known FALSE regimes**:
   - **Every exponent $\alpha < 2$ (for any constant $C > 0$)**: **FALSE** for Boolean $\{0, 1\}$ matrices! For every integer $d \ge 2$ and prime $p \ge 2$, the symmetric Boolean Cayley matrix $M_{d, p}[X, Y] := \mathbf{1}[\det_{\mathbb{F}_p}(X - Y) \neq 0]$ on $G = (\mathbb{F}_p^{d \times d}, +)$ ($N = p^{d^2}$) satisfies $\operatorname{spiky}^{\mathbb{R}}(M_{d, p}) \le r(d, p) := \sum_{j=0}^d \binom{d}{j}_p < \frac{d + 1}{\phi(1/p)}\, p^{d^2/4}$ via Rota's Möbius inversion on $\mathcal{L}(\mathbb{F}_p^d)$, whereas exact Fourier analysis gives $\gamma_2(M_{d, p}) = \|M_{d, p}\|_* / p^{d^2} > \phi(1/p)\, p^{(d^2 - d)/2}$, driving $\gamma_2(M_{d, p}) / \operatorname{spiky}^{\mathbb{R}}(M_{d, p})^\alpha \to +\infty$ for every $\alpha < 2$.
   - **Exponent $\alpha = 1$, $C = 1$ at $N = 64$**: For $q = 8$, $M_{\mathrm{XOR}_2, 8}[(x_1, x_2), (y_1, y_2)] := \mathbf{1}[x_1 = y_1] \oplus \mathbf{1}[x_2 = y_2]$ satisfies $\operatorname{spiky}^{\mathbb{R}} \le 3$ while $\gamma_2 = 49/16 = 3.0625 > 3$.
   - **Unbounded real entries**: **FALSE** for $D_N = \operatorname{diag}(1, \dots, N)$ ($\operatorname{spiky}^{\mathbb{R}} = 1$, $\gamma_2 = N$).

3. **Open frontier**: Whether any polynomial bound $\gamma_2(M) \le O(\operatorname{spiky}^{\mathbb{R}}(M)^{\alpha^*})$ holds for Boolean matrices is open for every $\alpha^* \in [2, \infty)$; the conjecture pins the critical threshold $\alpha = 2, C = 1$ with zero exponent slack.
