---
slug: algorithmic-method-f4-lattice-nuc-r2
title: "Mod-2 Eisenstein Lattice Nuclear-Norm Lower Bound for F_4 Kronecker Powers"
arena: algorithmic-method
rung: Rung 2
status: promoted
updated: "2026-12-07T05:56:00Z"
links_to:
  - algorithmic-method-sm-heavy-quotient-r1
  - algorithmic-method-poly6-fourier-r1
---

# Mod-2 Eisenstein Lattice Nuclear-Norm Lower Bound for $\mathbb{F}_4$ Kronecker Powers (`algorithmic-method-f4-lattice-nuc-r2`)

## Formal Definitions

1. **Eisenstein integers and $\mathbb{F}_4$ quotient:**
   Let $\omega := e^{2\pi i / 3} = -\frac{1}{2} + i \frac{\sqrt{3}}{2} \in \mathbb{C}$, so $\omega^2 + \omega + 1 = 0$, and let $\mathbb{Z}[\omega] := \{a + b\omega : a, b \in \mathbb{Z}\}$ be the ring of Eisenstein integers. Because $2$ is inert in $\mathbb{Z}[\omega]$ and $\omega^2 + \omega + 1 \equiv 0 \pmod{2\mathbb{Z}[\omega]}$, the canonical projection
   $$\pi : \mathbb{Z}[\omega] \longrightarrow \mathbb{Z}[\omega] / 2\mathbb{Z}[\omega] \cong \mathbb{F}_4$$
   is a surjective ring homomorphism identifying $\{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ bijectively with $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ ($\alpha^2 + \alpha + 1 = 0$). Let $\sigma : \mathbb{F}_4 \to \{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ denote the canonical section ($\sigma(0) = 0$, $\sigma(1) = 1$, $\sigma(\alpha) = \omega$, $\sigma(\alpha^2) = \omega^2$).

2. **Lifted Kronecker inner-product matrix:**
   For each integer $k \ge 1$ and $N := 2^k$, define
   $$\widetilde{W}_k := \begin{pmatrix} 1 & 1 \\ 1 & \omega \end{pmatrix}^{\otimes k} \in \mathbb{Z}[\omega]^{N \times N}, \qquad W_k := \pi(\widetilde{W}_k) = \begin{pmatrix} 1 & 1 \\ 1 & \alpha \end{pmatrix}^{\otimes k} \in \mathbb{F}_4^{N \times N}.$$
   Indexing rows and columns by $x, y \in \{0, 1\}^k$, we have $(\widetilde{W}_k)_{x,y} = \omega^{\langle x, y \rangle}$ where $\langle x, y \rangle = \sum_{j=1}^k x_j y_j$.

3. **Mod-$2$ lattice nuclear norm:**
   For any complex matrix $M \in \mathbb{C}^{N \times N}$ with singular values $\sigma_1(M) \ge \dots \ge \sigma_N(M) \ge 0$, let $\|M\|_* := \sum_{j=1}^N \sigma_j(M)$ denote its nuclear (Schatten-$1$) norm. Define the **mod-$2$ lattice nuclear norm** of $W_k$ by
   $$N_{\mathrm{lift}}(W_k) := \min \Bigl\{ \|\widetilde{M}\|_* \;:\; \widetilde{M} \in \mathbb{Z}[\omega]^{N \times N},\;\; \widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]} \Bigr\}.$$
   *(Finite computability: Since $\|\widetilde{M}\|_F \le \|\widetilde{M}\|_*$ and $\mathbb{Z}[\omega]$ is discrete, for any finite bound $B$ there are only finitely many matrices $\widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]}$ with $\|\widetilde{M}\|_* \le B$. Thus the minimum is always attained, and deciding $N_{\mathrm{lift}}(W_k) < B$ at any fixed $k$ is a finite search over bounded Eisenstein integer matrices.)*

## Main Conjecture Statement

> **Conjecture (`algorithmic-method-f4-lattice-nuc-r2`)**
>
> For every integer $k \ge 1$,
> $$N_{\mathrm{lift}}(W_k) \;\ge\; 2^{\frac{11}{10} k}.$$
> Equivalently, every matrix $\widetilde{M} \in \mathbb{Z}[\omega]^{2^k \times 2^k}$ congruent to $\widetilde{W}_k$ modulo $2\mathbb{Z}[\omega]$ has nuclear norm $\|\widetilde{M}\|_* \ge 2^{\frac{11}{10} k}$.

