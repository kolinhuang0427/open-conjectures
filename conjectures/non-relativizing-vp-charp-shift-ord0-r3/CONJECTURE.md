---
slug: non-relativizing-vp-charp-shift-ord0-r3
title: Characteristic-p Multiplicative-Shift Power-Series Vanishing Order Bound for Commutative Arithmetic Circuits
arena: non-relativizing
rung: Rung 3
status: promoted
updated: "2026-12-28T19:43:00Z"
links_to:
  - non-relativizing-vp-logseries-ord0-r3
  - non-relativizing-abp-logseries-ord0-r2
  - non-relativizing-depth3-logseries-ord0-r1
---

# Characteristic-$p$ Multiplicative-Shift Power-Series Vanishing Order Bound for Commutative Arithmetic Circuits

## 1. Formal Statement

Fix any prime $p \ge 2$, let $u$ be an indeterminate over $\mathbb{F}_p$, and let $K := \overline{\mathbb{F}_p(u)}$ be an algebraic closure of $\mathbb{F}_p(u)$. Equip the formal power series ring $K[[z]]$ with the $K$-algebra automorphism $\sigma : K[[z]] \to K[[z]]$ defined by $(\sigma g)(z) := g(u z)$ (fixing $K$ pointwise).

1. **Characteristic-$p$ $u$-shift power series:** For each integer $i \ge 1$, define
   $$P_i(z) \;:=\; \sum_{k=1}^{\infty} \frac{(1+u)^{i(k-1)}}{u^k - 1} z^k \;\in\; \mathbb{F}_p(u)[[z]] \;\subseteq\; K[[z]].$$
   Since $u$ is transcendental over $\mathbb{F}_p$, we have $u^k - 1 \neq 0$ in $\mathbb{F}_p[u]$ for every $k \ge 1$, so every $P_i(z)$ is well-defined in every prime characteristic $p \ge 2$ (including $p = 2$) and satisfies the first-order multiplicative difference equation
   $$(\sigma - 1) P_i(z) \;=\; \frac{z}{1 - (1+u)^i z} \;=:\; b_i(z) \;\in\; \mathbb{F}_p(u)(z).$$
   For any non-zero formal power series $F(z) = \sum_{k=0}^{\infty} c_k z^k \in K[[z]] \setminus \{0\}$, define its order of vanishing at $z = 0$ by
   $$\operatorname{ord}_z(F) \;:=\; \min\{\, k \in \mathbb{Z}_{\ge 0} : c_k \neq 0 \,\}.$$

2. **Multiplication-counted arithmetic circuits $\mathcal{C}_\times(n, s, d; K)$:** For integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, an **$n$-variate multiplication-counted arithmetic circuit** $C$ over $K$ with $s$ multiplication gates is a straight-line sequence of $s$ multiplication gates $g_1, \dots, g_s$ (empty when $s = 0$) together with an output affine-linear form $L_{\mathrm{out}}$, where each gate computes $g_m = L_{m,1} \cdot L_{m,2}$ ($1 \le m \le s$) and each $L_{m,1}, L_{m,2}$ (respectively $L_{\mathrm{out}}$) is an explicit $K$-linear combination of $\{1, x_1, \dots, x_n, g_1, \dots, g_{m-1}\}$ (respectively $\{1, x_1, \dots, x_n, g_1, \dots, g_s\}$). Define the **syntactic formal degree** $\operatorname{fdeg}(v) \in \{-\infty\} \cup \mathbb{Z}_{\ge 0}$ recursively by $\operatorname{fdeg}(0) := -\infty$ for the syntactically zero linear form (all coefficients equal to $0$), $\operatorname{fdeg}(1) := 0$, $\operatorname{fdeg}(x_i) := 1$,
   $$\operatorname{fdeg}(L) := \max\bigl(\{0\} \cup \{1 : \text{some } x_i \text{ has non-zero coeff in } L\} \cup \{\operatorname{fdeg}(g_j) : g_j \text{ has non-zero coeff in } L\}\bigr)$$
   for any non-zero affine form $L$ (so a gate with $\operatorname{fdeg}(g_j) = -\infty$ contributes $-\infty$ to the $\max$, which is floored at $0$ by the element $0 \in \{0\}$), $\operatorname{fdeg}(g_m) := -\infty$ if either $\operatorname{fdeg}(L_{m,1}) = -\infty$ or $\operatorname{fdeg}(L_{m,2}) = -\infty$ and $\operatorname{fdeg}(g_m) := \operatorname{fdeg}(L_{m,1}) + \operatorname{fdeg}(L_{m,2})$ otherwise, and $\operatorname{fdeg}(C) := \max(0, \operatorname{fdeg}(L_{\mathrm{out}}))$ (so $\operatorname{fdeg}(C) \le 1 \le d$ whenever $s = 0$).

   Let $\mathcal{C}_\times(n, s, d; K) \subset K[x_1, \dots, x_n] \setminus \{0\}$ denote the class of all **non-zero** $n$-variate polynomials computable by an arithmetic circuit $C$ over $K$ with at most $s$ multiplication gates and syntactic formal degree $\operatorname{fdeg}(C) \le d$ (for any subfield $E \subseteq K$, write $\mathcal{C}_\times(n, s, d; E)$ for the restriction to $E$-coefficients).

