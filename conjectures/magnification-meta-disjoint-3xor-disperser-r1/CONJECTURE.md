---
slug: magnification-meta-disjoint-3xor-disperser-r1
title: Zero-Error Dispersion for Disjoint 3-XOR Linear Families at Linear Stretch and Square-Root Entropy Deficiency
arena: magnification-meta
rung: Rung 1
status: promoted
updated: "2026-12-02T06:12:20Z"
links_to:
  - magnification-meta-nonadaptive-mkp-r2
---

# Conjecture: Zero-Error Dispersion for Disjoint $3$-XOR Linear Families at Linear Stretch and Square-Root Entropy Deficiency (`magnification-meta-disjoint-3xor-disperser-r1`)

## Formal Definitions

Let $N \ge 5$ be an integer, write $[N] := \{0, 1, \dots, N - 1\}$, and let $m, \Delta$ be integers satisfying $1 \le m \le \lfloor N / 4 \rfloor$ and $1 \le \Delta \le \lfloor \sqrt{N} \rfloor$.

1. **Disjoint $3$-XOR Map Family $\mathcal{F}^{\oplus 3}_{N, m}$:**
   Let $\mathcal{T}_{N, m}$ denote the set of all ordered $m$-tuples $A = (T_1, \dots, T_m)$ of pairwise disjoint $3$-element subsets $T_j \subset [N]$ ($|T_j| = 3$ for each $1 \le j \le m$, and $T_j \cap T_{j'} = \varnothing$ for $j \neq j'$), of exact cardinality
   $$|\mathcal{T}_{N, m}| \;=\; \frac{N!}{(3!)^m \, (N - 3m)!}.$$
   Each $A = (T_1, \dots, T_m) \in \mathcal{T}_{N, m}$ defines a linear map $f_A : \{0, 1\}^N \to \{0, 1\}^m$ given coordinatewise for $x = (x_0, \dots, x_{N-1}) \in \{0, 1\}^N$ and $1 \le j \le m$ by
   $$f_A(x)_j \;:=\; \bigoplus_{i \in T_j} x_i \pmod 2.$$
   Let $\mathcal{F}^{\oplus 3}_{N, m}$ denote the uniform probability distribution over $\{f_A : A \in \mathcal{T}_{N, m}\}$. Every $f_A$ in the support of $\mathcal{F}^{\oplus 3}_{N, m}$ has exact locality $3$, column weight at most $1$, $\mathbb{F}_2$-rank $m$, and normalized Hamming Lipschitz constant $\alpha_{\mathrm{Lip}} = N / m$, i.e., $\delta(f_A(x_1), f_A(x_2)) \le \frac{N}{m}\,\delta(x_1, x_2)$ for all $x_1, x_2 \in \{0, 1\}^N$, where $\delta(u, v) := \frac{1}{\ell} |\{r : u_r \neq v_r\}|$ on $\{0, 1\}^\ell$ (`ECCC TR26-196` / [`arXiv:2609.23228`](https://arxiv.org/abs/2609.23228), Definitions 3.1 and 6.3).

2. **Zero-Error Disperser Failure Count:**
   For any subset $S \subseteq \{0, 1\}^N$, define
   $$\operatorname{Fail}_{N, m}(S) \;:=\; \bigl|\bigl\{A \in \mathcal{T}_{N, m} : f_A(S) \neq \{0, 1\}^m\bigr\}\bigr|,$$
   where $f_A(S) := \{f_A(x) : x \in S\}$. Note that $f_A(S) = \{0, 1\}^m$ is invariant under permuting the $m$ coordinates $(T_1, \dots, T_m)$, so sampling $A$ uniformly from $\mathcal{T}_{N, m}$ is identical in failure probability to sampling an unordered set of $m$ pairwise disjoint triples uniformly.

## Main Conjecture Statement

> **Conjecture (`magnification-meta-disjoint-3xor-disperser-r1`)**
>
> For every integer $N \ge 5$, every integer $m$ satisfying $1 \le m \le \lfloor N / 4 \rfloor$, every integer $\Delta$ satisfying $1 \le \Delta \le \lfloor \sqrt{N} \rfloor$, and every subset $S \subseteq \{0, 1\}^N$ of cardinality $|S| \ge 2^{N - \Delta}$, the disjoint $3$-XOR failure count satisfies the exact integer inequality
> $$N(N - 1)(N - 2) \cdot \operatorname{Fail}_{N, m}(S) \;\le\; 2 m \, \Delta(\Delta + 1)(\Delta + 2) \cdot |\mathcal{T}_{N, m}|$$
> (equivalently, $\Pr_{A \sim \mathcal{T}_{N, m}}\!\bigl[f_A(S) \neq \{0, 1\}^m\bigr] \le \dfrac{2 m \binom{\Delta + 2}{3}}{\binom{N}{3}} = \dfrac{2 m \Delta(\Delta + 1)(\Delta + 2)}{N(N - 1)(N - 2)}$).

*(All quantifiers are finite and integer-exact over $\mathbb{Z}_{\ge 0}$, with zero hidden constants and no floating-point parameters. Across all $N \ge 5$, $1 \le m \le \lfloor N/4 \rfloor$, and $1 \le \Delta \le \lfloor \sqrt{N} \rfloor$, the normalized bound satisfies $\frac{2 m \Delta(\Delta+1)(\Delta+2)}{N(N-1)(N-2)} \le \frac{4}{5} < 1$ (and $< 1/2$ for all $N \ge 6$), decaying as $O(N^{-1/2})$ at $m = \lfloor N/4 \rfloor, \Delta = \lfloor \sqrt{N} \rfloor$.)*

## Context

In `ECCC TR26-196` / [`arXiv:2609.23228`](https://arxiv.org/abs/2609.23228) (Li–Ren–Zhong, September 2026), Definition 3.1 and Definition 6.3 introduce $(k, \varepsilon)$ zero-error disperser families and $(k, \varepsilon, \alpha)$-Lipschitz zero-error disperser families to convert $(1 - 2^{-\Delta})$-secure demi-bits generators (and remote-point demi-bits generators) $G : \{0, 1\}^n \to \{0, 1\}^N$ into average-case hard $\mathsf{Avoid}$ instances, proof complexity generators, and average-case hard $\mathsf{RemotePoint}$ instances. However, `TR26-196` establishes only two extreme instantiations:
1. Random projections $\mathrm{Proj}_{N \to m}$ (`Theorem 3.3`), which have minimal locality $1$ and optimal Lipschitz constant $N/m$ but suffer error $\varepsilon = 4 m \Delta / N$ that becomes vacuous ($\ge 1$) once $\Delta \ge N / (4m) = O(1)$ (already at $\Delta = 1$ when $m = \lfloor N/4 \rfloor$, and collapsing to $1 - o(1)$ subcube failure for any $\Delta = \omega(1)$); and
2. Pairwise and $t$-wise independent hash families (`Theorems 3.5` and `3.7`) or seeded shift families (`Theorem 3.8`), which handle super-constant $\Delta$ at the cost of $\Omega(N)$ or $\Omega(\Delta + \log N)$ locality and $\Omega(N)$ Lipschitz distortion, breaking both $\mathsf{NC}^0$ locality and `Theorem 6.4` `k-XOR-Remote-Point` hardness.

A positive resolution of the conjecture supplies an efficient $(N - \Delta, O(N^{-1/2}), N/m)$-Lipschitz zero-error disperser family in $\mathsf{NC}^0_3$ at linear stretch $m = \lfloor N/4 \rfloor$ and super-constant entropy deficiency $\Delta = \lfloor \sqrt{N} \rfloor$:
- Via `TR26-196` `Theorem 4.1`, any $(1 - 2^{-\sqrt{N}})$-secure demi-bits generator $G : \{0, 1\}^n \to \{0, 1\}^N$ computable in $\mathsf{NC}^0_{k'}$ ($N \ge 4m > 4n$, $N \le \mathrm{poly}(n)$) yields **average-case** hardness ($1 - O(N^{-1/2})$ failure of errorless $\mathsf{SearchNP}$ heuristics) for $\mathsf{NC}^0_{3k'}$-$\mathsf{Avoid}[n, m]$ at linear stretch $m = \lfloor N/4 \rfloor$ (well below `[KPI25]`/`[GLY26]`'s $\Omega_{k}(n^{(k-1)/2}\log n)$ algorithmic threshold);
- Via `TR26-196` `Theorem 4.3`, any $(1 - 2^{-\Delta})$-secure $\mathsf{NP/poly}$ demi-bits generator yields an explicit distribution over $\mathsf{NC}^0_{3k'}$ generators that are proof complexity generators against all uniform Cook–Reckhow proof systems with probability $1 - O(N^{-1/2})$; and
- Via `TR26-196` `Theorem 6.4` and `Assumption 6.6` (`Sparse LPN-Style Demi-Bits`), any $(1 - 2^{-\sqrt{N}}, \tau / c)$-secure $k'$-sparse LPN remote-point demi-bits generator ($N = c m \le \mathrm{poly}(n)$, $c \ge 4$) yields $1 - O(N^{-1/2})$ average-case $\mathsf{SearchNP}$-hardness of $3k'$-$\mathsf{XOR}$-$\mathsf{RemotePoint}[n, m, \tau]$—surpassing `Theorem 6.7`'s $\Delta < c/4$ constant-deficiency ceiling.

See also the Arena 2 permutation-inversion conjecture [`magnification-meta-nonadaptive-mkp-r2`](../magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Exact $m = 1$ for all $N \ge 5$ and all $\Delta \ge 1$**: By affine-span orthogonality ($\operatorname{codim}(\operatorname{affspan}(S)) \le \Delta$) and an information-set count of weight-$3$ vectors in a $\Delta$-dimensional subspace of $\mathbb{F}_2^N$, $\Pr_{T}[f_T(S) \neq \{0, 1\}] \le \frac{\binom{\Delta}{1} + \binom{\Delta}{2} + \binom{\Delta}{3}}{\binom{N}{3}} = \frac{\Delta(\Delta^2 + 5)}{N(N - 1)(N - 2)} < \frac{2 \cdot 1 \cdot \Delta(\Delta + 1)(\Delta + 2)}{N(N - 1)(N - 2)}$ unconditionally.
   - **Arbitrary affine subspaces $S \subseteq \mathbb{F}_2^N$ of codimension $\le \Delta$ (for all $N \ge 5, 1 \le m \le \lfloor N/4 \rfloor, 1 \le \Delta \le \lfloor \sqrt{N} \rfloor$)**: By exact coding-theoretic weight counting across coset intersections $\operatorname{rowspan}(A) \cap (\operatorname{affspan}(S))^\perp \neq \{0\}$, every affine subspace satisfies the conjectured inequality unconditionally (verified by exact rational arithmetic for $5 \le N \le 160$ and proved analytically for all $N \ge 161$).
   - **Standard Fourier extraction (approximate dispersion) for all $S$**: By the Level-$k$ inequality (Bonami–Beckner hypercontractivity) and Parseval's identity, for any $S$ of size $\ge 2^{N - \Delta}$ ($\Delta \le \sqrt{N}$), $\mathbb{E}_A[d_{\mathrm{TV}}(f_A(U_S), U_m)^2] \le O(\frac{m \Delta^3}{N^3})$, establishing standard $(N - \Delta, o(1))$-extraction / ordinary dispersion (support $\ge (1 - o(1)) 2^m$), though not zero-error dispersion (all $2^m$ outputs hit).
   - **Exact small-$N$ exhaustive checks**: Verified across all $280$ maps at $(N, m) = (8, 2)$ and all $840$ maps at $(N, m) = (9, 2)$ for $\Delta \in \{1, 2, 3\}$ against arbitrary subsets via exact SAT proofs at $\Delta = 1$ (and at $(10, 2, 1)$ across all $2{,}100$ maps) as well as affine, Fano $[7,4,3]$-code duals, subcubes, quadratic/cubic varieties, monotone CNFs, and coset-packing searches (e.g., at $N = 8, m = 2$: $\Delta = 1$ achieves $10/280 = 1/28 \le 1/14$; $\Delta = 2$ achieves $28/280 = 1/10 \le 2/7$).

2. **Nearest known FALSE / collapse regimes** *(showing every hypothesis is essential)*:
   - **Lowering locality to $d = 1$ ($\mathrm{Proj}_{N \to m}$)**: **FALSE** for all $N \ge 6$ at $\Delta = 1$ (e.g., $1/6 > 1/10$ at $N = 6, m = 1, \Delta = 1$) and for all $N \ge 7$ at $m = \lfloor N/4 \rfloor, \Delta = \lfloor \sqrt{N} \rfloor$ (e.g., $2/7 > 8/35$ at $N = 7, m = 1, \Delta = 2$, and $13/28 > 2/7$ at $N = 8, m = 2, \Delta = 2$) via the coordinate subcube $S = \{x : x_0 = \dots = x_{\Delta - 1} = 0\}$, whose failure probability $1 - \binom{N-\Delta}{m}/\binom{N}{m} = 1 - e^{-\Omega(\sqrt{N})} \to 1$.
   - **Lowering locality to $d = 2$ (disjoint $2$-XOR blocks)**: **FALSE** at $m = \lfloor N/4 \rfloor, \Delta = \lfloor \sqrt{N} \rfloor$ for all $N \ge 13$ via the equal-coordinate union $S = \{x : x_0 = x_1 = \dots = x_\Delta\}$ (cardinality $2^{N - \Delta}$), which forces $x_i \oplus x_j = 0$ on every pair $\{i, j\} \subseteq \{0, \dots, \Delta\}$ and fails with probability $\Omega(1) \gg O(N^{-1/2})$ (explicitly $0.2266 > 0.2098$ already at $N = 13$).
   - **Over-packing blocks to $3m = N$ or $3m = N - 1$**: **FALSE** at $\Delta = 1$: when $3m = N$ (e.g., $N = 6, m = 2$), the even-weight hyperplane $S = \{x : \bigoplus_{i=0}^{N-1} x_i = 0\}$ defeats **$100\%$** of disjoint $3$-XOR maps ($10/10$ at $N=6, m=2$); when $3m = N - 1$ (e.g., $N = 7, m = 2$ or $N = 10, m = 3$), the $(N-1)$-bit hyperplane $S = \{x : \bigoplus_{i=0}^{N-2} x_i = 0\}$ defeats $1/N$ of all maps ($10/70 = 1/7 > 4/35$ at $N=7$; $280/2800 = 1/10 > 1/20$ at $N=10$).
   - **Relaxing $\Delta$ to $\Omega(N^{2/3})$ or linear $\Delta \ge (1 - H(1/4))N$**: At $\Delta = \Omega(N^{2/3})$, coordinate subcubes defeat $1 - \exp(-\Omega(\alpha \Delta^3 / N^2))$ fraction; at $\Delta \ge (1 - H(1/4))N$ (for instance $N = 100, m = 25, \Delta = 24$), the Hamming ball $S = \{x : |x| < m\}$ has cardinality $\ge 2^{N - \Delta}$ and defeats **$100\%$** of disjoint $3$-XOR maps (missing $y = 1^m$) while the right-hand side is $780{,}000 / 970{,}200 \approx 0.804 < 1$.
   - **Why standard Pajor / union-bound proofs do not apply**: Pajor's shattering inequality fails directly on disjoint $3$-XOR collections ($21 < 32$ at $N = 6$ on the even-weight hyperplane), and any union bound over $2^m$ outputs fails even on a codimension-$3$ subcube since $\Pr_A[y \notin f_A(S)] \ge \Omega(\alpha \Delta^3 / N^2) \gg 2^{-m}$.

3. **Open frontier**:
   - **General non-affine sets $S$ for $m \ge 2$**: Bridging the gap between standard Fourier extraction ($d_{\mathrm{TV}} \to 0$) and zero-error surjectivity across all $2^m$ cosets simultaneously for arbitrary non-affine $S \subseteq \{0, 1\}^N$ of size $\ge 2^{N - \lfloor \sqrt{N} \rfloor}$ starting at $N \ge 8, m \ge 2$.
   - **Finite-$N$ extremal coset-packing regimes**: Determining the exact worst-case failure counts for $\Delta \ge 2$ and $m \ge 3$ across $(N, m) \in \{(8, 2), (9, 2), (10, 2), (12, 3), (13, 3), (16, 4)\}$ and testing whether hybrid partial-subspace unions $S = \bigcup_r C_r$, complements of tightly packed fiber coverings $B = \bigcup_i f_{A_i}^{-1}(y_i)$, or high-degree non-linear varieties can beat the affine $1/2$ ratio ($\rho = 1/2$ observed at $\Delta = 1$ weight-$3$ hyperplanes).
