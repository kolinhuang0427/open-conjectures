---
slug: algorithmic-method-mod6-ip5-nuc-r2
title: "Composite-Modulus MOD_6 Accepting-Set Lattice Nuclear Norm for IP_5"
arena: algorithmic-method
rung: Rung 2
status: promoted
updated: "2026-12-28T20:25:00Z"
links_to:
  - algorithmic-method-f4-lattice-nuc-r2
  - rigidity-tensors-f4-depthd-schatten-r2
  - algorithmic-method-poly6-fourier-r1
---

# Composite-Modulus $\mathsf{MOD}_6$ Accepting-Set Lattice Nuclear Norm for $\mathrm{IP}_5$ (`algorithmic-method-mod6-ip5-nuc-r2`)

## Formal Definitions

1. **Inner-product-mod-$5$ matrix:**
   For each integer $k \ge 1$, set $N := 2^k$. Index rows and columns by $x, y \in \{0, 1\}^k$, and define $\langle x, y \rangle := \sum_{i=1}^k x_i y_i \in \{0, 1, \dots, k\}$. Define the Boolean matrix $\mathrm{IP}_5^{(k)} \in \{0, 1\}^{N \times N}$ by
   $$\mathrm{IP}_5^{(k)}(x, y) \;:=\; \mathbf{1}\!\left[\langle x, y \rangle \equiv 0 \pmod 5\right], \qquad x, y \in \{0, 1\}^k.$$
   We write $M_0^{(k)} := \mathrm{IP}_5^{(k)}$ and $J_N \in \{0, 1\}^{N \times N}$ for the all-ones matrix.

2. **Nuclear (Schatten-$1$) norm:**
   For any complex matrix $S \in \mathbb{C}^{N \times N}$ with singular values $\sigma_1(S) \ge \sigma_2(S) \ge \dots \ge \sigma_N(S) \ge 0$, let $\|S\|_* := \sum_{j=1}^N \sigma_j(S)$ denote its nuclear (trace / Schatten-$1$) norm. For real matrices $S \in \mathbb{R}^{N \times N}$, the singular values over $\mathbb{R}$ and $\mathbb{C}$ coincide.

3. **$\mathbb{Z}_6$ accepting-set lattice nuclear norm:**
   For any Boolean matrix $M \in \{0, 1\}^{N \times N}$, write $\widetilde{S}_{x,y} \bmod 6$ for the unique residue of $\widetilde{S}_{x,y}$ in $\mathbb{Z}_6 := \{0, 1, 2, 3, 4, 5\}$. Define the **$\mathbb{Z}_6$ accepting-set lattice nuclear norm** of $M$ by
   $$N_{\mathrm{acc}}^{(6)}(M) \;:=\; \min_{\emptyset \subsetneq A \subsetneq \mathbb{Z}_6} \;\min\!\left\{ \|\widetilde{S}\|_* \;:\; \widetilde{S} \in \mathbb{Z}^{N \times N},\;\; \forall x, y \in \{0, 1\}^k,\; \widetilde{S}_{x,y} \bmod 6 \in A \iff M_{x,y} = 1 \right\}.$$
   *(Symmetry: complementing $A \mapsto \mathbb{Z}_6 \setminus A$ leaves $\widetilde{S}$ valid for $J_N - M$, so $N_{\mathrm{acc}}^{(6)}(J_N - M) = N_{\mathrm{acc}}^{(6)}(M)$ identically. Notice also there are exactly $2^6 - 2 = 62$ nonempty proper subsets $A \subsetneq \mathbb{Z}_6$, including both CRT-product sets and non-eliminable cyclic intervals $\{a, a+1, a+2\} \subseteq \mathbb{Z}_6$.)*

4. **Finite computability (attainment of the minimum):**
   For every Boolean matrix $M \in \{0, 1\}^{N \times N}$, the minimum in $N_{\mathrm{acc}}^{(6)}(M)$ is attained over a finite nonempty set. Indeed, choosing $A = \{1\}$ and $\widetilde{S} = M$ gives a feasible realization with $B := \|M\|_* < \infty$. Every feasible matrix $\widetilde{S} \in \mathbb{Z}^{N \times N}$ with $\|\widetilde{S}\|_* \le B$ satisfies $\|\widetilde{S}\|_F \le \|\widetilde{S}\|_* \le B$. Since $\mathbb{Z}^{N \times N}$ is discrete, only finitely many integer matrices lie in the Frobenius ball $\{\|\widetilde{S}\|_F \le B\}$, and there are only $62$ choices of $A$. Hence $N_{\mathrm{acc}}^{(6)}(M)$ is always attained and decidable in finite time for every fixed $k$.

