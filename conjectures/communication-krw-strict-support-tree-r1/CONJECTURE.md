---
slug: communication-krw-strict-support-tree-r1
title: Sub-Triple-Exponential Strict Support Tree Concentration for Randomized Balanced DeMorgan Conversion
arena: communication-krw
rung: Rung 1
status: contested
updated: "2026-12-31T21:18:44Z"
---

# Conjecture: Sub-Triple-Exponential Strict Support Tree Concentration for Randomized Balanced DeMorgan Conversion (`communication-krw-strict-support-tree-r1`)

> [!IMPORTANT]
> **Under review.** [Open Math Results #374](CONTESTED.md) reports a counterexample. Local review is pending. The original text follows for reference.

## Definitions and Notation

Fix positive integers $k, d \ge 1$. Let $\mathsf{Path}_k$ denote the $k$-edge path graph with vertex set $\{0, 1, \dots, k\}$ and edge set $\{E_1, \dots, E_k\}$, where $E_i := \{i-1, i\}$. We identify subsets $H \subseteq [k] := \{1, \dots, k\}$ with subgraphs $\bigcup_{i \in H} E_i \subseteq \mathsf{Path}_k$ (identifying $\emptyset$ with the empty graph), and write $\|H\| := |E(H)|$ for the number of edges of a subgraph $H \subseteq \mathsf{Path}_k$.

1. **Unbounded Fan-In $\mathsf{AC}^0$ Formulas and Total Leaf Count $|\mathbf{G}|$:**
   A *$k$-variable $\mathsf{AC}^0$ formula* $\mathbf{G}$ is a rooted finite tree whose leaves are labeled by constants ($0$ or $1$) or literals ($x_i$ or $\overline{x}_i$, $i \in [k]$) and whose internal nodes (gates) are labeled by $\bigwedge$ or $\bigvee$ of arbitrary positive fan-in $m \ge 1$. Its *depth* is the maximum number of gates on a root-to-leaf path, and its *total leaf count* $|\mathbf{G}| \ge 1$ is the number of leaves of $\mathbf{G}$ (counting both constants and literals). A *DeMorgan formula* $\mathbf{g}$ is a binary $\mathsf{AC}^0$ formula in which every gate has fan-in $2$ (depth-$0$ formulas are leaves). We write $\mathbf{g}_1 \equiv \mathbf{g}_2$ when two formulas compute the same Boolean function $\{0,1\}^k \to \{0,1\}$, and $\mathbf{g}_1 = \mathbf{g}_2$ for syntactic equality as ordered rooted labeled trees.

2. **Randomized Balanced DeMorgan Conversion $\mathscr{D}_t(\mathbf{G})$ ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definition 7.4):**
   For any ordered list $A_1, \dots, A_N$ ($N \ge 1$) of DeMorgan formulas and $\star \in \{\wedge, \vee\}$, define the canonical *balanced binary $\star$-tree* $\mathrm{Bal}_\star(A_1, \dots, A_N)$ recursively by $\mathrm{Bal}_\star(A_1) := A_1$ and, for $N \ge 2$,
   $$\mathrm{Bal}_\star(A_1, \dots, A_N) \;:=\; \mathrm{Bal}_\star(A_1, \dots, A_{\lfloor N/2 \rfloor}) \;\star\; \mathrm{Bal}_\star(A_{\lfloor N/2 \rfloor + 1}, \dots, A_N).$$
   For any integer $t \ge 1$ and $k$-variable $\mathsf{AC}^0$ formula $\mathbf{G}$, the random DeMorgan formula $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ is sampled recursively as follows:
   - If $\mathbf{G}$ has depth $0$ (a constant or literal), then $\mathbf{g} := \mathbf{G}$ with probability $1$.
   - If $\mathbf{G} = \bigwedge_{i=1}^m \mathbf{G}_i$ (resp. $\bigvee_{i=1}^m \mathbf{G}_i$), sample independent random DeMorgan formulas $\mathbf{g}_i \sim \mathscr{D}_t(\mathbf{G}_i)$ for $i \in [m]$ and, independently, uniform random indices $\bm{\iota}_1, \dots, \bm{\iota}_{tm} \in [m]$; output $\mathbf{g} := \mathrm{Bal}_\wedge(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_{tm}})$ (resp. $\mathrm{Bal}_\vee(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_{tm}})$).

