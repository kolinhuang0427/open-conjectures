---
slug: rigidity-tensors-distance-logrank-r2
title: Low-Rank Boolean Rigidity of the Hamming-Distance Majority Matrix at Logarithmic Rank
arena: rigidity-tensors
rung: Rung 2
status: promoted
updated: "2026-12-02T02:56:00Z"
links_to:
  - rigidity-tensors-spiky-rank-r1
---

# Conjecture: Low-Rank Boolean Rigidity of the Hamming-Distance Majority Matrix at Logarithmic Rank (`rigidity-tensors-distance-logrank-r2`)

## Formal Definitions

Let $n \ge 1$ be an integer and let $N = 2^n$. Index rows and columns by $x, y \in \{0, 1\}^n$, and let $d_H(x, y) := |\{i \in [n] : x_i \neq y_i\}|$ denote the Hamming distance.

1. **Hamming-distance Majority matrices ([`arXiv:2502.19580v1`](https://arxiv.org/abs/2502.19580), Definitions 3.7 and 3.9):**
   Define $M_1 := \begin{pmatrix} +1 & -1 \\ -1 & +1 \end{pmatrix} \in \{-1, +1\}^{2 \times 2}$, and let $\operatorname{Maj} : \{-1, +1\}^n \to \{-1, +1\}$ satisfy $\operatorname{Maj}(a_1, \dots, a_n) = +1$ if and only if $\sum_{i=1}^n a_i \ge 0$ (breaking ties to $+1$). The $n$-fold Majority-amplified distance matrix $M_n = M_1^{\circledM n} \in \{-1, +1\}^{2^n \times 2^n}$ is given explicitly by
   $$M_n[x, y] \;=\; \begin{cases} +1 & \text{if } d_H(x, y) \le \frac{n}{2}, \\ -1 & \text{if } d_H(x, y) > \frac{n}{2}, \end{cases}$$
   with corresponding $\mathbb{F}_2$-indicator matrix $\widetilde{M}_n \in \mathbb{F}_2^{2^n \times 2^n}$ defined by $\widetilde{M}_n[x, y] := \mathbf{1}[d_H(x, y) \le n/2]$.

2. **Boolean $\mathbb{F}_2^{\mathrm{bool}}$-rigidity and $\mathbb{F}_2$-rigidity ([`arXiv:2502.19580v1`](https://arxiv.org/abs/2502.19580), Definitions 1.1, 3.3, and Remark 3.4):**
   For $\mathbb{F}_2$, the map $\mathrm{bool}_{\mathbb{F}_2} : \mathbb{F}_2 \to \{-1, +1\}$ sends $\mathrm{bool}_{\mathbb{F}_2}(1) = +1$ and $\mathrm{bool}_{\mathbb{F}_2}(0) = -1$ (applied entrywise). For any matrix $A \in \{-1, +1\}^{N \times N}$ and integer rank $r \ge 0$, its Boolean $\mathbb{F}_2^{\mathrm{bool}}$-rigidity is
   $$\mathcal{R}_A^{\mathbb{F}_2^{\mathrm{bool}}}(r) \;:=\; \min_{\substack{L \in \mathbb{F}_2^{N \times N} \\ \operatorname{rank}_{\mathbb{F}_2}(L) \le r}} \bigl|\{(x, y) \in [N]^2 : \mathrm{bool}_{\mathbb{F}_2}(L[x, y]) \neq A[x, y]\}\bigr|.$$
   Because $\mathrm{bool}_{\mathbb{F}_2}$ is a bijection between $\mathbb{F}_2$ and $\{-1, +1\}$ sending $1 \mapsto +1$ and $0 \mapsto -1$, $\mathcal{R}_{M_n}^{\mathbb{F}_2^{\mathrm{bool}}}(r)$ equals the standard Hamming-distance $\mathbb{F}_2$-rigidity $\mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) := \min_{\operatorname{rank}_{\mathbb{F}_2}(L) \le r} \operatorname{wt}_H(\widetilde{M}_n - L)$ identically for every $n \ge 1$ and $r \ge 0$.

## Main Conjecture Statement

> **Conjecture (`rigidity-tensors-distance-logrank-r2`)**
> For every integer $n \ge 1$ and every rank parameter $r \ge 1$,
> $$\mathcal{R}_{M_n}^{\mathbb{F}_2^{\mathrm{bool}}}(r) \;=\; \mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) \;\ge\; 4^n \left(\frac{1}{2} - \frac{\log_2(r + 1)}{2\sqrt{n}}\right).$$

*(All quantifiers are finite and exact over $\mathbb{F}_2$ with zero hidden constants; the right-hand side is strictly positive and non-vacuous across $1 \le r < 2^{\sqrt{n}} - 1$.)*

## Context

In [`arXiv:2502.19580v1`](https://arxiv.org/abs/2502.19580) (STOC 2025), Alman and Liang proved `Theorem 1.4`: for every $\varepsilon > 0$ there exists $\beta > 0$ such that $\mathcal{R}_{M_n}^{\mathbb{F}_p^{\mathrm{bool}}}(\beta \log n) \ge 4^n(\frac{1}{2} - n^{-1/2+\varepsilon})$. Their spectral/Fourier lower bound (`Theorem 1.2`) pays an exponential rank penalty $c^r$ ($9^r$ / $C^{2r}$ over $\mathbb{F}_2$), creating a polynomial gap $n^\varepsilon$ at $r = \beta \log n$. On the other hand, their Majority hardness-amplification `Theorem 1.8` shows that establishing rigidity $\mathcal{R}_{M_n}^{\mathbb{F}_2^{\mathrm{bool}}}(r) \ge 4^n(\frac{1}{2} - \frac{2^{(\log\log n)^{o(1)}}}{\sqrt{n}})$ at $r = \beta \log n$ (`Theorem 1.9`) places $\{M_n\}$ outside Razborov's communication polynomial hierarchy $\mathsf{PH}^{\mathrm{cc}}$. The conjecture above eliminates all hidden constants and asserts a sharp, finite-$n$-testable linear-in-$\log_2(r+1)$ margin over $\mathbb{F}_2$ whose normalized margin $\frac{\log_2(\log_2 n + 1)}{2\sqrt{n}} = O\!\left(\frac{\log\log n}{\sqrt{n}}\right)$ beats the $n^{-1/2}\cdot 2^{(\log\log n)^{\varepsilon}}$ threshold (for every fixed constant $\varepsilon > 0$) required in `Theorem 1.9` and directly triggers `Theorem 1.8` to place $\{M_n\} \notin \mathsf{PH}^{\mathrm{cc}}$. See also the related Arena 6 real spiky-rank conjecture [`rigidity-tensors-spiky-rank-r1`](../rigidity-tensors-spiky-rank-r1/CONJECTURE.md).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Exact $r = 1$ for all $n \ge 1$**: Proved unconditionally for every $n \ge 1$ via orthogonal decomposition and exact closed-form spectral norm $\sigma_1(M_n)$ (exact normalized rigidity errors $\mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(1)/4^n$ are $1/4, 4/16, 24/64, 80/256$ for $n = 1, 2, 3, 4$).
   - **Exact $r = 2$ for all $n \ge 1$**: Proved unconditionally for every $n \ge 1$ using $\lambda_0(M_n) = 0$ on odd $n$ (a $3/4$ spectral bound) and a 3-case $4 \times 4$ nuclear-norm pinching bound ($\le 993/1000$) paired with the Wallis central-binomial inequality on even $n$ (exact values: $2/16$ at $n=2$, $16/64$ at $n=3$, $64/256$ at $n=4$).
   - **Exact $n = 3, r = 3$**: Exhaustive enumeration of all $97{,}155$ three-dimensional subspaces of $\mathbb{F}_2^8$ gives $\mathcal{R}_{\widetilde{M}_3}^{\mathbb{F}_2}(3) = 12$.
   - **Unconditional asymptotic $\mathbb{F}_2$-rigidity at $r = \beta \log_2 n$**: Combining Chang's Level-1 inequality ($\Phi_1(u, v) \le \sqrt{2 r \ln 2}$) and parity-split Level-$(n-1)$ inequality ($\Phi_{n-1}(u, v) \le \sqrt{2(r+1)\ln 2}$) with Bonami–Beckner hypercontractivity and Krawtchouk middle-weight spectral cancellation proves $\mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) \ge 4^n(\frac{1}{2} - O(\sqrt{r/n}))$ up to an $O(r/n)$ middle-weight tail for $1 \le r \le n/300$, removing the $n^\varepsilon$ loss of `Theorem 1.4` at $r = \beta \log n$ down to $O_\beta(\sqrt{\log n / n})$.
   - **Tight low-rank upper bounds inside the bound**: Prefix-Majority achieves margin $\Theta(\sqrt{\log r / n})$; iterated $\operatorname{Maj}_3^{\circ h}$ achieves $\Theta((\log r)^{\log_2(3/2)}/\sqrt{n})$ ($\log_2(3/2) \approx 0.585$); shifted Lucas binary-bit polynomials $\binom{d_H(x_{[m]}, y_{[m]}) + c}{2^t} \bmod 2$ achieve $\sim 0.476 \frac{\log_2 r}{\log_2 \log_2 r} \frac{1}{\sqrt{n}}$, remaining $\sim 9.3\times$ inside $\frac{\log_2(r+1)}{2\sqrt{n}}$.

2. **Nearest known FALSE regimes** *(showing every parameter dependence is essential)*:
   - **Strengthening $\log_2(r+1)$ to $\sqrt{\log_2(r+1)}$ fails**: Any bound of the form $\mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) \ge 4^n(\frac{1}{2} - c\sqrt{\frac{\log_2(r+1)}{n}})$ is **FALSE** for every constant $c > 0$. The shifted Lucas construction $L_{m, t, 0}[x, y] = \binom{d_H(x_{[m]}, y_{[m]})}{2^t} \bmod 2$ explicitly refutes $c = 1/2$ at $(n, m, t) = (16001, 127, 4)$ ($3.4780 > 3.1811$) and refutes $c = 1$ at $(n, m, t) = (5001, 4095, 7)$ ($\text{margin}\cdot\sqrt{n} \approx 25.4605 > 21.7098$).
   - **Tightening constant $1/2$ to $1/3$ fails**: Replacing $\frac{1}{2}\log_2(r+1)$ by $\frac{1}{3}\log_2(r+1)$ fails at $(n = 4, r = 1)$ since $(1/2 - 80/256)\sqrt{4} = 3/8 > 1/3$, fails at $(n = 2, r = 1)$ since $1/4 > 1/(3\sqrt{2})$, and fails at $(n = 2, r = 2)$ since $(1/2 - 2/16)\sqrt{2} = \frac{3\sqrt{2}}{8} > \frac{1}{3}\log_2 3$.
   - **Generic $\sigma_1$-bounded matrices fail**: The bound does **not** hold for arbitrary $\{-1, +1\}$ matrices with $\sigma_1(A)/N = O(1/\sqrt{n})$. A planted rank-$r$ matrix hidden behind orthogonal noise preserves $\sigma_1(A)/N = O(1/\sqrt{n})$ at $r = \log_2 n$ while achieving $\mathcal{R}_A^{\mathbb{F}_2}(r) \approx N^2/4$.

3. **Open frontier**:
   - **Exact low-$(n, r)$ certificates**: Computing exact values of $\mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r)$ for $(n, r) \in \{(4, 3), (4, 4), (5, 2), (5, 3), (6, 2)\}$ via symmetry-reduced integer/SAT formulations or subspace enumeration.
   - **Adversarial symmetric/Boolean low-rank polynomials**: Searching over arbitrary symmetric Boolean functions $g(d_H(x_{[m]}, y_{[m]}))$ of low $\mathbb{F}_2$-degree (combining multiple Lucas bit positions, Reed–Muller codes, or symmetric degree-$d$ combinations) to probe whether $\frac{\log r}{\log\log r}$ can be sharpened to $\Omega(\log r)$ or can approach $\frac{1}{2}\log_2(r+1)$ at intermediate $r$.
   - **Analytic Level-1 $\Phi_1(u, v)$ bottleneck vs. non-monotone structure**: Bridging the gap between the unconditional $O(\sqrt{r/n})$ Chang Level-1 bound and $\frac{\log_2(r+1)}{2\sqrt{n}}$—determining whether rank-$r$ $\mathbb{F}_2$ bilinear partitions force $\Phi_1(u, v) \le O(\log r)$ or admit weight-$1$ Krawtchouk concentration without higher-weight cancellations.
   - **Even- vs. odd-$n$ sensitivity and $\mathbb{F}_3^{\mathrm{bool}}$ comparison**: Determining whether even $n$ ($\lambda_0(M_n) = \sigma_1(M_n)$) admits stronger bias from constant-shifted low-rank approximations than odd $n$ ($\lambda_0 = 0$), and whether the analogous logarithmic-rank rigidity bound holds over $\mathbb{F}_3^{\mathrm{bool}}$.