## Main Conjecture Statement

> **Conjecture (`algorithmic-method-mod6-ip5-nuc-r2`)**
>
> For every integer $k \ge 3$ (with $N := 2^k$),
> $$N_{\mathrm{acc}}^{(6)}\!\left(\mathrm{IP}_5^{(k)}\right) \;\ge\; 2^{\frac{11}{10} k} \;=\; N^{\frac{11}{10}}.$$
> Equivalently, in exact integer-power form without fractional exponents, for every integer $k \ge 3$, every nonempty proper subset $A \subsetneq \mathbb{Z}_6$, and every integer matrix $\widetilde{S} \in \mathbb{Z}^{2^k \times 2^k}$ satisfying $\widetilde{S}_{x,y} \bmod 6 \in A \iff \langle x, y \rangle \equiv 0 \pmod 5$ for all $x, y \in \{0, 1\}^k$,
> $$\|\widetilde{S}\|_*^{10} \;\ge\; 2^{11 k}.$$

*(Calibration of $k \ge 3$ and exponent $11/10$: At $k = 2$, taking $A = \{0\}$ and $\widetilde{S} = J_4 - M_0^{(2)}$ yields $N_{\mathrm{acc}}^{(6)}(\mathrm{IP}_5^{(2)}) \le 1 + 2\sqrt{2} \approx 3.8284 < 2^{2.2} \approx 4.5948$, so $k \ge 3$ is the exact minimal starting dimension. On the upper side, $\|M_0^{(k)}\|_* = \Theta(\beta^k)$ where $\beta := 2(\cos\frac{\pi}{5} + \sin\frac{\pi}{5}) \approx 2.793604 \approx 2^{1.482128}$, leaving a conservative $0.382$ exponent cushion above $11/10$ to absorb potential multi-coordinate cancellations analogous to `AGP23` submultiplicativity.)*

## Context & Conditional Complexity Implications

