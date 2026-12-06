---
slug: non-relativizing-abp-logseries-ord0-r2
title: Quadratic-in-Width Logarithmic Power-Series Vanishing Order Bound for Commutative Algebraic Branching Programs
arena: non-relativizing
rung: Rung 2
status: promoted
updated: "2026-12-06T09:05:12Z"
---

# Quadratic-in-Width Logarithmic Power-Series Vanishing Order Bound for Commutative Algebraic Branching Programs

## 1. Formal Statement

For each integer $i \ge 1$, define the formal logarithmic power series
$$P_i(t) := -\ln(1 - i t) = \sum_{k=1}^{\infty} \frac{i^k}{k} t^k \in \mathbb{Q}[[t]],$$
and for any nonzero formal power series $g(t) = \sum_{k \ge 0} c_k t^k \in \mathbb{C}[[t]] \setminus \{0\}$, let $\operatorname{ord}_0(g) := \min\{k \ge 0 : c_k \neq 0\}$ denote its vanishing order at $t = 0$.

For positive integers $n, w, d \ge 1$, define the class $\mathrm{ABP}(n, w, d; \mathbb{C}) \subseteq \mathbb{C}[x_1, \dots, x_n]_{\le d}$ of commutative layered algebraic branching programs (ABPs) of width $w$ and length $d$ over $\mathbb{C}$ to be the set of all polynomials expressible as
$$f(x_1, \dots, x_n) = u^{\top} M^{(1)}(x) M^{(2)}(x) \cdots M^{(d)}(x) v,$$
where $u, v \in \mathbb{C}^w$ and each matrix $M^{(k)}(x) = A_0^{(k)} + \sum_{i=1}^n x_i A_i^{(k)} \in \bigl(\mathbb{C}[x_1, \dots, x_n]_{\le 1}\bigr)^{w \times w}$ has affine-linear entries in $x_1, \dots, x_n$. Note that $P_1, \dots, P_n$ are algebraically independent over $\mathbb{C}$ (analytic continuation around the branch point $t = 1/j$ shifts $P_j \mapsto P_j \pm 2\pi\sqrt{-1}$ while fixing $P_\ell$ for $\ell \neq j$), so $f \neq 0 \implies f(P_1, \dots, P_n) \neq 0$ in $\mathbb{C}[[t]]$ and $\operatorname{ord}_0(f(P_1, \dots, P_n))$ is well-defined.

> **Conjecture (Quadratic-in-Width Logarithmic Vanishing Order Bound for Commutative ABPs).**  
> *For all integers $n, w, d \ge 1$ and every nonzero polynomial $f \in \mathrm{ABP}(n, w, d; \mathbb{C}) \setminus \{0\}$,*
> $$\operatorname{ord}_0\bigl(f(P_1(t), \dots, P_n(t))\bigr) \;\le\; n w^2 d.$$

**Immediate Unlayered DAG Corollary.** Every unlayered DAG algebraic branching program with $s$ vertices (including source and sink), affine-linear edge weights in $\mathbb{C}[x_1, \dots, x_n]_{\le 1}$, and directed source-to-sink path length at most $d$ embeds into $\mathrm{ABP}(n, s, d; \mathbb{C})$ (by layering paths by hop length and padding shorter paths via identity transitions, with $d \le s - 1$ for any acyclic $s$-vertex graph), hence satisfies $\operatorname{ord}_0(f(P_1(t), \dots, P_n(t))) \le n s^2 d \le n s^3$.

---

## 2. Structural Context and Significance

1. **Strict Generalization of Rung 1 ([`non-relativizing-depth3-logseries-ord0-r1`](../non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md)).**  
   Every inhomogeneous depth-$3$ $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$ circuit $f(x) = \sum_{j=1}^s \prod_{k=1}^d \ell_{j,k}(x)$ embeds into $\mathrm{ABP}(n, s, d; \mathbb{C})$ by setting $u = v = (1, \dots, 1)^{\top}$ and $M^{(k)}(x) = \operatorname{diag}(\ell_{1,k}(x), \dots, \ell_{s,k}(x))$ for $1 \le k \le d$. Hence $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C}) \subseteq \mathrm{ABP}(n, s, d; \mathbb{C})$, generalizing the Rung 1 conjecture from diagonal depth-$3$ circuits to general non-abelian width-$w$ matrix products. For $s \ge 2$, $d \ge 3$, and $n$ sufficiently large—for example, already at $(n, s, d) = (4, 2, 3)$, where $\dim_{\mathrm{aff}} \overline{\Sigma^{[2]}\Pi^{[3]}\Sigma(\mathbb{C})} \le 26 < 28 = \dim_{\mathrm{aff}} \overline{\mathrm{ABP}(4, 2, 3; \mathbb{C})}$—the inclusion $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C}) \subsetneq \mathrm{ABP}(n, s, d; \mathbb{C})$ is strict; whereas at $n = 1$, every univariate polynomial splits over $\mathbb{C}$, so $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C}) = \mathrm{ABP}(1, s, d; \mathbb{C}) = \mathbb{C}[x_1]_{\le d}$.

