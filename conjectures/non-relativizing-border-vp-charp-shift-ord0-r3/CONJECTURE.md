---
slug: non-relativizing-border-vp-charp-shift-ord0-r3
title: "Characteristic-p Multiplicative-Shift Vanishing Order Bound for Unbounded-Internal-Degree Border Arithmetic Circuits"
arena: non-relativizing
rung: Rung 3
status: promoted
updated: "2026-12-29T02:00:00Z"
links_to:
  - non-relativizing-vp-charp-shift-ord0-r3
  - non-relativizing-vp-logseries-ord0-r3
---

# Characteristic-$p$ Multiplicative-Shift Vanishing Order Bound for Unbounded-Internal-Degree Border Arithmetic Circuits

## 1. Formal Statement

Fix any prime $p \ge 2$, let $u$ be an indeterminate over $\mathbb{F}_p$, and let $K := \overline{\mathbb{F}_p(u)}$ be an algebraic closure of $\mathbb{F}_p(u)$. Equip the formal power series ring $K[[z]]$ with the $K$-algebra automorphism $\sigma : K[[z]] \to K[[z]]$ defined by $(\sigma g)(z) := g(u z)$ (fixing $K$ pointwise).

1. **Characteristic-$p$ $u$-shift power series:** For each integer $i \ge 1$, define
   $$P_i(z) \;:=\; \sum_{k=1}^{\infty} \frac{(1+u)^{i(k-1)}}{u^k - 1} z^k \;\in\; \mathbb{F}_p(u)[[z]] \;\subseteq\; K[[z]].$$
   Since $u$ is transcendental over $\mathbb{F}_p$, $u^k - 1 \neq 0$ in $\mathbb{F}_p[u]$ for every $k \ge 1$, so every $P_i(z)$ is well-defined in every prime characteristic $p \ge 2$ (including $p = 2$) and satisfies
   $$(\sigma - 1) P_i(z) \;=\; \frac{z}{1 - (1+u)^i z}.$$
   For any non-zero formal power series $F(z) = \sum_{k=0}^{\infty} c_k z^k \in K[[z]] \setminus \{0\}$, write
   $$\operatorname{ord}_z(F) \;:=\; \min\{\, k \in \mathbb{Z}_{\ge 0} : c_k \neq 0 \,\}.$$

2. **Multiplication-counted circuits $\mathcal{C}_\times(n, s; R)$ (unbounded internal degree):** For any commutative ring $R$ and integers $n \ge 1$, $s \ge 0$, an **$n$-variate multiplication-counted arithmetic circuit** $C$ over $R$ with $s$ multiplication gates is a straight-line sequence of $s$ multiplication gates $g_1, \dots, g_s$ (empty when $s = 0$) together with an output affine-linear form $L_{\mathrm{out}}$, where each gate computes $g_m = L_{m,1} \cdot L_{m,2}$ ($1 \le m \le s$) and each $L_{m,1}, L_{m,2}$ (respectively $L_{\mathrm{out}}$) is an explicit $R$-linear combination of $\{1, x_1, \dots, x_n, g_1, \dots, g_{m-1}\}$ (respectively $\{1, x_1, \dots, x_n, g_1, \dots, g_s\}$), with **no cap on the intermediate syntactic formal $x$-degree** (which may reach $2^s$). Let $\mathcal{C}_\times(n, s; R) \subset R[x_1, \dots, x_n] \setminus \{0\}$ denote the set of all non-zero polynomials computable by such a circuit with at most $s$ multiplication gates (note that $\mathcal{C}_\times(n, s; K) \cup \{0\} \subseteq K[x_1, \dots, x_n]_{\le 2^s}$).

3. **Unbounded-internal-degree border class $\overline{\mathcal{C}_\times(n, s; K)}_d$:** For integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, define
   $$\overline{\mathcal{C}_\times(n, s; K)}_d \;:=\; \overline{\mathcal{C}_\times(n, s; K)}^{\mathrm{Zar}} \cap \bigl(K[x_1, \dots, x_n]_{\le d} \setminus \{0\}\bigr),$$
   where the Zariski closure is taken in the finite-dimensional affine space $K[x_1, \dots, x_n]_{\le 2^s}$. (Equivalently, over the algebraically closed field $K$, a non-zero $f \in K[x_1, \dots, x_n]_{\le d}$ lies in $\overline{\mathcal{C}_\times(n, s; K)}_d$ if and only if there exist $M \in \mathbb{Z}_{\ge 0}$, $F_\varepsilon \in \mathcal{C}_\times(n, s; K[\varepsilon])$, and $Q \in K[\varepsilon][x_1, \dots, x_n]$ such that $F_\varepsilon(x) = \varepsilon^M f(x) + \varepsilon^{M+1} Q(x, \varepsilon)$ — and equivalently if and only if $f$ admits a $K(\varepsilon)$- or $K((\varepsilon))$-border circuit with $\le s$ multiplication gates computing $f(x) + \varepsilon Q(x, \varepsilon)$ with $Q \in K[\varepsilon]_{(\varepsilon)}[x]$ or $K[[\varepsilon]][x]$.)

