---
slug: communication-krw-ip2-dag-lifting-r2
title: "Constant-Gadget IP_2 Triangle-DAG Lifting for Optimal Monotone Circuit and Cutting Planes Bounds"
arena: communication-krw
rung: Rung 2
status: promoted
updated: "2026-12-29T01:28:00Z"
links_to:
  - communication-krw-polyaspect-krw-r1
  - communication-krw-selfnorm-slice-removal-r1
  - communication-krw-strict-support-tree-r1
  - communication-krw-kparty-slice-removal-r2
---

# Constant-Gadget $\mathrm{IP}_2$ Triangle-DAG Lifting for Optimal Monotone Circuit and Cutting Planes Bounds (`communication-krw-ip2-dag-lifting-r2`)

## Definitions and Notation

1. **The $2$-bit inner-product gadget $\mathrm{IP}_2$:**
   Define $\mathrm{IP}_2 : \{0,1\}^2 \times \{0,1\}^2 \to \{0,1\}$ by
   $$\mathrm{IP}_2(x, y) := (x_1 y_1 + x_2 y_2) \bmod 2, \qquad x = (x_1, x_2),\; y = (y_1, y_2) \in \{0,1\}^2.$$
   For an integer $n \ge 1$, its $n$-fold coordinate-wise composition is $\mathrm{IP}_2^n : (\{0,1\}^2)^n \times (\{0,1\}^2)^n \to \{0,1\}^n$, given by
   $$\mathrm{IP}_2^n(x, y) := \bigl(\mathrm{IP}_2(x_1, y_1), \dots, \mathrm{IP}_2(x_n, y_n)\bigr).$$
   Explicitly, indexing $\{0,1\}^2$ in binary as $\{0=(0,0),\, 1=(0,1),\, 2=(1,0),\, 3=(1,1)\}$, the $4 \times 4$ truth table of $\mathrm{IP}_2$ has row $0$ and column $0$ all zeros, and its lower-right $3 \times 3$ submatrix on $\{1,2,3\} \times \{1,2,3\}$ is
   $$M' = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{pmatrix} = (J_3 - I_3)\,P_{(12)},$$
   where $P_{(12)}$ swaps columns $1$ and $2$ (so $M'$ is permutation-equivalent to $J_3 - I_3$).

2. **Total search problems and composed search problems:**
   A *total search problem* on $n$ Boolean variables is a relation $S \subseteq \{0,1\}^n \times \mathcal{O}$ with $\mathcal{O}$ a finite nonempty set such that for every $z \in \{0,1\}^n$, the valid-output set $S(z) := \{o \in \mathcal{O} : (z, o) \in S\}$ is nonempty. For each $o \in \mathcal{O}$, write $S^{-1}(o) := \{z \in \{0,1\}^n : (z, o) \in S\}$.

   The *$\mathrm{IP}_2^n$-composed search problem* $S \circ \mathrm{IP}_2^n \subseteq X \times Y \times \mathcal{O}$, with $X := (\{0,1\}^2)^n$ and $Y := (\{0,1\}^2)^n$, is defined by
   $$\bigl((x, y), o\bigr) \in S \circ \mathrm{IP}_2^n \iff \bigl(\mathrm{IP}_2^n(x, y), o\bigr) \in S.$$
   For each $o \in \mathcal{O}$, write $(S \circ \mathrm{IP}_2^n)^{-1}(o) := \{(x, y) \in X \times Y : \mathrm{IP}_2^n(x, y) \in S^{-1}(o)\}$.

3. **Abstract $\mathcal{F}$-DAGs (`GGKS20`, Section 2.1):**
   Let $\mathcal{I}$ be a finite input domain, let $R \subseteq \mathcal{I} \times \mathcal{O}$ be a total search problem, and let $\mathcal{F}$ be a family of functions $\mathcal{I} \to \{0,1\}$. An *$\mathcal{F}$-DAG solving $R$* is a finite directed acyclic graph $\Pi = (V, E)$ with the following properties:
   - **Bounded fan-out:** Every vertex $v \in V$ has out-degree at most $2$.
   - **Root:** There is a unique distinguished root vertex $r \in V$ (of in-degree $0$) whose associated function $f_r \in \mathcal{F}$ satisfies $f_r^{-1}(1) = \mathcal{I}$.
   - **Internal nodes:** Every vertex $v \in V$ is associated with a function $f_v \in \mathcal{F}$. For every non-sink vertex $v \in V$ with out-neighbors $u_1, u_2$ (or single out-neighbor $u_1$, taking $f_{u_2} \equiv 0$), we have $f_v^{-1}(1) \subseteq f_{u_1}^{-1}(1) \cup f_{u_2}^{-1}(1)$.
   - **Sinks:** Every sink vertex $v \in V$ (out-degree $0$) is labeled with some output $o_v \in \mathcal{O}$ such that $f_v^{-1}(1) \subseteq R^{-1}(o_v)$.

   The *size* of $\Pi$ is its vertex count $|V|$. (Note that every rooted DAG of fan-out at most $2$ with $I$ non-sink vertices and $L$ sinks satisfies $2I \ge (I - 1) + L$, hence $I \ge L - 1$ and $|V| = I + L \ge 2L - 1$.)

4. **Conjunction-DAG width $w(S)$ (`GGKS20`, Section 2.2):**
   On $\mathcal{I} = \{0,1\}^n$, identify each partial assignment $\rho \in \{0,1,*\}^n$ with its conjunction indicator $C_\rho : \{0,1\}^n \to \{0,1\}$, whose feasible set is the subcube
   $$C_\rho^{-1}(1) := \{z \in \{0,1\}^n : z_i = \rho_i \text{ for all } i \in \mathrm{fix}(\rho)\},$$
   where $\mathrm{fix}(\rho) := \{i \in [n] : \rho_i \neq *\}$. Let $\mathcal{F}_{\mathrm{conj}}$ be the set of all such $C_\rho$ (including the root $C_{*^n} \equiv 1$, of width $|\mathrm{fix}(*^n)| = 0$). A *conjunction-DAG* solving $S$ is an $\mathcal{F}_{\mathrm{conj}}$-DAG solving $S$. Its *width* is $\max_{v \in V} |\mathrm{fix}(\rho_v)|$, and the *conjunction-DAG width* of $S$ is
   $$w(S) := \min\bigl\{ \max_{v \in V(\Pi)} |\mathrm{fix}(\rho_v)| \;\big|\; \Pi \text{ is a conjunction-DAG solving } S \bigr\} \in \{0, 1, \dots, n\}.$$
   *(Remark: For any unsatisfiable CNF formula $F$ on $n$ variables, $w(\mathrm{Search}_C(F))$ equals the minimum syntactic Resolution refutation width $w(F \vdash \bot)$ exactly, with zero slack. Relative to the sequential Explorer–Adversary pebble game of width $w_{\mathrm{EA}}(S)$ that queries one variable or forgets variables in separate rounds, $w(S) \le w_{\mathrm{EA}}(S) \le w(S) + 1$ holds unconditionally.)*

5. **Combinatorial triangles, rectangles, $\mathrm{tri\text{-}DAG}$, and $\mathrm{rect\text{-}DAG}$ (`GGKS20`, Sections 2.2 & 3.1):**
   On the finite product domain $\mathcal{I} = X \times Y$:
   - A subset $T \subseteq X \times Y$ is a *combinatorial triangle* if there exist functions $a_T : X \to \mathbb{R}$ and $b_T : Y \to \mathbb{R}$ such that
     $$T = \{(x, y) \in X \times Y : a_T(x) < b_T(y)\}.$$
     Equivalently (on finite $X \times Y$), $T$ satisfies the forbidden-$2 \times 2$ condition: for all $(x, y), (x', y') \in T$, either $(x, y') \in T$ or $(x', y) \in T$ (or both). Also equivalently, $T = \{(x, y) : \tilde{a}_T(x) \le \tilde{b}_T(y)\}$ for real-valued labelings $\tilde{a}_T, \tilde{b}_T$.
   - A subset $R \subseteq X \times Y$ is a *combinatorial rectangle* if $R = A \times B$ for some $A \subseteq X$ and $B \subseteq Y$. Every rectangle is a triangle (take $a_R(x) = 0$ on $A$ and $2$ off $A$; $b_R(y) = 1$ on $B$ and $-1$ off $B$).
   - Define $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n)$ (resp. $\mathrm{rect\text{-}DAG}(S \circ \mathrm{IP}_2^n)$) as the minimum vertex count $|V(\Pi)|$ of an $\mathcal{F}$-DAG solving $S \circ \mathrm{IP}_2^n$ where $\mathcal{F}$ is the family of indicators of combinatorial triangles (resp. combinatorial rectangles) over $X \times Y$. Because every rectangle is a triangle,
     $$\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \;\le\; \mathrm{rect\text{-}DAG}(S \circ \mathrm{IP}_2^n).$$