2. **Why Noncommutative Wronskian Methods Fail on Commutative ABPs.**  
   Bhardwaj, Lakhani, Mukhopadhyay, Saptharishi, Shastri, and Sinhababu (`arXiv:2609.34436v2`, `ECCC TR26-217` rev. 1) prove that $\operatorname{ord}_0(\Psi(f)) \le n s^2 + s$ (sharpened in Appendix A to $s - 1 + \binom{s}{2}(n-1)$) for homogeneous noncommutative ABPs (`ncABPs`) of vertex size $s$ by bounding the dimension of the partial-derivative space $\dim \partial^{=*}(f) \le s$ and applying a Wronskian under the Shamsuddin derivation $D = t \prod_{j=1}^n (1 - j t) \frac{d}{dt}$. In the commutative ring $\mathbb{C}[x_1, \dots, x_n]$, partial derivatives blow up exponentially already at width $w = 1$ ($\dim \partial^{=*}\bigl(\prod_{k=1}^d (x_k + k)\bigr) = 2^d$) and width $w = 2$ ($\dim \partial^{=*}(\mathrm{IMM}_{2,d}) = 2 \cdot 3^{d-1}$), reducing the direct Wronskian bound to a vacuous $O(n \cdot 9^d)$ even for tiny ABPs. Moreover, as noted in `arXiv:2609.34436v2`, the commutative substitution $x_i \mapsto P_i(t)$ annihilates commutators $x_i x_j - x_j x_i$, so commutative vanishing order is strictly a property of the commutative evaluation map rather than noncommutative lifting.

3. **Complexity-Theoretic Consequences Without Depth Reduction.**  
   Unlike the depth-$3$ Rung 1 bound—which yields subexponential-time ($\mathsf{NSUBEXP}$) black-box PIT for general $\mathsf{VP}^{\mathrm{poly}}$ only through `GKKS13`/`Tav13` depth-reduction and Kabanets–Impagliazzo factoring—a positive resolution of this Rung 2 conjecture immediately yields:
   - **Deterministic $\mathsf{P}$ black-box PIT for $\mathsf{VBP}^{\mathrm{poly}}$:** Truncating each $P_i(t)$ at $B := n w^2 d$ produces an explicit rational hitting set $\mathcal{H}_{n,w,d} \subset \mathbb{Q}^n$ of polynomial size $d B + 1 = n w^2 d^2 + 1$ with polynomial coordinate bit-length, placing black-box PIT for $\mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q})$ in deterministic $\mathsf{P}$; together with Valiant–Skyum–Berkowitz–Rackoff depth reduction (`[VSBR83]`), this also gives $\mathsf{DTIME}(2^{O(\log^2 N)})$ black-box PIT for $\mathsf{VP}^{\mathrm{poly}}(\mathbb{Q})$.
   - **Direct Kabanets–Impagliazzo non-relativizing separations (`KI04`):** Because downward self-reducibility of the permanent preserves layered ABP structure with width $\le (m+1)w$ and length $\le D + 1$, deterministic $\mathsf{P}$ PIT for $\mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q})$ directly gives $\mathrm{Perm} \in \mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q}) \implies \mathrm{Perm} \in \mathsf{NP} \cap \mathsf{coNP}$ (collapsing $\mathsf{P}^{\#\mathsf{P}} = \mathsf{PH} = \mathsf{NP} = \mathsf{coNP}$) and the unconditional non-relativizing disjunction $\mathsf{NEXP} \cap \mathsf{coNEXP} \not\subseteq \mathsf{P}/\mathrm{poly} \;\lor\; \mathrm{Perm} \notin \mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q})$ without depth reduction or polynomial factoring.
   - **White-box $O(\log^2 S)$-space PIT & explicit hard polynomials:** Evaluating $\mathcal{H}_{n,w,d}$ modulo an $O(\log S)$-bit prime $p > B$ via divide-and-conquer matrix multiplication yields deterministic $O(\log^2 S)$-space white-box PIT for $\mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q})$, and the hitting set produces unconditional $\mathsf{DTIME}(2^{O(\sqrt{m})}) \subset \mathsf{E}$ and $\mathsf{DSPACE}(O(m^2))$-explicit multilinear polynomials outside $\mathsf{VBP}(\mathbb{C})$ (via `[HS80]`/`[Berk84]`/`[CDL01]`).