4. **Well-definedness:** By the characteristic-$p$ algebraic independence theorem ([`non-relativizing-vp-charp-shift-ord0-r3`](../non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md)), for every prime $p \ge 2$ and every $n \ge 1$, the series $P_1(z), \dots, P_n(z)$ are algebraically independent over $\overline{\mathbb{F}(u)}(z)$ for every field $\mathbb{F}$ of characteristic $p$. Hence every $f \in K[x_1, \dots, x_n] \setminus \{0\}$ satisfies $f(P_1(z), \dots, P_n(z)) \neq 0$, so $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) < \infty$ is always well-defined.

> **Conjecture (`non-relativizing-border-vp-charp-shift-ord0-r3`).**
> For every prime $p \ge 2$, all integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, and every non-zero border polynomial
> $$f \;\in\; \overline{\mathcal{C}_\times\bigl(n, s; \overline{\mathbb{F}_p(u)}\bigr)}_d,$$
> $$\operatorname{ord}_z\bigl(f(P_1(z), \dots, P_n(z))\bigr) \;\le\; n(s+1)^2 d.$$

*(Equivalent arbitrary-field form.)* Because every $P_i(z)$ has coefficients in $\mathbb{F}_p(u)$, the equivalence with $K[\varepsilon]$-border circuits and Hilbert's Weak Nullstellensatz over $K = \overline{\mathbb{F}_p(u)}$ imply that the conjecture above is logically equivalent to requiring $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) \le n(s+1)^2 d$ for **every** field $\mathbb{F}$ of characteristic $p$ and every $f \in \overline{\mathcal{C}_\times(n, s; \overline{\mathbb{F}(u)})}_d$ (in particular, all $f \in \overline{\mathcal{C}_\times(n, s; \overline{\mathbb{F}}_p)}_d$).

---

## 2. Context & Conditional Complexity Implications

The chain of inclusions over $K = \overline{\mathbb{F}_p(u)}$ is
$$\mathcal{C}_\times(n, s, d; K) \;\subseteq\; \overline{\mathcal{C}_\times(n, s, d; K)}^{\mathrm{Zar}} \setminus \{0\} \;\subseteq\; \overline{\mathcal{C}_\times(n, s; K)}_d \;\subseteq\; \overline{\mathcal{C}_\times\Bigl(n, s\binom{d}{2}, d; K\Bigr)}^{\mathrm{Zar}} \setminus \{0\},$$
where $\mathcal{C}_\times(n, s, d; K)$ is the exact syntactic-degree-$\le d$ class of [`non-relativizing-vp-charp-shift-ord0-r3`](../non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md) (which extends [`non-relativizing-vp-logseries-ord0-r3`](../non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md) into characteristic $p \ge 2$), and the rightmost inclusion follows from division-free Strassen homogenization over $K[\varepsilon]$.

1. **Even fixed-degree border closure is NOT implied by the non-border conjecture**: A polynomial map's image can avoid a closed linear subspace $V_B \setminus \{0\}$ while its Zariski closure meets $V_B \setminus \{0\}$ (e.g., $\Phi(a, b) = (ab, ab^2, a^2)$ avoids $\{x = z = 0\} \setminus \{0\}$, yet $\Phi(\varepsilon^2, \varepsilon^{-1}) \to (0, 1, 0)$). Moreover, $\mathcal{C}_\times(6, 4, 3; K) \subsetneq \overline{\mathcal{C}_\times(6, 4, 3; K)}^{\mathrm{Zar}} \setminus \{0\}$ unconditionally in every characteristic $p \ge 2$ (witnessed by Strassen's $W = x_1 y_1 z_2 + x_1 y_2 z_1 + x_2 y_1 z_1$).
2. **Unbounded internal degree avoids exponential blowup and the $O(d^2)$ homogenization penalty**: Applying [`non-relativizing-vp-charp-shift-ord0-r3`](../non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md) directly to an approximant $F_\varepsilon \in \mathcal{C}_\times(n, s; K[\varepsilon])$ over $K(\varepsilon)$ yields only $n(s+1)^2 2^s$ (exponential in $s$; ratio $349{,}525\times$ already at $n = 6, s = 20, d = 3$). Formulating directly on $\overline{\mathcal{C}_\times(n, s; K)}_d$ without Strassen homogenization saves a factor of $\Theta(d^4)$ in $B$ and $\Theta(d^{12})$ in hitting-set size (reducing $|\mathcal{H}_{n, s, d; q}|$ from $\Theta(n^3 s^6 d^{16})$ to $\Theta(n^3 s^6 d^4)$ for fixed $n$ and $s \ge 1$), sharpening the `[HS80]` $2^{\lfloor \sqrt{m} \rfloor}$ explicit lower-bound threshold from $m \ge 241$ to $m \ge 113$ and reaching $2^{\lfloor m/7 \rfloor}$ ($m \ge 484$).

