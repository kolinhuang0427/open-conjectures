---
slug: algebraic-gct-sum-prod-rof-hor-r2
title: "Hardness of Representation for Sums of Bounded-Read Products of Read-Once Formulas"
arena: algebraic-gct
rung: Rung 2
status: promoted
updated: "2026-12-06T23:50:00Z"
links_to:
  - algebraic-gct-chow-edeg-r2
  - non-relativizing-abp-logseries-ord0-r2
---

# Hardness of Representation for Sums of Bounded-Read Products of Read-Once Formulas (`algebraic-gct-sum-prod-rof-hor-r2`)

## Formal Definitions

Let $\mathbb{F}$ be an arbitrary field, and let $n, m, k \in \mathbb{Z}_{\ge 1}$.

1. **Read-Once Formula (`ROF` / `ROP`)** (`ECCC TR26-076 Def. 2.1`): An arithmetic formula over $\mathbb{F}[x_1, \dots, x_n]$ using $\{+, \times\}$ gates and field constants is a *read-once formula* (`ROF`) if each variable $x_r$ ($r \in [n]$) labels at most one leaf. Every polynomial computed by a `ROF` is multilinear (`ROP`). Let $\mathrm{var}(f) \subseteq \{x_1, \dots, x_n\}$ denote the set of variables on which $f$ depends essentially.
2. **$0$-Irreducible and $0$-Preserved Irreducible `ROF` Factors** (`ECCC TR26-076 Def. 2.27, Claim 2.29, Claim 2.30, Def. 2.31`): An irreducible `ROF` polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$ is **$0$-irreducible** and **$0$-preserved** if and only if:
   - $f(0) \neq 0$,
   - $\frac{\partial f}{\partial x_r}(0) \neq 0$ for every $x_r \in \mathrm{var}(f)$, and
   - the commutator $\Delta_{r,s} f := f \cdot \frac{\partial^2 f}{\partial x_r \partial x_s} - \frac{\partial f}{\partial x_r}\frac{\partial f}{\partial x_s}$ satisfies $\Delta_{r,s} f(0) \neq 0$ for all distinct $x_r, x_s \in \mathrm{var}(f)$.
   (Equivalently, $f(0) \neq 0$, every $0$-restriction $f|_{J \leftarrow 0}$ remains irreducible whenever nonconstant, and $\mathrm{var}(f|_{J \leftarrow 0}) = \mathrm{var}(f) \setminus J$ for every $J \subseteq [n]$.)
3. **The Unrestricted Class $\sum_m \prod_k \mathsf{ROF}$ vs. Restricted Class $\mathcal{F}_{m, k}(\mathbb{F}, n)$ (`ECCC TR26-076 Def. 2.2`)**: Let $\sum_m \prod_k \mathsf{ROF}$ denote the unrestricted class of polynomials in $\mathbb{F}[x_1, \dots, x_n]$ expressible as a sum of at most $m$ products $\sum_{i=1}^{m'} c_i \prod_{j=1}^{m_i} f_{i,j}$ ($m' \le m$) of arbitrary `ROF` factors with each variable appearing in at most $k$ factors per summand. A polynomial $F \in \mathbb{F}[x_1, \dots, x_n]$ belongs to the $0$-irreducible, $0$-preserved subclass $\mathcal{F}_{m, k}(\mathbb{F}, n) \subseteq \sum_m \prod_k \mathsf{ROF}$ if
   $$F(x_1, \dots, x_n) = \sum_{i=1}^{m} c_i \prod_{j=1}^{m_i} f_{i, j}(x_1, \dots, x_n),$$
   where for every $i \in [m]$:
   - $c_i \in \mathbb{F}^\times$ and $m_i \in \mathbb{Z}_{\ge 0}$ (with the empty product $m_i = 0$ equal to $1$, explicitly permitting nonzero scalar summands so $\mathcal{F}_{m, k}$ is closed under arbitrary $0$-restrictions $J \leftarrow 0$);
   - each $f_{i,j}$ is an irreducible, $0$-irreducible, $0$-preserved `ROF` polynomial; and
   - each variable $x_r$ ($r \in [n]$) appears in $\mathrm{var}(f_{i,j})$ for at most $k$ indices $j \in [m_i]$ (so $k$ bounds the *read count* of each variable per summand $F_i$, not the factor count $m_i$).

   *(Convention remark:* Over fields with $|\mathbb{F}| \ge 3$, any sum of $1 \le m' < m$ valid summands embeds into $\mathcal{F}_{m, k}$ by splitting a nonzero summand across $m - m' + 1$ copies with nonzero scalars summing to $c_1$; over $\mathbb{F}_2$, where $\mathbb{F}_2^\times = \{1\}$, parity prevents padding $1 \in \mathcal{F}_{1, k}(\mathbb{F}_2, n)$ into $\mathcal{F}_{2, k}(\mathbb{F}_2, n)$. Writing $1 \le m' \le m$ summands yields the same $M(m, k)$-hardness bound since $M(m', k) \le M(m, k)$ is monotone in $m$.)*