## Formal Conjecture

> **Conjecture (`communication-krw-ip2-dag-lifting-r2`).**  
> For every integer $n \ge 1$ and every total search problem $S \subseteq \{0,1\}^n \times \mathcal{O}$ (with finite nonempty output set $\mathcal{O}$),
> $$\bigl(\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n)\bigr)^4 \;\ge\; 2^{\,w(S)},$$
> equivalently $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \ge 2^{\,w(S)/4}$. In particular,
> $$\bigl(\mathrm{rect\text{-}DAG}(S \circ \mathrm{IP}_2^n)\bigr)^4 \;\ge\; 2^{\,w(S)}.$$

*(Calibration of the parameter-free exponent $4$: Since $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) = 1$ for $w(S) = 0$ and $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \ge 5$ unconditionally for every total search problem with $w(S) \ge 1$ by the $2 \times 2$ fiber-crossing lemma, the inequality holds unconditionally whenever $w(S) \le 9$ ($5^4 = 625 \ge 512 = 2^9$)—and whenever $w(S) \le 12$ for every non-constant Boolean function or search problem admitting an adjacent pair of inputs with disjoint valid-output sets, since then $\mathrm{tri\text{-}DAG} \ge 9$. Note that $\ge 9$ does not hold unconditionally for all $w(S) \ge 1$: the diagonal relation $S_{\mathrm{diag}}$ on $n = 2$ has $w = 1$ and exact $\mathrm{tri\text{-}DAG} = 7$.)*

