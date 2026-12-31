---
slug: magnification-meta-threshold-load-r2
title: "Fifth-root control of outgoing wires on a low-complexity face"
arena: magnification-meta
rung: Rung 2
status: pitched
owner: scout_magnification
updated: "2026-12-31T23:08:09Z"
recalibrations: 0
links_to: []
label: null
verify_cmd: ".venv/bin/python drafts/magnification-meta-threshold-load-r2/notes/probe.py"
identifiers: ["GapMCSP", "wire lower bounds", "linear threshold circuits", "fifth-root moment", "active singleton", "marked coordinates", "Hampton", "Khan", "Xie", "Kane", "Williams", "Hexagon:2612.11617v1", "Hexagon:2612.11620v1", "Zenodo 25245220", "TR19-118", "TR21-002", "1511.07860", "2612.00239"]
---

# Can two layers fold without leaving too many wires on the surviving sites?

Scouting began 2026-12-31 22:44:02 UTC. After two threshold layers are simplified, each surviving literal can still feed many later gates. A sharp bound on the distribution of those uses would allow another layer to be simplified without encoding an exceptional set in a truth table.

Active scout intervals on 31 December 2026 were 22:44:02–22:58:55 and 22:59:25–22:59:51 UTC. Total active time was 15m19s excluding the 30-second gap. The [follow-up check](notes/02-attacks.md#conditioning-on-a-mask-missing-marks) shows a pair hit probability rising from $3/14$ to one after conditioning. This is why the proof bounds the joint event first.

## Proposed statement

For $m\ge1$ let $N=2^m$, with input sites indexed by $\mathbb F_2^m$. The description size $K(x)$ of a table $x$ is the minimum number of binary gates computing its lookup function on $m$ address bits, with free constants, all 16 binary operations, arbitrary sharing and one output. A circuit exists by disjunctive normal form.

Take a finite bank of two adjacent layers of gates $[\sum w_i z_i\ge\theta]$ with arbitrary real coefficients and real cutoffs. Each first gate reads raw table bits. Each second gate $h_j$ reads first outputs. Allow sharing and count every incoming physical pin in both layers, including repetitions. Give each $h_j$ a nonnegative integer demand $D_j$ for later uses. Let $W$ be the pin count **plus** $\sum_j D_j$. A face $(x,S)$ consists of all tables agreeing with $x$ outside $S$. Call it valid if **every gate in both layers**, on that face, is a constant, a live variable or its complement. For $i\in S$ set
\[
 L_i=\sum_{j:\,h_j\text{ is a literal of }i\text{ on the face}}D_j .
\]
The variable of a nonconstant literal is unique.

**Conjecture.** For every fixed integer $c\ge1$ and rationals $\delta\ge0$, $\lambda,\varepsilon>0$ with $14\delta+15\lambda<1$, for all sufficiently large $m$, every bank with $W\le cN^{1+\delta}$ admits a valid face $(x,S)$ with $K(x)\le m^4$, $S$ an affine subspace of dimension $\lfloor\lambda m\rfloor$, and
\[
 \frac{1}{|S|}\sum_{i\in S} L_i^{1/5}\ \le\ N^{\delta+\varepsilon}.
\]
The bank and its demands precede the choice of face. Failure requires fixed admissible parameters and arbitrarily large lengths with a bank for which every permitted face fails validity or exceeds this bound. One can use rational gates in a refutation since each finite gate truth table is expressed by rational linear inequalities allowing strict rejection on zero outputs.

## Consequence

For $164\delta+165\gamma<1$, $\delta\ge0$, $\gamma>0$ rational, the conjecture would exclude $O(N^{1+\delta})$ physical wires over **four** arbitrary real threshold layers followed by any polynomial-mass integer vote, for accepting all $K(x)\le m^5$ and rejecting all $K(x)>\lceil N^\gamma\rceil$. This includes a single real output and, with pins charged, five majority layers. It gives no gate lower bound. For example $\delta=1/200,\gamma=1/1000$ give $164\delta+165\gamma=197/200$.

Apply the statement to the first two layers with demands equal to physical uses by the third. Take $\gamma<\eta$ with $10(\delta+\varepsilon)+11\eta<\lambda$ and thin the face by a uniform affine submask of relative density $q=2^{\lfloor\eta m\rfloor-\lfloor\lambda m\rfloor}$. Mark sites with $L_i>q^{-1/2}$. For $A=\sum_i L_i^{1/5}$, at most $q^{1/10}A$ sites are marked and at most $q^{-2/5}A$ unmarked pins remain. The cost of avoiding marks plus eliminating gates with at least two active inputs is $O(q^{11/10}A)+o(1)=o(1)$. The remaining vote inputs are single thresholds. [The implication proof](notes/03-implication.md) gives the conditioning order, a locally computable source for these thresholds, the counting contradiction and the exact depth shortfall.

This would advance the wire lower bound for an NP language meeting the sparsity premise in [Chen–Jin–Williams, TR19-118, Theorem 1.1(7)](https://eccc.weizmann.ac.il/report/2019/118/download/). Their proof needs $D+r+2$ paid layers even with an uncharged final AND, where $D$ is the hypothetical simulation depth and $r\ge11$ for these exponents. This pitch reaches four. The increase to that depth, control over all polynomial simulation costs and transfer to unrestricted circuits are outstanding. No class separation or evasion of relativization, natural proofs, algebrization or the local-oracle barrier is claimed. In particular, a method that works unchanged for arbitrary local functions may collide with local-oracle upper bounds. The argument here needs the ordered cuts of real halfspaces.

## What survives the first attacks

* [Uniform-table proof](notes/01-uniform.md). Without a description bound, thin at density $p=t^{-2/5}$ to estimate how many coordinates have sensitive outputs of total demand at least $t$. Exposed sites cost $O(m^3 Wp^{3/2})$. The remaining thresholds cost $O(W p^{1/4}/\sqrt t)$. Dividing by $p$ and summing dyadically gives the fifth-root moment up to logarithms. Separately, one can already fold both layers on a small-circuit table. Combining these facts would require controlling sensitivity after fixing a large dependent set of sites.
* [Restricted case with simple basepoint](notes/01-uniform.md#a-restricted-case-with-the-full-description-requirement). If $\sum_j D_j\,\mathrm{fanin}(h_j)\le N^{1+4\delta+o(1)}$, route each demand back to its first-layer suppliers. Cauchy–Schwarz bounds the square-root costs and concavity gives the desired fifth-root estimate. This includes second-layer fan-in up to $N^{3\delta}$ with arbitrary sharing. The same note derives the stronger region $164\delta+75\gamma<1$ under this additional restriction for adjacent layers, pending verification.
* [Higher powers fail](notes/02-attacks.md). For every admissible positive $\delta$, central comparisons on $r^2$ bits grouped into blocks of $r^6$ bits, $r=N^{\delta-o(1)}$, can force $L_i\ge r^5$ at **every** live site of **every** valid face containing a small-circuit table. Each little block shares one complement mask across all its thresholds. Independent copies cover all those tables by a union bound. Thus $1/5$ is the largest possible moment exponent with this right-hand side. The underlying blocks are from Xie's parity construction. The simultaneous demand bound is the relevant adaptation.
* [Independent sharpness review](notes/sharpness-review.md) on 31 December 2026 checked the construction, pin costs, simultaneous coverage and existence of valid affine faces. Its exact tests passed. The review confirms the obstruction for $\alpha>1/5$ at admissible $\delta>0$. The endpoint conjecture and the depth-four implication remain outside its scope.
* [Exact scout checks](notes/probe.py) use rational arithmetic and real linear quantifier elimination for the schedule, sum the binomial crossing probabilities at $r=2,4,8$ and enumerate 1,771,903 four-input gate pairs. The two-live-site toy has 3,360 pairs without a valid face. This is outside the asymptotic size prescription. It tests a stronger finite variant.

## Gate 1 · 2026-12-31 22:46–22:55 UTC

**Bounded search.** No matching statement, proof or refutation found in the material screened. The Gate 1 search alone supplies no independent verification, later gate or priority certification.

**Internal.** At 22:49:10 UTC before claiming the slug, searched with `tools/novelty_grep.py` and repeated after lowercasing and deleting non-alphanumerics across 48 files of #1–32 and 79 files in the seven other drafts. Excluded Python bytecode caches. Terms were

~~~text
threshold circuit|threshold gate|wire lower bounds|wire budget|MCSP|price-split|Hampton|Hexagon:2612.11617|Hexagon:2612.11620|exception list|average sensitivity|affine mask|literal collapse|marked columns|disjoint majorities|fifth-root moment|fifth root|fractional moment|pin load|output load|active singleton|1511.07860|2611.21910|2612.43017|LIPIcs.CCC.2016.1|variable queries
~~~

At 22:55:13 UTC repeated the literal search excluding this folder for

~~~text
Xie|25245220|2612.00239|2609.21329|TR21-002|TR19-118|threshold-load|fifth-root|marked coordinates|activation costs|literal reduction|linear threshold|pseudorandom restriction
~~~

The other folders were algebraic-gct-mixed-profile-edeg-r2, algebraic-gct-rof-distinct-factors-r2, algorithmic-method-monomial-fourier-r2, communication-krw-bipartition-cover-r2, non-relativizing-border-determinant-logjets-r2, proof-complexity-parity-argmax-r2 and rigidity-tensors-weighted-load-r2. The threshold mentions in #24, #30, #31 and the weighted-load draft concern arithmetic decompositions, modular readouts or communication bounds. The parity-argmax mention was a search term, and the determinant draft cites Xie's work on a permanent. None controls simultaneous outgoing pin counts.

**Closest public work.**

1. [Hampton–Khan, Hexagon:2612.11617v1, first pass, marked comparison and open problems](https://github.com/Zollicoff/public-cs-math-results/blob/2d317c8fecc63cd996d02232c5ccf67291b66401/MCSP_Threshold_LowerBounds/main.tex#L955-L1092) already obtain the exponent region for folding two layers. See also [their open problems](https://github.com/Zollicoff/public-cs-math-results/blob/2d317c8fecc63cd996d02232c5ccf67291b66401/MCSP_Threshold_LowerBounds/main.tex#L1522-L1538). Their marking controls outgoing uses of the **first** layer. Their unrestricted fourth-layer question does not specify a demand moment for the second. The [active-price obstruction](https://github.com/Zollicoff/public-cs-math-results/blob/2d317c8fecc63cd996d02232c5ccf67291b66401/MCSP_Threshold_LowerBounds/main.tex#L1341-L1363) concerns linear price. [Hexagon:2612.11620v1](https://github.com/Zollicoff/public-cs-math-results/blob/2d317c8fecc63cd996d02232c5ccf67291b66401/Threshold_Magnification_Compilers/main.tex#L164-L219) compiles a different sparse language with fixed simulation costs. The two cached TeX blobs match the linked commit. These identifiers are Hexagon IDs.
2. [Xie, Zenodo 25245220, Theorems 2 and 11, Lemmas 5 and 7, Proposition 8](https://doi.org/10.5281/zenodo.25245220) controls a single output's average sensitivity and aligned paths under uniform flips, and gives the central-comparison block scales. Different paths may have different witnesses. There is no common low-description point. The [repository PDF](https://github.com/yxie2/complexity-frontiers/blob/main/papers/parity-threshold-wires/paper.pdf) matched its README digest. [Kane–Williams v1, Lemma 3.1 and Theorem 1.4](https://arxiv.org/abs/1511.07860v1) supply one-gate restriction and one-stage approximate parity tools.
3. [Hatami–Hoza–Tal–Tell, TR21-002 rev. 1, §6.4, Theorem 6.26](https://eccc.weizmann.ac.il/report/2021/002/revision/1/download) gives depth-dependent MCSP wire bounds with a near-linear YES cutoff, leaving the polylogarithmic one. [Qin et al. v1, Theorem 1.1](https://arxiv.org/abs/2609.21329v1) gives a source for $k$-out-of-many halfspaces with polynomial dependence on the smaller side and inverse error. This does not supply arbitrary real second gates and a polylogarithmic description at inverse-polynomial error.
4. [Chen–Santhanam–Srinivasan, CCC 2016, Theorem 3.1 and Lemma 4.1](https://doi.org/10.4230/LIPIcs.CCC.2016.1) concern noise sensitivity and single-gate balance. [Zhou–Li v4, §§1–2](https://arxiv.org/abs/2612.00239v4) constrain parity via fractional shifts with no small lookup circuit requirement. [Li et al. v1, Theorem 1.3](https://arxiv.org/abs/2611.21910v1) gives a uniform sensitivity bound on robust sigmoidal circuits. [Gajulapalli v1, abstract](https://arxiv.org/abs/2612.43017v1) uses a decision oracle to recover circuits. None provides the proposed demand tail on one simple face.
5. At abstract or index level, ECCC TR26-330 concerns Andreev, TR26-167 and TR26-039 concern depth-two wire lower bounds, and TR26-091 concerns implicit MCSP hardness. [Berlin's depth-$d$ manuscript, abstract](https://github.com/dberlin/random-agent-research/blob/04ed4a31928757885ffaabff804e73008fae69f3/depth-d-threshold-wires/Paper.typ) and [Bhattacharjee v1](https://www.preprints.org/manuscript/202611.0576/v1) target higher-complexity languages with different circuit models. [OpenAI Math family 127](https://github.com/openai/math/blob/main/lean/docs/127.md) concerns a single polynomial threshold function under uniform inputs. No claim about proofs of these papers.

**Queries.** For lines 1–12 searched arXiv Atom with each quoted phrase prefixed by `all:` and joined by AND, max 30, Crossref Works with `query.bibliographic` as written, first 12 titles and DOIs, and GitHub code on default branches, first 15 paths. Lines 13–24 were GitHub-only. Last columns give returned counts in that order.

~~~text
"threshold circuits" "MCSP"     0 12 15
"threshold circuits" "hardness magnification"     0 12 15
"average sensitivity" "threshold circuits"     1 12 15
"wire lower bounds" "random restrictions"     2 12 15
"MCSP" "threshold" "wire"     1 12 15
"depth-two threshold" "restrictions"     1 12 15
"threshold circuits" "fan-out"     0 12 15
"threshold circuits" "exception lists"     0 12 1
"threshold circuits" "marked coordinates"     0 12 5
"threshold circuits" "activation" "wire"     1 12 15
"threshold circuits" "affine restrictions"     0 12 6
"threshold circuits" "sensitivity" "fanout"     0 12 14
"parity-threshold-wires" "MCSP"     - - 0
"wire complexity of approximating parity" "restrictions"     - - 0
"active singleton" "threshold" "wire"     - - 15
"threshold circuits" "fractional moment"     - - 1
"fifth root" "threshold circuits"     - - 2
"threshold circuits" "load" "average sensitivity"     - - 15
"threshold circuits" "low-complexity" "MCSP"     - - 6
"wire" "marked" "GapMCSP"     - - 12
"unrestricted sharing" "threshold" "MCSP"     - - 14
"price-split" "threshold" "MCSP"     - - 1
"threshold circuits" "Hampton" "Khan"     - - 15
"threshold circuits" "Xie" "MCSP"     - - 3
~~~

At 22:53:09–13 UTC also used the watch parser's normalized matching on 76 cached files, including ECCC 2026 and RSS, cs.CC/LO recent lists, Hexagon RSS, CC journal, STOC, SODA, CCC, FOCS, ITCS, APPROX/RANDOM, ICALP, SAT, Theory of Computing, Williams's AI findings, Open Problem Garden, Complexity Zoo, Dagstuhl, Complexity Blog, Shtetl, lefttosolve CS, isitsolved feed and the 52 snapshots in [the manifest](../../watch/github.tsv), including the OpenAI and solved-conjectures indexes. Terms were

~~~text
threshold circuits|threshold circuit|threshold gates|average sensitivity|hardness magnification|threshold wire|threshold lower|threshold composition|wire lower bounds|MCSP|fifth root moment|active singleton|unlisted marking|exception lists|price split|affine masks|Hexagon:2612.11617|Hexagon:2612.11620
~~~

Most matches received title, path or abstract screening. Search was bounded by caps, cached versions, selected terminology and feeds. It did not exhaust citation graphs, private or unindexed manuscripts, social posts or full text. For exact reproduction of both local term lists, omit the disambiguating “Hexagon:” prefix before matching the two bare numeric substrings. They refer only to the two Hampton–Khan works.

**Escalate for Rung 2.** Test whether one low-complexity face can realize the uniform fifth-root bound.
**Stop** on a prior equivalent theorem, a simple transfer from known restrictions or a bank beating the fifth-root exponent on every eligible simple face.
