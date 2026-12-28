---
slug: magnification-meta-distinct-3xor-disperser-r2
title: Zero-Error Dispersion for Distinct Overlapping 3-XOR Linear Families up to Stretch N/2 and Deficiency Theta(N^{2/3})
arena: magnification-meta
rung: Rung 2
status: promoted
updated: "2026-12-28T20:05:00Z"
links_to:
  - magnification-meta-disjoint-3xor-disperser-r1
  - magnification-meta-nonadaptive-mkp-r2
---

# Conjecture: Zero-Error Dispersion for Distinct Overlapping $3$-XOR Linear Families up to Stretch $N/2$ and Deficiency $\Theta(N^{2/3})$ (`magnification-meta-distinct-3xor-disperser-r2`)

## Formal Definitions

Let $N \ge 6$ be an integer, and write $[N] := \{0, 1, \dots, N - 1\}$. Let $m$ and $\Delta$ be integers satisfying
$$1 \le m \le \lfloor N / 2 \rfloor, \qquad \Delta \ge 1, \qquad 16 m \, \Delta(\Delta + 1)(\Delta + 2) \;\le\; N(N - 1)(N - 2).$$

1. **Distinct Overlapping $3$-XOR Map Family $\mathcal{F}^{\oplus 3,\mathrm{dist}}_{N, m}$:**
   Let $\binom{[N]}{3}$ denote the set of all $\binom{N}{3}$ three-element subsets of $[N]$, and let $\mathcal{U}^{\oplus 3}_{N, m} := \binom{\binom{[N]}{3}}{m}$ denote the collection of all unordered $m$-subsets $A = \{T_1, \dots, T_m\}$ of pairwise **distinct** triples $T_j \subset [N]$ (which may overlap arbitrarily in $0, 1,$ or $2$ coordinates), of exact cardinality
   $$|\mathcal{U}^{\oplus 3}_{N, m}| \;=\; \binom{\binom{N}{3}}{m}.$$
   Ordering the elements of $A$ lexicographically as $(T_1, \dots, T_m)$ defines a linear map $f_A : \{0, 1\}^N \to \{0, 1\}^m$ given coordinatewise for $x = (x_0, \dots, x_{N-1}) \in \{0, 1\}^N$ and $1 \le j \le m$ by
   $$f_A(x)_j \;:=\; \bigoplus_{i \in T_j} x_i \pmod 2.$$
   Let $\mathcal{F}^{\oplus 3,\mathrm{dist}}_{N, m}$ denote the uniform probability distribution over $\{f_A : A \in \mathcal{U}^{\oplus 3}_{N, m}\}$. Notice that surjectivity $f_A(S) = \{0, 1\}^m$ is invariant under permuting the $m$ coordinates, so sampling $A$ uniformly from $\mathcal{U}^{\oplus 3}_{N, m}$ induces the exact same failure probability as sampling an ordered $m$-tuple of pairwise distinct triples without replacement (`m!` multiplicity cancels). Unlike disjoint $3$-XOR, maps in $\mathcal{F}^{\oplus 3,\mathrm{dist}}_{N, m}$ can have column weight $> 1$ and can be rank-deficient over $\mathbb{F}_2$ ($\operatorname{rank}_{\mathbb{F}_2}(A) < m$, starting at $m \ge 4, N \ge 5$).

2. **Zero-Error Disperser Failure Count:**
   For any subset $S \subseteq \{0, 1\}^N$, define
   $$\operatorname{Fail}^{\mathrm{dist}}_{N, m}(S) \;:=\; \bigl|\bigl\{A \in \mathcal{U}^{\oplus 3}_{N, m} : f_A(S) \neq \{0, 1\}^m\bigr\}\bigr|,$$
   where $f_A(S) := \{f_A(x) : x \in S\}$. In particular, whenever $\operatorname{rank}_{\mathbb{F}_2}(A) < m$, we have $|f_A(\{0, 1\}^N)| < 2^m$, so $A$ is counted in $\operatorname{Fail}^{\mathrm{dist}}_{N, m}(S)$ for every $S \subseteq \{0, 1\}^N$.

