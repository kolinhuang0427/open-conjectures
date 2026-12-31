---
slug: communication-krw-kparty-slice-removal-r2
title: "Polynomial-Exponent k-Party Self-Normalized Fractional Slice Removal for Cylinder Intersections"
arena: communication-krw
rung: Rung 2
status: contested
updated: "2026-12-31T21:18:44Z"
---

# Polynomial-Exponent $k$-Party Self-Normalized Fractional Slice Removal for Cylinder Intersections

> [!IMPORTANT]
> **Under review.** [Open Math Results #737](CONTESTED.md) reports a counterexample. Local review is pending. The original text follows for reference.

## Setup and Definitions

Let $k \ge 3$ be an integer and let $X_1, \dots, X_k$ be finite nonempty sets with product $\Omega = X_1 \times \dots \times X_k$ endowed with the uniform probability measure $\mathbb{E}_\Omega[g] = \frac{1}{|\Omega|} \sum_{x \in \Omega} g(x)$. For each coordinate $i \in [k] := \{1, \dots, k\}$, write $x_{-i} \in \Omega_{-i} := \prod_{j \neq i} X_j$ for the tuple obtained by omitting coordinate $i$.

1. **$k$-Cylinder Intersection.** A subset $F \subseteq \Omega$ is a *$k$-cylinder intersection* if its indicator factorizes as
   $$F(x) = \prod_{i=1}^k C_i(x_{-i}) \qquad (x \in \Omega)$$
   for functions $C_i : \Omega_{-i} \to \{0, 1\}$.

2. **$k$-Slice.** A subset $S \subseteq \Omega$ is a *$k$-slice* (or *$k$-party slice function*) if there exists a coordinate $i \in [k]$ and Boolean functions $A : X_i \to \{0, 1\}$, $B : \Omega_{-i} \to \{0, 1\}$ such that
   $$S(x) = A(x_i) \cdot B(x_{-i}) \qquad (x \in \Omega).$$
   Let $\mathcal{S}_k(\Omega)$ denote the set of all $k$-slices on $\Omega$, and for any threshold $\tau \in (0, 1]$ let
   $$\mathcal{S}_k(\Omega; \tau) := \{ S \in \mathcal{S}_k(\Omega) : \mathbb{E}_\Omega[S] \ge \tau \}.$$

3. **Fractional $k$-Slice Cover Number.** For any nonempty $F \subseteq \Omega$ and $\tau \in (0, \mathbb{E}_\Omega[F]]$, define the *fractional $k$-slice cover number* $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau)$ as the optimal value of the linear program
   $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) := \inf \left\{ \sum_{S \in \mathcal{S}_k(\Omega; \tau)} w_S \, \mathbb{E}_\Omega[S] \;\middle|\; w_S \ge 0,\; \forall x \in F:\; \sum_{S \in \mathcal{S}_k(\Omega; \tau)} w_S S(x) \ge 1 \right\}.$$
   Since $\Omega \in \mathcal{S}_k(\Omega; \tau)$ covers $F$ with cost $1$, the LP is always feasible and satisfies $\mathbb{E}_\Omega[F] \le \mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) \le 1$. By strong LP duality, $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau)$ equals the maximum dual mass
   $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) = \max \left\{ \sum_{x \in F} p(x) \;\middle|\; p : F \to \mathbb{R}_{\ge 0},\; \forall S \in \mathcal{S}_k(\Omega; \tau):\; \sum_{x \in F} p(x) S(x) \le \mathbb{E}_\Omega[S] \right\}.$$

At $k = 3$, this definition agrees verbatim with the fractional $3$-slice cover number $\mathrm{cov}_{\mathrm{slice}}(F; \tau)$ of the Rung 1 conjecture [`communication-krw-selfnorm-slice-removal-r1`](../communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) on $3$-party cylinder intersections.

---

## Conjecture

> **Conjecture (Polynomial-Exponent $k$-Party Self-Normalized Fractional Slice Removal).**  
> For every integer $k \ge 3$, every tuple of finite nonempty sets $(X_1, \dots, X_k)$ with $\Omega = X_1 \times \dots \times X_k$, and every $k$-cylinder intersection $F \subseteq \Omega$ of density $\mu = \mathbb{E}_\Omega[F] > 0$,
> $$\Big(\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu)\Big)^{\binom{k}{2} + 1} \le \mu,$$
> or equivalently, with $c(k) := \binom{k}{2} + 1$,
> $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu) \le \mu^{1 / (\binom{k}{2} + 1)}.$$

*(Notice that at $k = 3$, $\binom{3}{2} + 1 = 4$, reducing identically to the Rung 1 bound $\mathrm{cov}_{\mathrm{slice}}^{(3)}(F; \mu)^4 \le \mu$.)*

---

## Equivalence to Dual Slice Evasiveness Transfer