3. **Join Trees, $\llbracket\cdot\rrbracket$-Depth, and Strictness ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definitions 2.6, 2.7, 2.8, 7.13, 7.26):**
   - For $H \subseteq \mathsf{Path}_k$, an *$H$-join tree* $T$ is a rooted binary tree whose nodes are labeled by subgraphs of $H$ such that each leaf is labeled by a single edge $E_i \subseteq H$ or $\emptyset$, each internal node $\langle T_1, T_2 \rangle$ is labeled by the union of the graphs labeling its children $T_1, T_2$, and the root is labeled by $H$.
   - For join trees $T_1, \dots, T_m$ ($m \ge 1$), define $\llbracket T_1 \rrbracket := T_1$ and inductively for $m \ge 2$:
     $$\llbracket T_1, \dots, T_m \rrbracket \;:=\; \bigl\langle \llbracket T_1, \dots, T_{m-1} \rrbracket,\; \llbracket T_1, \dots, T_{m-2}, T_m \rrbracket \bigr\rangle$$
     (where $\llbracket T_1, T_2 \rrbracket = \langle T_1, T_2 \rangle$). The *$\llbracket\cdot\rrbracket$-depth* $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T)$ is the minimum nesting depth of $\llbracket\cdot\rrbracket$ operations (with $m \ge 2$) needed to express $T$ from leaves (single edges or $\emptyset$): $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) := 0$ if $T$ is a leaf, and
     $$\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \;:=\; 1 + \min_{\substack{m \ge 2,\; T_1, \dots, T_m \\ T = \llbracket T_1, \dots, T_m \rrbracket}} \max_{j \in [m]} \mathrm{depth}_{\llbracket\cdot\rrbracket}(T_j)$$
     if $T$ is not a leaf.
   - A $G$-join tree $T$ is *strict* (written $T \in \mathscr{T}_G$) if either $\|G\| := |E(G)| \le 1$ and $T$ is a single leaf labeled $G$, or $\|G\| \ge 2$ and $T = \langle T_1, T_2 \rangle$ where $T_1 \in \mathscr{T}_{G_1}$, $T_2 \in \mathscr{T}_{G_2}$ with $G_1, G_2 \subsetneq G$ and $G_1 \cup G_2 = G$.
   - The strictification $\mathit{strict}(T) \in \mathscr{T}_G$ of any $G$-join tree $T$ is defined inductively: $\mathit{strict}(T) := T$ if $T$ is a leaf; if $T = \langle T_1, T_2 \rangle$ with child graphs $G_1, G_2$ ($G = G_1 \cup G_2$), then $\mathit{strict}(T) := \mathit{strict}(T_1)$ if $G_1 = G$, $\mathit{strict}(T) := \mathit{strict}(T_2)$ if $G_1 \ne G$ and $G_2 = G$, and $\mathit{strict}(T) := \langle \mathit{strict}(T_1), \mathit{strict}(T_2) \rangle$ otherwise.

4. **Support, Restriction, and Strict Support Tree $\mathit{strict}(S(\mathbf{g}))$ ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definition 7.29):**
   - For a Boolean function $g \colon \{0,1\}^k \to \{0,1\}$ (or DeMorgan formula $\mathbf{g}$ computing $g$), its *support* is the set of essential coordinates
     $$\mathsf{Supp}(g) \;:=\; \bigl\{i \in [k] \;\big|\; \exists y \in \{0,1\}^k,\; g(y) \ne g(y^{\oplus i})\bigr\} \;\subseteq\; \mathsf{Path}_k,$$
     where $y^{\oplus i}$ flips the $i$-th bit of $y$.
   - For a $k$-variable DeMorgan formula $\mathbf{g}$ and $H \subseteq \mathsf{Path}_k$, the restriction $\mathbf{g} \upharpoonright H$ is obtained from $\mathbf{g}$ by relabeling every positive literal $x_j$ with $j \notin H$ to $0$ and every negative literal $\overline{x}_j$ with $j \notin H$ to $1$.
   - The *support tree* $S(\mathbf{g})$ is the $\mathsf{Supp}(\mathbf{g})$-join tree defined inductively: if $\mathbf{g}$ is a constant ($0$ or $1$), $S(\mathbf{g})$ is the single-node $\emptyset$-join tree; if $\mathbf{g}$ is literal $x_i$ or $\overline{x}_i$, $S(\mathbf{g})$ is the single-node $E_i$-join tree; and if $\mathbf{g} = \mathbf{g}_1 \wedge \mathbf{g}_2$ or $\mathbf{g}_1 \vee \mathbf{g}_2$, then
     $$S(\mathbf{g}) \;:=\; \bigl\langle S(\mathbf{g}_1 \upharpoonright \mathsf{Supp}(\mathbf{g})),\; S(\mathbf{g}_2 \upharpoonright \mathsf{Supp}(\mathbf{g})) \bigr\rangle.$$
     Its strictification $\mathit{strict}(S(\mathbf{g})) \in \mathscr{T}_{\mathsf{Supp}(\mathbf{g})}$ is the *strict support tree* of $\mathbf{g}$.