3. **Normalized Error Function:**
   For valid $(N, m, \Delta)$, set
   $$\varepsilon_8(N, m, \Delta) \;:=\; \frac{8 m \, \Delta(\Delta + 1)(\Delta + 2)}{N(N - 1)(N - 2)} \;=\; \frac{8 m \binom{\Delta + 2}{3}}{\binom{N}{3}}.$$
   The parameter constraint $16 m \Delta(\Delta + 1)(\Delta + 2) \le N(N - 1)(N - 2)$ is precisely $\varepsilon_8(N, m, \Delta) \le \frac{1}{2}$.

## Main Conjecture Statement

> **Conjecture (`magnification-meta-distinct-3xor-disperser-r2`, `Rung 2`)**
>
> For every integer $N \ge 6$, every integer $m$ satisfying $1 \le m \le \lfloor N / 2 \rfloor$, every integer $\Delta \ge 1$ satisfying
> $$16 m \, \Delta(\Delta + 1)(\Delta + 2) \;\le\; N(N - 1)(N - 2),$$
> and every subset $S \subseteq \{0, 1\}^N$ of cardinality $|S| \ge 2^{N - \Delta}$, the distinct $3$-XOR failure count satisfies the exact integer inequality
> $$N(N - 1)(N - 2) \cdot \operatorname{Fail}^{\mathrm{dist}}_{N, m}(S) \;\le\; 8 m \, \Delta(\Delta + 1)(\Delta + 2) \cdot |\mathcal{U}^{\oplus 3}_{N, m}|$$
> (equivalently, $\Pr_{A \sim \mathcal{U}^{\oplus 3}_{N, m}}\!\bigl[f_A(S) \neq \{0, 1\}^m\bigr] \le \varepsilon_8(N, m, \Delta) \le \dfrac{1}{2}$).

*(All quantifiers are finite and integer-exact over $\mathbb{Z}_{\ge 0}$, with zero hidden constants and no floating-point parameters. Notable admissible slices at maximal linear stretch $m = \lfloor N / 2 \rfloor$ include: (i) $\Delta = \lfloor \log_2 N \rfloor$ for all $N \ge 43$, with $\varepsilon_8 = O((\log N)^3 / N^2)$; (ii) $\Delta = \lfloor \sqrt{N} \rfloor$ for all $N \ge 105$, with $\varepsilon_8 = O(N^{-1/2})$; and (iii) $\Delta = \lfloor \frac{2}{5} N^{2/3} \rfloor$ for all $N \ge 33$, with $\varepsilon_8 \le \frac{1}{2}$, matching the optimal $\Delta = \Theta(N^{2/3})$ exponent dictated by coordinate subcubes.)*

### Finite-$N$ Testable Specializations

- **Exact small-$N$ exhaustive slice** (all $35$ admissible triples for $6 \le N \le 12$, starting at $(6, 1, 1)$, $(7, 2, 1)$, $(8, 3, 1)$, $(9, 4, 1)$, $(10, 5, 1)$, $(11, 2, 2)$, $(12, 3, 2)$): exact integer bounds against arbitrary subsets $S$ of size $2^{N - \Delta}$, all codimension-$\Delta$ affine subspaces (`bit_fixing`, `pair_parity`, `triple_parity`, `overlap_triple_parity`, `all_equal`, all weight-$w$ hyperplanes, Fano/Hamming dual codes), and non-affine varieties/balls.
- **Exact motif and $\Delta = 1$ slice** ($m = \lfloor N/2 \rfloor$, $\Delta = 1$ for $N \ge 9$, and $m = \lfloor 2N/5 \rfloor$, $\Delta = 1$ for $N \ge 8$): `rank(A) < m` plus `e_0 in rowspan(A)` stays strictly below $\varepsilon_8$ (asymptotic $k \le 4$ motif ratio $243/384 = 0.6328125$ at $m = \lfloor N/2 \rfloor$; finite-$N$ $k \ge 5$ even-row dependencies push the empirical $\{x_0 = 0\}$ ratio up to $\approx 0.728$ around $N = 60\text{--}100$, still strictly below $1$).
- **Exact Hamming-ball slice** ($N \in \{15, 16, 20, 30, 40\}$, $m = \lfloor N/2 \rfloor$, $\Delta \in \{2, 3, 4\}$): $\min\{|x| : f_A(x) = 1^m\}$ inside the Hamming ball of size $\ge 2^{N-\Delta}$.

