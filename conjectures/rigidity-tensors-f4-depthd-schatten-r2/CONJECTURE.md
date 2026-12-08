---
slug: rigidity-tensors-f4-depthd-schatten-r2
title: "Mod-2 Eisenstein Lattice Schatten-(2/d) Quasi-Norm Lower Bound for F_4 Kronecker Powers"
arena: rigidity-tensors
rung: Rung 2
status: promoted
updated: "2026-12-08T12:10:00Z"
links_to:
  - rigidity-tensors-disjointness-vol-r1
  - algorithmic-method-f4-lattice-nuc-r2
---

# Mod-2 Eisenstein Lattice Schatten-(2/d) Quasi-Norm Lower Bound for $\mathbb{F}_4$ Kronecker Powers (`rigidity-tensors-f4-depthd-schatten-r2`)

## Formal Definitions

1. **Eisenstein integers and $\mathbb{F}_4$ quotient:**
   Let $\omega := e^{2\pi i / 3} = -\frac{1}{2} + i\frac{\sqrt{3}}{2} \in \mathbb{C}$, so $\omega^2 + \omega + 1 = 0$, and let $\mathbb{Z}[\omega] := \{a + b\omega : a, b \in \mathbb{Z}\}$ be the ring of Eisenstein integers. Because $2$ is inert in $\mathbb{Z}[\omega]$ and $\omega^2 + \omega + 1 = 0$ mod $2\mathbb{Z}[\omega]$, the canonical quotient map
   $$\pi : \mathbb{Z}[\omega] \longrightarrow \mathbb{Z}[\omega] / 2\mathbb{Z}[\omega] \cong \mathbb{F}_4$$
   is a surjective ring homomorphism mapping $\{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ bijectively onto $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ ($\alpha^2 + \alpha + 1 = 0$). Let $\sigma : \mathbb{F}_4 \to \{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ denote the canonical section ($\sigma(0) = 0$, $\sigma(1) = 1$, $\sigma(\alpha) = \omega$, $\sigma(\alpha^2) = \omega^2$), applied entrywise to matrices.

2. **Lifted Kronecker inner-product matrices:**
   For each integer $k \ge 1$ and $N := 2^k$, define
   $$\widetilde{W}_k := \begin{pmatrix} 1 & 1 \\ 1 & \omega \end{pmatrix}^{\otimes k} \in \mathbb{Z}[\omega]^{N \times N}, \qquad W_k := \pi(\widetilde{W}_k) = \begin{pmatrix} 1 & 1 \\ 1 & \alpha \end{pmatrix}^{\otimes k} \in \mathbb{F}_4^{N \times N}.$$
   Indexing rows and columns by $x, y \in \{0, 1\}^k$, we have $(\widetilde{W}_k)_{x,y} = \omega^{\langle x, y \rangle}$ where $\langle x, y \rangle = \sum_{j=1}^k x_j y_j$.

3. **Schatten-$(2/d)$ quasi-norm and Mod-$2\mathbb{Z}[\omega]$ lattice lift:**
   For any integer $d \ge 3$ (so $p := 2/d \in (0, 2/3] \subset (0, 1)$) and any complex matrix $A \in \mathbb{C}^{N \times N}$ with singular values $\sigma_1(A) \ge \dots \ge \sigma_N(A) \ge 0$, define the $p$-th power of the Schatten-$p$ quasi-norm:
   $$\|A\|_{S_{2/d}}^{2/d} := \sum_{j=1}^N \sigma_j(A)^{2/d} = \operatorname{tr}\!\left((A^* A)^{1/d}\right).$$
   For any $M \in \mathbb{F}_4^{N \times N}$, define its **Mod-$2\mathbb{Z}[\omega]$ Eisenstein lattice Schatten-$(2/d)$ quasi-norm** as
   $$N_{\mathrm{lift}}^{(d)}(M) := \min\Bigl\{ \|\widetilde{M}\|_{S_{2/d}}^{2/d} : \widetilde{M} \in \mathbb{Z}[\omega]^{N \times N},\;\; \pi(\widetilde{M}) = M \Bigr\}.$$

4. **Finite computability (attainment of the minimum):**
   For every $M \in \mathbb{F}_4^{N \times N}$ and $d \ge 3$, the minimum in $N_{\mathrm{lift}}^{(d)}(M)$ is attained over a finite non-empty set. Indeed, $\sigma(M) \in \mathbb{Z}[\omega]^{N \times N}$ is a valid lift with $B := \|\sigma(M)\|_{S_{2/d}}^{2/d} < \infty$. For any $u = (\sigma_1^2, \dots, \sigma_N^2) \in \mathbb{R}_{\ge 0}^N$ and $d \ge 1$, the $\ell_1$-to-$\ell_{1/d}$ bound $\sum_{j=1}^N u_j = \sum_{j=1}^N (u_j^{1/d})^d \le \bigl(\sum_{j=1}^N u_j^{1/d}\bigr)^d$ implies
   $$\|\widetilde{M}\|_F^2 = \sum_{j=1}^N \sigma_j(\widetilde{M})^2 \le \left(\sum_{j=1}^N \sigma_j(\widetilde{M})^{2/d}\right)^d = \bigl(\|\widetilde{M}\|_{S_{2/d}}^{2/d}\bigr)^d.$$
   Thus any candidate lift $\widetilde{M} \equiv \sigma(M) \pmod{2\mathbb{Z}[\omega]}$ with $\|\widetilde{M}\|_{S_{2/d}}^{2/d} \le B$ lies in the Frobenius ball $\|\widetilde{M}\|_F \le B^{d/2}$. Since $\mathbb{Z}[\omega]$ is a discrete lattice in $\mathbb{C}$, the ball $\mathbb{Z}[\omega]^{N \times N} \cap \{\|\widetilde{M}\|_F \le B^{d/2}\}$ is finite, so the minimum is attained and decidable in finite time for every $(d, k)$.

---

## Conjecture

> **Conjecture (`rigidity-tensors-f4-depthd-schatten-r2`)**
>
> For every integer $d \ge 3$ and every integer $k \ge 1$ (with $N = 2^k$),
> $$N_{\mathrm{lift}}^{(d)}(W_k) \;\ge\; 2^{\bigl(1 + \frac{1}{4 d^2}\bigr) k} \;=\; N^{1 + \frac{1}{4 d^2}}.$$
> Equivalently, in exact algebraic form without fractional powers, for every integer $d \ge 3$, every $k \ge 1$, and every $\widetilde{M} \in \mathbb{Z}[\omega]^{2^k \times 2^k}$ satisfying $\widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]}$,
> $$\left(\sum_{j=1}^{2^k} \sigma_j(\widetilde{M})^{2/d}\right)^{4 d^2} \;\ge\; 2^{(4 d^2 + 1) k}.$$