## Context & Conditional Complexity Implications

Garg, Göös, Kamath, and Sokolov (`GGKS20`, *Theory of Computing* 16(13), 2020, Theorems 3.1 & 3.3) lifted conjunction-DAG width $w(S)$ to $\mathrm{tri\text{-}DAG}(S \circ \mathrm{Ind}_m^n) = m^{\Omega(w(S))}$ for polynomial-size index gadgets $m = n^\Delta$, and explicitly left constant-size-gadget DAG-like lifting ($m = O(1)$, yielding $2^{\Omega(N)}$ monotone circuit lower bounds) open (Sections 3 and 8). Lovett–Meka–Mertz–Pitassi–Zhang (`ITCS 2022`, `LIPIcs.ITCS.2022.104`) and de Rezende–Vinyals (`LIPIcs.CCC.2025.36`, Corollary 12; Theorem 11 gives the general bound) shrank the gadget to $m = (|\Sigma| w(S) \log n)^{1+\epsilon}$, yielding $\exp(\Omega(N^{1/3-o(1)}))$ monotone Boolean circuits in $\mathsf{P}$ and $2^{\Omega((N/\log N)^{1/3})}$ Cutting Planes refutation size lower bounds. Separately, Anup Rao (`ECCC TR26-129`, rev. #5, Sep 2026) achieved $\exp(\widetilde{\Omega}(n^{1/2})) = \exp(\widetilde{\Omega}(N^{1/4}))$ monotone circuit size for bipartite perfect matching on $n$-vertex graphs ($N = n^2/4$ edges), and Karthik Sheshadri (Dec 2026, [`arXiv:2608.07611v2`](https://arxiv.org/abs/2608.07611)) achieved $2^{\Omega(\sqrt{N})}$ monotone Boolean circuit size in logspace-uniform $\mathsf{NC}^2$ while showing $\sqrt{N}$ is the limit of that sunflower approximation argument (and [`arXiv:2607.23471v2`](https://arxiv.org/abs/2607.23471) achieved $2^{\Omega(D^{1/(3+\eta)})}$ DAG-like $\mathsf{LS}^+$ and $2^{\Omega(N^{1/(5+2\eta)})}$ monotone circuits using polynomial-size label gadgets). Most recently, `anthropics/crypto-notes` Note `000153` (Dec 22, 2026) and S. McGuire (*Explicit monotone lower bounds*, Dec 2026) established unconditional $2^{\Omega(N)}$ **monotone Boolean circuit** lower bounds via leaky constant-length table/index-style lifting and `LocalMonotoneCert` on Walsh seeds, respectively, while `anthropics/crypto-notes` Note `000177` (Dec 22, 2026) obtained $2^{m^{1/10 - o(1)}}$ lines only for *bounded-coefficient* Cutting Planes. In contrast, **$2^{\Omega(N)}$ monotone real circuits in $\oplus\mathsf{L} \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$**, **$2^{\Omega(N_{\mathrm{var}})}$ semantic unbounded-real-coefficient Cutting Planes**, and **generic constant-size-gadget $\mathrm{IP}_2$ `tri-DAG` lifting** remain completely open (as DNF-approximation arguments fail for real threshold gates / halfspace-DAGs, and bounded-coefficient Cutting Planes bounds do not handle arbitrary real weights).

Meanwhile, Beame–Koroth ([`arXiv:2211.17211v2`](https://arxiv.org/abs/2211.17211), `ITCS 2023`) refuted the entropy-deficiency / disperser hypothesis of `LMMPZ` for both $\mathrm{Ind}_m$ and $\mathrm{IP}_b$ below logarithmic gadget size, blocking all known simulation proofs for constant-size gadgets. Yet $\mathrm{IP}_2$ resists known collapse attacks: unlike $1$-bit gadgets ($\mathrm{AND}_1, \mathrm{OR}_1$ collapse on $\mathrm{AND}_n/\mathrm{OR}_n$; $\mathrm{XOR}_1, \mathrm{EQ}_1$ collapse Tseitin search to $D^{\mathrm{cc}} = O(\log n)$), $\mathrm{IP}_2$ is $1$-stifled, bilinear, embeds $\mathrm{AND}_1, \mathrm{OR}_1, \mathrm{NAND}_1, \mathrm{XOR}_1, \mathrm{EQ}_1$ as $2 \times 2$ submatrices, has exact uniform discrepancy $\mathrm{disc}_U(\mathrm{IP}_2) = 5/16$ (witnessed by $\{0,1,2\} \times \{0,1,2\}$, strictly sharper than the Lindsey upper bound $1/2$), and lifts query complexity to parity decision trees (`ITCS 2023.33`) and semi-structured communication (`ITCS 2025.78`).

Resolving this conjecture positively immediately yields (via a $6$-cycle-substituted Lubotzky–Phillips–Sarnak $p = 5$ explicit $3$-regular expander family $G_q$ on $|V_q| = 3q(q^2 - 1)$ vertices with edge-expansion $c_0 \ge 1/180$):
1. **Optimal $2^{\Omega(N)}$ monotone Boolean and monotone real circuit lower bound in $\oplus\mathsf{L} \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$:** An explicit monotone Boolean function family $f_{G_q} \in \oplus\mathsf{L} \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$ on $N_q = 64|V_q|$ input bits (deciding $\mathbb{F}_2$-unsatisfiability of active $3$-XOR constraints) requiring monotone Boolean **and** monotone real circuit size at least $2^{N_q / 46080} - N_q = 2^{\Omega(N_q)}$.
2. **Optimal $2^{\Omega(N_{\mathrm{var}})}$ semantic unbounded-real-coefficient Cutting Planes lower bound:** An explicit unsatisfiable $12$-CNF family $F_{G_q} = \mathrm{TS}_{G_q} \circ \mathrm{IP}_2^{n_q}$ on $N_{\mathrm{var}} = 4n_q = 6|V_q|$ variables and $2016|V_q| + 64 = O(N_{\mathrm{var}})$ clauses requiring (even semantic, unbounded real-coefficient, fan-in-$\le 2$) Cutting Planes refutations of at least $2^{N_{\mathrm{var}} / 4320} = 2^{\Omega(N_{\mathrm{var}})}$ lines (and $2^{\Omega(|F_{G_q}|_{\mathrm{lit}})}$ literal size), while admitting $O(N_{\mathrm{var}})$-size, degree-$\le 12$ $\mathbb{F}_2$-Nullstellensatz refutations.

## Known Regimes & Open Frontier

1. **Known TRUE Regimes:**
   - **Universal low-width base regimes:** $w(S) = 0 \implies \mathrm{tri\text{-}DAG} = 1$ (tight); $w(S) \ge 1 \implies \mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \ge 5$ unconditionally via the $2 \times 2$ fiber-crossing lemma (settling all $w(S) \le 9$); and whenever $S$ has Hamming-adjacent inputs with disjoint valid outputs, $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \ge 9$ (settling all $w(S) \le 12$, with $\mathrm{tri\text{-}DAG}(\mathrm{ID}_1 \circ \mathrm{IP}_2^1) = 9$ exactly).
   - **Unconditional exponential families:** $\mathrm{AND}_n \circ \mathrm{IP}_2^n$ ($w = n$, $\mathrm{tri\text{-}DAG} \ge 2(\lceil 3^n/(n+1)\rceil + 3) - 1 = 2^{(\log_2 3 - o(1))n}$ via the $C_3^n$ chain bound); $\mathrm{OR}_n \circ \mathrm{IP}_2^n$ ($w = n$, $\mathrm{tri\text{-}DAG} \ge 2\cdot 3^n + 3$); $\mathrm{PARITY}_n \circ \mathrm{IP}_2^n = \mathrm{IP}_{2n}$ ($w = n$, $\mathrm{tri\text{-}DAG} \ge 2\lceil M^2 / \sum_{k=1}^M \lfloor M/k\rfloor\rceil - 1 = 2^{(2 - o(1))n}$ for $M = 4^n$ via row-wise Lindsey); $\mathrm{MAJ}_{2k+1} \circ \mathrm{IP}_2^{2k+1}$ (exact $w = 2k$, $\mathrm{tri\text{-}DAG} \ge 2(3^{k+1} + \lceil 3^{k+1}/(k+2)\rceil) - 1$); and $\mathrm{Tribes}_{s,2} \circ \mathrm{IP}_2^{2s}$ (exact $w = s$ for $s \ge 2$, $\mathrm{tri\text{-}DAG} \ge 2\cdot 3^s + 3$).
   - **Exhaustive small-$n$ and bridge checks:** All $16$ Boolean functions on $n=2$, all $256$ Boolean functions on $n=3$, $680$ random total search problems ($n = 2..4$), `Card_{2k,k}` ($k=1..3$), Tseitin `TS_G` on $C_3, K_4, K_{3,3}$, and the full $24$-variable $F_{K_4}$ ($8{,}128$ clauses) and $\mathrm{mKW}(f_{K_4})$ ($N = 256$ constraints) reductions are verified by exact computation.

2. **Nearest Collapse / Boundary Regimes:**
   - **$S_{\mathrm{diag}}$ below $9$:** The diagonal relation $S_{\mathrm{diag}}$ on $n = 2$ has $w = 1$, no Hamming-adjacent disjoint pair, and exact $\mathrm{tri\text{-}DAG}(S_{\mathrm{diag}} \circ \mathrm{IP}_2^2) = 7 < 9$ ($7^4 = 2401 \ge 2^1$).
   - **Exhaustive $1$-bit gadget collapse:** All $16$ $1$-bit gadgets ($2 \times 2$ truth tables) fall into $4$ equivalence classes (`const`, `DICT_1`, `AND_1`/`OR_1`, `XOR_1`/`EQ_1`) and every one is refuted (`ID_1`, `PARITY_7`, `AND_10`/`OR_10`, and `Search_V(TS_{K_{15}})`).
   - **Alice `00`-avoidance communication shortcut:** $D^{\mathrm{cc}}_{1\text{-player}}(\mathrm{AND}_n \circ \mathrm{IP}_2^n) \le 1 + \lceil n \log_2 3 \rceil$ ($< 2n$ for $n \ge 5$) and $D^{\mathrm{cc}}_{2\text{-player}}(\mathrm{AND}_n \circ \mathrm{IP}_2^n) \le 2 + \lceil n \log_2 3 \rceil$ ($< 2n$ for $n \ge 8$), while `tri-DAG` remains $\Omega(3^n/n)$.
   - **Proof-technique barrier ($S_{n, 1/\sqrt{n}, 1} \circ \mathrm{IP}_2^n$):** Defining $S_{n, k/n, 1}(z)$ to output $\{0\}$ for $|z| \le k$, $\{1\}$ for $z = 1^n$, and $\{0,1\}$ otherwise with $k = \lfloor \sqrt{n} \rfloor$ gives exact $w = k + 1 = \Theta(\sqrt{n})$, yet $0$-triangle cover $N^0 \le 3n$, $1$-rectangle cover $N^1 = O(n)$ (and $\mathrm{rk}_+ = O(n)$, $1$-sided $R^{\mathrm{cc}} = O(1)$), ruling out any proof relying solely on cover numbers, fooling sets, nonnegative rank, discrepancy, or randomized communication for any constant exponent $c$, while leaving `tri-DAG` open due to overlap on $k < |z| < n$.

3. **Closest Published Relatives:**
   - **Garg–Göös–Kamath–Sokolov (`GGKS20`, *ToC* 16(13), 2020):** Proves `tri-DAG` lifting for $m = n^\Delta$ `Ind_m` and leaves constant-size-gadget DAG lifting open without specifying $\mathrm{IP}_2$ or exponent $4$.
   - **Lovett–Meka–Mertz–Pitassi–Zhang (`LIPIcs.ITCS.2022.104`) & de Rezende–Vinyals (`LIPIcs.CCC.2025.36`, Cor. 12):** Shrink `Ind_m` to $m = (|\Sigma| w(S) \log n)^{1+\epsilon}$.
   - **Beame–Koroth ([`arXiv:2211.17211v2`](https://arxiv.org/abs/2211.17211)), `LIPIcs.ITCS.2023.33`, & `LIPIcs.ITCS.2025.78`:** Refute sub-logarithmic dispersers and lift $\mathrm{IP}_2$ only to parity decision trees / semi-structured communication.
   - **Rao (`ECCC TR26-129` rev. #5), Sheshadri ([`arXiv:2608.07611v2`](https://arxiv.org/abs/2608.07611), [`arXiv:2607.23471v2`](https://arxiv.org/abs/2607.23471)), `anthropics/crypto-notes` (Notes `000153` & `000177`), McGuire (Dec 2026), & Janett–Robere–Sofronova–Sokolov (2026):** Prove $2^{\Omega(N)}$ monotone Boolean circuit bounds (via leaky table/Walsh-seed lifting, failing for monotone real circuits / real threshold gates), $2^{m^{1/10-o(1)}}$ bounded-coefficient Cutting Planes, or formula-specific DAG bounds without generic constant-gadget $\mathrm{IP}_2$ `tri-DAG` lifting.
   - **Related Arena entries:** [`communication-krw-polyaspect-krw-r1`](../communication-krw-polyaspect-krw-r1/CONJECTURE.md), [`communication-krw-selfnorm-slice-removal-r1`](../communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md), [`communication-krw-strict-support-tree-r1`](../communication-krw-strict-support-tree-r1/CONJECTURE.md), and [`communication-krw-kparty-slice-removal-r2`](../communication-krw-kparty-slice-removal-r2/CONJECTURE.md).

## Direct Falsification Criterion

Exhibiting an integer $n \ge 1$, a finite nonempty output set $\mathcal{O}$, a total search problem $S \subseteq \{0,1\}^n \times \mathcal{O}$ of conjunction-DAG width $w(S)$, and an explicit combinatorial triangle-DAG $\Pi = (V, E)$ solving $S \circ \mathrm{IP}_2^n$ with $|V|^4 < 2^{w(S)}$ immediately falsifies this conjecture.