## Context & Ladder Climb

In `ECCC TR26-196` / [`arXiv:2609.23228v1`](https://arxiv.org/abs/2609.23228) (Li–Ren–Zhong, September 2026), Definition 3.1 introduces $(k, \varepsilon)$ zero-error disperser families to transform $(1 - 2^{-\Delta})$-secure demi-bits generators $G : \{0, 1\}^n \to \{0, 1\}^N$ into average-case hard $\mathsf{Avoid}$ instances (`Theorem 4.1`), uniform proof complexity generators (`Theorem 4.3`), and (with Lipschitzness, `Definition 6.3`) average-case hard $\mathsf{RemotePoint}$ instances (`Theorem 6.4`). Random projections $\mathrm{Proj}_{N \to m}$ (`Theorem 3.3`) fail once $m \Delta \ge N$ ($\Delta = O(1)$ at linear stretch), while dense $t$-wise independent hashes (`Theorems 3.5, 3.7`) lose $\mathsf{NC}^0$ locality.

Promoted `Rung 1` conjecture [`magnification-meta-disjoint-3xor-disperser-r1`](../magnification-meta-disjoint-3xor-disperser-r1/CONJECTURE.md) (`#14`) conjectures zero-error dispersion for **disjoint** $3$-XOR maps with optimal Lipschitz constant $N/m$, but is inherently blocked at stretch $m \le \lfloor N/4 \rfloor$ (failing $100\%$ on even parity at $3m = N$ and $1/N$ at $3m = N - 1$) and deficiency $\Delta \le \lfloor \sqrt{N} \rfloor$. Dropping disjointness to $\mathcal{F}^{\oplus 3,\mathrm{dist}}_{N, m}$ climbs `#14` to `Rung 2` along two orthogonal axes simultaneously (while `#14` retains the strictly sharper constant Lipschitz factor $N/m = 4$):
1. **Halves the demi-bits stretch overhead ($m = \lfloor N/2 \rfloor$ vs. $\lfloor N/4 \rfloor$):** via `TR26-196` `Theorem 4.1`, yields average-case hardness of $\mathsf{NC}^0_{3k'}$-$\mathsf{Avoid}[n, \lfloor N/2 \rfloor]$ (over the composed distribution $\{f_A \circ G : A \sim \mathcal{U}^{\oplus 3}_{N, m}\}$) from any $(1 - 2^{-\Delta})$-secure $\mathsf{NC}^0_{k'}$ demi-bits generator ($k' \ge 3$, $N \ge 2n + 2$, $N \le \mathrm{poly}(n)$, with $N < 3.29458n$ and at least $N - n$ balanced degree-$2$ outputs at $k' = 3$; $k' = 2$ is vacuous via $\mathsf{2\text{-}SAT} \in \mathsf{P}$)—note that for $k' \ge 3$, locality is $3k' \ge 9$, strictly outside the $\mathsf{NC}^0_3$ linear-stretch algorithm in [`hexagon:2612.03044v1`](https://hexagonmath.org/2612.03044v1) (Gajulapalli–Saraogi, Dec 16, 2026).
2. **Pushes tolerated weakness from $\Delta = \lfloor \sqrt{N} \rfloor$ to the subcube-optimal exponent $\Delta = \Theta(N^{2/3})$:** tolerates exponentially weaker $(1 - 2^{-\lfloor \frac{2}{5} N^{2/3} \rfloor})$-secure demi-bits generators (leaving only a $2^{-\Omega(N^{2/3})}$ fraction of hard strings) in `TR26-196` `Theorem 4.1`, `Theorem 4.3` (proof complexity generators against $\mathcal{P}_{\mathrm{opt}}$ and all uniform Cook–Reckhow systems), and—upon conditioning on $\max_i \deg_A(i) < 2\lceil\log_2 N\rceil$ (losing $\le 1/N^2$ error for all $N \ge 33$)—`Theorem 6.4` ($3k'$-$\mathsf{XOR}$-$\mathsf{RemotePoint}[n, m, \tau]$ for $k' \ge 3$, starting at $9$-$\mathsf{XOR}$-$\mathsf{RemotePoint}$, from a strengthened `TR26-196` `Assump. 6.6` $(1 - 2^{-\Delta}, \frac{\tau}{c(2\lceil\log_2 N\rceil - 1)})$-secure $k'$-sparse LPN remote-point demi-bits generator at subconstant noise $\Theta(\tau / \log N)$ and failure $2^{-\Theta(N^{2/3})}$; $k' = 2$ fails in $\mathsf{P/poly}$ via Alon–Hoory–Linial edge-disjoint cycles).

See also the Arena 2 permutation-inversion conjecture [`magnification-meta-nonadaptive-mkp-r2`](../magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Exact $m = 1$, all $N \ge 6$ and all $\Delta \ge 1$**: By affine-span orthogonality and an information-set count of weight-$3$ vectors in a $\Delta$-dimensional subspace, $\Pr_T[f_T(S) \neq \{0, 1\}] \le \frac{\Delta(\Delta^2+5)}{N(N-1)(N-2)} < \frac{1}{4}\varepsilon_8(N, 1, \Delta)$.
   - **All affine subspaces $S$ of codimension $\le \Delta$ at $m = 2$, all $N \ge 6$ and all valid $\Delta$**: Proved unconditionally via weight-$2, 3, 4, 6$ exact union bounds over $W = (\operatorname{affspan}(S) - x_0)^\perp$ (bound $\le \frac{97}{192}\,\varepsilon_8(N, 2, \Delta) < \varepsilon_8$).
   - **Exact Parseval $\chi^2$ identity & approximate dispersion**: The exact Krawtchouk identity accounts for rank-deficient maps ($\mathbb{E}_A[2^{m - \operatorname{rank}(A)} - 1] = O(N^{-2})$), and standard Fourier extraction covers ordinary dispersion at $m = \lfloor N/2 \rfloor$, $\Delta \le \lfloor \sqrt{N} \rfloor$, though not zero-error surjectivity over all $2^m$ fibers.
   - **Exact small-$N$ checks**: Exact `PySAT` proof at $(N, m, \Delta) = (5, 2, 1)$ (max failure $9/45 = 1/5$ attained by `triple_parity`), exact `PySAT` global optimality over all $S \subseteq \{0, 1\}^N$ at $(6, 1, 1)$ ($1/20$) and $(7, 1, 1)$ ($1/35$), exact rational enumeration across the $23$ admissible triples with $|\mathcal{U}| \le 100{,}000$ for $N \in [6, 12]$, exact medium-$N$ affine scans for $m \in \{3, 4\}$ ($9 \le N \le 12$, tightest exact ratio $43627/245016 \approx 0.1781$ at $(9, 4, 1)$), exact Krawtchouk hyperplane evaluations for $N \le 30$, and exact `Z3` `PbLe` Hamming-ball feasibility ($10$ random full-rank samples each) at $(15, 7, 2), (16, 8, 2), (20, 10, 2), (30, 15, 3), (40, 20, 4)$.

2. **Nearest known FALSE / collapse regimes** *(showing every hypothesis is sharp)*:
   - **Lowering constant $C = 8$ to $C = 2$ or $C = 4$ at $m = \lfloor N/2 \rfloor, \Delta = 1$**: **FALSE** for all sufficiently large $N$: spanning $4$-row dependencies on $6$ vertices (`rank(A) < m`) contribute $\frac{135 \alpha^4}{N^2}$ and spanning $3$-row sums equaling $e_0$ contribute $\frac{54 \alpha^3}{N^2}$, giving failure probability $\ge \frac{243}{16 N^2} - O(N^{-3}) = \frac{15.1875}{N^2} - O(N^{-3}) > \frac{12}{N^2}$ ($C = 4$) $> \frac{6}{N^2}$ ($C = 2$) on $S = \{x : x_0 = 0\}$.
   - **Raising stretch ceiling from $m \le \lfloor N/2 \rfloor$ to $m = \lfloor 3N/5 \rfloor$ (keeping $C = 8$)**: **FALSE** at $\Delta = 1$ for all sufficiently large $N$ since $\frac{135 (0.6)^4 + 54 (0.6)^3}{N^2} = \frac{29.160}{N^2} > \frac{28.800}{N^2} = \frac{8 \cdot 6 \cdot 0.6}{N^2}$ (and for $m \ge 0.918 N$, random $3$-XORSAT rank deficiency occurs with probability $1 - o(1)$).
   - **Extending $\Delta$ to $\lceil \frac{3}{2} N^{2/3} \rceil$ at $m = \lfloor N/2 \rfloor$**: **FALSE** for all $N \ge 100$ against the coordinate subcube $S = \{x : x_0 = \dots = x_{\Delta - 1} = 0\}$, which defeats $> 1 - e^{-1.379} > 0.74 > \frac{1}{2}$ of all maps.
   - **Lowering locality to $d = 2$ (distinct $2$-XOR)**: **FALSE** for all $N \ge 27$ at $m = \lfloor N/2 \rfloor, \Delta = 1$ via $S = \{x : x_0 = x_1\}$ (failure probability $\frac{2m}{N(N-1)} > \frac{48m}{N(N-1)(N-2)}$ iff $N \ge 27$), and for $d = 1$ ($\mathrm{Proj}_{N \to m}$) via coordinate subcubes (failure $\frac{m}{N} \gg \frac{48m}{N^3}$).
   - **Forcing disjointness or $\max_i \deg_A(i) \le 2$**: Disjoint $3$-XOR is empty for $m > \lfloor N/3 \rfloor$ and fails $100\%$ on `global_parity` at $m = N/3, \Delta = 1$ (inadmissible $(6, 2, 1)$ with $\varepsilon_8 = 4/5$, and first admissibly at $(9, 3, 1)$ with $\varepsilon_8 = 2/7$); degree-$\le 2$ distinct $3$-XOR reaches $3/8 = 0.3750$ on `global_parity` at inadmissible $(6, 3, 1)$ (vs. unrestricted distinct $3$-XOR's $3/19 = 0.1579$, exceeding only the $C=2$ bound $3/10$, not $C=8$'s $6/5$).

3. **Open frontier**:
   - **General non-affine sets $S$ for $m \ge 2$ and general affine sets for $m \ge 3$**: Controlling both zero-error single-fiber collapse across $2^m$ cosets and overlapping $k$-row dependencies ($\operatorname{rank}(A) < m$ plus mixed-weight sums) uniformly up to $m = \lfloor N/2 \rfloor$ and $\Delta = \Theta(N^{2/3})$.
   - **Exact finite-$N$ extremal subsets** at all $35$ admissible triples for $6 \le N \le 12$ plus $(15, 7, 2)$, $(16, 8, 2)$, $(20, 10, 2)$, $(30, 15, 3)$, and $(40, 20, 4)$, testing whether any non-affine perturbation (e.g., 1-exception subcube/hyperplane hybrids or coset-packed complements) can exceed the $\Delta = 1$ ratio $243/384 \approx 0.6328$ (already reached near $0.728$ by $k \ge 5$ finite-$N$ effects) or the $\Delta = \Theta(N^{2/3})$ `bit_fixing` failure rate.