Assuming this conjecture, for every prime power $q = p^r$:
1. **Deterministic $\mathsf{P}$ & $O(\log S + \log q)$-Space Hitting Sets for $\overline{\mathsf{VP}}_{\overline{\mathbb{F}}_p}$ (closing the hitting-set GCT chasm)**: Setting $B := n(s+1)^2 d$, $D_u := \frac{B(B+1)}{2} + (n-1)B$, and $m := \lceil \log_q(B^2 + nB + 1) \rceil$, the explicit hitting set $\mathcal{H}_{n, s, d; q} \subset \mathbb{F}_{q^m}^n$ of size $(D_u + 1)(B d + 1) = O(n^3 (s+1)^6 d^4)$ (with exact cyclotomic denominator clearing $\widehat{\Delta}_B(u) := \prod_{1 \le e \le B,\, p \nmid e} \Phi_e(u)^{\lfloor B/e \rfloor}$) hits **every** non-zero $f \in \overline{\mathcal{C}_\times(n, s; \overline{\mathbb{F}}_p)}_d$ uniformly across all extension degrees of $f$'s coefficients, all approximation orders $M$, and all internal formal degrees up to $2^s$. It is constructible in deterministic $\operatorname{poly}(n, s, d, \log q)$ time (closing the $\overline{\mathsf{VP}}$ hitting-set construction chasm from $\mathsf{FP}^{\mathsf{CH}}$ in `arXiv:2610.42138v2` / `ECCC TR26-299` Cor. 1.7(iii) down to $\mathsf{P}$, over every $\mathbb{F}_q$) with $O(\log(nsd) + \log q)$ coordinate-streaming space ($O(\log S)$ for fixed $q$).
2. **Self-Contained `[HS80]` Explicit Lower Bounds Against $\overline{\mathsf{VP}}(\overline{\mathbb{F}}_p)$**: For every prime $p \ge 2$, explicit multilinear families $f_m \in \mathbb{F}_p[x_1, \dots, x_m]$ whose individual coefficient queries and non-zero colexicographic support prefix $\{A_0, \dots, A_k\}$ ($k \le M = 2^{O(\sqrt{m})}$) are computable in $\mathsf{DTIME}(2^{O(\sqrt{m})}) \cap \mathsf{DSPACE}(O(m))$ (while streaming the full $2^m$-length vector runs in $\mathsf{DSPACE}(O(m))$ and time $2^{m + O(\sqrt{m})}$) beat all border circuits over $\overline{\mathbb{F}}_p$ with $\le 2^{\lfloor \sqrt{m} \rfloor}$ multiplication gates ($m \ge 113$), and in $\mathsf{DSPACE}(O(m^2))$ beat $2^{\lfloor m/7 \rfloor}$ ($m \ge 484$), $2^{\lfloor m/8 \rfloor}$ ($m \ge 242$), and $2^{\lfloor m/10 \rfloor}$ ($m \ge 133$), yielding $\mathsf{VPSPACE}_{\mathbb{F}_q, b} \not\subseteq \overline{\mathsf{VP}}(\overline{\mathbb{F}}_p)$ and (via `[BDS24]` + `TR26-207` Thm. 2 & Rem. 10) $\mathsf{TP}_{\mathbb{F}_q} \notin \mathsf{VP}_\varepsilon(\mathbb{F}_q)$.
3. **Self-Contained Exact-Circuit Separations**: Because $\mathcal{C}_\times(n, s, d; K) \subseteq \overline{\mathcal{C}_\times(n, s; K)}_d$, the conjecture implies [`non-relativizing-vp-charp-shift-ord0-r3`](../non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md) and yields `[CIKK15]` $\mathrm{ml\text{-}NE}_{\mathbb{F}_q} \not\subseteq \mathsf{ASizeDegPow}_{\mathbb{F}_q}[\mathrm{superpoly}_c]$, `[CGM26]` $\mathsf{NE} \not\subseteq \mathsf{SIZE}[2^n/(2n)] \lor \mathsf{VP}_{\mathbb{F}_q} \neq \mathsf{VNP}_{\mathbb{F}_q}$ (and for $q = p$, the **disjunction** $\mathsf{NE} \not\subseteq \mathsf{SIZE}[2^n/(2n)] \lor \mathsf{VP}_{\mathbb{Z}} \neq \mathsf{VNP}_{\mathbb{Z}}$; separately, `[CGM26]`'s $\mathsf{PIT}_{\mathbb{Z}} \in \mathsf{NP}$ win-win yields $\mathsf{VP}_{\mathbb{Z}} \neq \mathsf{VNP}_{\mathbb{Z}}$ or $\mathsf{FNP}$-constructible constant-degree polynomials of maximum circuit complexity, with Theorem 1's uniformity in $\log p$ handling $\operatorname{poly}(n)$-bit primes), `TR26-207` $\widehat{\mathrm{TQBF}}_{\mathbb{F}_q} \in \mathsf{VP}_{\mathbb{F}_q} \implies \mathsf{PSPACE} = \mathsf{NP} = \mathsf{coNP}$, and $\mathsf{TP}_{\mathbb{F}_q} \notin \mathsf{VP}(\overline{\mathbb{F}}_p)$. *(No claim is made for unconditional $\mathsf{VP}_{\mathbb{Z}} \neq \mathsf{VNP}_{\mathbb{Z}}$, $\overline{\mathsf{VP}}_{\mathbb{F}_q} \neq \mathsf{VNP}_{\mathbb{F}_q}$, $\mathrm{ml\text{-}NE}_{\mathbb{F}_q} \not\subseteq \overline{\mathsf{VP}}_{\mathbb{F}_q}$, or $\mathsf{TP}_{\mathbb{F}_q} \notin \overline{\mathsf{VP}}(\overline{\mathbb{F}}_p)$.)*