In December 2026, Ryan Williams (*Communication and Circuit Complexity Consequences of Fourier Matrix Rigidity*, Dec 13–14, 2026, `Theorem 8`) and Tejasvi Singh Tomar ([`arXiv:2612.00720v7`](https://arxiv.org/abs/2612.00720), Dec 23–24, 2026, `Section 7` / `Corollary 7.2` / `Theorem 7.5`) proved stretched-exponential $2^{\Omega(\sqrt{n})}$ lower bounds for $\mathrm{IP}_q$ ($\gcd(q, 6) = 1$) against $\mathsf{MOD}_6 \circ \mathsf{THR}$ (and $\mathsf{MOD}_{15} \circ \mathsf{THR}$) circuits with arbitrary real weights. Both results rely on **planar tensor-price theorems (`[OAI26b]` / Hypothesis F)**, stall at $2^{\Omega(\sqrt{n})}$, and in Tomar's Section 7 hold only for *eliminable* accepting sets (CRT products and their complements, excluding e.g. the six cyclic intervals $\{a, a+1, a+2\} \subseteq \mathbb{Z}_6$). Meanwhile, Tomar's unconditional `Theorem M` (`arXiv:2612.00720v7`, `Section 3`) gives $2^{\Omega(n)}$ only for *bounded* integer bottom weights ($\mathsf{MOD}_m \circ \mathsf{SYM}$), failing for arbitrary-weight $\mathsf{THR}$ gates.

Earlier in this repository, [`algorithmic-method-f4-lattice-nuc-r2`](../algorithmic-method-f4-lattice-nuc-r2/CONJECTURE.md) (`#24`, see also [`rigidity-tensors-f4-depthd-schatten-r2`](../rigidity-tensors-f4-depthd-schatten-r2/CONJECTURE.md) `#26` and [`algorithmic-method-poly6-fourier-r1`](../algorithmic-method-poly6-fourier-r1/CONJECTURE.md) `#5`) formulated a characteristic-$2$ Eisenstein lattice nuclear-norm conjecture over $\mathbb{Z}[\omega]/2\mathbb{Z}[\omega] \cong \mathbb{F}_4$, targeting $\mathsf{CC}^0[2] \circ \mathsf{THR}$ (equivalently $\mathsf{MOD}_2 \circ \mathsf{THR}$). It cannot reach composite modulus $m = 6$ or arbitrary accepting sets $A \subsetneq \mathbb{Z}_6$.

Conjecture `algorithmic-method-mod6-ip5-nuc-r2` climbs strictly past `#24` to composite modulus $6$ with **zero** reliance on Hypothesis F / `[OAI26b]`, via a self-contained dyadic-staircase nuclear-norm lemma ($\|M_g\|_* \le (\frac{k}{\sqrt{2}} + 1)N$ for every real-weight $\mathsf{THR}$ gate $g$) and signed mod-$6$ reduction ($|w_j| \le 3$), proving unconditionally on $n = 2k$ input bits:

1. **Truly exponential $\mathsf{MOD}_6 \circ \mathsf{THR}$ lower bound (all $62$ accepting sets, arbitrary real weights):**
   Every depth-$2$ $\mathsf{MOD}_6 \circ \mathsf{THR}$ circuit computing $\mathrm{IP}_5^{(k)}$ (with integer top-gate weights $w_j \in \mathbb{Z}$, additive bias $c_0 \in \mathbb{Z}_6$, any $\emptyset \subsetneq A' \subsetneq \mathbb{Z}_6$, and arbitrary real-weight $\ge$ or $>$ threshold gates) has size $s \ge \frac{2^{k/10}}{3(k/\sqrt{2} + 1)} = 2^{n/20 - O(\log n)}$ (and $s \ge \frac{2^{k/10}}{3}$ for $\mathsf{MOD}_6 \circ \mathsf{ETHR}$; shifting $A'$ absorbs $c_0$ at zero norm cost, while keeping $c_0 J_N$ unshifted adds at most $|c_0| N \le 3N$, losing at most $1$ in $s$).
2. **Depth-$3$ $\mathsf{MOD}_6 \circ \mathsf{AND}_t \circ \mathsf{THR}$ lower bound (all $62$ accepting sets):**
   For every $t \ge 1$, every $\mathsf{MOD}_6 \circ \mathsf{AND}_t \circ \mathsf{THR}$ circuit computing $\mathrm{IP}_5^{(k)}$ (with integer top-gate weights $w_j \in \mathbb{Z}$ and additive bias $c_0 \in \mathbb{Z}_6$) has size $s \ge \frac{2^{k/10}}{3(k + 1)^t}$ (truly exponential $2^{\Omega(n)}$ for every fixed $t$, and superpolynomial up to $t = o(n/\log n)$).
3. **Depth-$3$ $\mathsf{AND}_t \circ \mathsf{MOD}_6^{A_r} \circ \mathsf{THR}$ and $\mathsf{OR}_t \circ \mathsf{MOD}_6^{B_r} \circ \mathsf{THR}$ lower bounds:**
   For every $t \ge 1$, CRT-product accepting sets $A_r$ (including $\{0\}$), and their complements $B_r$ (including $\mathbb{Z}_6 \setminus \{0\}$), every such depth-$3$ circuit computing $\mathrm{IP}_5^{(k)}$ with integer $\mathsf{MOD}_6$ weights $w_{r,j} \in \mathbb{Z}$ and additive biases $c_r \in \mathbb{Z}_6$ requires bottom fan-in $s \ge \frac{2^{k/(20t)}}{5^{1/(2t)}(k + 1)} - 2 = 2^{\Omega_t(n)}$.
4. **Arbitrary Boolean combiner of $\mathsf{CC}^0_\Delta[2] \circ \mathsf{THR}$ and $\mathsf{CC}^0_\Delta[3] \circ \mathsf{THR}$:**
   For any fixed depth $\Delta \ge 1$ and any non-trivial $B : \{0, 1\}^2 \to \{0, 1\}$, computing $\mathrm{IP}_5^{(k)}$ as $B(C_2, C_3)$ forces $\max(s_2, s_3) \ge \Omega_\Delta(2^{k/(10 \cdot 2^\Delta)} / k) = 2^{\Omega_\Delta(n)}$.

## Known Regimes & Open Frontier

1. **Known TRUE Regimes:**
   - **Base case $k = 1$:** $\|M_0^{(1)}\|_* = \sqrt{5} > 2^{1.1}$, while $k = 1$ is excluded only because $\|J_2 - M_0^{(1)}\|_* = 1 < 2^{1.1}$.
   - **Unconditional period-$5$ lower bound ($k \ge 20$):** Every non-constant period-$5$ integer matrix $S_{x,y} = f(\langle x, y \rangle \bmod 5)$ ($f : \mathbb{Z}_5 \to \mathbb{Z}$, unbounded entries) satisfies $\|S\|_* \ge \Omega(\|M_1\|_*^k) > 2^{11k/10}$ for all $k \ge 20$ (with $\|M_1\|_* = 2(\cos\frac{\pi}{10} + \sin\frac{\pi}{10}) \approx 2.520147$), and $\|M_0^{(k)}\|_* \in [(\frac{1}{5} - o(1))\beta^k, (\frac{2}{5} + o(1))\beta^k]$ with $\beta \approx 2.793604$.
   - **Exact linear-degree $\mathbb{Z}_6$-BBR94 immunity ($k \ge 14$):** No $(P_2, P_3)$-periodic CRT pair $(f_2(t \bmod P_2), f_3(t \bmod P_3))$ with $\gcd(P_2 P_3, 5) = 1$ and $k \ge \max(5P_3 - 1, P_2 + P_3 + 4)$ realizes $\mathbf{1}[5 \mid t]$ on $\{0, \dots, k\}$ for any $A \subsetneq \mathbb{Z}_6$; thus every symmetric $\mathbb{Z}_6$-polynomial in $z_i = x_i y_i$ (and every univariate $p(\langle x, y \rangle) \in \mathbb{Z}_6[t]$) computing $\mathrm{IP}_5^{(k)}$ requires degree $d > (k + 1)/15 = \Omega(k)$ (contrasting with BBR94's $O(\sqrt{k})$ collapse for $\mathrm{DISJ}_k$).
   - **Unconditional $k = 3$ mod-$2$ coset proof:** Every $\widetilde{S} \in \mathbb{Z}^{8 \times 8}$ with $\widetilde{S} \equiv M_0^{(3)} \pmod 2$ satisfies $\|\widetilde{S}\|_* > 9.85 > 2^{3.3}$ via determinant-Frobenius Vandermonde–KKT ($|\det M_0^{(3)}| = 1$, $\mathrm{nnz}(M_0^{(3)}) = 27$).
   - **Random-matrix separation:** For every $\delta \in [0, 1/2)$, at most $62 \cdot 2^{O(N^{3/2 + \delta} \log N)} = o(2^{N^2})$ Boolean matrices $M \in \{0, 1\}^{N \times N}$ satisfy $N_{\mathrm{acc}}^{(6)}(M) \le N^{1+\delta}$.
   - **Finite certifications ($k = 3..15$):** All $62$ accepting sets at $k = 3$ ($\min \ge 10.9772$, $A = \{0\}$) and $k = 4$ ($\min \ge 25.0000$, $A = \{1\}$); $18$ representative/hard classes at $k = 5$ (top $3$ distinct certified, $\min \ge 56.4097$) and $11$ at $k = 6$ (top $2$ distinct certified, $\min \ge 130.5005$ vs. $2^{6.6} \approx 97.0059$); exhaustive symmetric $f(t)$ at $k = 3..6$ ($\min \ge 130.4461$ at $k = 6$ over $\{-1..2\}$); periodic and Galois-trace lifts `J + Tr(M(-z5^2)^k)` for $k = 3..15$; CRT `3B_2 + 2B_3` lifts for $k = 6, 8, 10$; Z3 rank-$1$ `UNSAT` ($k = 3, 4$) and rank-$2$ minimal signed lift at $k = 3$ ($A = \{0, 2, 3\}$, $\ge 36.4675$); and universal mod-$2/3$ KKT coset bounds ($\ge 10.3488$ at $k = 3$, $\ge 21.3696 > 2^{4.4}$ at $k = 4$) and continuous-box duals ($k = 3, 4$)—all certified with outward-rounded 50-dps `mpmath.iv`.

2. **Nearest Collapse / Boundary Regimes:**
   - **$k = 2$ failure:** $N_{\mathrm{acc}}^{(6)}(\mathrm{IP}_5^{(2)}) \le \|J_4 - M_0^{(2)}\|_* = 1 + 2\sqrt{2} < 2^{2.2}$.
   - **$\mathrm{DISJ}_k$ collapse (why $\mathrm{IP}_5$ replaces $\mathrm{DISJ}$):** BBR94 represents $\mathrm{DISJ}_k(x,y) = \mathbf{1}[\langle x, y\rangle = 0]$ as $3 E_2(t) + 4 E_3(t) \pmod 6$ of degree $O(\sqrt{k})$, giving an integer lift of nuclear norm $2^{(1 + o(1))k} < 2^{11k/10}$ for large $k$.
   - **Linear-degree periodic sharpness:** At $k = 50$, $(P_2, P_3) = (2, 27)$ ($5P_3 - 1 = 134 > 50$) succeeds with $|A| = 2$.
   - **Single-band approximation failure:** Allowing constant pointwise error $\varepsilon > 0$ collapses nuclear norms to $2^{(1+o(1))k}$ via single-band bilinear interpolation; $N_{\mathrm{acc}}^{(6)}$ demands zero pointwise error.
   - **Non-full-rank threshold ($k \ge 5$):** $\mathrm{rank}_{\mathbb{R}}(M_0^{(k)}) < 2^k$ for all $k \ge 5$ (`31, 58, 107, 200, 386, 772, 1586, 3304` for $k = 5..12$), and $\mathrm{rank}_{\mathbb{F}_2}(M_0^{(k)}) = (\frac{8}{15} + o(1)) 2^k$, so determinant-based KKT bounds (`|\det| >= 1`) stop at $k = 4$.

3. **Closest Published Relatives:**
   - **Tomar ([`arXiv:2612.00720v7`](https://arxiv.org/abs/2612.00720), Dec 2026):** `Section 7` (`Cor. 7.2`, `Thm. 7.5`) gives $2^{\Omega(\sqrt{n})}$ for $\mathsf{MOD}_6 \circ \mathsf{THR}$ on $\mathrm{IP}_q$ only conditionally on `[OAI26b]` and only for eliminable accepting sets; `Theorem M` (`Sec. 3`) is unconditional only for bounded-weight $\mathsf{SYM}$ bottom gates.
   - **Williams (`fourier-matrix-rigidity.pdf`, Dec 2026):** `Theorem 8` gives $2^{\Omega(\sqrt{n})}$ for $\mathsf{MOD}_{15} \circ \mathsf{THR}$ conditionally on `[OAI26b]`.
   - **[`algorithmic-method-f4-lattice-nuc-r2`](../algorithmic-method-f4-lattice-nuc-r2/CONJECTURE.md) (`#24`):** Characteristic-$2$ $\mathbb{F}_4$ Eisenstein single-coset lift targeting $\mathsf{CC}^0[2] \circ \mathsf{THR}$.
   - **Barrington–Beigel–Rudich (1994) & Tardos–Barrington (1998):** Composite-modulus degree bounds for symmetric/$\mathrm{OR}$ functions over $\mathbb{Z}_6$.
   - **Alman–Guan–Padaki ([`arXiv:2211.05217`](https://arxiv.org/abs/2211.05217), SODA 2023):** Submultiplicative $\mathbb{Z}/3$-lift drops on $H_k$.

## Direct Falsification Criterion

Exhibiting an integer $k \ge 3$ ($N = 2^k$), a nonempty proper subset $A \subsetneq \mathbb{Z}_6$, and an integer matrix $\widetilde{S} \in \mathbb{Z}^{N \times N}$ satisfying
$$\forall x, y \in \{0, 1\}^k,\quad \widetilde{S}_{x,y} \bmod 6 \in A \iff \langle x, y \rangle \equiv 0 \pmod 5$$
such that $\|\widetilde{S}\|_* < 2^{\frac{11}{10}k}$ (equivalently $\|\widetilde{S}\|_*^{10} < 2^{11k}$) immediately falsifies this conjecture.
