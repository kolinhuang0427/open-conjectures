---
slug: non-relativizing-trinv-rrank-r1
title: Two-Thirds Polynomial Replacement-Rank Lower Bound for the Explicit Trace-of-Inverse Matrix
arena: non-relativizing
rung: Rung 1
status: promoted
updated: "2026-12-01T10:45:00Z"
links_to:
  - algorithmic-method-small-field-prg-r1
---

# Conjecture: Two-Thirds Polynomial Replacement-Rank Lower Bound for $\mathrm{TrInv}_n$ (`non-relativizing-trinv-rrank-r1`)

## Formal Definitions

1. **Replacement rank over $\mathbb{F}_p$** (`ECCC TR25-030` Definition 18, p. 42): Let $p$ be a prime and let $F \in \{0, 1\}^{N \times M}$ be a Boolean matrix. The *replacement rank of $F$ over $\mathbb{F}_p$*, denoted $\operatorname{r-rank}_p(F)$, is the least integer $r \ge 0$ for which there exist a matrix $\tilde{F} \in \mathbb{F}_p^{N \times M}$ of matrix rank $\operatorname{rank}_{\mathbb{F}_p}(\tilde{F}) \le r$ over $\mathbb{F}_p$ and a predicate $\phi : \mathbb{F}_p \to \{0, 1\}$ such that
   $$F(x, y) \;=\; \phi\bigl(\tilde{F}(x, y)\bigr) \qquad \text{for all } (x, y) \in [N] \times [M].$$

2. **Canonical dyadic field tower $\mathbb{F}_{2^{2n}}$**: For every integer $n \ge 1$, let $f_{2n}(t) = t^{2n} + \sum_{i=0}^{2n-1} c_i t^i \in \mathbb{F}_2[t]$ be the unique monic irreducible polynomial of degree $2n$ minimizing $\sum_{i=0}^{2n-1} c_i 2^i$ (for instance: $f_4(t) = t^4 + t + 1$, $f_6(t) = t^6 + t + 1$, $f_8(t) = t^8 + t^4 + t^3 + t + 1$, $f_{10}(t) = t^{10} + t^3 + 1$). Identify
   $$\mathbb{F}_{2^{2n}} \;:=\; \mathbb{F}_2[t] / \bigl(f_{2n}(t)\bigr),$$
   equipped with the canonical embedding $\iota : \{0, 1\}^n \hookrightarrow \mathbb{F}_{2^{2n}}$, $\iota(x_0, \dots, x_{n-1}) := \sum_{i=0}^{n-1} x_i t^i \pmod{f_{2n}(t)}$, and the absolute field trace $\operatorname{Tr}_{\mathbb{F}_{2^{2n}}/\mathbb{F}_2}(z) := \sum_{j=0}^{2n-1} z^{2^j} \in \mathbb{F}_2 \cong \{0, 1\}$.

3. **Trace-of-Inverse matrix $\mathrm{TrInv}_n$** (after `[AGHP92]`): Define $\mathrm{inv} : \mathbb{F}_{2^{2n}} \to \mathbb{F}_{2^{2n}}$ by $\mathrm{inv}(z) := z^{-1}$ for $z \neq 0$ and $\mathrm{inv}(0) := 0$. For each integer $n \ge 2$, set $N := 2^n$ and $M := N^4 = 2^{4n}$. Define the Boolean matrix $\mathrm{TrInv}_n \in \{0, 1\}^{\{0, 1\}^n \times \mathbb{F}_{2^{2n}}^2}$ of dimensions $N \times N^4$ by
   $$\mathrm{TrInv}_n\bigl[x, (a, b)\bigr] \;:=\; \operatorname{Tr}_{\mathbb{F}_{2^{2n}}/\mathbb{F}_2}\!\Bigl(a \cdot \mathrm{inv}\bigl(\iota(x) + b\bigr)\Bigr) \;\in\; \{0, 1\},$$
   for all $x \in \{0, 1\}^n$ and $(a, b) \in \mathbb{F}_{2^{2n}} \times \mathbb{F}_{2^{2n}}$.

## Main Conjecture Statement