3. **Well-definedness (characteristic-$p$ algebraic independence):** For every prime $p \ge 2$ and every integer $n \ge 1$, the series $P_1(z), \dots, P_n(z)$ are algebraically independent over $K(z)$ (in fact, over $\overline{\mathbb{F}(u)}(z)$ for every field $\mathbb{F}$ of characteristic $p$). Consequently, every $f \in K[x_1, \dots, x_n] \setminus \{0\}$ satisfies $f(P_1(z), \dots, P_n(z)) \neq 0$ in $K[[z]]$, so $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) < \infty$ is always well-defined.

> **Conjecture (`non-relativizing-vp-charp-shift-ord0-r3`).**
> For every prime $p \ge 2$, all integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, and every non-zero polynomial $f \in \mathcal{C}_\times\bigl(n, s, d; \overline{\mathbb{F}_p(u)}\bigr)$,
> $$\operatorname{ord}_z\bigl(f(P_1(z), \dots, P_n(z))\bigr) \;\le\; n(s+1)^2 d.$$

*(Equivalent arbitrary-field form.)* Because every $P_i(z)$ has coefficients in $\mathbb{F}_p(u)$, the Weak Nullstellensatz over $K = \overline{\mathbb{F}_p(u)}$ implies that the conjecture above is logically equivalent to requiring $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) \le n(s+1)^2 d$ for **every** field $\mathbb{F}$ of characteristic $p$ and every non-zero $f \in \mathcal{C}_\times(n, s, d; \overline{\mathbb{F}(u)})$ (in particular, all $f \in \mathcal{C}_\times(n, s, d; \mathbb{F}(u))$ and all $f \in \mathcal{C}_\times(n, s, d; \overline{\mathbb{F}}_p)$).

### Immediate Semantic-Degree Corollary

Strassen homogenization at the multiplication-gate level uses **no divisions** (zero factorials or inverses of integers), so it holds identically over every commutative ring and hence in every characteristic $p \ge 2$. Any $n$-variate arithmetic circuit over $K$ with $s$ multiplication gates computing a non-zero polynomial $f \in K[x_1, \dots, x_n] \setminus \{0\}$ of **semantic total degree** $\deg(f) \le d$ (regardless of syntactic formal degree) admits an equivalent circuit $C_{\mathrm{hom}} \in \mathcal{C}_\times(n, s_{\mathrm{hom}}, d; K)$ with
$$s_{\mathrm{hom}} \le s \binom{d}{2}$$
($s_{\mathrm{hom}} = 0$ for $d = 1$, $s_{\mathrm{hom}} \le s$ for $d = 2$). Consequently, the conjecture immediately implies
$$\operatorname{ord}_z\bigl(f(P_1(z), \dots, P_n(z))\bigr) \;\le\; n \Bigl(s\binom{d}{2} + 1\Bigr)^2 d \;=\; O(n s^2 d^5)$$
for all $s$-multiplication circuits over $K$ computing a non-zero polynomial of semantic total degree at most $d$.

---

## 2. Motivation and Structural Consequences

This conjecture directly crosses the positive-characteristic obstruction of [`non-relativizing-vp-logseries-ord0-r3`](../non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md) (extending the characteristic-$0$ chain [`non-relativizing-depth3-logseries-ord0-r1`](../non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md) $\to$ [`non-relativizing-abp-logseries-ord0-r2`](../non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md) $\to$ [`non-relativizing-vp-logseries-ord0-r3`](../non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md), which uses $P_i(t) = -\ln(1 - it)$ and $\frac{d}{dt}$ and therefore breaks at $k = p$ and whenever $\frac{d}{dt}(x^p) = 0$) and complements recent positive-characteristic multiplicative-shift matrix hitting points for **noncommutative** formulas (`[OpenAI-26]`) and large-characteristic noncommutative ABPs (`[Lu26]`).

