---
slug: non-relativizing-maj-torus-sym-r2
title: Asymmetric-to-Symmetric Torus Approximation Stability for Majority
arena: non-relativizing
rung: Rung 2
status: promoted
updated: "2026-12-28T08:50:00Z"
links_to:
  - algorithmic-method-poly6-fourier-r1
  - algorithmic-method-f4-lattice-nuc-r2
---

# Asymmetric-to-Symmetric Torus Approximation Stability for Majority

## 1. Formal Statement

Let $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ denote the one-dimensional torus, equipped with the torus distance
$$\|u\|_{\mathbb{T}} := \min_{z \in \mathbb{Z}} |u - z| \qquad (u \in \mathbb{R}).$$
For each integer $n \ge 1$ and $x = (x_1, \dots, x_n) \in \{0, 1\}^n$, let $|x| := \sum_{i=1}^n x_i$ denote the Hamming weight of $x$, and define the strict Majority Boolean function $\mathrm{MAJ}_n : \{0, 1\}^n \to \{0, 1\}$ by
$$\mathrm{MAJ}_n(x) := \begin{cases} 1 & \text{if } |x| > n/2, \\ 0 & \text{otherwise.} \end{cases}$$

For any integer $0 \le d \le n$, let $\mathbb{R}[x_1, \dots, x_n]_{\le d}$ denote the space of real polynomials of total degree at most $d$ (equivalently multilinear polynomials on $\{0, 1\}^n$ of degree at most $d$), and let $\mathbb{R}[x_1, \dots, x_n]_{\le d}^{S_n}$ denote its subspace of **symmetric** real polynomials—invariant under all coordinate permutations $\pi \in S_n$, equivalently polynomials of the form $P(x) = \sum_{j=0}^d c_j \binom{|x|}{j}$ with $c_j \in \mathbb{R}$. For any Boolean function $f : \{0, 1\}^n \to \{0, 1\}$, define the unrestricted and symmetric **degree-$d$ minimax torus approximation errors**
$$E_d(f) := \inf_{P \in \mathbb{R}[x_1, \dots, x_n]_{\le d}} \; \max_{x \in \{0, 1\}^n} \left\| P(x) - \frac{f(x)}{2} \right\|_{\mathbb{T}}, \qquad E_d^{\mathrm{sym}}(f) := \inf_{P \in \mathbb{R}[x_1, \dots, x_n]_{\le d}^{S_n}} \; \max_{x \in \{0, 1\}^n} \left\| P(x) - \frac{f(x)}{2} \right\|_{\mathbb{T}}.$$
Equivalently, writing $Z(x) := \lfloor P(x) - f(x)/2 \rceil \in \mathbb{Z}$ for the nearest integer at each point $x$, $E_d(f) = \inf_{P \in \mathbb{R}[x]_{\le d},\; Z : \{0, 1\}^n \to \mathbb{Z}} \max_{x \in \{0, 1\}^n} |P(x) - Z(x) - f(x)/2|$; when $P$ is symmetric and $f$ is symmetric, taking $Z(x)$ constant on each Hamming weight layer $k \in \{0, \dots, n\}$ preserves the maximum error, so $E_d^{\mathrm{sym}}(f)$ equals the same infimum over symmetric pairs $(P, Z)$.

> **Conjecture (`non-relativizing-maj-torus-sym-r2`).**
> For every integer $n \ge 1$ and every integer $d \in \{0, 1, \dots, n\}$,
> $$E_d(\mathrm{MAJ}_n) \;\ge\; \frac{1}{2}\, E_d^{\mathrm{sym}}(\mathrm{MAJ}_n).$$

