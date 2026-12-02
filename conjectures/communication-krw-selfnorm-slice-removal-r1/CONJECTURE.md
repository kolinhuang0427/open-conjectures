---
slug: communication-krw-selfnorm-slice-removal-r1
title: Self-Normalized Polynomial Fractional Slice-Cover Inequality for 3-Cylinder Intersections
arena: communication-krw
rung: Rung 1
status: promoted
updated: "2026-12-02T11:23:02Z"
---

# Conjecture: Self-Normalized Polynomial Fractional Slice-Cover Inequality for $3$-Cylinder Intersections (`communication-krw-selfnorm-slice-removal-r1`)

## Definitions and Notation

Let $X, Y, Z$ be nonempty finite sets and set $\Omega := X \times Y \times Z$. For any function $u : \Omega \to \mathbb{R}$, write $\mathbb{E}_\Omega[u] := \frac{1}{|\Omega|} \sum_{w \in \Omega} u(w)$.

1. **$3$-Cylinder Intersection:**
   A Boolean function $F : \Omega \to \{0, 1\}$ is a *$3$-cylinder intersection* if there exist Boolean functions $f : X \times Y \to \{0, 1\}$, $g : X \times Z \to \{0, 1\}$, and $h : Y \times Z \to \{0, 1\}$ such that
   $$F(x, y, z) = f(x, y)\, g(x, z)\, h(y, z) \qquad \forall (x, y, z) \in \Omega.$$
   Let $\mu(F) := \mathbb{E}_\Omega[F] = \frac{|F^{-1}(1)|}{|\Omega|} \in [0, 1]$ denote its ambient density.