4. **$M$-Hardness of Representation (`ECCC TR26-076 Def. 2.37`)**: A nonzero polynomial $F \in \mathbb{F}[x_1, \dots, x_n]$ is **$M$-hard** (for $M \in \mathbb{Z}_{\ge 1}$) if for every subset $I \subseteq [n]$ of size $|I| \ge M$, the squarefree monomial $\prod_{r \in I} x_r$ does not divide $F$ in $\mathbb{F}[x_1, \dots, x_n]$. Let $M^*(m, k) := \sup_{\mathbb{F}, n} \min \{M \in \mathbb{Z}_{\ge 1} : \text{every } 0 \not\equiv F \in \mathcal{F}_{m, k}(\mathbb{F}, n) \text{ is } M\text{-hard}\}$ denote the sharp optimal hardness threshold.

## Main Conjecture Statement

Define the explicit threshold function $M : \mathbb{Z}_{\ge 1} \times \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ by
$$M(1, k) := 1 \quad (k \ge 1), \qquad M(m, k) := 3m + 2k - 2 \quad (m \ge 2,\; k \ge 1).$$

> **Conjecture (`algebraic-gct-sum-prod-rof-hor-r2`).** *For every field $\mathbb{F}$, all integers $m, k, n \in \mathbb{Z}_{\ge 1}$, and every nonzero polynomial $F \in \mathcal{F}_{m, k}(\mathbb{F}, n)$, the polynomial $F$ is $M(m, k)$-hard (equivalently, $M^*(m, k) \le M(m, k)$). Explicitly, for every subset $I \subseteq [n]$ with $|I| \ge M(m, k)$,*
> $$\prod_{r \in I} x_r \nmid F(x_1, \dots, x_n) \quad \text{in } \mathbb{F}[x_1, \dots, x_n].$$

## Context

In *Polynomial Identity Testing for Read-4 Arithmetic Formulas* (`ECCC TR26-076`, May 2026 / `LIPIcs.CCC.2026.25`), Kaplan and Shpilka prove `(2k+1)`-hardness of representation (`Lemma 7.13` / `CCC 2026 Lemma 26`) for $m = 2$ summands in $\sum_2 \prod_k \mathsf{ROF}$ with irreducible, $0$-irreducible, and $0$-preserved `ROF` factors. Their proof sets $x_s = 0$ to equate two factorizations ($F_1|_{x_s=0} = -F_2|_{x_s=0}$) and uses unique factorization in $\mathbb{F}[x_1, \dots, x_n]$ to match factors. That mechanism breaks down completely for $m \ge 3$ summands, where $\sum_{i=1}^m F_i|_{x_s=0} = 0$ admits three-term cancellations with no pairwise factorization matching—matching the open frontier flagged earlier by Bisht, Gupta, and Volkovich (`ECCC TR23-109` / `LIPIcs.FSTTCS.2023.9`, 2023), who handled $m = 2$ products of `ROF`s and $m = 3$ sums of powers ($\sum_3 \mathsf{ROF}^d$) while leaving $\sum_m \prod \mathsf{ROF}$ ($m \ge 3$) open. Meanwhile, Shpilka–Volkovich (`Comput. Complex.` 2015, cited via `TR26-076 Thm. 2.41`) settle $k = 1$ with $M^*(m, 1) \le 3m$, but for $k \ge 2$ products of `ROF`s, Leibniz differentiation multiplies the top fan-in $m$ by up to $k$ at every step ($m \mapsto m k^d$).