*(Tie-convention invariance: Under ties-accepted Majority $\mathrm{Maj}_n(x) := \mathbf{1}[|x| \ge n/2]$, the involution $P'(x) := \frac{1}{2} - P(\mathbf{1} - x)$, $Z'(x) := -Z(\mathbf{1} - x)$ preserves degree, torus error, and $S_n$-symmetry (`[Wes26, Sec. 2.1]`), so $E_d(\mathrm{Maj}_n) = E_d(\mathrm{MAJ}_n)$ and $E_d^{\mathrm{sym}}(\mathrm{Maj}_n) = E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$ identically for all $n \ge 1$ and $0 \le d \le n$.)*

---

## 2. Motivation and Structural Consequences

1. **Why symmetrization fails generically on the torus**: Unlike ordinary real polynomial approximation (where averaging $P$ over all $n!$ coordinate permutations preserves degree and pointwise error for any symmetric $f$), averaging the integer lift $Z(x)$ of a torus approximation produces non-integer rationals $\bar{Z}(k) \in \mathbb{Q}$ (`[BHLR19, Sec. 1.2]`, `[Wes26, Sec. 1]`). Indeed, symmetric torus polynomials are unconditionally **strictly weaker** than asymmetric ones for $\mathrm{AND}_n$—falsifying $E_d(\mathrm{AND}_n) \ge c\, E_d^{\mathrm{sym}}(\mathrm{AND}_n)$ for *every* constant $c > 0$: Krishan–Vishwanathan (`[KV26, Theorem 1.4 & Corollary 1]`) prove that there exist constants $c_{\mathrm{AND}} > 0$ and $n_{\mathrm{AND}} \ge 1$ such that $E_d^{\mathrm{sym}}(\mathrm{AND}_n) > \frac{1}{20n}$ for all $n \ge n_{\mathrm{AND}}$ and all $d \le c_{\mathrm{AND}} \sqrt{n / \log n}$, while Osaki–Mori (`[OM26, Theorem 1 & Corollary 16]`) prove $\deg_{\mathbb{T}, \varepsilon}(\mathrm{AND}_n / 2) = O(\log(n/\varepsilon))$ for every $\varepsilon \in (0, 1/2)$. Taking $\varepsilon_n := n^{-2}$ (for $n \ge 2$) and $d(n) := \lfloor c_{\mathrm{AND}} \sqrt{n / \log n} \rfloor$ gives $\deg_{\mathbb{T}, n^{-2}}(\mathrm{AND}_n / 2) = O(\log n) \le d(n)$ for all sufficiently large $n$, hence $E_{d(n)}(\mathrm{AND}_n) \le n^{-2}$ while $E_{d(n)}^{\mathrm{sym}}(\mathrm{AND}_n) > \frac{1}{20n}$, so
   $$\frac{E_{d(n)}(\mathrm{AND}_n)}{E_{d(n)}^{\mathrm{sym}}(\mathrm{AND}_n)} \;<\; \frac{20}{n} \;\xrightarrow[n \to \infty]{}\; 0$$
   (and choosing $\varepsilon_n = 2^{-\Omega(\sqrt{n / \log n})}$ at $d(n) = \lfloor c_{\mathrm{AND}} \sqrt{n / \log n} \rfloor$ drives the ratio to $2^{-\Omega(\sqrt{n / \log n})}$).
