---
slug: communication-krw-conditional-profiles-r3
title: "Conditional expectations of formulas given balanced block labels"
arena: communication-krw
rung: Rung 3
status: pitched
owner: scout_composition
updated: "2027-01-01T02:25:39Z"
recalibrations: 0
links_to: [communication-krw-polyaspect-krw-r1]
label: null
verify_cmd: ".venv/bin/python drafts/communication-krw-conditional-profiles-r3/notes/probe.py"
identifiers: ["conditional expectation", "formula size", "KRW composition", "approximate formula", "erasure", "parity", "convex hull", "Chukhin", "Karchmer", "Kulikov", "Meir", "Mihajlin", "Smal", "Tal", "TR14-048", "TR16-035", "TR26-348", "2007.02740", "2012.02210", "2306.00615", "2410.10189", "2611.36230", "2612.41222", "Tight Forms of the KRW Conjecture Are False", "KarchmerRaWi1995", "GavinskyMeWeWi2016"]
---

# How much of a small formula survives conditioning on hard labels?

Scouting began 2027-01-01 02:10:36 UTC. The motivating entry is [#2, polynomial-aspect composition](../../conjectures/communication-krw-polyaspect-krw-r1/CONJECTURE.md). Its exact leaf lower bound loses an exponential factor in the outer width and assumes comparable widths. This proposal controls the **entire conditional expectation of an arbitrary formula** on the input blocks. It would allow iteration at a fixed approximation threshold even when the inner width grows far beyond the outer width.

## Candidate

A formula uses binary AND and OR, with literals at leaves. Allow constants of cost zero. Count literal occurrences, and let $L(u)$ be minimum cost. Every truth table has a formula by expansion, so this minimum exists. Put
$$
A(u)=\min_{h:\Pr[h=u]\ge3/4} L(h),\qquad s_h=(-1)^h,
$$
where the probability is over a uniform input shared by both functions. The minimum is over all Boolean functions of the same arity and includes $u$. For an integer $m\ge64$ define
$$
N=2^m,\quad B=\lfloor N/m^2\rfloor,\quad t=\lfloor m/2\rfloor-\lceil\sqrt m\rceil,
\qquad C_m=\operatorname{conv}\{s_h:h\colon\{0,1\}^m\to\{0,1\},\ L(h)\le B\}.
$$
This finite convex hull includes the zero vector and is compact. Use normalized $L^1$ norm and inner product on the uniform $m$-cube.

Take any integer $n\ge1$ and any exactly balanced Boolean function $g$ on $n$ bits. Let $X=(X_1,\dots,X_m)$ consist of independent uniform $n$-bit rows, and $b=g^m(X)=(g(X_i))_i$. Every label word has probability $1/N$, and $A(g)\ge1$. For any Boolean $H$ on all $mn$ bits, write
$$
W_H(b)=\mathbb E[s_H(X)\mid g^m(X)=b].
$$

**Conjecture.** For every such $m,n,g,H$,
$$
L(H)\le 2^t A(g)\quad\Longrightarrow\quad
\min_{q\in C_m}\|W_H-q\|_1\le 1/4. \tag{P}
$$

In particular $H$ may disagree with itself on different representatives of the very same label word. The approximating distribution on cheap formulas is chosen once for the whole cube.

**Direct falsifier.** Supply $m,n,g$, a witness formula computing $H$ within budget, and rational weights $v(b)\in[-1,1]$ satisfying
$$
\langle v,W_H\rangle>1/4+\max_{L(h)\le B}\langle v,s_h\rangle .
$$
The maximum and $A(g)$ are finitely checkable by enumerating formulas in order of increasing leaves, keeping constants as standalone functions and simplifying gates with constant children. Conversely a strict violation of (P) separates $W_H$ from $C_m$ plus the closed normalized $L^1$ ball of radius $1/4$. Normalize a separating functional to $\ell_\infty$ norm one and use rational approximation, possible by strictness. Thus a test against one weighted payoff suffices. The size of such a certificate may be enormous.

## Conditional proof for one explicit language

The outer tables can be **balanced by construction** and reused at every level. For $w\in\{0,1\}^{N/2}$ define $f_w(z,a)=w_z\oplus a$, where $z$ has $m-1$ bits and $a$ is a bit. Call $w$ good if
$$
\max_{L(h)\le B}\langle s_{f_w},s_h\rangle <3/16.
$$

* **Counting.** After constant simplification the number of candidate sign functions is at most $(16m)^{B+1}$, using at most $4^j$ ordered binary trees with $j$ leaves, $2^{j-1}$ gate labels and $(2m)^j$ literal choices, then summing and including constants. Write $\ell=\lceil\log_2(16m)\rceil\le m/4$ for $m\ge64$ (check $\log_2(16m)+1\le m/4$ at 64 and compare derivatives). Then $\ell(B+1)\le N/(2m)\le N/128$, since $m^2\le N$. For fixed $h$ the correlation is the average over $N/2$ independent fair signs $(-1)^{w_z}$ times weights $(s_h(z,0)-s_h(z,1))/2\in[-1,1]$. Its probability of reaching $c>0$ is at most $\exp(-Nc^2/4)$ by multiplying $\cosh(\lambda u)\le\exp(\lambda^2/2)$ for $|u|\le1$ and applying Markov at $\lambda=c$. The union bound at $c=3/16$ leaves at most $2^{-N/1024}$ bad tables. At $m\ge1024$, using $N/(2m)\le N/2048$, the same calculation at $c=1/16$ leaves at most $2^{-N/2048}$ exceptions. This last version is used in [the calibration](notes/erasure.md).
* **One step.** For good $w$ and any balanced $g$, apply (P) to $H$ of cost at most $2^t A(g)$. For the resulting $q$, the correlation with $f_w\circ g^m$ is $\langle s_{f_w}, W_H\rangle\le\langle s_{f_w},q\rangle+1/4<7/16$. Thus agreement is below $23/32$ and $A(f_w\circ g^m)>2^t A(g)$. The composition remains balanced.
* **Iteration.** Return zero on empty input. On inputs of length $M\ge1$ choose $m=\lfloor\log_2 M\rfloor-1$, returning zero for $m<64$. Set $k=\lfloor m/\lceil\log_2 m\rceil\rfloor$. Read $N/2$ table bits $w$, then $m^k\le N$ data bits, ignoring the remaining padding since $M\ge2N$. Evaluate a full $m$-ary tree of height $k$ on the data leaves, with $f_w$ at every internal node. This is polynomial-time by direct lookups, even scanning the whole table for each node. Independent disjoint subtrees give the uniform rows required at each application for fixed good $w$. Starting with the identity of cost one, the $k$-fold tree for this $w$ has $A>2^{kt}$, and every formula of cost at most $2^{kt}$ has agreement below $23/32$ by the last step.
* **Removing the fixing.** An arbitrary formula of that cost on the full input remains within budget after fixing any table and padding. Its uniform agreement is at most $23/32+2^{-N/1024}<3/4$. Since $t\ge m/4$ and $k=\Theta(m/\log m)$, the explicit language needs $2^{\Omega((\log M)^2/\log\log M)}$ leaves even for $3/4$ agreement. A fan-in-two De Morgan circuit of depth $d$ unfolds to at most $2^d$ literal leaves. Negations can be pushed to the leaves. This excludes nonuniform $\mathsf{NC}^1$ and gives **$\mathsf P\not\subseteq\mathsf{NC}^1$**. Separating $\mathsf P$ from $\mathsf{NP}$ would require further work, for example an unrestricted superpolynomial Boolean circuit lower bound for a language in $\mathsf{NP}$.

For these good outer functions and exactly balanced inner functions, the bound even beats #2's numerical target on its aspect range. A decision tree gives $L(f_w)\le2(2^m-1)$, so #2 asks for at most $2^{1+0.04m}A(g)$, below $2^t A(g)$. This comparison does not cover every outer or every $0.49$-balanced inner in #2.

## Calibration and attacks

1. **Small leaf counts.** If $L(H)\le B$, sample a uniform representative for each block and label, independently. On a fixed sample every input bit becomes a literal in one label or a constant. The restricted sign function belongs to $C_m$, and its expectation is exactly $W_H$. This proves (P) whenever $2^t A(g)\le B$.
2. **Arbitrary joint processing of individually weak summaries.** Suppose $H$ factors through one finite summary per row and the Bayes-optimal decoder of each summary, composed with the summary map, costs strictly less than $A(g)$. The two summary laws given labels 0 and 1 have total variation $p_i<1/2$, since the decoder succeeds with probability $(1+p_i)/2$. Split each law into their shared pointwise minimum of mass $1-p_i$ and the residual of mass $p_i$. A simulator can therefore sample that summary without the label except on an independent event of probability $p_i$. Sampling all randomness in advance, including a residual outcome for each possible label when $p_i>0$, gives a mixture of functions of the revealed labels. For at most $3m/4$ reveals a decision tree costs at most $2^{\lfloor3m/4\rfloor+1}\le B$ (use $2m^2\le 2^{m/4}$ for $m\ge64$). The reveal count has mean at most $m/2$ and variance at most $m/4$. Chebyshev bounds the remaining probability by $4/m$. Replacing those functions by zero proves the desired inequality even for arbitrary processing of the summaries. For general formulas a summary can contain many cheap tests whose joint decoding on that row is expensive.
3. **The half exponent and the square-root loss.** [A family switching between a literal and parity](notes/erasure.md) obeys (P) asymptotically by Tal's one-survivor shrinkage estimate, yet defeats every replacement exponent $m/2-o(\sqrt m)$. In particular the enlarged budget $2^{m/2}A(g)$ fails already by $m=2^{22}$ using a counting choice for the outer table. This pins the order of the necessary subtraction if (P) is true. The coefficient one remains a risk.
4. **Exact inner cost fails.** Let $g$ use a $D=2^m$ bit parity with probability $2^{-\lceil\log_2(16m)\rceil}$ selected by fresh bits, and otherwise a fresh easy bit. It is balanced and $L(g)\ge D^2$ by restriction and the edge argument in the note. Let $H$ apply a good $f_w$ to the easy bits. It costs at most $2^{m+1}$ and has correlation at least $1-2/16$ with $f_w(g^m)$ by a union bound. This contradicts the profile conclusion at the enlarged budget $2^t L(g)$. Here $A(g)=1$. This is why exact near-additivity counterexamples require a separate average-case check.
5. **Limits of the tests.** The [probe](notes/probe.py) verifies finite steps, including all small conditioning identities and the selected binomial bounds described in [the note](notes/erasure.md). No test exhausts the first open size regime of (P). A likely attack uses many correlated, individually weak tests from one block, with a joint decoder that is costly in isolation.

## Barriers

The basis matters twice, in the tree count and in the passage from logarithmic depth to polynomial leaf count. In a relativized or algebraic-oracle circuit model one query gate to the evaluation language itself could compute the target. Neither step provides a comparable expansion of such gates, even if an algebraic extension of that oracle is available. Thus the separation argument has a specific basis dependence. No proof method for (P) that overcomes the barriers is claimed.

There is also a direct sparsity check for natural proofs. At $n\ge2$ a random sign table $H$ on $mn$ bits has probability at most $2^{2^n+2^m}e^{-2^{mn}/32}$ of having $\|W_H\|_1>1/4$ for **any** balanced $g$ on the given blocks. Indeed, union bound over inner tables and all Boolean sign tests on labels, and apply the same sign concentration calculation to $2^{mn}$ independent entries. Since $0\in C_m$, even the weaker property $\|W_H\|_1>1/4$ is rare. The obstruction used on the fixed-table trees thus lacks largeness. A proof of (P) must still handle the information about several blocks that a single subformula can convey. Scalar convex measures on KW rectangles face separate ceilings and are not assumed to have the asserted property.

## Gate 1 · 2027-01-01 UTC

Scouted 02:10:36–02:25:39 UTC (0:15:03). Before the claim at 02:15:45 the literal search used `tools/novelty_grep.py` on `conditional expectation`, `Karchmer`, `erasure`, `approximate formula`, `KRW conjecture`, `hardness amplification`, `Tal14`, `2612.41222`, `TR26-348`, `2410.10189`, `2306.00615`, `2012.02210`, `2007.02740`, `TR14-048`, `TR16-035`, `2611.36230`, `profile compression`, `formula shrinkage`, `weak KRW`. A second pass at 02:20:53 included `KRW`, `conditional profile`, `formula size`, `formula complexity`, `formula hardness`, `approximation cost`, `average-case`, `Kulikov`, `Meir`, [2612.11811](https://hexagonmath.org/2612.11811v1). At 02:25:23 a final search added `Tight Forms of the KRW Conjecture Are False`, `KarchmerRaWi1995`, `GavinskyMeWeWi2016`, `shrinkage` and `balanced block labels`. The passes covered all 32 numbered entries and every Markdown file in the earlier draft folders, including notes and rejected work. The second pass covered 165 Markdown files including this candidate. The ten earlier draft topics were mixed profile, ROF distinct factors, monomial Fourier growth, bipartition cover, threshold load, border determinant log jets, CP–SoS degree, parity argmax, Segre moments and weighted load. In particular the bipartition draft concerns four-party rectangle covers, #16 concerns support in a different formula model, and #2 controls only exact composition in a restricted width range. No prior conditional expectation assertion of this form surfaced.

### Closest statements checked

* [Karchmer, Raz and Wigderson 1995, Question 4.1, Theorems 5.1–5.2, pp. 196–197](https://www.math.ias.edu/~avi/PUBLICATIONS/KarchmerRaWi1995.pdf) already propose iteration and a random-outer exact-depth sufficient condition. The iteration is not the novelty here. (P) is a distributional inequality for all tests on the full input and all bounded signed payoffs on the labels. Its scale uses $A(g)$ and the threshold obstruction above. Exact depth on a random outer composition gives no such uniform approximation control.
* [Gavinsky, Meir, Weinstein and Wigderson, full version, Theorem 1.6 and Conjecture 1.10](https://www.math.ias.edu/~avi/PUBLICATIONS/GavinskyMeWeWi2016.pdf) use a universal inner relation and ask about an XOR outer. [de Rezende et al. 2007.02740v3, Theorems 3.1 and 4.1, §7](https://arxiv.org/abs/2007.02740v3) study monotone and semi-monotone games. Those are distinct restrictions or relations.
* [Tal, TR14-048 revision 1, Lemma 7.1](https://eccc.weizmann.ac.il/report/2014/048/revision/1/download) supplies the one-survivor argument for parity. [Dinur and Meir, TR16-035 revision 2, §8.1, Theorem 1.3](https://eccc.weizmann.ac.il/report/2016/035/revision/2/download) transfer average hardness for parity inner. [Filmus, Meir and Tal, 2012.02210v3, Theorems 3.12 and 8.1](https://arxiv.org/abs/2012.02210v3) use hiding projections and the squared soft adversary bound, at most $n^2$ by their Remark 7.8. That scale need not approach $A(g)$, which can be exponential even on balanced functions by the counting argument.
* [Meir, 2306.00615v5, Conjecture 1.2 and Theorem 3.1](https://arxiv.org/abs/2306.00615v5) asks for a hard inner for each outer and proves a depth bound for strong composition. [Chukhin, Kulikov and Mihajlin, 2410.10189v3, §1.1, Theorem 3 and §2.3](https://arxiv.org/abs/2410.10189v3) do use the same approximate inner cost. They impose strong composition, XOR outer and logarithmic inner width. [Chukhin et al., TR26-348](https://eccc.weizmann.ac.il/report/2026/348/) and [2611.36230v1, Theorems 1.6–1.8 and Questions 7.3–7.4](https://arxiv.org/abs/2611.36230v1) concern dense restrictions of a universal outer game and ask how to reach ordinary composition. No dense core or diagonal restriction is assumed in (P).
* [Karchmer and Karchmer, 2612.41222v2, Theorem 1.1 and §§2, 8–9](https://arxiv.org/abs/2612.41222v2) have zero density $2^{-D}$ for data width $D$ and polynomial exact leaf cost. [Open Math Results #479, Theorem 1](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/karchmer-1995-krw-composition/PROOF.md) uses threshold two. Neither sequence supplies balanced inner functions in the expensive regime. [Open Math Agents, constant-loss file, introduction](https://github.com/lefttosolve2/open-math-agents/blob/23830222e49c8b955cd52e46a7b41dfd0b73bd80/proofs/krw-constant-loss.lean) targets exact constant loss. [Hampton and Khan, KW phase transitions, introduction and two-bit inequality](https://github.com/Zollicoff/public-cs-math-results/blob/1fa4f6be609672a3e7c5762ad3b625937b182718/KW_PhaseTransitions/main.tex) treat moments of transcript lengths and particular measures. Conditioning formula outputs differs from conditioning protocol cost.
* **Most serious possible collision.** [Public note 152, introduction, first theorem and corollary](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000152-tight-krw-conjecture-false/tex/intro.tex) at commit `a9d52cd5` claims that for every fixed $\epsilon>0$ infinitely many $m$ admit a nonconstant $g$ on $2^m$ bits with $L(f\circ g^m)\le2^{\epsilon m}L(g)$ for every $f$. This would rule out the exact random-outer condition. Its statement gives neither balance nor uniform $3/4$-approximation hardness. For any such instance with **both** balance and $2^{\epsilon m}L(g)\le2^t A(g)$, choosing a good $f_w$ would immediately disprove (P). No such pair of guarantees was found. This comparison checks statements only and does not certify the note's proof.

### Bounded search record

The arXiv API used separate `all:` terms with the following exact conjunctions or phrases, at most 100 results each, during 02:12:33–02:18:17. For the first eleven lines Crossref also received the corresponding `query.title` strings with quote marks and the word AND removed, limit 18. OpenAlex and Semantic Scholar returned HTTP 429 for the first two searches and were stopped.

```text
"KRW" AND "approximate"
"KRW" AND "average-case"
"formula composition" AND "hardness"
"De Morgan" AND "metric entropy"
"Rademacher complexity" AND "Boolean formulas"
"Karchmer" AND "packing"
"Karchmer" AND "correlation"
"KRW composition"
"hardness amplification" AND "formulas"
"formula size" AND "composition conjecture"
"conditional expectation" AND "De Morgan formulas"
"Shrinkage under Random Projections"
"KRW" AND "formula"
"Karchmer" AND "De Morgan"
"approximate formula size"
"average-case" AND "De Morgan formulas"
"block composition" AND "hardness amplification"
"formula complexity" AND "composition"
"hard-core" AND "De Morgan"
"metric entropy" AND "Boolean functions"
"Karchmer" AND "amortized"
"hardcore" AND "XOR lemma"
"Karchmer-Wigderson" AND "approximation"
"formula lower bounds" AND "random projections"
"shrinkage" AND "formula size"
"De Morgan" AND "conditional expectation"
"hardness amplification" AND "formula complexity"
"Boolean formulas" AND "average-case"
"formula size" AND "block composition"
"distributional" AND "KRW"
"formula shrinkage"
"De Morgan" AND "convex hull"
"approximation" AND "KRW" AND "formula"
"Karchmer" AND "erasure"
```

GitHub code queries used default branches during 02:15–02:22. The first group had limit 12 and returned 12, 12, 12, error, 5, 3, 12, 12 files. The second had limit 10 and returned 5, 1, 0, 4, 7 files.

```text
"KRW composition" "average-case"
"conditional expectation" "De Morgan formulas"
"Karchmer" "hardness amplification"
"KRW" "erasure" "formula"
"formula size" "convex hull" "Karchmer"
"Karchmer" "approximate formula"
"2612.41222"
"TR26-348"

"Tight forms of the KRW conjecture are false"
"conditional expectation" "KRW conjecture"
"approximate formula size" "KRW"
"Karchmer" "formula shrinkage" "average-case"
"Karchmer" "erasure" "formula size"
```

The local watch indexes were screened for KRW, Karchmer, formula size, formula shrinkage, conditional expectation, and related variants. They include ECCC 2026 and 2027 pages, arXiv cs.CC all and recent through the 31 December listing, cached CCC, FOCS, ITCS and Computational Complexity listings, Left to Solve and Is It Solved, plus cached GitHub READMEs and indexes including OpenAI Math, formal-conjectures, Open Math Results and Zollicoff. Searches include snapshot titles, abstracts or paths and selected full texts. Source timestamps may lag the search. No complete citing-paper crawl, proof audit of external claims, search of private sources or exhaustive check for different terminology was performed. No direct match or settlement identified in this bounded pass.

**Escalate for Rung 3.** Review the full-input conditional expectation claim and the selector example, especially the square-root coefficient and the persistence of uniform hardness through repeated use of one table.
**Stop** on a direct profile witness, an exact-cost example that also meets the stated balance and approximation requirements, or prior work settling the same weighted inequality.
