---
slug: proof-complexity-ptfk-parity-cover-r2
title: "Sharp Degree-k PTF Parity-Covering Bound for k-Equality and Exponential Separation of the Semantic Q-PTF_k QBF Hierarchy"
arena: proof-complexity
rung: Rung 2
status: promoted
updated: "2026-12-06T19:47:00Z"
links_to:
  - proof-complexity-bitphp-advice-ns2-r1
  - proof-complexity-cpls-cheb-psd-r1
---

# Sharp Degree-$k$ PTF Parity-Covering Bound for $k\text{-}\mathsf{Equality}_n$ (`proof-complexity-ptfk-parity-cover-r2`)

## Formal Definitions

Let $k \ge 1$ and $n \ge 1$ be integers. Let
$$X := \bigl\{ x_i^j \;\big|\; i \in [n],\; j \in [k] \bigr\} \qquad\text{and}\qquad U := \bigl\{ u_i \;\big|\; i \in [n] \bigr\}$$
be disjoint sets of $kn$ existential Boolean variables and $n$ universal Boolean variables, respectively (where $[m] := \{1, \dots, m\}$).

1. **Blockwise Parity Winning Strategy ($k\text{-}\mathsf{Equality}_n$, `ECCC TR26-219`, `Definition 4.2` & `Lemma 4.6`):**
   Define the parity map $p : \{0, 1\}^{kn} \to \{0, 1\}^n$ blockwise for each $\alpha \in \{0, 1\}^{kn}$ and $i \in [n]$ by
   $$p(\alpha)_i := \bigoplus_{j=1}^{k} \alpha(x_i^j) = \left(\sum_{j=1}^k \alpha(x_i^j)\right) \bmod 2 \;\in\; \{0, 1\}.$$
   This $p$ is the unique universal winning strategy for the quantified Boolean formula $k\text{-}\mathsf{Equality}_n$ (`ECCC TR26-219`, `Definition 4.2`).

2. **Degree-$k$ Polynomial Threshold Functions ($\mathsf{PTF}_k$, `ECCC TR26-219`, `Definition 5.1` & `Remark 5.2`):**
   A Boolean function $P : \{0, 1\}^{kn + n} \to \{0, 1\}$ over $(X, U)$ belongs to $\mathsf{PTF}_k$ if there exists a multilinear integer-coefficient polynomial $p_P \in \mathbb{Z}[X, U]$ of total degree at most $k$ such that for every $(\alpha, \beta) \in \{0, 1\}^{kn} \times \{0, 1\}^n$,
   $$P(\alpha, \beta) = 1 \iff p_P(\alpha, \beta) \ge 0 \qquad\bigl(\text{equivalently, } P(\alpha, \beta) = 0 \iff p_P(\alpha, \beta) \le -1\bigr).$$
   *(Finite-cube equivalence to real strict separation: Because $\{0, 1\}^{kn+n}$ is finite, any real polynomial $q \in \mathbb{R}[X, U]$ of total degree $\le k$ separating $P^{-1}(1)$ via $q \ge 0$ from $P^{-1}(0)$ via $q < 0$ can be multilinearized via $v^2 = v$, and—putting $p_P \equiv 1$ when $P \equiv 1$, and otherwise—shifted by $\frac{1}{2}\min_{\sigma \in P^{-1}(0)} (-q(\sigma)) > 0$, approximated in $\mathbb{Q}[X, U]$ within $\frac{1}{4}\min_{\sigma \in P^{-1}(0)} (-q(\sigma))$ across all $2^{kn+n}$ inputs, and cleared of denominators to obtain $p_P \in \mathbb{Z}[X, U]$ of degree $\le k$ with $p_P \ge 1$ on $P^{-1}(1)$ and $p_P \le -1$ on $P^{-1}(0)$.)*

3. **Uniquely Parity-Covered Set ($B_P$, `ECCC TR26-219`, `Lemma 4.6` analogue):**
   For any $P \in \mathsf{PTF}_k$ over $(X, U)$, define its uniquely parity-covered existential subset $B_P \subseteq \{0, 1\}^{kn}$ by
   $$B_P := \Bigl\{\, \alpha \in \{0, 1\}^{kn} \;\Big|\; P\bigl(\alpha, p(\alpha)\bigr) = 1 \;\;\text{and}\;\; \forall \beta \in \{0, 1\}^n \setminus \{p(\alpha)\},\; P(\alpha, \beta) = 0 \,\Bigr\}.$$

## Main Conjecture Statement