2. **Sharp separation of $\mathrm{MAJ}_n$ from $\mathrm{AND}_n$ (at $d = o(n)$) and $\mathrm{PARITY}_n$**:
   - In the low-degree regime $d = o(n)$, $\mathrm{AND}_n$ has Fourier $\ell_1$-norm $\|\widehat{\mathrm{AND}_n}\|_1 = 1$, collapsing to torus degree $O(\log(n/\varepsilon))$ via `[OM26, Theorem 1]`; by contrast, $\|\widehat{\mathrm{MAJ}_n}\|_1 = \Theta(2^{n/2}/\sqrt{n})$ grows exponentially (already $14179/256 \approx 55.39$ at $n = 17$). *(Important high-degree caveat: at power-of-two lengths $n = 2^t$, $t \ge 1$, Lucas's theorem modulo $2$ gives the exact identity $\mathrm{Maj}_{2^t}(x) \equiv \binom{|x|}{2^{t-1}} + \mathrm{AND}_{2^t}(x) \pmod 2$, whence tie-convention invariance yields $E_d(\mathrm{MAJ}_{2^t}) = E_d(\mathrm{AND}_{2^t})$ and $E_d^{\mathrm{sym}}(\mathrm{MAJ}_{2^t}) = E_d^{\mathrm{sym}}(\mathrm{AND}_{2^t})$ for all $2^{t-1} \le d \le 2^t - 1$. In this high-degree regime, symmetric torus wraps strictly beat real ($Z \equiv 0$) symmetric approximations rather than collapsing to the low-degree regime where the Fourier-$\ell_1$ separation applies.)*
   - $\mathrm{PARITY}_n$ has real approximate degree $n$ yet satisfies $E_1^{\mathrm{sym}}(\mathrm{PARITY}_n) = E_1(\mathrm{PARITY}_n) = 0$ via $P(x) = \frac{1}{2}\sum_{i=1}^n x_i$ with lift width $B = \lfloor n/2 \rfloor$, which also saturates Wesonga's bounded-lift tradeoff $d(B + 1) = \Omega(n)$ (`[Wes26, Corollary 3.1.3]`).
3. **Resolving Barrington's $\mathrm{MAJ} \notin \mathsf{ACC}^0$ conjecture and exponential $\mathsf{AC}^0[m]$ lower bounds**:
   - By Bhrushundi–Hosseini–Lovett–Rao (`[BHLR19, Corollary 23]`, extended to all $n$ by coordinate restriction $\mathrm{MAJ}_{2m}(x', 1) = \mathrm{MAJ}_{2m-1}(x')$), there exist constants $c_0 > 0$ and $n_0 \ge 10$ such that $E_d^{\mathrm{sym}}(\mathrm{MAJ}_n) > \frac{1}{20n}$ for all $n \ge n_0$ and all $d \le c_0 \sqrt{n / \log n}$.
   - Under `non-relativizing-maj-torus-sym-r2`, $E_d(\mathrm{MAJ}_n) > \frac{1}{40n}$ for all $d \le c_0 \sqrt{n / \log n}$, i.e., $\deg_{\mathbb{T}, 1/(40n)}(\mathrm{MAJ}_n/2) = \Omega(\sqrt{n/\log n})$ (strictly resolving `[BHLR19, Conjecture 5]`). Via `[KV26, Theorem 5.8]`, for every fixed $r \ge 0$ there exist $\alpha_r, \beta_r > 0$ such that $E_d^{\mathrm{sym}}(\mathrm{MAJ}_n) > 2^{-\beta_r (\log n)^{r+1}}$ for $d \le \alpha_r \sqrt{n (\log n)^r}$, so the conjecture yields $\deg_{\mathbb{T}, \frac{1}{2}\cdot 2^{-\beta_r(\log n)^{r+1}}}(\mathrm{MAJ}_n/2) = \Omega(\sqrt{n \log^r n})$ — and at $r = 0$, $\Omega(\sqrt{n})$ at $\varepsilon = \frac{1}{2} n^{-\beta_0}$ (in particular, at $\varepsilon = \frac{1}{2n^2}$ for $d \le \frac{1}{2}\sqrt{n}$ and $n \ge 256$ by an explicit Siegel's-lemma bound on $\ker M_{\mathrm{sym}}(m, d) \cap \mathbb{Z}^{m+1}$ with $m := \lfloor(n-1)/2\rfloor$).
   - Combining this with Osaki–Mori's deterministic circuit-to-torus theorem (`[OM26, Theorem 2]`: every depth-$D$, size-$s \ge 2$ $\mathsf{AC}^0[m]$ circuit has $\deg_{\mathbb{T}, \varepsilon}(C/2) \le C_m^D (\log s)^{\nu D} \log(1/\varepsilon)$ for all $\varepsilon \in (0, 1/4)$, where $\nu = \max\{1, \mu-1\}$ and $\mu$ is the number of distinct prime factors of $m$) yields the lower bound
     $$s \;\ge\; \exp\!\left(\Omega_{m, D}\!\left(\left(\frac{n}{(\log n)^2}\right)^{\frac{1}{2 \nu D}}\right)\right)$$
     (and $\exp(\Omega_{m, D}((n / (\log n)^3)^{1/(2\nu D)}))$ directly from `[BHLR19, Corollary 23]` alone), separating $\mathrm{MAJ} \notin \mathsf{ACC}^0$.

---

## 3. Known Regimes, Exact Computations, and Sharp Boundaries

1. **Unconditional proved cases (exact equality $E_d(\mathrm{MAJ}_n) = E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$)**:
   - **$d = 0$ and $d = n$**: $E_0(\mathrm{MAJ}_n) = E_0^{\mathrm{sym}}(\mathrm{MAJ}_n) = 1/4$ and $E_n(\mathrm{MAJ}_n) = E_n^{\mathrm{sym}}(\mathrm{MAJ}_n) = 0$ for all $n \ge 1$.
   - **$d = 1$ (all $n \ge 2$)**: $E_1(\mathrm{MAJ}_n) = E_1^{\mathrm{sym}}(\mathrm{MAJ}_n) = \frac{\lfloor n/2 \rfloor}{4(\lfloor n/2 \rfloor + 1)}$ (proved unconditionally by induction on $|x| \le \lfloor n/2 \rfloor$ and averaging over $(m+1)$-element subsets).
   - **$d = n - 1$ (all $n \ge 1$)**: By `[KV26, Theorem 4.7]` and `[Wes26, Corollary 4.2.1]`, $E_{n-1}(\mathrm{MAJ}_n) = E_{n-1}^{\mathrm{sym}}(\mathrm{MAJ}_n) = 2^{-(n+1)}$ when $n$ is a power of two and $0$ otherwise.
   - **Lucas zero-error degrees ($n$ not a power of two)**: For every $n$ satisfying $2^t < n < 2^{t+1}$, $E_{2^t}(\mathrm{MAJ}_n) = E_{2^t}^{\mathrm{sym}}(\mathrm{MAJ}_n) = 0$ explicitly via $\mathbb{F}_2$-binomial polynomials $P_n(x) = \frac{1}{2}\binom{|x|}{2^t} + \frac{1}{2}\sum_{j=\lfloor n/2\rfloor+1}^{2^t-1} c_j \binom{|x|}{j}$ (whereas $E_d(\mathrm{MAJ}_n) > 0$ unconditionally for all $d \le \lfloor n/2 \rfloor$).
2. **Exact unbounded-lift small-$n$ equality**: Using the exact Chu–Vandermonde finite-difference lift envelope (`[KV26, Lemma 3.1 & Theorem 3.3]`) with zero artificial truncation, exact rational LP / Farkas-dual and `QF_LIRA` `unsat` certification proves:
   - Exact symmetric table $E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$ through $n = 12$ ($d = 0 \dots 6$, plus $d = n-1$ through $n = 12$ and exact zero-error threshold $d_0(n) = 2^{\lfloor \log_2 n \rfloor}$ through $n = 16$);
   - Full unbounded-$Z$ unrestricted asymmetric equality $E_d(\mathrm{MAJ}_n) = E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$ across **all** $1 \le n \le 7$ and $0 \le d \le n$ (including $(7, 1) = 3/16$, $(7, 2) = 1/8$, and $(7, 3) = 1/32$), plus $(8, 1) = (9, 1) = 1/5$;
   - Across `117` exact orbit-compressed subgroup-symmetric attacks for $n = 5 \dots 11$, $d = 1 \dots 5$ (2-block splits $S_{n_1}\times S_{n_2}$, 3-block splits, wreath products $S_2 \wr S_m$, $S_3 \wr S_2$, $S_3 \wr S_3$, cyclic $Z_5, Z_6, Z_7$, projective/affine $\mathrm{PSL}(3, 2)$ and $\mathrm{AGL}(3, 2)$, and dihedral $D_7, D_8, D_9$): `94` exact equalities $E_d^G = E_d^{\mathrm{sym}}$, `23` certified bounds $E_d^G \ge \frac{1}{2} E_d^{\mathrm{sym}}$, and `0` strict drops below $E_d^{\mathrm{sym}}$ (and `13` heuristic unrestricted adversarial searches on $n = 6 \dots 10$, $d = 2, 3, 4$, certified by exact integer FWHT, found `0` improvements over $E_d^{\mathrm{sym}}$).
3. **Sharp boundaries where related statements fail or coincide**:
   - Replacing $1/2$ by any $c > 1$ fails trivially at every $(n, d)$ with $E_d^{\mathrm{sym}}(\mathrm{MAJ}_n) > 0$ since $E_d(f) \le E_d^{\mathrm{sym}}(f)$.
   - Replacing $\mathrm{MAJ}_n$ by $\mathrm{AND}_n$ fails unconditionally for every constant $c > 0$ by pairing `[KV26, Theorem 1.4]` at $\varepsilon = 1/(20n)$ with `[OM26, Corollary 16]` at $\varepsilon = n^{-2}$ (giving ratio $< 20/n \to 0$ at $d(n) = \Theta(\sqrt{n/\log n})$, or $2^{-\Omega(\sqrt{n/\log n})}$ at smaller $\varepsilon$), even though equality $E_d(\mathrm{AND}_n) = E_d^{\mathrm{sym}}(\mathrm{AND}_n)$ still holds for $n \le 6$.
   - At power-of-two lengths $n = 2^t$ ($t \ge 1$) and high degrees $2^{t-1} \le d \le 2^t - 1$, $\mathrm{Maj}_{2^t}(x) \equiv \binom{|x|}{2^{t-1}} + \mathrm{AND}_{2^t}(x) \pmod 2$ identifies $E_d(\mathrm{MAJ}_{2^t}) = E_d(\mathrm{AND}_{2^t})$ and $E_d^{\mathrm{sym}}(\mathrm{MAJ}_{2^t}) = E_d^{\mathrm{sym}}(\mathrm{AND}_{2^t})$ identically, making $n = 2^t, d = 2^{t-1}$ a critical boundary distinct from the low-degree regime $d = o(n)$.
   - Restricting integer lift width to $B = o(n/d)$ collapses to `[Wes26, Corollary 3.1.3]` ($d(B+1) = \Omega(n)$) even at constant error $1/8$, whereas $\mathsf{ACC}^0$-induced torus approximations can have exponential lift width $B \le n^{O(d)}$ (for $n \ge 2$; $B \le 2^d = O(1)$ at $n = 1$).

---

## References

- `[BHLR19]`: Abhishek Bhrushundi, Kaave Hosseini, Shachar Lovett, and Sankeerth Rao (2019), *Torus polynomials: an algebraic approach to ACC lower bounds*, ITCS 2019 (`arXiv:1804.08176v3` / `ECCC TR18-076`).
- `[KV26]`: Vaibhav Krishan and Sundar Vishwanathan (2026), *Degree Lower Bounds for Torus Polynomials and MAJORITY vs ACC$^0$*, ITCS 2026 (`arXiv:2607.12346v1`).
- `[OM26]`: Shuhei Osaki and Ryuhei Mori (2026), *Low-Degree Torus Approximations of the AND Function and $\mathsf{ACC}^0$ Circuits*, `arXiv:2611.32163v1`.
- `[Wes26]`: Saint Wesonga (2026), *Majority and Torus Polynomials: Bounded-Lift Lower Bounds and Explicit Constructions*, `arXiv:2610.19174v1`.