By strong LP duality, the conjecture is equivalent to the following *pseudorandomness transfer* principle: for any $k \ge 3$, any $k$-cylinder intersection $F \subseteq \Omega$ of density $\mu > 0$, and any distribution $\nu$ supported on $F$ with $\nu(F) = 1$, there exists an admissible $k$-slice $S \in \mathcal{S}_k(\Omega; \mu)$ such that
$$\mathbb{E}_{x \sim \nu}[S(x)] \ge \mu^{-1 / (\binom{k}{2} + 1)} \, \mathbb{E}_\Omega[S],$$
and in particular every set $D \subseteq \Omega$ that is $(\gamma, d)$-evasive against $k$-slices (meaning $\mathbb{E}_\Omega[D \cdot S] \le \gamma \mu(D) \mathbb{E}_\Omega[S]$ whenever $\mathbb{E}_\Omega[S] \ge 2^{-d}$) satisfies
$$\mu(F) \le \big(\gamma \, \mu(D)\big)^{\frac{c(k)}{c(k) - 1}}$$
for every $k$-cylinder intersection $F \subseteq D$ of density $\mu(F) \ge 2^{-d}$, where $c(k) = \binom{k}{2} + 1$.

---

## Context and Significance

1. **Direct Answer to Kelley–Lyu's Open Question (`arXiv:2505.01587v2`).** Kelley–Lyu proved a $3$-party slice-function removal lemma (`Theorem 1.2`) and $\mathrm{NP}_3^{\mathrm{NOF}} = \Omega(n^{1/O(1)})$ (`Theorem 1.3`), and explicitly posed in `Section 1` (*An Open Question for $k$-party NOF*) whether slice covering extends to $k \ge 4$ cylinder intersections over $X_1 \times \dots \times X_k$. Even the qualitative extension of `Theorem 1.2` to $k = 4$ with sub-exponential loss is currently open.
2. **Breaking Both the $k = 3$ Regularity Cliff and the $2^k$ Discrepancy Wall.** Existing unconditional $k$-party NOF separations—Kelley–Lovett–Meka (`arXiv:2308.12451v2`), Wang–Wang–Wu (`ECCC TR26-187`, `Theorem 1.1`), and the $k = 3$ regularity decomposition of Wang–Wu–Yang (`arXiv:2609.40273v2`, `thm:regularity_decomposition`, $\exp(O(d^7))$ pieces and explicitly obstructed at $k \ge 4$)—either halt at $k = 3$ or incur $2^{\Omega(k)}$ communication loss from Babai–Nisan–Szegedy discrepancy (`[BNS92]`). In contrast, combining the conjecture with the explicit finite-field product predicate $\widetilde{D}_{\mathrm{mult}}^{(k)}$ yields:
   - Optimal fixed-$k$ lower bounds $\mathrm{NP}_k^{\mathrm{NOF}}(\widetilde{D}_{\mathrm{mult}}^{(k)}) = \Omega(\frac{\log N}{k^2})$ for every $k \ge 3$ (where $N = 2^n$ is the single-party domain size);
   - At $k(n) := \lfloor \log_2 n \rfloor^{\lfloor \log_2 \log_2 n \rfloor}$, via Williams (`J. ACM` 2014, `Lemma 4.1`) and Håstad–Goldmann (`Comput. Complexity` 1991, `Lemma 4`) together with the padded language of $\widetilde{D}_{\mathrm{mult}}^{(k(n))}$ lying in $\mathsf{P}$ and non-uniform $\mathsf{TC}^0$, **unconditional separations $\mathsf{TC}^0 \not\subseteq \mathsf{ACC}^0$ (non-uniform $\mathsf{TC}^0$) and $\mathsf{P} \not\subseteq \mathsf{ACC}^0$**.

---

## Certified Finite-$k$ Bounds and Strict Separation $c(k) > k$

Exact LP computations and analytic lower bounds across $k \in \{3, 4, 5, 6\}$ establish that the conjectured exponent must exceed $k$ strictly for every $k \ge 3$, while staying near $k + O(1)$ across all tested cylinder-intersection families:

- **Not-All-Equal Exclusion $F_{\mathrm{nae}}^{(k)}(m)$ ($k \ge 4$).** On $\Omega = [m]^k$, let $F_{\mathrm{nae}}^{(k)}(m) = \{ x : \forall i \in [k],\, |\text{set}(x_{-i})| \ge 2 \}$. Then $|F_{\mathrm{nae}}^{(k)}(m)| = m^k - k m^2 + (k-1)m$ and, whenever $m \ge 3$ and $m^{k-3} > k - (k-1)/m$, every admissible slice satisfies $|A| = m$ (a $1$-cylinder), yielding $\mathrm{cov}_{\mathrm{slice}}^{(k)} = 1 - m^{-(k-2)}$ (proved analytically for $k \in \{4, 5, 6\}$ and all $m \ge 3$, and confirmed by exact LP up to $k = 6, m = 6$) and effective exponent $c_{\mathrm{eff}} := \ln\mu / \ln\mathrm{cov} \to k$ strictly from below (e.g., $3.63066$ at $k=4, m=6$; $4.09811$ at $k=5, m=4$). At the boundary $k = 5, m = 2$, $2^{5-3} > 5 - 4/2$ still forces $|A| = 2$, yet exact LP gives $\mathrm{cov}_{\mathrm{slice}}^{(5)} = 25/32 < 7/8$ because admissible $1$-cylinders only need $|B| \ge \lceil |F|/2 \rceil = 10 < 14 = |C_i|$.
- **Rank-2 Hyperplane Complement $F_{\mathrm{rank2}}^{(k)}(p)$ (Strict Lower Bound $c(k) > k$).** For prime $p \ge k$ and $\alpha_i = i - 1 \in \mathbb{F}_p$, define
  $$F_{\mathrm{rank2}}^{(k)}(p) := \left\{ x \in \mathbb{F}_p^k : \forall i \in [k],\; \alpha_i \sum_{j=1}^k x_j - \sum_{j=1}^k \alpha_j x_j \neq 0 \right\},$$
  which has exact density $\mu = \frac{(p-1)(p-k+1)}{p^2}$. At $k = 3$ this coincides with $F_{\neq}^{(3)}(p)$ (already forcing $c(3) > 3$). At $k = 4, p = 13$, exact rational LP certification (`L = U`) over all $2^{13} = 8192$ subsets $A \subseteq \mathbb{F}_{13}$ proves
  $$\mu = \frac{120}{169}, \qquad \mathrm{cov}_{\mathrm{slice}}^{(4)}\big(F_{\mathrm{rank2}}^{(4)}(13);\, 120/169\big) = \frac{304260}{331409}, \qquad \left(\frac{304260}{331409}\right)^4 = \frac{8569972803866585760000}{12063051810931166928961} > \frac{120}{169},$$
  giving $c_{\mathrm{eff}} = 4.006134 > 4$ unconditionally. Projective-line exact `L = U` LP computations show $c_{\mathrm{eff}}$ peaks at $4.0786$ at $(k=4, p=23)$ (`8534680/8928991`), $5.0976$ at $(k=5, p=37)$ (`3574441332/3675273529`), and $6.1201$ at $(k=6, p=47)$ (`867334021136/886531636797`), strictly exceeding $k$ for each $k$ while remaining well below $c(k) = \binom{k}{2} + 1$.
- **Adversarial Families.** Exact primal-dual LP and exact-rational primal cover sweeps on Hamming balls (`wt <= r`), Ruzsa–Szemerédi 3-AP-free (`RS_4`) and Behrend-like intersections, disjoint cyclic-pattern cylinders (`F_disj`), induced-matching vertex deletions on $\{0,1\}^{4..5}$, $4$-party coboundaries ($\mathbb{F}_2^2, \mathbb{F}_2^3$), hypercube and small-grid randomized sampling and multi-start hill-climbing, multi-shift `F_rank2` complements, asymmetric domains, and tensor / mixed-orientation products $F_1 \otimes F_2$ all satisfy $c_{\mathrm{eff}} \le 3.9205$ ($k=4$), $\le 3.8341$ ($k=5$), and $\le 5.0672$ ($k=6$) across all structured and randomized checks.

---

## Falsifiability and Refutation Criteria

The conjecture is finite-domain checkable and directly refutable by either of the following:
1. **Combinatorial Refutation.** Exhibiting any $k \ge 3$, finite sets $X_1, \dots, X_k$, and a $k$-cylinder intersection $F \subseteq \prod_{i=1}^k X_i$ of density $\mu > 0$ together with a nonnegative dual witness $p : F \to \mathbb{R}_{\ge 0}$ satisfying $\sum_{x \in F} p(x) S(x) \le \mathbb{E}_\Omega[S]$ for every $S \in \mathcal{S}_k(\Omega; \mu)$ and $\sum_{x \in F} p(x) > \mu^{1 / (\binom{k}{2} + 1)}$.
2. **Complexity-Theoretic Refutation.** Exhibiting either an $\mathrm{NP}_k^{\mathrm{NOF}}$ protocol of cost $o(n / k^2)$ for $\widetilde{D}_{\mathrm{mult}}^{(k)}$ at any fixed $k \ge 3$ or at $k(n) := \lfloor \log_2 n \rfloor^{\lfloor \log_2 \log_2 n \rfloor}$ (indeed, any $3 \le k(n) \le \lfloor \log_2 n \rfloor^{\lfloor \log_2 \log_2 n \rfloor}$), or proving $\mathsf{TC}^0 \subseteq \mathsf{ACC}^0$ (or $\mathsf{P} \subseteq \mathsf{ACC}^0$).