---

## Context & Conditional Implications

In depth-$2$ linear circuits, the $d = 2$ specialization (`algorithmic-method-f4-lattice-nuc-r2`, which conjectures $N_{\mathrm{lift}}^{(2)}(W_k) \ge 2^{11k/10}$ for nuclear norm $p = 2/2 = 1$) gives an algebraic lattice relaxation of depth-$2$ wire count. For general depth $d \ge 3$, Tomar (arXiv:2612.00720v3, Dec 2026) introduced the $L^{1/d}$ area-decomposition cost $\operatorname{cost}_{1/d}(D)$ of rank-1 tensor decompositions and showed via path-profile grouping that any depth-$d$ linear circuit over $\mathbb{F}_4$ for $W_k$ with $s$ wires yields a decomposition of $\mathbb{F}_4$-lifts with $\operatorname{cost}_{1/d} \le 2ds(\log_2(ds) + 1)^{2d-2}$.

Combined with the Rotfel'd–McCarthy Schatten-$p$ inequality $\|A + B\|_{S_p}^p \le \|A\|_{S_p}^p + \|B\|_{S_p}^p$ for $0 < p = 2/d \le 1$, any rank-1 Eisenstein summand $u v^*$ satisfies $\|u v^*\|_{S_{2/d}}^{2/d} = (\|u\|_2 \|v\|_2)^{2/d} = (|R||C|)^{1/d}$ on unit entries, making $N_{\mathrm{lift}}^{(d)}(W_k)$ an unconditional lower bound on $\operatorname{cost}_{1/d}$ over $\mathbb{Z}[\omega]$. Consequently, `rigidity-tensors-f4-depthd-schatten-r2` implies unconditional Valiant-style super-linear wire-count lower bounds across all constant depths $d \ge 3$ and growing depths up to $O\bigl((\log N / \log\log N)^{1/3}\bigr)$ for explicit Kronecker matrices over both $\mathbb{F}_4$ and $\mathbb{F}_2$:

1. **Depth-$d$ $\mathbb{F}_4$-linear circuits for $W_k$:** for every $d \ge 3$ and $k \ge 1$ ($N = 2^k$) with $d \le N$, any depth-$d$ linear circuit over $\mathbb{F}_4$ computing $x \mapsto W_k x$ requires wire count
   $$s \;\ge\; \min\!\left\{ N^2,\;\; \frac{N^{1 + 1/(4 d^2)}}{2 d \, (4 \log_2 N)^{2d - 2}} \right\}$$
   (which is $\Omega\!\left(\frac{N^{1 + 1/(4 d^2)}}{d \, (\log N)^{2d - 2}}\right) = N^{1 + 1/(4d^2) - o(1)}$ for every fixed depth $d \ge 3$, and $N \cdot 2^{\Omega((\log N)^{1/3}(\log\log N)^{2/3})}$ up to $d = \bigl\lfloor \frac{1}{3} \bigl(\frac{\log_2 N}{\log_2\log_2 N}\bigr)^{1/3} \bigr\rfloor$ for all $k \ge 9650$).
2. **Depth-$d$ $\mathbb{F}_2$-linear circuits for the realification $B'_k$:** writing multiplication by $\alpha$ on $\mathbb{F}_4 \cong \mathbb{F}_2^2$ in the basis $\{1, \alpha\}$, the canonical $2N \times 2N$ $\mathbb{F}_2$-matrix $B'_k$ satisfies $(I_N \otimes (1, \alpha)) B'_k (I_N \otimes (1, 0)^T) = W_k$, so for $n := 2N = 2^{k+1}$ and $d \le N = n/2$, any depth-$d$ linear circuit over $\mathbb{F}_2$ for $B'_k$ likewise requires
   $$s \;\ge\; \min\!\left\{ N^2,\;\; \frac{N^{1 + 1/(4 d^2)}}{2 d \, (4 \log_2 N)^{2d - 2}} \right\}$$
   (giving $\Omega\!\left(\frac{n^{1 + 1/(4 d^2)}}{d \, (\log n)^{2d - 2}}\right) = n^{1 + 1/(4d^2) - o(1)}$ for every fixed $d \ge 3$, and $n \cdot 2^{\Omega((\log n)^{1/3}(\log\log n)^{2/3})}$ up to $d = \bigl\lfloor \frac{1}{3} \bigl(\frac{\log_2(n/2)}{\log_2\log_2(n/2)}\bigr)^{1/3} \bigr\rfloor$ for all $k \ge 9650$).