---

## 3. Exact Extremals, Boundary Proofs, and Refutation of Tighter Bounds

- **Exact solved regimes.**
  - **$w = 1$ ($\Pi^{[d]}\Sigma$):** $\det\bigl([i^k / k]_{1 \le k, i \le n}\bigr) = \prod_{j=1}^{n-1} j! \neq 0$ implies $\operatorname{ord}_0(\ell(P)) \le n$ for every nonzero affine-linear form $\ell(x)$, hence $\operatorname{ord}_0(f(P)) \le n d = n \cdot 1^2 \cdot d$ is exact and achieved tightly by $\ell_*(x)^d$ where $\ell_*(x) = \sum_{i=1}^n (-1)^i \binom{n}{i} x_i$.
  - **$n = 1$:** $P_1(t) = t + \frac{1}{2} t^2 + \cdots$ has $\operatorname{ord}_0(P_1) = 1$, so every nonzero univariate degree-$d$ polynomial satisfies $\operatorname{ord}_0(f(P_1)) \le \deg(f) \le d \le 1 \cdot w^2 \cdot d$.
  - **$d = 1$ ($\Sigma$):** Every nonzero $f \in \mathrm{ABP}(n, w, 1; \mathbb{C})$ is a single affine-linear form, giving $\operatorname{ord}_0(f(P)) \le n \le n w^2 \cdot 1$.
  - **Algebraic variety dimension ($d \ge 3$ $\mathrm{GL}_w^{d-1}$ gauge vs. $d = 2$ symmetric rank):** For $d \ge 3, w \ge 2$, and $n \ge 2$, quotienting $(n+1)(2w + (d-2)w^2)$ affine parameters by the $(d-1)w^2$-dimensional gauge action of $\mathrm{GL}_w(\mathbb{C})^{d-1}$—whose generic stabilizer is $0$-dimensional via $G_2 = B_0^{-1} G_1 B_0$, trivial centralizer of generic $(B_1 B_0^{-1}, B_2 B_0^{-1})$ generating $M_w(\mathbb{C})$, and induction to $G_3, \dots, G_{d-1}$—yields $\dim_{\mathrm{aff}} \overline{\mathrm{ABP}(n, w, d; \mathbb{C})} \le n(2w + (d-2)w^2) + 2w - w^2 \le n w^2 d - 4n < n w^2 d$ (for $n = 1, d \ge 3, w \ge 2$, $\mathrm{ABP}(1, w, d; \mathbb{C}) = \mathbb{C}[x_1]_{\le d}$ trivially has $\dim_{\mathrm{aff}} = d + 1 < w^2 d$; modular Jacobian ranks reveal an additional $-w^2(w-1)$ Koszul syzygy reduction for $d \ge 3, w \ge 2$). At $d = 2$ ($n \ge 1, w \ge 2$), $\overline{\mathrm{ABP}(n, w, 2; \mathbb{C})}$ is the locus of quadratic forms of symmetric rank $\le r := \min(n + 1, 2w)$, with exact affine dimension $\binom{n+2}{2} - \binom{n+2-r}{2} \le \min\bigl(\binom{n+2}{2},\, 2w(n+1) - 1\bigr) < 2 n w^2$.