*(Calibration & stronger open frontier: By exact evaluation at $k = 1$, $N_{\mathrm{lift}}(W_1) = \sqrt{6} = 2^{\frac{1}{2}\log_2 6 \cdot 1} \approx 2^{1.29248}$, and submultiplicativity gives $N_{\mathrm{lift}}(W_k) \le (\sqrt{6})^k \approx 2^{1.29248 k}$ for all $k \ge 1$. On the lower side, an elementary determinant-Frobenius bound already proves $N_{\mathrm{lift}}(W_k) > 2^{\frac{11}{10} k}$ unconditionally for all $k = 1, \dots, 9$, so $k = 10$ ($N = 1024$) is the first non-trivial threshold. Why we fix the conservative explicit exponent $11/10$ rather than $\frac{1}{2}\log_2 6$ or Tomar's Hypothesis-F depth-2 exponent $\frac{1+\sqrt{2}}{2} \approx 1.2071$: using Alman–Guan–Padaki's (`arXiv:2211.05217`) rank-1 plus sparse decomposition of $H_k \bmod 3$ — where $H_k := \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & -1 \end{smallmatrix}\bigr)^{\otimes k}$ and $N_{\mathrm{lift}}^{\mathbb{Z}/3}(H_k) := \min\{\|\widetilde{M}\|_* : \widetilde{M} \in \mathbb{Z}^{N\times N},\ \widetilde{M} \equiv H_k \pmod 3\}$ — multi-coordinate cancellations strictly drop $N_{\mathrm{lift}}^{\mathbb{Z}/3}(H_k)$ below $(2\sqrt{2})^k$ by $k = 4$ (`52 < 64`, exponent dropping from `1.500` to `1.404` at $k = 6$). The conservative exponent $11/10$ leaves a `0.192` margin below $(\sqrt{6})^k$ and a `0.107` margin below $\frac{1+\sqrt{2}}{2}$, while unconditionally unlocking exponential Threshold Razborov–Smolensky separations without Hypothesis F. Whether the stronger bound $N_{\mathrm{lift}}(W_k) \ge N^{(1+\sqrt{2})/2}$ holds for all $k$ remains an open frontier problem.)*

## Context

In *Lower bounds for inner product and Kronecker powers: composite moduli, threshold gates, and linear circuits of every depth* (`arXiv:2612.00720v3`, Dec 2026), Tejasvi Singh Tomar reduces exponential lower bounds for arbitrary-weight constant-depth parity-threshold circuits $\mathsf{CC}^0[2] \circ \mathsf{THR}$ (computing $G_3(x,y,u) := [\langle x, y \rangle \equiv u_0 + 2u_1 \pmod 3] \in \mathsf{MOD}_3 \circ \mathsf{AND}_2[n]$) to a super-linear depth-2 linear circuit cost bound $\mathrm{cost}_{\mathbb{F}_4}(W_k) \ge 2^{(1+\delta)k}$ over $\mathbb{F}_4$. Every step of that circuit-to-matrix reduction (`Definition 2.1`, `Corollary 4.6`, `Lemma 6.3(b)`, `Lemma 6.5(b)-(c)`, `Lemma 6.6`, and `Eq. (14)` / `thr:eq-W`) is unconditional, whereas the matrix cost bound itself (`Theorem 4.5` / `Proposition 6.1(a)`) relies on **Hypothesis F** (from the Nov 2026 manuscript *Euclidean geometry in the asymptotic spectrum of tensors* proposing 2D Euclidean flats in Strassen's asymptotic tensor spectrum). Meanwhile, Ye (`arXiv:2612.05835v1`, `Proposition 10.9` and `Question 10.16`) establishes complex nuclear-norm lower bounds only for bounded-coefficient circuits over $\mathbb{C}$, noting that bounded-coefficient nuclear bounds say nothing over $\mathbb{Z}$ or finite fields $\mathbb{F}_q$.

Lifting $\mathbb{F}_4$ via $\mathbb{Z}[\omega]/2\mathbb{Z}[\omega] \cong \mathbb{F}_4$ and minimizing $\|\widetilde{M}\|_*$ over the entire congruence coset $\widetilde{W}_k + 2\mathbb{Z}[\omega]^{N \times N}$ captures arbitrary unbounded mod-$2$ cancellations and yields an unconditional characteristic-$0$ bridge bypassing Hypothesis F for $(q, p) = (3, 2)$:
1. **Lattice-Lift Dominance:** Applying the canonical section $\sigma : \mathbb{F}_4 \to \{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ entrywise to any depth-2 $\mathbb{F}_4$-decomposition $D: W_k = \sum_{i=1}^r U_i V_i^{\mathsf{T}} + Z$ produces $\widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]}$ with
   $$N_{\mathrm{lift}}(W_k) \;\le\; \|\widetilde{M}\|_* \;\le\; \sum_{i=1}^r \sqrt{\mathrm{nnz}(U_i)\,\mathrm{nnz}(V_i)} + \mathrm{nnz}(Z) \;=:\; \mathrm{cost}_{\mathbb{F}_4}(D) \;\le\; \mathrm{size}(D).$$
