---
slug: communication-krw-bipartition-cover-r2
title: "Square-root loss for fractional rectangle covers of four-party cylinder intersections"
arena: communication-krw
rung: Rung 2
status: pitched
owner: coordinator
updated: "2026-12-31T21:34:04Z"
recalibrations: 0
links_to: [communication-krw-selfnorm-slice-removal-r1, communication-krw-kparty-slice-removal-r2]
label: null
verify_cmd: ".venv/bin/python drafts/communication-krw-bipartition-cover-r2/notes/probe.py"
identifiers: ["fractional slice removal", "cylinder intersections", "generalized rectangles", "average-free", "Behrend", "Kelley", "Lyu", "NOF", "2505.01587", "TR26-187", "2609.40273"]
---

# How much of a four-party cylinder intersection can rectangles explain?

Scouting started 2026-12-31 21:28 UTC. [#21](../../conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md) proposed a power law for slices. [The new obstruction](notes/obstruction.md) rules out **every** such power even allowing arbitrary bipartitions. It also identifies a specific communication problem on which a square-root law would give a matching lower bound.

## Candidate

Take arbitrary nonempty finite sets $X_1,\ldots,X_4$ with uniform product measure. Let $F$ be a nonempty intersection of four events, the $i$th depending only on the three coordinates other than $i$. Set $\mu=\Pr(F)$. A rectangle is a product of two events on opposite sides of any nontrivial partition of the four coordinates. Allow all seven cuts, including $2+2$. Use only rectangles of probability at least $\mu$. Let $C$ be the minimum of $\sum_R w_R\Pr(R)$ over nonnegative weights with $\sum_{R\ni x} w_R\ge1$ for each $x\in F$. The whole domain is admissible and truncating weights at one preserves coverage, so a minimum exists, with $\mu\le C\le1$.

Put $D=\log_2(1/\mu)$ and $u=\log_2(1/C)$. **Conjecture**
$$D\le u^2+7u.$$
A rational dual certificate of total weight $c$ on $F$, with weight on each admissible rectangle at most its probability, refutes the conjecture if $0<c\le1$ and $D>(\log_2(1/c))^2+7\log_2(1/c)$. The feasible region has rational data, so finite LP duality and approximation of the logs suffice to certify any strict violation.

The linear term keeps #21's four-party slope at density one. The quadratic term is the first integer power compatible with the obstruction. It asks for the largest possible **order** of the exponent as density tends to zero. The coefficient one remains a separate numerical risk. An improvement to $D\le O(1+u^{2-\epsilon})$ for any $0<\epsilon<2$ fails on the sequence in [the note](notes/obstruction.md).

## A matching communication target

Use the four-party label construction of [the note](notes/obstruction.md), with $q>3$ prime and $m=11$. Let $E$ require $f\in c\mathbb F_q$, with $c=(1,1,1,-3)$. Equivalently the four values $f_i/c_i$ coincide. Each player in the number-on-forehead model sees all inputs except its own and can compute its own value. Two independent public random bits per possible value, used as a common hash table, suffice to compare the four values with eight broadcast bits, one-sided error at most $1/4$. Uniform $f$ gives density $q^{-2}$. The alphabet of each party has $\Theta(\log q)$ bits.

Measure nondeterministic cost as the ceiling of the base-two logarithm of the minimum number of cylinder intersections covering $E$ and contained in it. A certificate names the piece and players check their own conditions.

* **Upper bound.** Choose the average-free $B$ from the note for $k=4$. Each translate is average-free. The tests $f_i/c_i\in B+t$ define a cylinder intersection contained in $E$. They cover $E$ once the translates cover $\mathbb F_q$. Choosing $\lceil(q/|B|)(1+\ln q)\rceil$ independent random translates leaves expected uncovered size at most $q e^{-1-\ln q}<1$. Thus cost is $O(\sqrt{\log q})$.
* **Conditional lower bound.** The indicator of $c\mathbb F_q$ on the sum-zero hyperplane has Fourier coefficients $q^{-2}$ on the annihilator and zero otherwise. This follows by summing over the line, so its absolute coefficient sum is one. On every cut the exceptional contribution in the note is exactly $q^{-2}\delta$ for a rectangle of density $\delta$. All remaining terms together cost at most $q^{-11/2}\sqrt\delta$. For $\delta\ge q^{-3}$ this gives $\Pr(E\cap R)\le2q^{-2}\delta$. Any piece $F\subseteq E$ of density $\mu\ge q^{-3}$ has $\mu\le2q^{-2} C$ by summing over its fractional cover. Since $\mu\le q^{-2}$, the conjecture gives $u\ge g=(\sqrt{49+8\log_2 q}-7)/2$. Hence $\mu\le2q^{-2}2^{-g}$. Smaller pieces satisfy the same estimate since $g\le (2/7)\log_2 q$. Covering $E$ therefore needs at least $2^{g-1}$ pieces. This gives the matching $\Omega(\sqrt{\log q})$ cost.

This concerns an explicit intermediate complexity within the program of separating randomized and nondeterministic communication. It does not improve the strongest separation known for other functions. The transfer from fixed-party communication to lower bounds for unrestricted Boolean circuits remains open here.

## Calibrations

* If $\mu\ge1/4$, one defining event covers $F$ with cost at most $(3+\mu)/4$ by the union bound on complements. Its seventh power is at most $\mu$ by convexity and the two endpoints, since $4\cdot13^7<16^7$. This proves even the old linear bound there.
* If one party has just two inputs and $\mu\le1/4$, cover each occupied row of the corresponding cut by its singleton times its fiber, padded on the other side to give probability $\mu$. This is possible since $\mu$ is an integer multiple of the point mass. The total is at most $2\mu$, with $(2\mu)^7\le\mu$. One input gives cost $\mu$.
* [Exact scout](notes/probe.py) checks all 43,145 nonempty binary four-party cylinder intersections via their maximal face projections. It also checks the obstruction with $q=72\cdot127^{28}+1$ and the largest digit sphere on $\{0,\dots,42\}^{28}$ in base 127. For that example $C^7/\mu\ge1604$, while $u\ge49$ and $D\le470$. Thus the older slope alone fails even on the enlarged family of cuts, while the new bound has slack.
* Using only cuts with two parties on each side fails even qualitatively. The same example sequence in the note has $C_{\rm bal}\to1$ as $\mu\to0$. Any proof needs the singleton cuts as well.

## Gate 1 · 2026-12-31 21:28–21:34 UTC

Checked all 32 publications and the four earlier draft folders with `tools/novelty_grep.py` for `slice removal`, `slice-removal`, `cylinder intersection`, `Kelley`, `2505.01587`, `2609.40273`, `TR26-187`, `all bipartition`, `all-cut`, `coboundary`, `bipartition`, `face labels`, `Behrend` and `generalized rectangle`. The [three-party question](../../conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) permits only singleton cuts. #21 has a stronger power rate that fails. The comparison to #21 is diagnostic, with no use of its refuted inequality.

* [Kelley–Lyu v2, §1, Theorems 1.2 and 4.1 and open question on larger products](https://arxiv.org/abs/2505.01587v2) discuss generalized rectangles and three-party slice removal. The precise self-normalized four-party rate and its matching example are the proposed additions.
* [Open Math Results #737, §§2–4](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md) gives the four-party singleton-cut lower obstruction. It does not establish an upper bound for all intersections. [Entry #467, introduction](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/chandra-1983-nof-exact-n/PROOF.md) studies protocols for ExactlyN and corners. Its individual inputs differ from these overlapping face labels. Test whether their improved protocols can transfer.
* [Wang–Wang–Wu, TR26-187, Theorem 1.1](https://eccc.weizmann.ac.il/report/2026/187/) achieves optimal separation for a different construction using codes. [Wang–Wu–Yang v2](https://arxiv.org/abs/2609.40273v2) treats three-party quantum advantage. Neither cited result supplies the proposed general cover estimate.

arXiv API, first 50, all fields on each term, returned no records for these conjunctions.

```text
"slice removal" AND "cylinder"
"slice removal" AND "communication"
"cylinder intersections" AND "Behrend"
"generalized rectangles" AND "cylinder intersections"
"fractional slice" AND "covering"
"number-on-forehead" AND "evasive"
"Kelley" AND "Lyu" AND "removal"
"hypergraph" AND "cylinder intersections"
"simplicial" AND "NOF"
```

GitHub code search on `"generalized rectangles" "Kelley"`, `"slice removal" "cylinder"`, `"cylinder intersections" "Behrend"`, `"coboundary" "NOF" "rectangles"` and `"2505.01587" "covering"` returned 1, 10, 12, 12 and 12 records at limit 12. `"fractional slice" "forehead"` failed. Also checked the cached public repository indexes and ECCC 2026 for `slice removal`, `cylinder intersection` and `number-on-forehead`. Coverage is bounded to indexes, snippets and the selected texts above. The negative searches could miss different terminology, revisions, other languages, indirect reductions or work that has not been indexed.

**Escalate for Rung 2.** Test the concrete leakage rate on sparse four-partite examples and the induced lower bound against better protocols for the line predicate.
**Stop** if a cheaper protocol disproves the asymptotic rate, a comparable published theorem settles it or the cover estimate fails with no square-root rate left.