- **Certified refutation of linear-in-$w$ bounds ($n w d$ and $n w d + w - 1$).**  
  Because $\dim_{\mathrm{proj}} \mathrm{ABP}(n, w, d; \mathbb{C})$ scales as $\Theta(n w^2 d)$, linear-in-$w$ bounds fail systematically in overconstrained regimes ($\binom{n+d}{d} > \dim_{\mathrm{aff}}$). Rigorous outward-rounded Krawczyk interval-arithmetic certificates establish non-diagonal real and complex ABPs with exact vanishing order exceeding both $n w d$ and $n w d + w - 1$ across 12 witnesses in 10 regimes:
  - $\mathrm{ABP}(4, 2, 3)$ ($\mathbb{R}$ & $\mathbb{C}$): $\operatorname{ord}_0 = 27 > 24 = nwd$ (`27 > 25 = nwd + w - 1`, ambient dim $35$, affine dim $28$, $n w^2 d = 48$, slack `21`; $\mathbb{R}$: $\|F_0\|_\infty \le 1.33\times 10^{-78}$, $\|M\|_\infty \le 1.94\times 10^{-31}$, $\rho = 10^{-36}$, $c_{27} \ge 8.92\times 10^{-5}$; $\mathbb{C}$: $\|F_0\|_\infty \le 1.39\times 10^{-82}$, $\|M\|_\infty \le 1.44\times 10^{-30}$, $\rho = 10^{-36}$, $c_{27} \ge 2.93\times 10^{-5}$);
  - $\mathrm{ABP}(3, 2, 4)$ ($\mathbb{R}$ & $\mathbb{C}$): $\operatorname{ord}_0 = 31 > 24 = nwd$ (`31 > 25`, ambient dim $35$, affine dim $32$, $n w^2 d = 48$, slack `17`; $\mathbb{R}$: $\|F_0\|_\infty \le 8.25\times 10^{-77}$, $\|M\|_\infty \le 1.25\times 10^{-28}$, $\rho = 10^{-34}$, $c_{31} \ge 8.37\times 10^{-10}$; $\mathbb{C}$: $\|F_0\|_\infty \le 1.40\times 10^{-80}$, $\|M\|_\infty \le 1.02\times 10^{-28}$, $\rho = 10^{-34}$, $c_{31} \ge 6.50\times 10^{-10}$);
  - $\mathrm{ABP}(5, 2, 3)$ ($\mathbb{R}$): $\operatorname{ord}_0 = 35 > 30 = nwd$ (`35 > 31`, ambient dim $56$, affine dim $36$, $n w^2 d = 60$, slack `25`, $\|F_0\|_\infty \le 3.13\times 10^{-83}$, $\|M\|_\infty \le 8.07\times 10^{-38}$, $\rho = 10^{-44}$, $c_{35} \ge 9.10\times 10^{-3}$);
  - $\mathrm{ABP}(3, 2, 5)$ ($\mathbb{C}$): $\operatorname{ord}_0 = 42 > 30 = nwd$ (`42 > 31`, ambient dim $56$, affine dim $44$, $n w^2 d = 60$, slack `18`, $\|F_0\|_\infty \le 3.48\times 10^{-81}$, $\|M\|_\infty \le 1.10\times 10^{-32}$, $\rho = 10^{-40}$, $c_{42} \ge 3.51\times 10^{-13}$);
  - $\mathrm{ABP}(4, 2, 4)$ ($\mathbb{C}$): $\operatorname{ord}_0 = 43 > 32 = nwd$ (`43 > 33`, ambient dim $70$, affine dim $44$, $n w^2 d = 64$, slack `21`, $\|F_0\|_\infty \le 4.55\times 10^{-81}$, $\|M\|_\infty \le 1.06\times 10^{-37}$, $\rho = 10^{-45}$, $c_{43} \ge 9.37\times 10^{-8}$);
  - $\mathrm{ABP}(6, 2, 3)$ ($\mathbb{R}$): $\operatorname{ord}_0 = 40 > 36 = nwd$ (`40 > 37`, ambient dim $84$, affine dim $44$, $n w^2 d = 72$, slack `32`, $\|F_0\|_\infty \le 3.59\times 10^{-87}$, $\|M\|_\infty \le 3.88\times 10^{-41}$, $\rho = 10^{-47}$, $c_{40} \ge 1.51\times 10^{2}$);
  - $\mathrm{ABP}(3, 2, 6)$ ($\mathbb{R}$): $\operatorname{ord}_0 = 50 > 36 = nwd$ (`50 > 37`, ambient dim $84$, affine dim $56$, $n w^2 d = 72$, slack `22`, $\|F_0\|_\infty \le 7.50\times 10^{-79}$, $\|M\|_\infty \le 5.66\times 10^{-34}$, $\rho = 10^{-43}$, $c_{50} \ge 5.98\times 10^{-15}$);
  - $\mathrm{ABP}(4, 2, 5)$ ($\mathbb{R}$): $\operatorname{ord}_0 = 48 > 40 = nwd$ (`48 > 41`, ambient dim $126$, affine dim $60$, $n w^2 d = 80$, slack `32`, $\|F_0\|_\infty \le 1.71\times 10^{-83}$, $\|M\|_\infty \le 1.33\times 10^{-40}$, $\rho = 10^{-48}$, $c_{48} \ge 5.38\times 10^{-8}$);
  - $\mathrm{ABP}(5, 3, 3)$ ($\mathbb{R}$): $\operatorname{ord}_0 = 51 > 45 = nwd$ (`51 > 47`, ambient dim $56$, affine dim $54$, $n w^2 d = 135$, slack `84`, $\|F_0\|_\infty \le 7.30\times 10^{-102}$, $\|M\|_\infty \le 5.77\times 10^{-46}$, $\rho = 10^{-51}$, $c_{51} \ge 1.33\times 10^{-3}$);
  - $\mathrm{ABP}(6, 3, 3)$ ($\mathbb{R}$): $\operatorname{ord}_0 = 64 > 54 = nwd$ (`64 > 56`, ambient dim $84$, affine dim $69$, $n w^2 d = 162$, slack `98`, $\|F_0\|_\infty \le 1.43\times 10^{-134}$, $\|M\|_\infty \le 5.06\times 10^{-59}$, $\rho = 10^{-65}$, $c_{64} \ge 3.86\times 10^{2}$).
  Every certified $w = 2$ and $w = 3$ witness stays near or below $\dim_{\mathrm{proj}} = \dim_{\mathrm{aff}} - 1$ (maximum $w \ge 2$ ratio $7/10 = 0.700$ at $(3, 2, 5)$), leaving margins of $+17$ to $+98$ below $n w^2 d$.