## Statement

> **Conjecture (`communication-krw-strict-support-tree-r1`).**  
> For all integers $k \ge 1$ and $d \ge 1$, every $k$-variable $\mathsf{AC}^0$ formula $\mathbf{G}$ of depth at most $d$ satisfying $\mathsf{Supp}(\mathbf{G}) = [k]$, and every integer
> $$t \;\ge\; 2^k \bigl\lceil \log_2\bigl(|\mathbf{G}| + 2\bigr) \bigr\rceil,$$
> there exists a strict $\mathsf{Path}_k$-join tree $T^* \in \mathscr{T}_{\mathsf{Path}_k}$ with $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d$ such that the randomized balanced DeMorgan conversion $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ satisfies
> $$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathit{strict}(S(\mathbf{g})) = T^*\bigr] \;\ge\; 2^{-2^{3 d k}}.$$
> Equivalently, $\max_{T^* \in \mathscr{T}_{\mathsf{Path}_k},\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d} \Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathit{strict}(S(\mathbf{g})) = T^*] \ge 2^{-2^{3 d k}}$; in particular, $\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le d] \ge 2^{-2^{3 d k}}$.

## Context

In [`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015) / `ECCC TR24-107` (`Theorem 7.34` / `Theorem 1.6(II)^-`), Rossman proved a $n^{\Omega(d k^{1/2d})}$ size lower bound for depth-$(d+1)$ unbounded fan-in $\mathsf{AC}^0$ formulas solving Iterated Sub-Permutation Matrix Multiplication ($\mathsf{sub}\text{-}\mathsf{pmm}_{n,k}$), restricted to $k \le 0.99 \log\log\log\log n$ (`Remark 7.35`). The quadruple-logarithmic ceiling arises solely because `Theorem 7.34` routes through `Lemma 7.33`, which concentrates $\mathscr{D}_t(\mathbf{G})$ onto a fixed *syntactic* strict DeMorgan formula $\mathbf{G}^*$ (`Lemma 7.28`: $\le 2^{2^{(d+1)(k+1)}}$ formulas) over all $s \le 2^{2^k}$ distinct child functions, paying $t \ge 2^{2^{2^k}} (\log \mathrm{size}(\mathbf{G}))^3$ and probability $2^{-\exp(O(d 2^{2^k}))}$. Yet `Theorem 7.34` only requires concentrating onto a *strict $\mathsf{Path}_k$-join tree* $T^* = \mathit{strict}(S(\mathbf{g}))$ of $\llbracket\cdot\rrbracket$-depth at most $d$, of which there are at most $2^{k^{d+1}}$ (`Lemma 7.14`). Bypassing syntactic $\mathbf{G}^*$ to obtain double-exponential concentration $2^{-2^{3dk}}$ at $t = 2^k \lceil \log_2(|\mathbf{G}| + 2) \rceil$ upgrades `Theorem 7.34` from $k \le 0.99 \log\log\log\log n$ to $k \le \frac{1}{4d}\log_2\log_2 n$, matching the monotone $\mathsf{SAC}^0$ parameter range (`Theorem 7.25`) up to $O(1/d)$ and reaching $k = \Omega(\frac{\log\log n}{\log\log\log n})$ at $d = \log_2 k$ toward $\mathsf{NC}^1 \neq \mathsf{L}$.

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Depth $d = 1$ ($\Pi_1$ / $\Sigma_1$ formulas, all $k \ge 1$ and arbitrary distributions)**: Proved unconditionally with explicit constant $2^{-2^{3k}}$ for all $k \ge 1$, all depth-$1$ formulas $\mathbf{G}$ with $\mathsf{Supp}(\mathbf{G}) = [k]$ (allowing arbitrary skewness and constant identity leaves), and all $t \ge 2^k \lceil \log_2(|\mathbf{G}|+2)\rceil$ via a strengthened planted-leaf dyadic induction.
   - **Small support dimension $k \le d + 1$ with respect to $\mathrm{depth}_{\llbracket\cdot\rrbracket} \le d$**: Every strict $\mathsf{Path}_k$-join tree has $\cup$-depth at most $k - 1$, so $\mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le k - 1 \le d$ holds deterministically whenever $\mathbf{g} \equiv \mathbf{G}$; combining the deterministic witness bound $\Pr[\mathbf{g} \equiv \mathbf{G}] \ge 1 - |\mathbf{G}| 2^k e^{-t} \ge \frac{1}{2}$ with `Lemma 7.14` ($|\mathscr{T}_{\mathsf{Path}_k}^{\llbracket\cdot\rrbracket \le d}| \le 2^{k^{d+1}}$) proves the conjecture for all $k \le d + 1$ unconditionally.
   - **Adversarial depth-$2$ and depth-$3$ test families ($k \in \{2, 3, 4, 5\}$)**: Verified via exact rational dynamic programming on `XOR_2` and skewed $3$-clause `AND_2` CNFs (showing $362$ syntactic strict formulas collapsing onto $2$ strict support trees with $18.35\times$ higher peak probability at $t=2$, and peak $0.499999$ at $t=12$), and via $\mathscr{D}_t$ sampling and interval-certified dynamic programming on skewed `MAJ_3`, `MUX_3`, $6$- and $10$-clause skewed antichains, cancelling bloated CNFs, depth-$3$ skewed `MUX` trees, and skewed implication chains.

2. **Nearest known FALSE / sharpness boundaries** *(showing every quantifier and rate is essential)*:
   - **Tightening the lower bound to single-exponential $2^{-\mathrm{poly}(k)}$ or $2^{-c 2^k}$**: **FALSE** already at $d = 1$ on uniform $\mathsf{AND}_k = \bigwedge_{i=1}^k x_i$, where for all $t \ge 1$, both $\max_{T^*} \Pr[\mathit{strict}(S(\mathbf{g})) = T^*]$ and $\Pr[\mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 1]$ decay as $k!^{\le 1} k^{-2^{k-1}} = 2^{-(1 - o(1)) 2^{k-1} \log_2 k}$ (`k = 3, 4, 5` exact DP values $2^{-2.46}, 2^{-10.47}, 2^{-29.94}$ for $\mathrm{JK} \le 1$ and $2^{-5.04}, 2^{-15.06}, 2^{-36.84}$ for $\max_{T^*}$), refuting $2^{-c 2^k}$ for every fixed $c > 0$. (Geometrically skewed $d = 1$ weights similarly lock $\Pr[\mathrm{JK} \le 1] \to 2^{-(2^{k-1}-2)}$ and $\max_{T^*} \Pr \to 2^{-(2^{k-1}-1)}$.)
   - **Lowering $t$ below $\lceil 2^{k-1}/k \rceil$**: **FALSE** — on $\mathbf{G} = \bigwedge_{i=1}^k x_i$ ($|\mathbf{G}| = k$), every strict $\mathsf{Path}_k$-join tree of $\llbracket\cdot\rrbracket$-depth $\le 1$ has $2^{k-1}$ leaves, whereas $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ has $t k$ leaves; hence for $t < 2^{k-1}/k$, $\Pr[\mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 1] = 0$ identically (even at $k=5, t=3$, where $\Pr[\mathbf{g} \equiv \mathbf{G}] = 1011681216/1220703125 \approx 0.8288$).
   - **Dropping $\mathsf{Supp}(\mathbf{G}) = [k]$**: **FALSE** — if $\mathsf{Supp}(\mathbf{G}) \subsetneq [k]$, then $\mathit{strict}(S(\mathbf{g}))$ lies in $\mathscr{T}_{\mathsf{Supp}(\mathbf{g})}$ whenever $\mathbf{g} \equiv \mathbf{G}$, so $\Pr[\mathbf{g} \equiv \mathbf{G} \wedge \mathit{strict}(S(\mathbf{g})) \in \mathscr{T}_{\mathsf{Path}_k}] = 0$.
   - **Replacing $\mathit{strict}(S(\mathbf{g})) = T^*$ by syntactic $\mathtt{strict}(\mathbf{g}) = \mathbf{G}^*$**: Even at $k = 2, d = 2$ on a $3$-clause CNF for $\mathsf{AND}_2$ ($t = 2$), syntactic $\mathtt{strict}(\mathbf{g})$ disperses over $362$ distinct formulas with peak $13643/746496 \approx 0.0183$, whereas $\mathit{strict}(S(\mathbf{g}))$ concentrates onto $2$ trees with peak $62579/186624 \approx 0.3353$; at general $(k, d)$ with $s \le 2^{2^k}$ distinct subfunctions, syntactic strictness incurs `Lemma 7.33`'s $2^{-\exp(O(d 2^{2^k}))}$ decay.

3. **Open frontier**:
   - **Unbounded fan-in depth $d \ge 2$ with $k \ge d + 2$**: Ruling out whether an adversary can construct a depth-$2$ or depth-$3$ formula with up to $2^{2^k}$ distinct non-monotone subfunctions and multi-scale support cancellations whose top-level skeleton resists double-exponential $2^{-2^{O(dk)}}$ stabilization onto a bounded-$\llbracket\cdot\rrbracket$-depth template.