3. **Depth-$d'$ $\mathbb{F}_2$- and $\mathbb{F}_4$-linear circuits for Disjointness $R_k$, Sierpiński $Z_k$, and Möbius $Z_k^{-1}$:** for every depth $d' \ge 2$ and $k \ge 1$, the identity $W_k = D_1 P R_k D_2 R_k$ (with $D_1 = D_2 = \operatorname{diag}(1, \alpha)^{\otimes k}$) embeds two layered depth-$d'$ linear circuits for $R_k$ (or for $Z_k = Z_k^{-1} = P R_k$) into a depth-$2d'$ linear circuit over $\mathbb{F}_4$ for $W_k$. Applying the conjecture at $d = 2d' \ge 4$ yields an unconditional lower bound for all $d' \ge 2$ over $\mathbb{F}_2$ and $\mathbb{F}_4$:
   $$s \;\ge\; \min\!\left\{ \frac{N^2}{2 d'},\;\; \frac{N^{1 + 1/(16 d'^2)}}{4 d' \, (4 \log_2 N)^{4 d' - 2}} \right\}$$
   (giving $\Omega\!\left(\frac{N^{1 + 1/(16 d'^2)}}{d' \, (\log N)^{4 d' - 2}}\right) = N^{1 + 1/(16 d'^2) - o(1)}$ for every fixed $d' \ge 2$, and $N \cdot 2^{\Omega((\log N)^{1/3}(\log\log N)^{2/3})}$ up to $d' = \bigl\lfloor \frac{1}{5} \bigl(\frac{\log_2 N}{\log_2\log_2 N}\bigr)^{1/3} \bigr\rfloor$ for all $k \ge 13747$).

Notably, this removes the `Hypothesis F` circuit-entropy assumption required in Tomar (2026) and strictly strengthens `rigidity-tensors-disjointness-vol-r1` ($d'=2$ volume lower bound for $R_k$) to all depths $d' \ge 2$ over $\mathbb{F}_2$ and $\mathbb{F}_4$.

---

## Known Regimes & Calibrations

1. **Exact $k = 1$ solution for all $d \ge 2$:**
   In the $k = 1$ congruence coset $\widetilde{W}_1 + 2\mathbb{Z}[\omega]^{2 \times 2}$, the Frobenius-minimal unit-determinant lift $\widetilde{M}_1 := \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & -\omega \end{smallmatrix}\bigr)$ satisfies $|\det \widetilde{M}_1| = |-\omega - 1| = |\omega^2| = 1$ and has singular values $\sigma_{1,2}(\widetilde{M}_1) = \sqrt{2 \pm \sqrt{3}}$ (whereas $\widetilde{W}_1$ itself has $|\det \widetilde{W}_1| = \sqrt{3}$ and singular values $\sqrt{3}, 1$). Since every lift $\widetilde{M} \equiv \widetilde{W}_1 \pmod{2\mathbb{Z}[\omega]}$ satisfies $\|\widetilde{M}\|_F^2 \ge 4$ and $|\det \widetilde{M}|^2 \ge 1$, monotonicity of $s_1^{1/d} + s_2^{1/d}$ in both Frobenius norm and determinant proves analytically for all $d \ge 2$:
   $$N_{\mathrm{lift}}^{(d)}(W_1) = (2 + \sqrt{3})^{1/d} + (2 - \sqrt{3})^{1/d} = 2 \cosh\!\left(\frac{\ln(2 + \sqrt{3})}{d}\right) > 2^{1 + \frac{1}{4 d^2}}.$$
   At small depths, $N_{\mathrm{lift}}^{(3)}(W_1) \approx 2.19582 > 2.03888$, $N_{\mathrm{lift}}^{(4)}(W_1) \approx 2.10938 > 2.02178$, and $N_{\mathrm{lift}}^{(5)}(W_1) \approx 2.06978 > 2.01391$; as $d \to \infty$, $\frac{\log_2(N_{\mathrm{lift}}^{(d)}(W_1)) - 1}{1/(4d^2)} \to \frac{2 (\ln(2+\sqrt{3}))^2}{\ln 2} \approx 5.0044$.

2. **Exact $k = 2$ global minimum across all $d \in \{3, 4, 5\}$ and continuous `Det-Frob` thresholds:**
   - At $k = 2$, exhaustive certification over all $512$ canonical unit-entry lifts ($\|\widetilde{M}\|_F^2 = 16$), all $8{,}192$ single non-unit lifts ($\|\widetilde{M}\|_F^2 = 18$), and all $61{,}440$ two-non-unit lifts ($\|\widetilde{M}\|_F^2 = 20$) paired with the continuous determinant-Frobenius KKT bound for $\|\widetilde{M}\|_F^2 \ge 22$ (`4.89502 > 4.82164` at $d=3$, `4.46700 > 4.44949` at $d=4$, `4.28646 > 4.28398` at $d=5$; already at $\|\widetilde{M}\|_F^2 \ge 20$ for $d=3$ with `4.82697 > 4.82164`) unconditionally proves the exact global minimum $N_{\mathrm{lift}}^{(d)}(W_2) = N_{\mathrm{lift}}^{(d)}(W_1)^2$ for **all $d \in \{3, 4, 5\}$**: `4.82164 > 4.15704` ($d=3$), `4.44949 > 4.08759` ($d=4$), and `4.28398 > 4.05584` ($d=5$).
   - Because $|\det \widetilde{M}| \ge 1$ in $\mathbb{Z}[\omega]$ (using $\det \widetilde{W}_k \equiv \omega^{k 2^k} \not\equiv 0 \pmod{2\mathbb{Z}[\omega]}$), the KKT floor for minimizing $\sum_{j=1}^N \lambda_j^{1/d}$ subject to $\prod_{j=1}^N \lambda_j \ge 1$ and $\sum_{j=1}^N \lambda_j \ge N^2$ holds unconditionally uniformly in $d \ge 3$ for $k \in \{1, 2, 3, 4\}$, and certifies the conjecture at $d = 3$ through $k \le 7$, at $d = 4$ through $k \le 6$, and at $d = 5$ through $k \le 5$. The first dimensions where continuous `Det-Frob` drops below $2^{(1 + 1/(4d^2))k}$ are $k_0(3) = 8$ ($N = 256$), $k_0(4) = 7$ ($N = 128$), and $k_0(5) = 6$ ($N = 64$).

3. **Comparison with Kronecker, `Hypothesis F`, and Butterfly exponents:**
   - The optimal Kronecker product lift $\widetilde{M}_1^{\otimes k} = \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & -\omega \end{smallmatrix}\bigr)^{\otimes k}$ achieves $\|\widetilde{M}_1^{\otimes k}\|_{S_{2/d}}^{2/d} = 2^{\alpha_{\mathrm{Kron}}(d) k}$ with
     $$\alpha_{\mathrm{Kron}}(d) = \log_2\!\left((2+\sqrt{3})^{1/d} + (2-\sqrt{3})^{1/d}\right) = 1 + \frac{(\ln(2+\sqrt{3}))^2}{2 \ln 2} \frac{1}{d^2} + O\!\left(\frac{1}{d^4}\right) \approx 1 + \frac{1.251089}{d^2}.$$
   - Tomar's conditional depth-$d$ `Hypothesis F` circuit exponent $E_d$ satisfies $E_3 \approx 1.07869$, $E_4 \approx 1.04057$, $E_5 \approx 1.02462$, asymptotically $1 + \frac{1}{2d(d-1)} + O(d^{-3})$.
   - Yates/butterfly depth-$d$ linear circuits achieve size $O(d N^{1 + 1/d})$.
   - For all $d \ge 3$, $1 + \frac{1}{4d^2} < E_d < \alpha_{\mathrm{Kron}}(d) < 1 + \frac{1}{d}$: e.g., at $d = 3$, $1.02778 < 1.07869 < 1.13476 < 1.33333$; at $d = 4$, $1.01563 < 1.04057 < 1.07682 < 1.25000$; at $d = 5$, $1.01000 < 1.02462 < 1.04948 < 1.20000$.

4. **Structural separations (`O(N)` dyadic matrices, characteristic-2 collapse, random matrices, and `AGP23` contrast):**
   - **Random matrices:** a lattice counting argument shows that for every fixed $d \ge 3$ and $\delta \in [0, 1/d)$, at most $2^{O(d N^{2 - 1/d + \delta} \log N)} = o(4^{N^2})$ matrices in $\mathbb{F}_4^{N \times N}$ satisfy $N_{\mathrm{lift}}^{(d)}(M) \le N^{1+\delta}$, so generic $\mathbb{F}_4$-matrices have $N_{\mathrm{lift}}^{(d)}(M) = \Omega(N^{1 + 1/d - o(1)})$.
   - **Dyadic-scale $O(N)$ family:** block-structured dyadic shift/Hadamard matrices admitting a $2$-sparse depth-$1$ decomposition over scales $2^t \times 2^t$ ($0 \le t \le k$) satisfy $N_{\mathrm{lift}}^{(d)}(M_{\mathrm{dyad}}) \le N / (1 - 2^{2/d - 1}) < 4.85\, N$ for all $d \ge 3$, showing the exponent $1 + \Omega(1/d^2)$ genuinely distinguishes $W_k$ from dyadic-scale decompositions.
   - **Characteristic-2 collapse:** the real Hadamard matrix $H_k \bmod 2$ reduces to the all-ones matrix $J_N$, whose minimal $\mathbb{Z}$-lift gives $N_{\mathrm{lift}}^{(d), \mathbb{Z}/2}(H_k) = N^{2/d} = o(N)$ for all $d \ge 3$; passing to $\mathbb{F}_4 \cong \mathbb{Z}[\omega]/2\mathbb{Z}[\omega]$ defeats this rank-1 collapse.
   - **Characteristic-3 `AGP23` contrast:** Alman, Guan, and Padaki (2023) observed that $H_k \bmod 3$ admits rank-1 congruence perturbations beating multiplicativity in $\mathbb{Z}$; in Schatten-$(2/d)$ quasi-norm, the `AGP23` $\pm 1 \mapsto \mp 2$ perturbation drops $H_4$ from $40.32$ to $30.95$ ($d=3$) and $32.00$ to $25.24$ ($d=4$), and drops $H_6$ from $256.00$ to $177.63$ ($d=3$) and $181.02$ to $134.36$ ($d=4$). On $W_4$ and $W_6$, by contrast, the uniform coset flip `AGP(1, -\omega, -\omega^2)` gives `32.3592` ($k=4, d=3$) and `192.8417` ($k=6, d=3$), coset rounding of $1 \cdot J_N$ gives `28.1855` ($k=4, d=3$) and `158.6146` ($k=6, d=3$), and optimal $\mathbb{Z}/3$ rank-1 sign-flip alignment ($160/256$ entries on $W_4$ and $2240/4096$ entries on $W_6$, keeping aligned entries as $+W_k[x,y]$ and flipping unaligned entries to $-W_k[x,y]$) stays at or above the Kronecker value (gauge-equivalent to $\widetilde{M}_1^{\otimes 4}$ at `23.2482` for $k=4, d=3$, and strictly above at `149.2810 > 112.0945` for $k=6, d=3$).

---

## Closest Published Relatives

- **Tomar (Dec 2026), arXiv:2612.00720v3:** establishes the depth-$d$ path-profile bound $\operatorname{cost}_{1/d}(D) \le 2ds(\log_2(ds)+1)^{2d-2}$ over $\mathbb{F}_4$, `Corollary 4.6` ($\mathbb{F}_2$-realification $B'_k$), and `Lemma 4.11` / `Theorem 4.12` ($W_k = D_1 P R_k D_2 R_k$ for $R_k, Z_k, Z_k^{-1}$), conditional on `Hypothesis F` ($E_d \sim 1 + \frac{1}{2d(d-1)}$).
- **`algorithmic-method-f4-lattice-nuc-r2`:** the $d = 2$ nuclear-norm ($p = 1$) counterpart conjecturing $N_{\mathrm{lift}}^{(2)}(W_k) \ge 2^{11k/10}$.
- **`rigidity-tensors-disjointness-vol-r1`:** the $d' = 2$ depth-$2$ $\mathbb{F}_2$-circuit lower bound for Disjointness $R_k$ via matrix volume.
- **Alman (2021) & Alman–Guan–Padaki (2023, arXiv:2211.05217):** prove small-constant rank/rigidity upper bounds and non-multiplicativity of $\mathbb{Z}/3$-lifts of Hadamard matrices, establishing the barriers that any $\mathbb{F}_4$-lattice norm must respect.

---

## Direct Falsification Criterion

Any explicit integer pair $(d, k)$ with $d \ge 3$, $k \ge 1$ and any explicit Eisenstein integer matrix $\widetilde{M} \in \mathbb{Z}[\omega]^{2^k \times 2^k}$ satisfying $\widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]}$ and
$$\sum_{j=1}^{2^k} \sigma_j(\widetilde{M})^{2/d} \;<\; 2^{\bigl(1 + \frac{1}{4 d^2}\bigr) k}$$
immediately falsifies this conjecture. Equivalently, falsification reduces to checking an exact integer polynomial inequality in the eigenvalues of the integer Hermitian matrix $\widetilde{M}^* \widetilde{M}$.