Proving $M^*(m, k) \le M(m, k) = 3m + 2k - 2$ ($m \ge 2$) unlocks two conditional deterministic blackbox Polynomial Identity Testing (PIT) algorithms via a finite calibration shift set $\mathcal{S}(F) \subseteq \mathsf{ROF} \setminus \{0\}$ of size $\le m k n (n + 1)$:
1. **Backbone blackbox PIT for $\sum_m \prod_k \mathsf{ROF}$:** Using Minahan–Volkovich's (`ECCC TR16-171` / `ACM TOCT` 2018) polynomial-size `ROF` hitting set, Lagrange interpolation finds a common nonzero shift $\alpha$ of $\mathcal{S}(F)$, reducing $F_\alpha$ to $\mathcal{F}_{m', k}(\mathbb{K}, n)$ ($1 \le m' \le m$) and yielding an explicit hitting set of size $\mathrm{poly}(m, k, n) \cdot (n k)^{O(m + k)}$ (polynomial time for constant $m, k$) via Shpilka–Volkovich's generator $G_{M(m, k) - 1}$.
2. **Quasipolynomial affine-orbit PIT for $(\sum_m \prod_k \mathsf{ROF})^{\mathrm{GL}_n^{\mathrm{aff}}(\mathbb{F})}$:** Pairing `TR26-076 Lemma 9.11` with Medini–Shpilka (`arXiv:2102.05632v2`, `Theorem 1.22` for $G_{\lceil \log_2 N \rceil + 1}$) on disjoint seed variables $(u, v)$ yields an explicit hitting set of size $(n k)^{O(\log n + k(m + k))}$ over arbitrary fields $\mathbb{F}$ (passing to a polynomial-size extension $\mathbb{K}/\mathbb{F}$ when $|\mathbb{F}|$ is small), advancing deterministic PIT past read-4 formulas (`R4F`) into multi-summand, unbounded-read affine orbits.

## Known Regimes & Open Frontier

1. **Known TRUE regimes (unconditional proofs & exact structural checks):**
   - **$m = 1$, arbitrary $k \ge 1$:** $M^*(1, k) = M(1, k) = 1$ unconditionally, since $F(0) = c_1 \prod_{j=1}^{m_1} f_{1, j}(0) \neq 0$.
   - **Arbitrary $m \ge 2$, $k = 1$:** $M^*(m, 1) \le 3m = M(m, 1)$ by Shpilka–Volkovich (`Comput. Complex.` 2015; `ECCC TR26-076 Thm. 2.41`; `ECCC TR10-011 Thm. 8.3` gives $m^2$).
   - **$m = 2$, arbitrary $k \ge 1$:** $M^*(2, k) \le 2k + 1 < 2k + 4 = M(2, k)$ by Kaplan–Shpilka (`ECCC TR26-076 Lemma 7.13` / `LIPIcs.CCC.2026.25 Lemma 26`), saturated at $(2, 1) \implies M^*(2, 1) = 3$ and $(2, 2) \implies M^*(2, 2) = 5$.
   - **Block-separable constructions (all $k \ge 1$):** Any construction $F = \sum_{i=1}^m c_i \prod_{j=1}^d Q_{i,j}(x_{B_j})$ with $Q_{i,j}(0) = 1$ over $d$ disjoint variable blocks $B_j$ satisfies $d \le m - 1$ for arbitrary $k$ (by restricting each block along $(0, \beta_{B_j})$ to $\{0, 1\}^d$), proving that super-$m$ hardness requires cross-block factor coupling.
   - **Small-parameter exact rigidity & search checks:** Exhaustive enumeration over $\mathbb{F}_2$, $\mathbb{F}_3$, and $\mathbb{R}$ establishes $0$ pairs of distinct $0$-irreducible, $0$-preserved $3$-variable `ROF`s agreeing on all three $x_t = 0$ restrictions, and $0$ degree-$\le 2$ collisions among all valid $4$-variable `ROF`s over $\mathbb{F}_2$ (`1` linear `ROF`) and $\mathbb{F}_3$ (`832` `ROF`s); exact Z3 bipartite UFD matching checks rule out $(2, 2) \to P_5$, $(2, 3) \to P_5, P_6$ (across all $M \le \lfloor rk/2 \rfloor$), $(2, 4) \to P_7, P_8$, and $(2, 5) \to P_{10}$ (blocking $q = 2$ tensor amplification to $(4, 5) \to P_{20}$); exhaustive $\mathbb{F}_5$ $2$-factor search at $(3, 2) \to P_6$ (`153` triples) and $20$ cyclic/hybrid configurations ($C_5, C_6, K_{3,3}, C_9, C_{10}$) find zero violations.

2. **Explicit Constructive Lower-Bound Witnesses:**
   - **Vandermonde family ($k = 1$, $m \ge 2$):** Over any field with $|\mathbb{F}| \ge m + 3$, an explicit Vandermonde combination of $m$ `ROF`s realizes $P_{2m-2} = x_1 \cdots x_{2m-2}$ ($M^*(m, 1) \ge 2m - 1$; verified explicitly for $m = 2 \dots 6$).
   - **Parity-cube family ($m = 2$, $k = 2^{s-1}$):** Over any field with $\mathrm{char}(\mathbb{F}) \nmid 2(2^s + 1)(2^{s-1} + 1)$, pairing $U_j = (x_{2j-1}+1)(x_{2j}+1)+1$ and $U'_j = x_{2j-1} + x_{2j} + 2$ across even/odd parities $E_s, O_s \subset \{0, 1\}^s$ yields $F_1 + F_2$ divisible by $P_{2s}$ with $(F_1 + F_2)(-1, \dots, -1) = 1 \neq 0$, proving $M^*(2, 2^{s-1}) \ge 2s + 1$.
   - **Coupled $(m \ge 3, k \ge 2)$ witnesses:** Tensoring $q$ disjoint copies of the $(2, 2^{s-1})$ parity cube realizes $P_{2qs}$ at $(2^q, 2^{s-1})$: $(4, 2) \to P_8$ ($M^* \ge 9$), $(4, 4) \to P_{12}$ ($M^* \ge 13 > \max(3m, 2k+1) = 12$), $(8, 4) \to P_{18}$ ($M^* \ge 19$), and $(8, 8) \to P_{24}$ ($M^* \ge 25 > \max(3m, 2k+1) = 24$), refuting any uncoupled bound $\max(3m, 2k+1)$. Additional non-binary constructions yield $(3, 3) \to P_4$ over $\mathbb{F}_7$ ($\mathbb{Z}_3$ roots of unity) and $(6, 3) \to P_8$ over $\mathbb{Q}$ ($3 \times 3$ determinant).

3. **Nearest Known FALSE / Collapse Regimes** *(showing every hypothesis is sharp)*:
   - **Dropping $0$-preservation yields unbounded $r$ already at $(m = 2, k = 1)$:** $f_1(x) = x_1(x_2 \cdots x_r + 1) + 1$ and $f_2(x) = -(x_1 + 1)$ are irreducible `ROF`s with $f_1(0), f_2(0) \neq 0$ whose proper $0$-restrictions $J \neq \emptyset$ are constant $1$ (vacuously irreducible whenever nonconstant), yet $\partial_{x_2} f_1(0) = 0$ (failing $0$-preservation for $r \ge 2$, and $\Delta_{2,3} f_1(0) = 0$ for $r \ge 3$), while $f_1 + f_2 = x_1 \cdots x_r = P_r$ for arbitrarily large $r \ge 2$.
   - **$0$-preserved + irreducible $\not\implies$ $0$-irreducible:** $f(x_1, x_2, x_3) = (x_1 + 1)(x_2 + 1) + x_3$ is an irreducible `ROF` with $f(0) = 1$ and $\partial_{x_r} f(0) = 1 \neq 0$ for all $r$, yet $\Delta_{1,2} f(0) = 0$ and $f|_{x_3 \leftarrow 0} = (x_1 + 1)(x_2 + 1)$ is reducible.
   - **Necessity of $m_i = 0$ scalar summands & small-field rigidity:** Under $0$-restrictions $J \leftarrow 0$, factors supported inside $J$ collapse to $f_{i,j}(0) \in \mathbb{F}^\times$, requiring constant summands ($m_i = 0$) for closure. Over $\mathbb{F}_2$, the only valid $4$-variable $0$-irreducible $0$-preserved `ROF` is linear ($1 + x_1 + x_2 + x_3 + x_4$), blocking the $(3, 1) \to P_4$ witness over $\mathbb{F}_2$ and $\mathbb{F}_3$.

4. **Open Frontier & Most Likely Counterexample Mechanism:**
   Proving $M^*(m, k) \le 3m + 2k - 2$ for general coupled $(m \ge 3, k \ge 2)$ remains open. Because $0$-preserved normalized `ROF`s are uniquely determined by their degree-$\le 2$ coefficients over every field, the most plausible counterexample mechanism is an unexpected non-tensor algebraic identity in $\mathcal{F}_{m, k}(\mathbb{F}, n)$ realizing $P_{\Omega(mk)}$ (or $(2, k) \to P_{\Omega(k)}$ tensored across $q$ disjoint blocks to yield $P_{\Omega(k \log m)}$), which would violate the additive threshold $3m + 2k - 2$ for large $m, k$ while potentially preserving a bilinear $O(mk)$ bound.

## Closest Published Relatives & Falsifiability

- **Closest relatives:** Kaplan–Shpilka (`ECCC TR26-076` May 2026 / `LIPIcs.CCC.2026.25` July 2026, `Lemma 7.13` / `Lemma 26`: $(2k+1)$-HoR strictly for $m = 2$, and `Lemma 9.11` orbit lifting); Shpilka–Volkovich (`ECCC TR10-011` `Thm. 8.3` / `Comput. Complex.` 2015 `Thm. 2.41`: $3m$-HoR strictly for $k = 1$); Minahan–Volkovich (`ECCC TR16-171` / `ACM TOCT` 2018: poly-time `ROF` and $\sum_m \mathsf{ROF}$ PIT for $k = 1$); Bisht–Gupta–Volkovich (`ECCC TR23-109` / `LIPIcs.FSTTCS.2023.9` 2023: $\sum_2 \prod \mathsf{ROF}$ and $\sum_3 \mathsf{ROF}^d$ PIT, leaving $m \ge 3$ sums of products open); Medini–Shpilka (`arXiv:2102.05632v2`, `Thm. 1.22` / `Cor. 1.23`: affine orbits of $m = 1, k = 1$ `ROF`); Kaplan–Shpilka–Tal (`arXiv:2611.07106v1` Nov 2026: sums of powers $\sum \alpha_i f_i^d$, distinct from $\sum_m \prod_k \mathsf{ROF}$); Anderson–van Melkebeek–Volkovich (`CC` 2015, multilinear read-$k$); Mahajan–Rao–Sreenivasaiah (`TR15-202` / `Algorithmica` 2016); Hu–van Melkebeek–Morgan (`arXiv:2211.01062` / `ToC` 2024).
- **Direct Falsification Criterion:** Exhibiting a field $\mathbb{F}$, integers $m \ge 3$, $k \ge 2$, $n \ge 3m + 2k - 2$, a nonzero polynomial $F = \sum_{i=1}^m c_i \prod_{j=1}^{m_i} f_{i,j} \in \mathcal{F}_{m, k}(\mathbb{F}, n)$ with irreducible, $0$-irreducible, $0$-preserved `ROF` factors reading each variable at most $k$ times per summand, and a subset $I \subseteq [n]$ of size $|I| \ge 3m + 2k - 2$ such that $\prod_{r \in I} x_r \mid F$ in $\mathbb{F}[x_1, \dots, x_n]$.