2. **Slice Function ([`arXiv:2505.01587`](https://arxiv.org/abs/2505.01587), Definition 1.1):**
   A Boolean function $s : \Omega \to \{0, 1\}$ is a *slice function* if there exist subsets $A, B$ in one of the three coordinate partitions such that $s$ takes one of the three factored forms:
   $$s(x, y, z) = \mathbf{1}_A(x, y)\mathbf{1}_B(z), \qquad s(x, y, z) = \mathbf{1}_A(x, z)\mathbf{1}_B(y), \qquad \text{or} \qquad s(x, y, z) = \mathbf{1}_A(y, z)\mathbf{1}_B(x),$$
   where $(A, B) \subseteq (X \times Y) \times Z$, $(X \times Z) \times Y$, or $(Y \times Z) \times X$, respectively.

3. **Admissible Fractional Slice-Cover Value $\mathrm{cov}_{\mathrm{slice}}(F; \tau)$:**
   For any threshold $\tau \in (0, 1]$, let
   $$\mathcal{S}_\tau(\Omega) := \bigl\{ s : \Omega \to \{0, 1\} \;\big|\; s \text{ is a slice function on } \Omega \text{ and } \mathbb{E}_\Omega[s] \ge \tau \bigr\}.$$
   Note that $\mathcal{S}_\tau(\Omega)$ is finite and nonempty because the all-ones slice $s^* \equiv 1$ satisfies $\mathbb{E}_\Omega[s^*] = 1 \ge \tau$. Define the *$\tau$-admissible fractional slice-cover value* of $F : \Omega \to \{0, 1\}$ by the linear program
   $$\mathrm{cov}_{\mathrm{slice}}(F; \tau) := \min\left\{ \sum_{s \in \mathcal{S}_\tau(\Omega)} c_s\, \mathbb{E}_\Omega[s] \;\middle|\; c_s \ge 0 \;\forall s \in \mathcal{S}_\tau(\Omega),\quad \sum_{s \in \mathcal{S}_\tau(\Omega)} c_s\, s(w) \ge F(w) \;\forall w \in \Omega \right\}.$$

4. **Equivalent Dual Evasiveness Formulation:**
   By strong linear programming duality, $\mathrm{cov}_{\mathrm{slice}}(F; \tau)$ equals
   $$\max\left\{ \sum_{w \in \Omega} F(w)\, p(w) \;\middle|\; p : \Omega \to \mathbb{R}_{\ge 0},\quad \sum_{w \in \Omega} s(w)\, p(w) \le \mathbb{E}_\Omega[s] \;\forall s \in \mathcal{S}_\tau(\Omega) \right\}.$$
   Equivalently, $\mathrm{cov}_{\mathrm{slice}}(F; \tau) \le \mu^{1/4}$ holds for a nonempty $F$ ($\mu = \mu(F) > 0$) at $\tau = \mu$ if and only if every probability distribution $\mathcal{D}$ supported on $\operatorname{supp}(F)$ admits at least one slice $s \in \mathcal{S}_\mu(\Omega)$ satisfying
   $$\mathbb{E}_{w \sim \mathcal{D}}[s(w)] \;\ge\; \mu^{-1/4}\, \mathbb{E}_{w \sim \Omega}[s(w)].$$

## Statement

> **Conjecture (`communication-krw-selfnorm-slice-removal-r1`).**  
> For every nonempty finite product set $\Omega = X \times Y \times Z$ and every $3$-cylinder intersection $F : \Omega \to \{0, 1\}$ of density $\mu := \mathbb{E}_\Omega[F] \in (0, 1]$, the self-normalized fractional slice-cover value at threshold $\tau = \mu$ satisfies
> $$\mathrm{cov}_{\mathrm{slice}}(F;\, \mu) \;\le\; \mu^{1/4}, \qquad \text{equivalently} \qquad \bigl(\mathrm{cov}_{\mathrm{slice}}(F;\, \mu)\bigr)^4 \;\le\; \mu.$$
> In dual form: for every probability distribution $\mathcal{D}$ supported on $\operatorname{supp}(F)$, there exists a slice function $s$ on $\Omega$ with $\mathbb{E}_\Omega[s] \ge \mu$ such that $\mathbb{E}_{w \sim \mathcal{D}}[s(w)] \ge \mu^{-1/4}\, \mathbb{E}_\Omega[s(w)]$.

## Context

Kelley and Lyu ([`arXiv:2505.01587`](https://arxiv.org/abs/2505.01587), `Theorem 4.1`) proved a quasipolynomial fractional slice-removal lemma: for $\mu \le 2^{-d}$, $\mathrm{cov}_{\mathrm{slice}}(F; 2^{-O(d)}) \le 2^{-\Omega(d^{1/2})}$, yielding an explicit separation between public-coin randomized $3$-party Number-on-Forehead ($\mathrm{NOF}$) communication complexity ($O(1)$ bits) and nondeterministic $3$-$\mathrm{NOF}$ complexity ($\Omega((\log N)^{1/2})$ bits) for the $\mathbb{F}_q^k$ inner-product equality set (`Theorem 1.3`). In `Footnote 11` of [`arXiv:2505.01587`](https://arxiv.org/abs/2505.01587), Kelley and Lyu noted that no Behrend-type or other obstruction is known even to dramatic quantitative improvements of slice removal.

This conjecture isolates a sharp, parameter-free, self-normalized polynomial form of slice removal:
1. **Self-normalization at $\tau = \mu$:** Setting the minimum slice density equal to $\mu = \mathbb{E}_\Omega[F]$ (rather than $2^{-O(d)}$ or $\mu^2$) prevents trivial single-fiber covers $A \times \{z\}$ whenever $\mu > 1/|Z|$ while keeping every $1$-cylinder cover ($f \cdot 1$, $g \cdot 1$, $h \cdot 1$) admissible, giving the immediate structural upper bound $\mathrm{cov}_{\mathrm{slice}}(F; \mu) \le \min(\mathbb{E}[f], \mathbb{E}[g], \mathbb{E}[h])$.
2. **Calibration of exponent $1/4$:** Exponent $1/2$ fails already on the all-distinct triple set $F_{\ne}(4)$ ($\mu = 3/8$, $\mathrm{cov}_{\mathrm{slice}} = 9/14 > \sqrt{3/8}$), and exponent $1/3$ fails unconditionally on $F_{\ne}(m)$ for every $m \ge 9$ ($m=9$: $1568/1773 > (56/81)^{1/3}$). Exponent $1/4$ clears $F_{\ne}(m)$ strictly for all $m \ge 3$ and clears tested small-$n$, Ruzsa–Szemerédi, inner-product, tensor-power, and Cayley cylinder intersections.
3. **Optimal $3$-$\mathrm{NOF}$ separation:** Combined with a Fourier–Lindsey evasiveness bound on the $\mathbb{F}_q^{10}$ inner-product equality predicate $D_q(x, y, z) := \mathbf{1}[\langle x, y \rangle = \langle x, z \rangle = \langle y, z \rangle]$ ($N = q^{10}$, giving $\mathbb{E}_{D_q}[S] < 2\,\mathbb{E}_\Omega[S]$ for all slices of density $\ge q^{-3}$), the inequality boosts the explicit $\mathrm{BPP}_3^{\mathrm{NOF}}(D_q) \le 5$ versus $\mathrm{NP}_3^{\mathrm{NOF}}(D_q) \ge \frac{1}{20}\log_2 N - 2 = \Omega(\log N)$ separation to the asymptotically optimal $\Theta(\log N)$ scale (matching $\mathrm{D}_3^{\mathrm{NOF}}(D_q) \le \lceil\log_2 q\rceil + 2$ up to a factor of $2$).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **$1$-cylinder cover regime ($\min(\mathbb{E}[f], \mathbb{E}[g], \mathbb{E}[h]) \le \mu^{1/4}$)**: Since $f(x, y)\mathbf{1}_Z(z)$, $g(x, z)\mathbf{1}_Y(y)$, and $h(y, z)\mathbf{1}_X(x)$ are all slice functions of density at least $\mu$, $\mathrm{cov}_{\mathrm{slice}}(F; \mu) \le \min(\mathbb{E}[f], \mathbb{E}[g], \mathbb{E}[h])$ holds unconditionally.
   - **High-density regime ($\mu \ge 0.43165$)**: Because $1 - F \le (1 - f) + (1 - g) + (1 - h)$, every $3$-cylinder intersection satisfies $\min(\mathbb{E}[f], \mathbb{E}[g], \mathbb{E}[h]) \le \frac{2 + \mu}{3} \le \mu^{1/4}$ for all $\mu \ge (t^*)^4 \approx 0.43165$ (where $(t^*)^3 + (t^*)^2 + t^* - 2 = 0$).
   - **Behrend / Ruzsa–Szemerédi constructions and arbitrary blowups**: For any odd $m \ge 3$, any nonempty $3$-AP-free set $S \subseteq \mathbb{Z}_m$ of density $\rho = |S|/m$, and any blowup $B \ge 1$, the Ruzsa–Szemerédi cylinder intersection $F_{\mathrm{RS}}^{(B)}$ ($\mu = \rho/m$) requires cylinder-cover cost $\rho = 2^{-\Theta(\sqrt{\log m})}$, whereas partitioning $Z$ into $\lceil\sqrt{m}\rceil$ balanced blocks yields $\mathrm{cov}_{\mathrm{slice}}(F_{\mathrm{RS}}^{(B)}; \mu) \le \sqrt{\rho\mu} + 7\mu = (\sqrt{\rho} + o(1))\mu^{1/2} \ll \mu^{1/4}$.
   - **Diagonal family $\mathrm{Diag}(M)$**: Satisfies $\mathrm{cov}_{\mathrm{slice}}(\mathrm{Diag}(M); M^{-2}) \ge \lceil\sqrt{M}\rceil / M^2$ (attaining $M^{-3/2} = \mu^{3/4}$ when $M = r^2$, with exact values $1/2$ at $M = 2$, $2/9$ at $M = 3$, and $1/8$ at $M = 4$).
   - **All-distinct triple family $F_{\ne}(m)$**: Exact closed form $\mathrm{cov}_{\mathrm{slice}}(F_{\ne}(m); \mu_m) = \frac{(m-1)^2(m-2)^2}{m(m^3 - 5m^2 + 8m - 2)} < 1 - \frac{1}{m} < \mu_m^{1/4}$ for all $m \ge 4$ (and $4/9 < (2/9)^{1/4}$ at $m = 3$), verified by exact rational arithmetic up to $m = 100$ ($\mu_{100} = 4851/5000$, $\mathrm{cov}^4/\mu \le 970299/980000 \approx 0.990101$).
   - **Exhaustive small grids and structured families**: Verified by exact rational linear programming across all $165$ distinct $3$-cylinder intersections on $2 \times 2 \times 2$, all $1{,}581$ on $2 \times 2 \times 3$, all $685$ canonical $S_2 \times S_3 \times S_3$-orbits on $2 \times 3 \times 3$, tensor powers ($F_{\ne}(3)^{\otimes 2}$, $F_{\ne}(4)^{\otimes 2}$, $\mathrm{IP}_{\mathbb{F}_3}^{\otimes 2}$), Cayley/Latin/Fano/$\mathbb{F}_q^r$ inner-product intersections, and blowups.

2. **Nearest known FALSE / sharpness regimes** *(showing every hypothesis is essential)*:
   - **Tightening exponent to $1/2$ or $1/3$**: **FALSE** — on $F_{\ne}(4)$ ($\mu = 3/8$), $\mathrm{cov}_{\mathrm{slice}}(F_{\ne}(4); 3/8) = 9/14 \approx 0.642857 > \sqrt{3/8} \approx 0.612372$; on $F_{\ne}(m)$, $\mathrm{cov}_{\mathrm{slice}}(F_{\ne}(m); \mu_m) > \mu_m^{1/3}$ unconditionally for **every** integer $m \ge 9$ (e.g., at $m = 9$, $1568/1773 \approx 0.884377 > (56/81)^{1/3} \approx 0.884235$).
   - **Dropping the $3$-cylinder-intersection hypothesis**: **FALSE** — for uniformly random subsets $F \subseteq [N]^3$ of density $\mu \in (0, 1/32)$, $\mathrm{cov}_{\mathrm{slice}}(F; \mu) \ge 1/2 > \mu^{1/4}$ with high probability as $N \to \infty$ (and explicitly on $2 \times 2 \times 2$ parity, $4 \times 4 \times 4$ Latin-cube complement, and $11 \times 11 \times 11$ non-intersection subsets).
   - **Raising the slice threshold $\tau$ above $\mu^{1/4}$**: **FALSE** — for every nonempty $F$ and every $\tau \in (0, 1]$, $\mathrm{cov}_{\mathrm{slice}}(F; \tau) \ge \tau$ unconditionally, so $\tau = \mu^{1/5}$ violates $\mathrm{cov}_{\mathrm{slice}}(F; \tau) \le \mu^{1/4}$ for every $\mu \in (0, 1)$.
   - **Why single-subcube grid-norm proofs stall at $2^{-\Omega(d^{1/2})}$**: On the $\mathbb{F}_q^2$ point-line incidence matrix $\tilde{M}$ ($\|\tilde{M}\|_1 = 1/q$, $\|\tilde{M}\|_\infty / \|\tilde{M}\|_1 = q$), $\|\tilde{M}\|_{\overline{3}, \overline{3}} \le 2\|\tilde{M}\|_1$ for every prime power $q \ge 2$ while $\|\tilde{M}\|_{U(2,3)} / \|\tilde{M}\|_1 = (q + 1 - 1/q)^{1/6} \to \infty$, locking any proof routed through `arXiv:2505.01587` `Lemma 3.2` and `Section 4.1` at $2^{-\Omega(d^{1/2})}$.

3. **Open frontier**:
   - **Sparse and intermediate-density regime ($\mu < 0.43165$ with $\min(\mathbb{E}[f], \mathbb{E}[g], \mathbb{E}[h]) > \mu^{1/4}$)**: Establishing polynomial slice removal beyond single-subcube potential arguments via multi-subcube slice decompositions or direct tripartite correlation inequalities on balanced grids with large $N = |X| = |Y| = |Z|$ and $\mu \ll 1/N$ or $\mu \in (N^{-1}, N^{-1/4})$.