2. **Depth-2 $\mathbb{F}_4$ & $\mathbb{F}_2$ Cost Lower Bounds:** Conjecture `algorithmic-method-f4-lattice-nuc-r2` unconditionally implies $\mathrm{cost}_{\mathbb{F}_4}(W_k) \ge 2^{\frac{11}{10}k}$ and $\mathrm{cost}_{\mathbb{F}_2}(B'_k) \ge \frac{1}{4} 2^{\frac{11}{10}k}$ for the $\mathbb{F}_2$ realification $B'_k$ (`arXiv:2612.00720v3`, `Corollary 4.6`).
3. **Unconditional Threshold Razborov–Smolensky:** Substituting into Tomar's `Lemmas 6.3, 6.5, 6.6` and `Eq. (14)` yields $\sum_{c \neq c^*} (s_c + 1)(k + 2) \ge 2^{k/10} - 1$ and unconditionally proves
   $$\mathsf{MOD}_3 \circ \mathsf{AND}_2[n] \;\not\subseteq\; \mathsf{CC}^0[2] \circ \mathsf{THR}\bigl[2^{o(n)}\bigr]$$
   (in particular $\mathsf{MOD}_2 \circ \mathsf{THR}$ size $\ge 2^{n/20 - O(\log n)}$) with arbitrary real threshold weights.

## Known Regimes & Open Frontier

1. **Known TRUE Regimes (Unconditional Proofs & Exact Certifications):**
   - **Exact $k = 1$ evaluation:** $N_{\mathrm{lift}}(W_1) = \sqrt{6} < 2\sqrt{2} = \mathrm{cost}_{\mathbb{F}_4}(W_1)$, attained by $\widetilde{M}_1 = \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & -\omega \end{smallmatrix}\bigr)$, and $N_{\mathrm{lift}}(W_k) \le (\sqrt{6})^k$ for all $k \ge 1$.
   - **Exact $k = 2$ global minimum:** Exhaustive certification over all $512$ canonical unit lifts, $8{,}192$ $1$-nonunit lifts, and $\ge 2$-nonunit AM-GM bounds establishes $N_{\mathrm{lift}}(W_2) = 6$, strictly separating it from $\mathrm{cost}_{\mathbb{F}_4}(W_2) = 3 + 2\sqrt{6} \approx 7.89898$ (exhaustively certified across all ranks $r \ge 1$, including $1{,}523{,}200$ projective $4$-bases and $17{,}496$ rank-$1$ $3\times 4$/$4\times 3$ matrices).
   - **Unconditional base regime $k = 1, \dots, 9$:** Because $\|\widetilde{M}\|_F^2 \ge N^2$ and $|\det(\widetilde{M})| \ge 1$, an exact Vandermonde–KKT determinant-Frobenius proof proves $N_{\mathrm{lift}}(W_k) > 2^{\frac{11}{10}k}$ unconditionally for all $k \in \{1, \dots, 9\}$ (crossing below $2^{1.1k}$ at $k = 10$ where the $m = 1$ KKT floor is $T_{\min} \approx 2039.60 < 2048$).
   - **Random-matrix $\Omega(N^{3/2})$ separation:** For every $\delta \in [0, 1/2)$, at most $2^{O(N^{3/2+\delta}\log N)} = o(4^{N^2})$ matrices $M \in \mathbb{F}_4^{N \times N}$ satisfy $N_{\mathrm{lift}}(M) \le N^{1+\delta}$, separating $W_k$ ($\le N^{1.2925}$) from random matrices ($\Omega(N^{3/2})$).
   - **Larger-$k$ structural & dual certifications ($k = 3, \dots, 12$):** Exact $\mathbb{Z}[\omega]$ Faddeev–LeVerrier + Sturm root isolation and exact rational Hermitian $LDL^*$ dual certificates (including $64\times 64$ $LDL^*$ at $k=6$) confirm $\|\widetilde{M}_1^{\otimes k}\|_* = (\sqrt{6})^k$, while dot-product symmetric lifts, homotopy optimization + lattice rounding, simulated annealing non-unit lifts, and structured degree-1/degree-2/rank-1 $L + S$ coset decompositions all remain at or above $(\sqrt{6})^k$ through $k = 12$ ($N = 4096$).