Setting $B := n(s+1)^2 d$ and $D_u := \frac{B(B+1)}{2} + (n-1)B$, the conjecture implies for every prime power $q = p^r$:
1. **Deterministic $\mathsf{P}$ and $O(\log S)$-space black-box PIT for $\mathsf{VP}_{\mathbb{F}_q}$ and $\mathcal{C}_\times(n, s, d; \overline{\mathbb{F}}_p)$**: For any $m \ge \lceil \log_q(B^2 + nB + 1) \rceil = O(\log(nsd) + \log q)$, evaluating $(P_{1,\le B}(\alpha, \beta), \dots, P_{n,\le B}(\alpha, \beta))$ over $(\alpha, \beta) \in S_u \times S_z \subset \mathbb{F}_{q^m}^2$ ($|S_u| = D_u + 1$ avoiding roots of $\prod_{k=1}^B (u^k - 1)$, $|S_z| = Bd + 1$) yields an explicit black-box hitting set $\mathcal{H}_{n,s,d;q} \subset \mathbb{F}_{q^m}^n$ of size $O(n^3 (s+1)^6 d^4)$ with **no** `PosSLP` / bit-size restriction and deterministic polynomial-time `low-PIT_{\mathbb{F}_q}` (even for arbitrary syntactic formal degree).
2. **Unconditional explicit multilinear lower bounds (`[CIKK15]` Theorem 2(1))**: $\mathrm{ml\text{-}NE}_{\mathbb{F}_q} \not\subseteq \mathsf{ASizeDegPow}_{\mathbb{F}_q}[\mathrm{superpoly}_c]$ (in particular, $\mathrm{ml\text{-}NE}_{\mathbb{F}_q} \not\subseteq \mathsf{VP}_{\mathbb{F}_q}$).
3. **Fine-grained $\mathsf{NE}$ vs. $\mathsf{VP}_{\mathbb{F}_q} \neq \mathsf{VNP}_{\mathbb{F}_q}$ dichotomy (`[CGM26]`, `arXiv:2611.07972v1`)**: Deterministic time $\tilde{O}(t^5 s^8 d^{21})$ clears $s^{o(d)} t^{(1-\varepsilon)d}$ for every $\varepsilon \in (0, 1)$ and all sufficiently large $d$, yielding $\mathsf{NE} \not\subseteq \mathsf{SIZE}[2^n/(2n)] \;\lor\; \mathsf{VP}_{\mathbb{F}_q} \neq \mathsf{VNP}_{\mathbb{F}_q}$ (and $\mathsf{VP}_{\mathbb{Z}} \neq \mathsf{VNP}_{\mathbb{Z}}$ for $q = p$).
4. **$\mathsf{PSPACE}$ collapse & $\mathsf{VPSPACE}_{\mathbb{F}_q, b}$ lower bounds (`ECCC TR26-207` / `LIPIcs.ISAAC.2026.17` & `[HS80]`)**: $\widehat{\mathrm{TQBF}}_{\mathbb{F}_q} \in \mathsf{VP}_{\mathbb{F}_q} \implies \mathsf{PSPACE} = \mathsf{NP} = \mathsf{coNP}$, explicit multilinear polynomials $f_m \in \mathbb{F}_p[x_1, \dots, x_m]$ in $\mathsf{DTIME}(2^{O(\sqrt{m})}) \cap \mathsf{DSPACE}(O(m))$ beating size-$2^{\lfloor \sqrt{m} \rfloor}$ circuits over all of $\overline{\mathbb{F}}_p$ ($m \ge 241$; and $\mathsf{DSPACE}(O(m^2))$ beating $2^{\lfloor m/8 \rfloor}$ for $m \ge 729$, $2^{\lfloor m/10 \rfloor}$ for $m \ge 413$, $2^{\lfloor m/14 \rfloor}$ for $m \ge 268$), and $\mathsf{TP}_{\mathbb{F}_q} \notin \mathsf{VP}(\overline{\mathbb{F}}_p)$.

---

## 3. Known Regimes and Unconditionally Refuted Tighter Bounds