---

## 3. Known Regimes, Calibration & Open Frontier

1. **Proved base cases & structural properties (every prime $p \ge 2$):**
   - **$s = 0$ (all $n \ge 1, d \ge 1$):** $\overline{\mathcal{C}_\times(n, 0; K)}_d = K[x_1, \dots, x_n]_{\le 1} \setminus \{0\}$; the exact Vandermonde determinant of $[[z^k]P_i(z)]_{1 \le k, i \le n}$ proves $\operatorname{ord}_z(f(P)) \le n \le n(0+1)^2 d$ (tight at $d = 1$ via $\ell_{*,n}$).
   - **$n = 1$ (all $s \ge 0, d \ge 1$):** $\operatorname{ord}_z(f(P_1)) = \operatorname{ord}_{x_1}(f) \le d \le (s+1)^2 d$, tight **only** at $(n, s, d) = (1, 0, 1)$ via $x_1$ (for $d \ge 2$, $x_1^d$ requires $s \ge 1$, giving strict inequality $d < (s+1)^2 d$).
   - **$d = 1$ (all $n \ge 1, s \ge 0$):** $\overline{\mathcal{C}_\times(n, s; K)}_1 = K[x_1, \dots, x_n]_{\le 1} \setminus \{0\}$, so $\operatorname{ord}_z(f(P)) \le n \le n(s+1)^2$ (tight at $s = 0$ via $\ell_{*,n}$).
   - **$s = 1$ Zariski closedness:** $\mathcal{C}_\times(n, 1; K) \cup \{0\} = \{L_1 L_2 + L_0 : L_0, L_1, L_2 \in K[x]_{\le 1}\}$ is Zariski-closed in $K[x]_{\le 2}$ in every characteristic $p \ge 2$.
   - **Krull/affine dimension dominance ($d \ge 2$):** $\dim \overline{\mathcal{C}_\times(n, s; K)} \le 2ns + s^2 - 2s + n + 1$ (projective $2ns + s^2 - 2s + n$), strictly below $n(s+1)^2 d$ for all $d \ge 2$ (affine equality only at $(1, 0, 2)$).
2. **Unconditionally refuted tighter bounds (every prime $p \ge 2$):**
   - **$n s^2 d$:** Refuted at $(n, s, d) = (2, 1, 2)$ over $K = \overline{\mathbb{F}_p(u)}$ ($\operatorname{ord}_z = 5 > 4$).
   - **$d$-independent parameter bounds:** Refuted via $\ell_{*,n}^{p^k}$ ($\operatorname{ord}_z = n d = n p^k$; at $p = 2, (2, 4, 16)$, $\operatorname{ord}_z = 32 > 27$).
   - **Linear-in-$s$ bounds $n(s+1)d$:** Refuted for all $n \ge 87$ via dense degree-$4$ subspace powering ($\binom{87+4}{4} = 2{,}672{,}670$, projective $2{,}672{,}669 > 2{,}664{,}636$).