> **Conjecture (`proof-complexity-ptfk-parity-cover-r2`)**
>
> For every integer $k \ge 1$, every integer $n \ge 1$, and every degree-$k$ polynomial threshold function $P \in \mathsf{PTF}_k$ over the $(kn + n)$ Boolean variables $(X, U)$, the uniquely parity-covered subset $B_P \subseteq \{0, 1\}^{kn}$ satisfies the exact integer bound
> $$|B_P| \;\le\; \bigl(2^k - 1\bigr)^n.$$

*(Every quantifier is finite and exact over $\mathbb{Z}$, with zero hidden constants or asymptotic notation. At every pair $(k, n) \in \mathbb{Z}_{\ge 1}^2$, the bound is matched with exact equality $|B_{P_{\mathrm{blk}}^{(k,n)}}| = (2^k - 1)^n$ by the Boolean threshold function $P_{\mathrm{blk}}^{(k,n)} := \mathbf{1}\bigl[p_{\mathrm{blk}}^{(k,n)} \ge 0\bigr] \in \mathsf{PTF}_k$ of an explicit Möbius-cancelled blockwise polynomial $p_{\mathrm{blk}}^{(k,n)} \in \mathbb{Z}[X, U]$.)*

## Context

In *Fine-Grained Size-Cost-Capacity for Strong Semantic QBF Proof Systems* (`ECCC TR26-219`, 28th September 2026), Beyersdorff, Kasche, and Spachmann introduce $\mathcal{L}$-parametrized size-cost-capacity (`Theorem 3.10`) and unconditionally separate every consecutive level of the semantic $\mathsf{Q}\text{-}k\text{-}\mathsf{DNF}$ hierarchy (`Theorem 4.9`) via a $k$-CNF parity-covering lemma (`Lemma 4.6`: $|B_F| \le 2^{kn - n/k^2}$). In `Section 5`, they introduce the stronger semantic polynomial threshold QBF proof systems $\mathsf{Q}\text{-}\mathsf{PTF}_k$ (extending semantic QBF cutting planes $\mathsf{Q}\text{-}\mathsf{CP} = \mathsf{Q}\text{-}\mathsf{PTF}_1$ and $p$-simulating $\mathsf{Q}\text{-}k\text{-}\mathsf{DNF}$ via `Lemma 5.3`), prove $\mathrm{capacity}_{\mathsf{PTF}_k}(\pi) = 1$ (`Section 5` & `Corollary 5.4`), separate only $k = 1$ vs. $k = 2$ (`Proposition 5.5`), and stall at **`Conjecture 5.6`** ($\mathrm{cost}_{\mathsf{PTF}_k}(k\text{-}\mathsf{Equality}_n) = \exp(\Omega(n))$) and **`Corollary 5.7`** because `Lemma 4.6`'s single-clause omission argument fails for threshold inequalities.

Proving the sharp $\mathsf{PTF}_k$ Parity-Covering Conjecture above replaces `Lemma 4.6` in `TR26-219` with zero gaps:
1. **Resolves `TR26-219` `Conjecture 5.6` with exact optimal base:** Since any $\mathsf{PTF}_k$ Two-Step-Strategy $T = (T_1)$ for $k\text{-}\mathsf{Equality}_n$ satisfies $\{0, 1\}^{kn} = \bigcup_{P \in \mathrm{rng}(T_1)} B_P$, it forces $\mathrm{cost}_{\mathsf{PTF}_k}(k\text{-}\mathsf{Equality}_n) \ge \left(\frac{2^k}{2^k - 1}\right)^n = \exp(\Omega_k(n))$.
2. **Proves `TR26-219` `Corollary 5.7` unconditionally:** Combining `Theorem 3.10` and `Corollary 5.4` (`capacity = 1`) with `Lemma 4.3` + `Lemma 5.3` (and an explicit $\mathsf{Q}\text{-}\mathsf{PTF}_{k+1}$ refutation of $(2^k + 3)n + 2 = O_k(n)$ lines and $\Theta_k(n^2)$ syntactic monomials) establishes unconditional exponential proof-size lower bounds for every semantic system $\mathsf{Q}\text{-}\mathsf{PTF}_k$ ($k \ge 1$) and exponentially separates $\mathsf{Q}\text{-}\mathsf{PTF}_{k+1}$ from both $\mathsf{Q}\text{-}\mathsf{PTF}_k$ and $\mathsf{Q}\text{-}k\text{-}\mathsf{DNF}$ (`Theorem 4.9`) above $\mathsf{Q}\text{-}\mathsf{CP} = \mathsf{Q}\text{-}\mathsf{PTF}_1$.