2. **Nearest Known Collapse / Calibration Regimes:**
   - **Characteristic-$2$ Hadamard collapse:** For $H_k = \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & -1 \end{smallmatrix}\bigr)^{\otimes k}$, $H_k \equiv J_N \pmod 2$ drops the mod-$2$ integer lift all the way to $N_{\mathrm{lift}}^{\mathbb{Z}/2}(H_k) = \|J_N\|_* = 2^k = N$, proving the $2\mathbb{Z}[\omega]$ congruence minimization genuinely captures characteristic-$2$ cancellations.
   - **Dyadic-scale matrix consistency:** Every dyadic-scale matrix $M_{\mathrm{dyad}} = \sum_{t=0}^k M^{(t)}$ satisfies $N_{\mathrm{lift}}(M_{\mathrm{dyad}}) \le \mathrm{cost}_{\mathbb{F}_4}(M_{\mathrm{dyad}}) \le (k + 1)N = O(N \log N)$, showing $N_{\mathrm{lift}}$ does not falsely inflate easy matrices that saturate classical $\Theta(N^2/r)$ rigidity.
   - **Mod-$3$ Hadamard submultiplicativity:** Lifting Alman–Guan–Padaki's (`arXiv:2211.05217`) rank-$1$ plus sparse decomposition of $H_k \bmod 3$ gives exact integer nuclear norm $52 < 64 = (2\sqrt{2})^4$ at $k = 4$ and $344 < 512$ at $k = 6$ (exponent dropping `1.500 -> 1.404`), motivating the conservative $11/10$ threshold over $(\sqrt{6})^k$.

3. **Open Frontier & Most Likely Counterexample Mechanism:**
   Proving $N_{\mathrm{lift}}(W_k) \ge 2^{\frac{11}{10}k}$ for $k \ge 10$ ($N \ge 1024$) remains open. Any counterexample must arise at $k \ge 10$ via an unexpected multi-coordinate cancellation inside the congruence coset $\widetilde{W}_k + 2\mathbb{Z}[\omega]^{2^k \times 2^k}$ (analogous to Alman–Guan–Padaki's non-multiplicative decompositions over $\mathbb{F}_4$ or $H_k \bmod 3$ submultiplicativity, or an improved $\mathbb{F}_4$ depth-2 linear circuit of cost $< 2^{1.1k}$) driving the singular-value sum below $2^{1.1k}$ while preserving $\det(\widetilde{M}) \not\equiv 0 \pmod{2\mathbb{Z}[\omega]}$ and $|\widetilde{M}_{x,y}| \ge 1$.

## Closest Published Relatives & Falsifiability

- **Closest relatives:** Tejasvi Singh Tomar (`arXiv:2612.00720v3`, Dec 2026: reduces $\mathsf{MOD}_3 \circ \mathsf{AND}_2 \not\subseteq \mathsf{CC}^0[2] \circ \mathsf{THR}[2^{o(n)}]$ to $\mathrm{cost}_{\mathbb{F}_4}(W_k) \ge 2^{(1+\delta)k}$ assuming Hypothesis F, with no characteristic-$0$ congruence lift); Lixi Ye (`arXiv:2612.05835v1`, Dec 2026, `Proposition 10.9` & `Question 10.16`: bounds unlifted $\|\mathcal{M}\|_*$ only for bounded-coefficient $\mathbb{C}$-circuits); Alman–Guan–Padaki (`arXiv:2211.05217`, SODA 2023, `Theorem 1.5`: depth-2 upper bounds $O(2^{1.4458 k})$ over $\mathbb{F}_4$); OpenAI (`2026`, *Euclidean geometry in the asymptotic spectrum of tensors*: Hypothesis F); Alman (`arXiv:2102.11992`, STOC 2021); Forster (`2002`) / Linial–Shraibman (`2009`) / Pudlák (`2000`) / Lokam (`2009`).
- **Direct Falsification Criterion:** Exhibiting an integer $k \ge 10$ ($N = 2^k$) and a matrix $\widetilde{M} \in \mathbb{Z}[\omega]^{N \times N}$ satisfying $\widetilde{M}_{x,y} \equiv \omega^{\langle x, y \rangle} \pmod{2\mathbb{Z}[\omega]}$ for all $x, y \in \{0, 1\}^k$ such that $\|\widetilde{M}\|_* < 2^{\frac{11}{10}k}$.