1. **Known true — exact proved base cases (every prime $p \ge 2$):**
   - **$s = 0$ (all $n \ge 1, d \ge 1$):** The $n \times n$ matrix $[[z^k] P_i(z)]_{1 \le k, i \le n}$ has exact Vandermonde determinant
     $$\frac{\prod_{1 \le i < j \le n}\bigl((1+u)^j - (1+u)^i\bigr)}{\prod_{k=1}^n (u^k - 1)} \neq 0 \quad \text{in } \mathbb{F}_p(u),$$
     proving $\operatorname{ord}_z(f(P)) \le n = n(0+1)^2 \cdot 1$ for every non-zero affine-linear $f \in K[x_1, \dots, x_n]_{\le 1}$. Tight via the unique (up to scaling) $\ell_{*,n} \in \mathbb{F}_p(u)[x_1, \dots, x_n]$ attaining $\operatorname{ord}_z(\ell_{*,n}(P)) = n$.
   - **$n = 1$ (all $s \ge 0, d \ge 1$):** Since $P_1(z) = \frac{1}{u-1} z + O(z^2)$ has $\operatorname{ord}_z(P_1) = 1$, every non-zero $f \in K[x_1]_{\le d}$ satisfies $\operatorname{ord}_z(f(P_1)) = \operatorname{ord}_{x_1}(f) \le \deg(f) \le d \le (s+1)^2 d$ (tight via $x_1^d$).
   - **$d = 1$ (all $n \ge 1, s \ge 0$):** Semantic degree $\le 1$, so $\operatorname{ord}_z(f(P)) \le n \le n(s+1)^2$ (tight via $\ell_{*,n}$).
   - **Projective parameter-dimension dominance ($d \ge 2$):** Absorbing the $2s$ additive constants of $L_{m,1}, L_{m,2}$ into downstream affine forms and normalizing both input scales per gate into consumers yields the minimal parameter dimension $2ns + s^2 - 2s + n + 1$ affine ($2ns + s^2 - 2s + n$ projective). For all $n \ge 1, s \ge 0, d \ge 2$, the projective parameter dimension $2ns + s^2 - 2s + n < n(s+1)^2 d$ strictly (with affine dimension $2ns + s^2 - 2s + n + 1 = n(s+1)^2 d$ only at $(n, s, d) = (1, 0, 2)$). Even the constant-eliminated un-normalized bound ($2ns + s^2 + n + 1$) and the raw un-eliminated bound ($2ns + s^2 + 2s + n + 1$) remain dominated for all $d \ge 2$, with equality only at $(1, 0, 2)$.