---

## 4. References

- **Bhardwaj, Lakhani, Mukhopadhyay, Saptharishi, Shastri, Sinhababu (2026):** *Hitting sets From Derivations: Waring Rank and Noncommutative ABPs*, `arXiv:2609.34436v2` (and `ECCC TR26-217`, rev. 1; base report by Bhardwaj & Saptharishi, *Hitting Sets for Polynomials with Small Partial Derivative Spaces*).
- **Kabanets & Impagliazzo (2004):** *Derandomizing Polynomial Identity Tests Means Proving Circuit Lower Bounds*, *Comput. Complex.* 13(1–2), 1–46 (`STOC 2003`, `KI04`).
- **Carmosino, Gupta, Volkovich (2026):** *Towards an Interesting VPSPACE-complete Problem*, `ECCC TR26-207`.
- **Bisht, Gupta, Nimbhorkar, Volkovich (2026):** *Launching Identity Testing into (Bounded) Space*, *LATIN 2026*, `ECCC TR24-041` (`[BGNV26]`).
- **Gabrielov (1997):** *Multiplicity of a Zero of an Analytic Function on a Trajectory of a Vector Field*, `arXiv:math/9702229`.
- **Binyamini (2015, 2024):** *Zero Counting for Noetherian and Pfaffian Functions*, `arXiv:1501.03247`, `arXiv:2405.16963`.
- **Valiant, Skyum, Berkowitz, Rackoff (1983):** *Fast Parallel Computation of Polynomials Using Few Processors*, *SIAM J. Comput.* 12(4), 641–644 (`[VSBR83]`).
- **Heintz & Schnorr (1980):** *Testing Polynomials Which Are Easy to Compute*, *STOC 1980* (`[HS80]`).
- **Berkowitz (1984):** *On Computing the Determinant in Small Parallel Time Using a Small Number of Processors*, *Inf. Process. Lett.* 18(3) (`[Berk84]`).
- **Chiu, Davida, Litow (2001) & Hesse (2001):** *Division in Logspace-Uniform $\mathsf{NC}^1$*, *RAIRO* / *STOC 2001* (`[CDL01]`, `[Hes01]`).
- **Toda (1992):** *PP is as Hard as the Polynomial-Time Hierarchy*, *SIAM J. Comput.* (`[Tod92]`).
- **Moura (2004):** *On the multiplicity of hyperelliptic integrals*, *Nonlinearity* 17(6), 2057–2068 (`[Mou04]`; cited via `arXiv:2609.34436v2` Theorem A.4).