> **Conjecture (`non-relativizing-trinv-rrank-r1`).** *For every integer $n \ge 2$ (setting $N := 2^n$) and every prime $p \ge 2$ satisfying $p^2 \le N$,*
> $$\bigl(\operatorname{r-rank}_p(\mathrm{TrInv}_n)\bigr)^3 \;\ge\; N^2$$
> *(equivalently, $\operatorname{r-rank}_p(\mathrm{TrInv}_n) \ge N^{2/3}$ for all $n \ge 2$ and all primes $p \le \sqrt{N}$).*

*(All quantifiers are finite and integer-exact with zero hidden constants: the conjecture asserts a concrete lower bound on an explicitly constructible matrix for every pair $(n, p)$ with $p^2 \le 2^n$.)*

## Context

Korten, Pitassi, and Impagliazzo (`ECCC TR25-030` / FOCS 2025, Section 6.3, Definition 18 & Lemma 17, p. 42) introduced replacement rank $\operatorname{r-rank}_p(F)$ as a linear-algebraic relaxation of $(O(1), \log S)$-parallel protocols and nonadaptive (or adaptive) constant-time bit-probe data structures (`Goal 1`). Specifically, `TR25-030` observes that exhibiting an explicit Boolean matrix $F \in \{0, 1\}^{N \times \operatorname{poly}(N)}$ with $\operatorname{r-rank}_p(F) \ge N^\varepsilon$ for a fixed $\varepsilon > 0$ and all primes $p = O(1)$ resolves `Goal 1` at $M = \operatorname{poly}(N)$, which via `TR25-030` `Theorem 5(2)` yields an $\mathsf{FP}^{\mathsf{NP}}$ algorithm for $\mathsf{NC}^0$ Range Avoidance with polynomial stretch $n \mapsto n^{1+\Omega(1)}$ (an open problem of `[RSW22]`).

However, `TR25-030` poses only an existential question without proposing a concrete matrix family or any lower bound beyond the Fermat degree bound $\operatorname{r-rank}_p(F) \ge \Omega(\operatorname{rank}_{\mathbb{F}_p}(F)^{1/(p-1)})$. Classical hard communication matrices ($\mathrm{IP}_n$, $\mathrm{Disj}_n$, $\mathrm{GT}_N$, $I_N$, and constant-degree $\mathbb{F}_2$-$\mathrm{Eval}_n^d$) all collapse to $\operatorname{r-rank}_p \le N^{o_p(1)}$ as $p$ grows, and generic pseudorandom properties ($k$-wise independence or $\varepsilon$-bias alone) fail because of `[Sie04]` and `[MST03]` $\mathsf{NC}^0$ generators. Specializing to the `[AGHP92]` trace-of-inverse matrix $\mathrm{TrInv}_n \in \{0, 1\}^{N \times N^4}$ with $\varepsilon = 2/3$ gives a parameter-free, finite-$n$-testable target resolving `Goal 1` and `Theorem 5(2)` (while remaining below `Goal 2` / `Theorem 5(1)` $\mathsf{EXP}^{\mathsf{NP}} \not\subseteq \mathsf{NC}^1$, since $\operatorname{r-rank}_p(F) \le N$ cannot force space $S \ge N - N^{o(1)}$). See also the finite-field character-sum equidistribution conjecture [`algorithmic-method-small-field-prg-r1`](../algorithmic-method-small-field-prg-r1/CONJECTURE.md).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Exact $p = 2$ for all $n \ge 2$**: $\operatorname{r-rank}_2(\mathrm{TrInv}_n) = N$ unconditionally (since $\mathrm{TrInv}_n$ and $\mathbf{1}\mathbf{1}^\top - \mathrm{TrInv}_n$ both have full $\mathbb{F}_2$-rank $N$ by parity-bias bounds), so $(\operatorname{r-rank}_2(\mathrm{TrInv}_n))^3 = N^3 \ge N^2$ holds with room to spare.
   - **Full $\mathbb{F}_p$-rank for all primes $p \ge 2$ and all $n \ge 2$**: $\operatorname{rank}_{\mathbb{F}_p}(\mathrm{TrInv}_n) = N$ unconditionally (via Gram orthogonality $S S^\top = N^4 I_N$ for $S = (-1)^{\mathrm{TrInv}_n}$ and summing columns over $a \in \mathbb{F}_{2^{2n}}$ at any $b_0 \notin \iota(\{0,1\}^n)$).
   - **Fermat degree baseline**: $\binom{\operatorname{r-rank}_p(\mathrm{TrInv}_n) + p - 1}{p - 1} \ge \operatorname{rank}_{\mathbb{F}_p}(\mathrm{TrInv}_n) = N$, giving $\operatorname{r-rank}_p(\mathrm{TrInv}_n) \ge \Omega(N^{1/(p-1)})$.
   - **Unique-column pigeonhole floor**: $\operatorname{r-rank}_p(\mathrm{TrInv}_n) \ge \lceil \log_p U_n \rceil$ where $U_n \le N^4$ is the number of distinct columns of $\mathrm{TrInv}_n$ (computed exactly as $U_2 = 16$, $U_3 = 256$, $U_4 = 41{,}709$, $U_5 = 1{,}047{,}209$, $U_6 = 16{,}773{,}121$; generically capped at $\lceil 4n \log_p 2 \rceil = O_p(\log N)$).
   - **Exact small-$n$ SAT certifications**: $\operatorname{r-rank}_2(\mathrm{TrInv}_2) = 4$ and $\operatorname{r-rank}_3(\mathrm{TrInv}_2) = 4$ (full $4 \times 256$ matrix), $\operatorname{r-rank}_3(\mathrm{TrInv}_3) \ge 8$ ($8 \times 256$), $\operatorname{r-rank}_3(\mathrm{TrInv}_4) \ge 10$ (pigeonhole, plus $\ge 8$ via SAT on $16 \times 45$), $\operatorname{r-rank}_3(\mathrm{TrInv}_5) \ge 13$ (pigeonhole), and $\operatorname{r-rank}_3(\mathrm{TrInv}_6) \ge 16$ (pigeonhole).