2. **Known false — unconditional refutation of $n s^2 d$ (every prime $p \ge 2$):** Over the algebraically closed field $K = \overline{\mathbb{F}_p(u)}$, the $5 \times 6$ Taylor matrix of $\{1, x_1, x_2, x_1^2, x_1 x_2, x_2^2\}$ at $z^0, \dots, z^4$ has a non-zero kernel vector $f \in K[x_1, x_2]_{\le 2} \setminus \{0\}$. Every bivariate degree-$\le 2$ polynomial over an algebraically closed field factors as $L_1 L_2 + L_0 \in \mathcal{C}_\times(2, 1, 2; K)$ (valid identically in $p = 2$ and all odd primes $p$), giving $\operatorname{ord}_z(f(P_1, P_2)) \ge 5 > 4 = n s^2 d$ (and exact $\mathbb{F}_p(u)$ elimination confirms $\max \operatorname{ord}_z = 5$ for $p \in \{2, 3, 5, 7\}$).
3. **Known false — unconditional refutation of $d$-independent parameter bounds (Scaling (i)):** Letting $\ell_{*,n} \in \mathbb{F}_p(u)[x_1, \dots, x_n]$ satisfy $\operatorname{ord}_z(\ell_{*,n}(P)) = n$, computing $\ell_{*,n}^{p^k}$ (via $k \cdot \mu(p)$ multiplications, where $\mu(p) \le 2\lfloor \log_2 p \rfloor$ is the addition-chain length of $p$; for $p = 2$, $s = k$ squarings and $d = 2^k$) gives $\operatorname{ord}_z = n p^k = n d$. At $p = 2, (n, s, d) = (2, 4, 16)$, $\operatorname{ord}_z = 32 > 27 = 2ns + s^2 - 2s + n + 1$ (projective dimension $26$).
4. **Known false — unconditional refutation of linear-in-$s$ bounds $n(s+1)d$ (Scaling (ii), every prime $p \ge 2$):** Using $s_0 \le n(n+1)$ multiplication gates to span all $\binom{n+4}{4}$ inhomogeneous degree-$\le 4$ monomials over $\mathbb{F}_p(u)$ (or $\binom{n+3}{4}$ homogeneous degree-$4$ monomials) and taking a non-zero kernel element $g$ gives $\operatorname{ord}_z(g(P)) \ge \binom{n+4}{4} - 1$ (resp. $\binom{n+3}{4} + 3$). Already at $k = 0, d = 4$, for **all** $n \ge 87$ (and all primes $p \ge 2$), $\binom{n+4}{4} - 1 > 4n(n(n+1)+1)$ (at $n = 87$: $s_0 \le 7{,}656$, $2{,}672{,}669 > 2{,}664{,}636$; even for $s_0 = n(n+2)$, $n \ge 88$: $2{,}794{,}154 > 2{,}788{,}192$; homogeneous $d_0 = 4$ at $n \ge 91$: $3{,}049{,}504 > 3{,}047{,}772$; homogeneous $d_0 = 6$ at $n \ge 33$: $s_0 \le 13{,}651$, $2{,}760{,}686 > 2{,}703{,}096$). Raising $g$ to $p^k$-th powers extends this to arbitrarily large $d = 4 p^k$ with $\operatorname{ord}_z = \Omega((s - \mu(p)\log_p d)^2 d)$.
5. **Exact small-parameter & adversarial survival (no rank drops detected):** Across exact $\mathbb{F}_p(u)$ checks for $p \in \{2,3,5,7,11\}$ at $(n, d) \in \{(2,2),(2,3),(3,2)\}$, exact Rabin-verified $\mathbb{F}_{p^m}$ checks up to $(2,10)$ and Frobenius-adjacent degrees $d \in \{p, p+1, 2p, p^2\}$, exhaustive $\mathbb{F}_2$ ($s=1, d\le 2, n\le 4$ and $s=2, d\le 4, n=2$) and $\mathbb{F}_3$ ($s=1, d\le 2, n=2$) circuit searches, exact constant-coefficient $\mathbb{F}_p[x]$ comparisons (`max_ord = 4` vs `5` at `(2,2)` and `4` vs `9` at `(3,2)`), and adversarial Frobenius / Artin–Schreier / simultaneous-solve / Strassen-homogenization / border-limit tests (`127,477` evaluations total), zero rank drops occurred and every test survived (tightest nontrivial ratio `5/16 = 0.3125` at `(2,1,2)`).

---

## References

- `[BLMSS26]`: Shubham Bhardwaj, Foram Lakhani, Partha Mukhopadhyay, Ramprasad Saptharishi, Pratik Shastri, and Amit Kumar Sinhababu (2026), *Hitting sets From Derivations: Waring Rank and Noncommutative ABPs*, `arXiv:2609.34436v2` (`ECCC TR26-217 rev. 1`).
- `[CGM26]`: Nikolai Chukhin, Karthik Gajulapalli, Alexander Golovnev, and Ivan Mihajlin (2026), *A Little Derandomization Goes a Long Way: Unconditional Circuit Lower Bounds using Low-Degree PIT*, `arXiv:2611.07972v1`.
- `[CIKK15]`: Marco L. Carmosino, Russell Impagliazzo, Valentine Kabanets, and Antonina Kolokolova (2015), *Tighter Connections between Derandomization and Circuit Lower Bounds*, LIPIcs APPROX/RANDOM 2015, 645–658.
- `ECCC TR26-207` / `LIPIcs.ISAAC.2026.17`: Marco Carmosino, Nikhil Gupta, and Ilya Volkovich (2026), *Towards an Interesting VPSPACE-Complete Problem*, ISAAC 2026, Article 17 (full version `ECCC TR26-207`).
- `[HS80]`: Joos Heintz and Claus-Peter Schnorr (1980), *Testing polynomials which are easy to compute*, STOC 1980, 262–272.
- `[Lu26]`: Zhipeng Lu (2026), *Explicit matrix hitting points for noncommutative algebraic branching programs*, `arXiv:2610.37677v1`.
- `[OpenAI-26]`: OpenAI Math (Oct 4, 2026), *Uniform Matrix Hitting Points in Every Positive Characteristic*.