## Known Regimes & Open Frontier

1. **Known TRUE regimes (unconditional proofs and exact small-$(k, n)$ certifications):**
   - **Degree $k = 1$ (all $n \ge 1$):** $|B_P| \le 1 = (2^1 - 1)^n$ holds unconditionally (since any affine-linear $p_P(X, U) = L_X(X) + L_U(U) + c$ forces $p_P(\alpha, p(\alpha)) + p_P(\alpha', p(\alpha')) = p_P(\alpha, p(\alpha')) + p_P(\alpha', p(\alpha))$, contradicting $\ge 0$ vs. $\le -2$ whenever $\alpha \neq \alpha' \in B_P$).
   - **Single block $n = 1$ (all $k \ge 1$):** $|B_P| \le 2^k - 1$ holds unconditionally (collecting $u_1$ writes $p_P(x, u_1) = A(x) + u_1 D(x)$ with $\deg D \le k - 1$; if $B_P = \{0, 1\}^k$, then $D$ sign-represents $\bigoplus_{j=1}^k x_j$, contradicting $\sum_\alpha (-1)^{\oplus x_j} D(\alpha) = 0$).
   - **Cartesian product subsets $S = S_1 \times \dots \times S_n \subseteq B_P$ (all $k, n \ge 1$):** Fixing $n - 1$ blocks inside $\prod_{r \neq i} S_r$ and setting $u_r = p(\alpha^{(r)})_r$ reduces to the single-block case on block $i$, forcing $|S_i| \le 2^k - 1$ for every $i \in [n]$ and $|S| \le (2^k - 1)^n$.
   - **Restricted $k$-CNF lines (`ECCC TR26-219`, `Lemma 4.6`):** Every $k$-CNF $F(X, U)$ satisfies $|B_F| \le 2^{kn - n/k^2}$.
   - **Exact small-$(k, n)$ certifications:** Exact optimization over all $P \in \mathsf{PTF}_k$ establishes global maxima $|B_P| = 9 = 3^2$ at $(2, 2)$ (and $1, 1, 1, 3, 7$ at $(1,1), (1,2), (1,3), (2,1), (3,1)$); Reynolds-exact $S_k^n$-invariant Z3 checks prove $\max |B_P| \le (2^k - 1)^n$ over **all** $S_k^n$-invariant subsets at $(2, 3)$ (all $2^{27}$ orbit unions) and $(3, 2)$ (all $2^{16}$ orbit unions); exact Z3 neighborhood checks prove $|B_P| \le 27$ whenever $|S_0 \setminus B_P| \le 2$ at $(2, 3)$ and $|B_P| \le 49$ whenever $|S_0 \setminus B_P| \le 1$ at $(3, 2)$, and exact rational Farkas duals rule out tested non-product structured families across $(2,3)$, $(3,2)$, $(2,4)$, and $(4,2)$.

2. **Exact Constructive Sharpness (all $k, n \ge 1$):**
   The explicit integer polynomial
   $$p_{\mathrm{blk}}^{(k,n)}(X, U) := \sum_{i=1}^n (-1)^k \left( (1 - 2u_i)\prod_{j=1}^k (2x_i^j - 1) + 2^{k+1} u_i \prod_{j=1}^k x_i^j \right) - n \;\in\; \mathbb{Z}[X, U]$$
   has exact total degree $k$ (by exact Möbius cancellation of every degree-$(k+1)$ monomial $u_i \prod_{j=1}^k x_i^j$), and its Boolean threshold function $P_{\mathrm{blk}}^{(k,n)} := \mathbf{1}\bigl[p_{\mathrm{blk}}^{(k,n)} \ge 0\bigr] \in \mathsf{PTF}_k$ satisfies $B_{P_{\mathrm{blk}}^{(k,n)}} = (\{0, 1\}^k \setminus \{1^k\})^n$ of cardinality $(2^k - 1)^n$ identically for all $k, n \ge 1$.

3. **Nearest Known FALSE / Collapse Regimes** *(showing every hypothesis is sharp)*:
   - **Refutation of `TR26-219` `Lemma 4.6`'s $2^{kn - n/k^2}$ exponent for $\mathsf{PTF}_k$ ($k \ge 6$, all $n \ge 1$):** Because $(2^k - 1)^{k^2} > 2^{k^3 - 1}$ for every $k \ge 6$ (e.g., $63^{36} > 2^{215}$ at $k = 6$), $P_{\mathrm{blk}}^{(k,n)}$ strictly violates $|B_P| \le 2^{kn - n/k^2}$ for all $k \ge 6$ and $n \ge 1$.
   - **Degree $k + 1$ collapse (all $k, n \ge 1$):** Dropping the cancellation terms yields $p^*(X, U) := \sum_{i=1}^n (-1)^k (1 - 2u_i)\prod_{j=1}^k (2x_i^j - 1) - n \in \mathbb{Z}[X, U]$, whose Boolean threshold function $P^* := \mathbf{1}[p^* \ge 0] \in \mathsf{PTF}_{k+1}$ satisfies $B_{P^*} = \{0, 1\}^{kn}$ ($100\%$ coverage, $|B_{P^*}| = 2^{kn}$).
   - **Single-flip relaxation failure ($(k=2, n=2)$):** Replacing $P(\alpha, \beta) = 0 \;\forall \beta \neq p(\alpha)$ with the single-bit-flip condition $P(\alpha, p(\alpha) \oplus e_i) = 0 \;\forall i \in [n]$ admits explicit degree-$2$ integer polynomials $p_{\mathrm{sf}}, p_{\mathrm{sf}}' \in \mathbb{Z}[X, U]$ whose threshold functions $P_{\mathrm{sf}}, P_{\mathrm{sf}}' \in \mathsf{PTF}_2$ at $(k=2, n=2)$ cover $10 > 9$ existential assignments (for instance, exploiting $-16\, u_1 u_2$ so the double-flipped point $\beta = p(\alpha) \oplus (1, 1)$ stays $\ge 0$, with full $|B_{P_{\mathrm{sf}}}| = 6$; or a smaller-coefficient $+2\, u_1 u_2$ witness $p_{\mathrm{sf}}'$ with $|B^{\mathrm{sf}}_{P_{\mathrm{sf}}'}| = 10$ and $|B_{P_{\mathrm{sf}}'}| = 4$).

4. **Open Frontier & Most Likely Counterexample Mechanism:**
   Proving $|B_P| \le (2^k - 1)^n$ for general **non-product, non-$S_k^n$-invariant** subsets $B_P$ at $k \ge 2, n \ge 2$ remains open. Any counterexample must exploit cross-block couplings (such as $u_i x_{i'}^j$, $u_i u_{i'}$, or degree-3 terms $u_i u_{i'} x_{i''}^j$ at $k \ge 3$) to pack non-product subsets exceeding $(2^k - 1)^n$ simultaneously across all $2^n - 1$ wrong universal assignments $\beta \neq p(\alpha)$ (first unconstrained frontier: $(k=2, n=3)$ with $|S_0 \setminus B_P| \ge 3$, or $(k=3, n=2)$ with $|S_0 \setminus B_P| \ge 2$).

## Closest Published Relatives & Falsifiability

- **Closest relatives:** Beyersdorff–Kasche–Spachmann (`ECCC TR26-219`, Sept 28, 2026: states `Lemma 4.6` only for $k$-CNFs with false-for-$\mathsf{PTF}_k$ exponent $n/k^2$, and states the minimax Two-Step-Strategy `Conjecture 5.6` without formulating any single-function $\mathsf{PTF}_k$ parity-covering bound); Beyersdorff–Bonacina–Kasche–Mahajan–Spachmann (`arXiv:2511.08050v1` / `SAT 2025`: proves syntactic `Q-SOS` lower bounds on `1-Equality_n` via Q-pseudo-expectations in `Theorem 5.3`, and single-variable $\mathsf{PTF}$ strategy extraction for `Parity_n` in `Theorem 4.3` / `Corollary 4.4`); Beyersdorff–Chew–Mahajan–Shukla (`Inf. Comput.` 2018, $\mathsf{Q}\text{-}\mathsf{PTF}_1 = \mathsf{Q}\text{-}\mathsf{CP}$) and Beyersdorff–Blinkhorn–Hinde (`LMCS` 2019).
- **Direct Falsification Criterion:** Exhibiting integers $k \ge 2$, $n \ge 2$, a multilinear polynomial $p_P \in \mathbb{Z}[X, U]$ of total degree $\le k$, and a subset $S \subseteq \{0, 1\}^{kn}$ of cardinality $|S| \ge (2^k - 1)^n + 1$ satisfying $p_P(\alpha, p(\alpha)) \ge 0$ and $p_P(\alpha, \beta) \le -1$ for all $\alpha \in S$ and all $\beta \in \{0, 1\}^n \setminus \{p(\alpha)\}$.