2. **Nearest known FALSE regimes**:
   - **Universal $p \ge NM$ collapse**: For *any* Boolean matrix $F \in \{0, 1\}^{N \times M}$ and prime $p \ge NM$, $\tilde{F}(i, j) = (iM + j) \bmod p$ gives $\operatorname{r-rank}_p(F) \le 2$, ruling out bounds omitting an upper restriction on $p$.
   - **Dropping $p^2 \le N$**: **FALSE** already at $n = 2$ ($N = 4$, $\lceil N^{2/3} \rceil = 3$): exact full-matrix SAT gives $\operatorname{r-rank}_5(\mathrm{TrInv}_2) = \operatorname{r-rank}_7(\mathrm{TrInv}_2) = 2 < 3$, and at $n = 3$ ($N = 8$, $\lceil N^{2/3} \rceil = 4$) explicit rank-$3$ covers give $\operatorname{r-rank}_{11}(\mathrm{TrInv}_3) = \operatorname{r-rank}_{13}(\mathrm{TrInv}_3) = 3 < 4$.
   - **Exponents $> 1$ (e.g., $N - N^{o(1)}$)**: **FALSE** unconditionally because $\operatorname{r-rank}_p(F) \le N$ for every $N \times M$ matrix.
   - **Replacing $\mathrm{TrInv}_n$ by classical hard matrices or generic small-bias / $k$-wise independent spaces**: **FALSE** for uniform $N^\varepsilon$: $I_N$, $\mathrm{IP}_n$, $\mathrm{Disj}_n$, $\mathrm{GT}_N$, and low-degree $\mathbb{F}_2$-$\mathrm{Eval}_n^d$ all collapse to $\le O_p(N^{1/(p-1)})$ or $O(B N^{1/B})$, while `[Sie04]` and `[MST03]` $\mathsf{NC}^0_t$ generators give $\operatorname{r-rank}_p \le N^{O(1/\sqrt{t})}$.

3. **Open frontier**: All pairs $(n, p)$ with odd primes $3 \le p \le \sqrt{N}$ where pigeonhole and Fermat drop below $N^{2/3}$—starting at $(n = 5, p = 5)$ (pigeonhole $\ge 9$ vs. conjectured $\ge 11$), $(n = 6, p = 5)$ ($\ge 11$ vs. $\ge 16$), $(n = 6, p = 7)$ ($\ge 9$ vs. $\ge 16$), and $n \ge 7, p \ge 3$ ($\lceil 4n \log_p 2 \rceil < 2^{2n/3}$)—requiring non-natural algebraic invariants of $\operatorname{Tr}(a \cdot \mathrm{inv}(\iota(x) + b))$ over $\mathbb{F}_{2^{2n}}$ that evade the `TR25-030` `Theorem 6(2)` natural-proofs barrier.