3. **Exact computational survival:** Across `275` exact $\mathbb{F}_p(u)$ and Rabin-verified $\mathbb{F}_{p^m}$ checks (including $s=0, n=1, d=1, s=1$ boundaries, simulated canonical border tensors $W, W^{\otimes 2}, W^{\otimes 3}$, Bini $5$-product partial $2\times 2$ MM, Schönhage, smoothable $P_{2,2}$, border Waring up to $d=6$, high-order $\varepsilon$-degenerations up to $M = 16$, $2^s \to 2$ cancellations, Frobenius/inseparable limits, Kumar $\overline{\Sigma^{[2]}\Pi\Sigma}$, exact $\mathbb{F}_p(u)$ $u$-dependent $K[\varepsilon]$ degenerations, and canonical $\mathcal{H}_{2,1,2;q}$ tests including $\mathbb{F}_{q^{m+1}}$ extension witnesses), zero violations occurred (`max ratio = 1.0000` at $s = 0, d = 1$; `0.3125 = 5/16` for $s \ge 1$).
4. **Main open counterexample mechanisms:** (1) **Case B (Strassen homogenization gap):** an unbounded-internal-degree $2^s \to d$ degeneration beating $n(s+1)^2 d$ while obeying $n(s\binom{d}{2}+1)^2 d$; (2) **Case A (fixed-degree border jump):** a degeneration inside $\overline{\mathcal{C}_\times(n, s, d; K)}$ driving $\operatorname{ord}_z > n(s+1)^2 d$ even if exact $\mathcal{C}_\times(n, s, d; K)$ obeys the bound; or (3) high-order ($M \gg 4$) $u$-dependent $K[\varepsilon]$ degenerations with large internal degree ($2^s \gg d$) and algebraic-extension coefficients in $\overline{\mathbb{F}_p(u)}$.

---

## References

- `[BDS24]`: C. S. Bhargav, Prateek Dwivedi, and Nitin Saxena (2024), *Learning the Coefficients: A Presentable Version of Border Complexity and Applications to Circuit Factoring*, STOC 2024, pp. 129–139.
- `[CGM26]`: Nikolai Chukhin, Karthik Gajulapalli, Alexander Golovnev, and Ivan Mihajlin (2026), *A Little Derandomization Goes a Long Way: Unconditional Circuit Lower Bounds using Low-Degree PIT*, `arXiv:2611.07972v1`.
- `[CIKK15]`: Marco L. Carmosino, Russell Impagliazzo, Valentine Kabanets, and Antonina Kolokolova (2015), *Tighter Connections between Derandomization and Circuit Lower Bounds*, LIPIcs APPROX/RANDOM 2015, pp. 645–658.
- `[DDS21]`: Pranjal Dutta, Prateek Dwivedi, and Nitin Saxena (2021), *Demystifying the Border of Depth-3 Algebraic Circuits*, FOCS 2021 (and SICOMP).
- `[GSS19]`: Zeyu Guo, Nitin Saxena, and Amit Sinhababu (2019), *Algebraic Dependencies and PSPACE Algorithms in Approximative Complexity over Any Field*, Theory of Computing 15(16), 1–30 (prelim. CCC 2018; ECCC TR18-019).
- `[HS80]`: Joos Heintz and Claus-Peter Schnorr (1980), *Testing polynomials which are easy to compute*, STOC 1980, pp. 262–272.
- `[Mul17]`: Ketan D. Mulmuley (2017), *Geometric Complexity Theory V: Efficient Algorithms for Noether Normalization*, J. AMS 30(1), 225–309.
- `arXiv:2610.00644v1`: N. Balaji, M. Shirmohammadi, S. Tavenas, and J. Worrell (2026), *Approximate Polynomial Satisfiability is in the Counting Hierarchy*.
- `arXiv:2610.42138v2` / `ECCC TR26-299`: S. Agarwal, A. Hari, A. Pandey, and H. Shukla (2026), *Approximate Polynomial Satisfiability and Integral Closure Membership in the Counting Hierarchy*.
- `ECCC TR26-207` / `LIPIcs.ISAAC.2026.17`: Marco Carmosino, Nikhil Gupta, and Ilya Volkovich (2026), *Towards an Interesting VPSPACE-Complete Problem*, ISAAC 2026, Article 17.
