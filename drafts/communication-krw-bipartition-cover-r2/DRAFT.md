---
slug: communication-krw-bipartition-cover-r2
title: "Square-root loss for fractional rectangle covers of four-party cylinder intersections"
arena: communication-krw
rung: Rung 2
status: redteaming
owner: coordinator
updated: "2026-12-31T22:39:46Z"
recalibrations: 0
links_to: [communication-krw-selfnorm-slice-removal-r1, communication-krw-kparty-slice-removal-r2]
label: "conjecture, exact finite checks only, pending adversarial review and audit"
verify_cmd: ".venv/bin/python drafts/communication-krw-bipartition-cover-r2/verify.py"
identifiers: ["fractional slice removal", "cylinder intersections", "generalized rectangles", "average-free", "Behrend", "Kelley", "Lyu", "NOF", "2505.01587", "TR26-187", "2609.40273", "arithmetic removal", "sum-free", "1612.04172", "1804.08837", "2310.09584", "2309.06554", "1709.04440", "Fox", "Sauermann"]
---

# Square-root loss for fractional rectangle covers of four-party cylinder intersections

Started 2026-12-31 22:15 UTC. Unproved draft. An affirmative answer would determine the nondeterministic communication cost of comparing four overlapping labels and would give a quantitative four-set removal theorem.

## Formal definitions

Fix arbitrary nonempty finite sets $X_1,\ldots,X_4$. Use the uniform measure on $\Omega=\prod_{i=1}^4 X_i$. Write $x_S$ for the subtuple indexed by $S\subseteq[4]=\{1,2,3,4\}$ and $x_{-i}$ for the subtuple omitting $i$. Given arbitrary subsets $U_i\subseteq\prod_{j\ne i}X_j$, let
$$
F=\{x\in\Omega:x_{-i}\in U_i\text{ for all }i\},\qquad \mu=\Pr(F).
$$
Require $F\ne\varnothing$. Such an $F$ is a cylinder intersection. A rectangle on a cut $S\mid S^c$ with $\varnothing\ne S\ne[4]$ is an event $x_S\in A,\ x_{S^c}\in B$, with arbitrary subsets on the two sides. Allow all seven unordered cuts together. A rectangle may contain points outside $F$. Its cost is its probability $\delta_R$.

Let $\mathcal R$ consist of all rectangles with $\delta_R\ge\mu$. Define
$$
C(F)=\min\left\{\sum_{R\in\mathcal R}w_R\delta_R:
 w_R\ge0,\quad\sum_{R\ni x}w_R\ge1\text{ for every }x\in F\right\}.
$$
The whole space is feasible at unit weight. There are finitely many rectangles and truncating weights at one preserves feasibility, giving attainment by compactness. Averaging the covering inequalities, with a zero lower bound off $F$, gives $\mu\le C(F)\le1$. Put
$$
D=\log_2(1/\mu),\qquad u=\log_2(1/C(F)),\qquad
\Phi(t)=(\sqrt{49+4t}-7)/2 \quad (t\ge0).
$$

## Conjecture

For every choice above,
$$
\boxed{D\le u^2+7u.}
$$
Equivalently $C(F)\le2^{-\Phi(D)}$ since $s\mapsto s^2+7s$ is strictly increasing on the nonnegative reals. Full density gives equality. Empty intersections are excluded.

## Direct falsification criterion

Give the four finite alphabets and tests, a nonempty $F$ as above, and rational numbers $a_x\ge0$ indexed by $x\in F$ such that
$$
\sum_{x\in F\cap R}a_x\le\delta_R\quad(R\in\mathcal R),\qquad
c=\sum_{x\in F}a_x>0,\qquad
D>\log_2^2(1/c)+7\log_2(1/c).
$$
Indeed $c\le C(F)$ by multiplying the dual inequalities by the cover weights. Conversely a strict violation admits such a certificate by finite linear programming duality and rationality of an optimal vertex. The dual region is bounded by the whole-space constraint. The strict log comparison can be certified by rational intervals. For $x\ge 1$ set $t=(x-1)/(x+1)$. Integrating the geometric series gives $\ln x=2\sum_{j\ge0}t^{2j+1}/(2j+1)$ with remainder after $j=0,\ldots,h-1$ bounded above by $2t^{2h+1}/((2h+1)(1-t^2))$. Divide intervals by the positive interval for $\ln 2$ using $h\ge1$ and refine until separated.

## Context and conditional implications

### A four-party equality test

Let $q>3$ be prime, $m=11$ and $H=\{y\in\mathbb F_q^4:\sum_i y_i=0\}$. For each $i<j$, write $\{a,b\}=[4]\setminus\{i,j\}$ with $a<b$. Put a scalar $z_{ij}$ and a vector $s_{ij}\in\mathbb F_q^m$ at party $a$, and a vector $v_{ij}\in\mathbb F_q^m$ at $b$. All fields of the input are separate, each party's alphabet being their Cartesian product. Under uniform input they are mutually independent. Put
$$
L_{ij}=z_{ij}+s_{ij}\cdot v_{ij},\qquad
f_i=\sum_{j>i} L_{ij}-\sum_{j<i} L_{ji},\qquad c=(1,1,1,-3).
$$
Each $f_i$ omits party $i$. The independent shifts make the $L_{ij}$ uniform and independent. Conditional on the three edges among $1,2,3$, the other three edge labels map bijectively to $H$, so $f$ is uniform there. The predicate $E_q=[f\in\mathbb F_q c]$ has density $\rho=q^{-2}$. Equivalently all four values $f_i/c_i$ agree. Each input block has between $33$ and $36$ field elements. The cost scale in bits per block is therefore $\Theta(\log_2 q)$.

In the number-on-forehead model each player sees all blocks except its own and can compute its corresponding value. Sample a public independent uniform two-bit string for each field element. Each player broadcasts the string of its value. Accept if all agree. This uses eight bits, accepts every positive input and on any negative input accepts with probability at most $1/4$ by considering a pair of distinct values.

A direct reduction to a conjunction of ExactlyN tests faces a simple obstruction. A scalar visible to every player except $i$ must depend only on block $i$, since for each $j\ne i$ it must be unchanged when block $j$ varies. Set every field element to zero except $s_{12}=a e_1$ and $v_{12}=b e_1$ in blocks 3 and 4 for $a,b\in\{0,1\}$. The labels become $(ab,-ab,0,0)$, and $E_q$ accepts three corners of this square. A sum of four unary functions that is constant on those three corners is also constant on the fourth by subtraction. Any conjunction of such equalities has the same property. More general reductions or protocols remain possible.

Define nondeterministic cost as $\lceil\log_2 N_q\rceil$, where $N_q$ is the least number of cylinder intersections contained in $E_q^{-1}(1)$ that cover it. A certificate specifies one piece and the four players check their own tests. Such covers exist since points are intersections. Equivalently $N_q$ is the least number of terms in an OR of ANDs of arbitrary predicates each omitting at least one entire block. For each term group its predicates by a choice of omitted block. Their conjunctions give four tests, and conversely four tests realize a term.

### A uniform estimate for all cuts

Write $\chi(t)=\exp(2\pi\mathrm i t/q)$. The characters $\chi(h\cdot y)$ of $H$ are indexed by $h\in\mathbb F_q^4$ modulo constant vectors. They form an orthonormal basis by the finite geometric sum and the count $q^3$. The line indicator has Fourier coefficient $\rho$ for $h\cdot c=0$ and zero otherwise by summing over the line, so its sum of absolute coefficients is one.

Fix a rectangle $R$ of density $\delta$. In the phase at $f$ the coefficient of $L_{ij}$ is $h_i-h_j$. If this is nonzero and $a,b$ cross the cut, condition on all but $s_{ij},v_{ij}$. Up to a constant phase, the matrix of the resulting character has entries $\chi((h_i-h_j)s\cdot v)$. Its rows are orthogonal with squared norm $q^m$ by character cancellation. The rectangle now factors as two indicators of conditional means $p,p'$. The operator norm bound divided by $q^{2m}$ gives absolute correlation at most $q^{-m/2}\sqrt{pp'}$. Averaging gives $q^{-m/2}\sqrt\delta$ since $\mathbb E pp'=\delta$.

For a $2+2$ cut, every opposite-side pair $i,j$ has a crossing complement. Equalities $h_i=h_j$ on those pairs force $h$ constant. For a cut isolating $i$, all pairs avoiding $i$ have crossing complements, so the only exceptional characters are multiples of the $i$th coordinate character. Among them only the trivial one satisfies $h\cdot c=0$ since $c_i\ne0$. Thus for **every** cut
$$
|\Pr(E_q=1,\ R)-\rho\delta|\le q^{-11/2}\sqrt\delta.
$$
For $\delta\ge q^{-3}$ the right hand side is at most $q^{-4}\delta$.

### Conditional lower bound

Let $F$ be a nonempty cylinder intersection contained in $E_q^{-1}(1)$. Then $D\ge 2\log_2 q$ and the conjecture implies $u\ge g=\Phi(2\log_2 q)$. If $\mu\ge q^{-3}$, sum the estimate for $\Pr(E_q=1,\ R)$ against an optimal cover of $F$ to obtain
$$
\mu\le (1+q^{-2})\rho C(F)\le (1+q^{-2})\rho\,2^{-g}.
$$
For a smaller piece this last bound still holds since $7g\le 2\log_2 q$ implies $q^{-1}\le2^{-g}$. The union must have measure $\rho$, hence $N_q\ge 2^g/(1+q^{-2})$.

### Matching upper bound

Call $B\subseteq\mathbb F_q$ average-free here if $b_1+b_2+b_3=3b_4$ in $B$ forces all four entries equal, repetitions allowed. For large $q$ put $r=\lfloor\sqrt{\log_2 q}\rfloor$, $a=\lfloor q^{1/r}/3\rfloor$, $b=3(a-1)+1$. Choose a largest class in $\{0,\ldots,a-1\}^r$ of constant squared Euclidean norm and encode its members in base $b$. Adding three such numbers causes no carries or modular wraparound since $b^r\le q$. The modular equality is therefore a vector average. The sum of the three squared distances to the average is zero by equality of all four norms, giving the condition. By counting possible squared norms,
$$
\beta=|B|/q\ge \frac{a^r}{q(1+r(a-1)^2)}\ge\frac{1}{6^r(1+r)q^{2/r}}
=2^{-O(\sqrt{\log_2 q})},
$$
using $a\ge q^{1/r}/6$ for large $q$. Singletons work for the finitely many smaller primes.

For each translate $B+t$, require $f_i/c_i\in B+t$ for all four players. This gives a cylinder intersection contained in the positive inputs by translation invariance and the zero sum of the $f_i$. A family of translates covering the field gives a cover of the positive inputs. Taking $\lceil(1+\ln q)/\beta\rceil$ independent uniform translates leaves expected uncovered size at most $q\exp(-(1+\ln q))<1$. Such a cover therefore exists. Together with the lower bound this gives the conditional conclusion
$$
\lceil\log_2 N_q\rceil=\Theta(\sqrt{\log_2 q}),\qquad
N_q=2^{\Theta(\sqrt{\log_2 q})}.
$$
This determines a superpolynomial term count in the block bit length for the specified circuit model. It is a restricted-model milestone. Allowing gates to combine arbitrary bits across all four blocks removes the argument. Extending the lower bound to unrestricted polynomial-size circuits for a language in NP would suffice for $\mathrm P\ne\mathrm{NP}$. No such transfer follows here.

### A second implication for additive removal

Let $G$ be any finite abelian group of order $q\ge2$ and $T=\{y\in\prod_i A_i:\sum_i y_i=0\}$ for subsets $A_i\subseteq G$. If $T$ is nonempty write $\mu=|T|/q^3$. The conjecture implies that at most $4q\,2^{-\Phi(\log_2(1/\mu))}$ deletions in total from the four sets suffice to leave no zero sum. For empty $T$ no deletion is needed.

Here are the details. Use the same six-edge construction with independent shifts in $G$, but $s_{ij}\in\{0,1\}^m$, $v_{ij}\in G^m$, and arbitrary positive $m$. The sum is in $G$. Again $f$ is uniform on $H=\{y\in G^4:\sum_i y_i=0\}$ and $\{f\in T\}$ is a cylinder intersection of density $\mu$. Choose a maximum collection $W\subseteq T$ of tuples mutually disjoint in each coordinate, meaning that no two use the same element in the same part. Its $4|W|$ vertices meet every tuple by maximality.

Expand $1_W$ in characters of $H$. To justify the expansion for arbitrary $G$, translations commute and are unitary. Simultaneous diagonalization follows by successively diagonalizing on invariant eigenspaces. Each joint eigenfunction normalized to take value one at zero is a character by translation, and a nonzero one cannot vanish at zero. Using $H\simeq G^3$, characters are products of four coordinate characters modulo common multiplication. The crossing argument above now uses the ratio of two coordinate characters. For a nontrivial ratio $\psi$, the rows of $\psi(\sum_r s_r v_r)$ are orthogonal of squared norm $q^m$ because two distinct binary rows differ by a unit $\pm1$ somewhere. The correlation bound becomes $2^{-m/2}\sqrt\delta$. There are $q^3$ coefficients of magnitude at most one. On balanced cuts the exceptional part is the mean $|W|/q^3\le q^{-2}$. On a cut isolating $i$ it is the conditional mean given $f_i$, since averaging on a fiber kills all characters except those of that coordinate. This is also at most $q^{-2}$ because each fiber in $H$ has size $q^2$ and contains at most one tuple of $W$. Thus for each admissible rectangle
$$
\Pr(f\in W,\ R)\le (q^{-2}+q^3\,2^{-m/2}/\sqrt{\mu})\delta.
$$
Sum against an optimal cover of $\{f\in T\}$, apply the conjecture and let $m$ tend to infinity at fixed $T$. This gives $|W|/q^3\le q^{-2}2^{-\Phi(\log_2(1/\mu))}$ as desired. A stronger limit formula with fractional vertex covers is proved separately in [the transfer note](notes/transfer.md).

If $T$ itself is a matching then $\mu\le q^{-2}$ and $|T|\le q\,2^{-\Phi(2\log_2 q)}$. In particular this applies to average-free sets $B\subseteq\{1,\ldots,N\}$ for the integer equation $x+y+z=3w$. For $N\ge1$ take $q=3N+1$, $G=\mathbb Z/q\mathbb Z$ and sets $B,B,B,-3B$. There is no wraparound in the equality and $3$ is invertible. Hence $|B|\le q\,2^{-\Phi(2\log_2 q)}$.

## Known regimes and calibrations

* **Dense events.** If $\mu\ge1/4$, some defining cylinder has probability at most $(3+\mu)/4$ by applying the union bound to the four complements. It is an admissible rectangle. The convex function $((3+t)/4)^7-t$ is nonpositive at both endpoints of $[1/4,1]$ since $4\cdot13^7<16^7$. Thus $C(F)^7\le\mu$ on that interval.
* **Small alphabets.** If one party has size $d$ with $d^7\mu^6\le1$, then $\mu\le1/d$. On each occupied row of that cut, pad the fiber on the other side to exactly $|F|$ points, which fit since $|F|\le|\Omega|/d$. These rectangles each have probability $\mu$ and cost at most $d\mu$ in total. Again $C(F)^7\le\mu$. This includes $d=1$ and together the two regimes cover $d=2$ at every density.
* **Finite checks.** For binary alphabets, $43{,}145$ nonempty subsets are cylinder intersections. Test a subset by projecting off each coordinate and intersecting the four pullbacks. These pullbacks are contained in any corresponding defining cylinders, giving equality exactly for cylinder intersections.
* **Failure of any fixed power.** The family below has $\mu\to0$ and $u=O(\sqrt D)$. Thus even $D\le K(1+u^p)$ for fixed $K>0$ and $0<p<2$ fails. This calibrates the quadratic order. The coefficient of $u^2$ is a separate risk, and the linear term retains the four-party slope from [#21](../../conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md). No optimality claim for either coefficient.
* **The singleton cuts matter.** With only $2+2$ cuts the cost can tend to one as $\mu\to0$.

Here are the construction and estimates for the last two assertions. For a prime $q>3$, place an independent scalar $z_{ij}$ and an independent 11-vector $s_{ij}$ on the smaller of the two indices outside $i,j$ and an independent 11-vector $v_{ij}$ on the larger, for each $1\le i<j\le4$, all over $\mathbb F_q$. Use $L_{ij}=z_{ij}+s_{ij}\cdot v_{ij}$ and $f_i=\sum_{j>i}L_{ij}-\sum_{j<i}L_{ji}$. This makes $f$ uniform on the sum-zero hyperplane $H$ by the shifts on the three edges incident with $4$. Let $c=(1,1,1,-3)$ and $B\subseteq\mathbb F_q$ be nonempty with $b_1+b_2+b_3=3b_4$ in $B$ only on the diagonal. Use the four tests $f_i\in c_iB$. They are equivalent to $f\in cB$ and give $\mu=|B|/q^3$. One test alone costs $\beta=|B|/q$.

The line $\mathbb F_qc$ meets any rectangle of density $\delta\ge\mu$ in probability at most $(1+q^{-2})q^{-2}\delta$ under $f$. Indeed the line indicator has Fourier mass one. Every nonconstant frequency in its support has some $h_i\ne h_j$ with the complementary pair crossing the cut. On balanced cuts this follows by connectivity, and on a cut isolating $a$ the exceptional frequencies would depend only on coordinate $a$, excluded by $c_a\ne0$. Orthogonality of the resulting dot-product rows bounds each correlation by $q^{-11/2}\sqrt\delta\le q^{-4}\delta$. Thus $C(F)\ge\beta/(1+q^{-2})$. On balanced cuts alone apply the same argument to $1_{cB}$ with absolute Fourier mass at most $\sqrt{|B|}$ by Parseval and Cauchy–Schwarz. The error is at most $\sqrt{|B|}q^{-11/2}\sqrt\delta\le\mu\delta/q$ since $\delta\ge\mu=|B|/q^3$. Hence the balanced-only cost is at least $1/(1+1/q)$.

A largest sphere of digit vectors in $\{0,\dots,a-1\}^r$ in base $3(a-1)+1$, for $r=\lfloor\sqrt{\log_2 q}\rfloor$ and $a=\lfloor q^{1/r}/3\rfloor$, gives $\beta\ge1/(6^r(1+r)q^{2/r})$ for large $q$. There are no carries or wraparound and equality under averaging on a sphere forces equality of the vectors. Since $D\ge2\log_2 q$, this gives the asserted $u=O(\sqrt D)$.

For a finite comparison use $q=72\cdot127^{28}+1$, base 127 and digits $0,\ldots,42$ in 28 positions. The order of 7 modulo $q$ is $q-1$ by checking its power $q-1$ and the three exponents $(q-1)/p$ for $p=2,3,127$. A unit of order $q-1$ forces primality. A largest sphere has cardinality between $b_0=\lceil43^{28}/(1+28\cdot42^2)\rceil$ and $43^{28}$. Thus
$$
C(F)^7/\mu\ge b_0^6q^3/(q+1)^7\ge1604,
\qquad u\ge49,\qquad D\le470.
$$
These bounds use the weaker $C(F)\ge |B|/(q+1)$ for the first estimate and $C(F)\le\beta$ for the second. Hence the pure linear bound fails on all cuts, while this example is consistent with the proposed quadratic bound.

## Barrier analysis

* **Relativization.** The lower bound uses a specific product input and missing-block tests. Giving tests access to an arbitrary oracle on all four blocks destroys their factorization. No separation of relativized complexity classes follows.
* **Natural proofs.** The argument certifies a lower bound for a particular function against a restricted gate pattern. It supplies neither a largeness estimate nor an efficient property of truth tables useful against general small circuits.
* **Algebrization.** The arithmetic here computes one explicit function and estimates correlations by finite character sums. There is no simulation of a machine with access to a low-degree extension of an oracle.
* **Communication.** The old fixed-power estimate fails even with the extra orientations. A proof must handle sparse cylinder intersections and the exact minimum rectangle density. A protocol exploiting more than the four labels might reduce the cover count. The implication does not give a KRW composition principle or a communication-to-circuit simulation for circuits with unrestricted gates.

## Closest published relatives and references

* [Kelley and Lyu, arXiv:2505.01587v2, §1, “An Open Question for k-party NOF”, and Theorem 4.1](https://arxiv.org/abs/2505.01587v2) ask about generalized rectangles and prove a three-party fractional result with minimum slice density $2^{-O(d)}$ and cost $2^{-\Omega(\sqrt d)}$. The present statement specifies the four-party case, the exact threshold $\mu$, a finite rate and a matching obstruction. [#15](../../conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) concerns three parties.
* [Open Math Results #737, §§2–4](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md) supplied the sphere parameters and the obstruction to #21 on singleton cuts. The [extension](notes/obstruction.md) uses private pairs on complements of edges to handle every cut.
* [Wang, Wang and Wu, ECCC TR26-187, Theorem 1.1](https://eccc.weizmann.ac.il/report/2026/187/) give a linear nondeterministic lower bound at constant randomized cost for another function. The new target concerns the exact intermediate cost of the overlapping-label family. [Hambardzumyan, Pitassi, Sherif, Shirley and Shraibman, arXiv:2309.06554v1, Theorem 1](https://arxiv.org/abs/2309.06554v1) study ExactlyN, where each scalar input is visible to all players except one. Our label $f_i/c_i$ is computed from the other three blocks by player $i$. Other players can see partial information. A transfer of a protocol would need proof.
* [Fox, Lovász and Sauermann, arXiv:1709.04440v3, Theorems 1.3 and 1.5](https://arxiv.org/abs/1709.04440v3) give polynomial cycle removal and disjoint-cycle estimates in $\mathbb F_p^n$ with exponents depending on $p$. These are stronger as density tends to zero with $p$ fixed. Our conditional bound is uniform over all finite abelian groups, including cyclic groups of growing prime order.
* [Aaronson, arXiv:1612.04172v1, Theorem 1.1 and Corollary 1.2](https://arxiv.org/abs/1612.04172v1) connect a matching bound to triangle removal in cyclic groups. [Lovász and Sauermann, arXiv:1804.08837v2, Theorems 1.2–1.3](https://arxiv.org/abs/1804.08837v2) study multicolored sum-free sets in powers of cyclic groups, with matching exponential rates for fixed prime-power modulus. [Schoen, arXiv:2310.09584v1, Theorem 4](https://arxiv.org/abs/2310.09584v1) treats $x+y+z=3w$ in the integers. These address parts of the additive consequence. The proofs above use no external removal or communication estimates.

## Review record

[Gate 1](PITCH.md) covers the initial pitch. Additional scouting on 2026-12-31 at 22:15–22:16 UTC used the arXiv API with `all:"term"`, newest 60 by submission for each of `arithmetic removal lemma`, `arithmetic removal`, `colored sum-free`, `coloured sum-free`, `average-free sets`, `induced matching` and `Behrend`. Compared the additional primary texts cited above. The API results omit some papers with other terminology. This scan does not replace independent review.

The [independent check](CHECK.md) and [Gate 2 search](../../watch/GATE2-bipartition-cover.md) apply to the mathematical text in [d511358](https://github.com/kolinhuang0427/open-conjectures/blob/d511358/drafts/communication-krw-bipartition-cover-r2/DRAFT.md). The coordinator reran the checker on 2026-12-31 at 22:39 UTC. Its two four-symbol examples outside the dense and small-alphabet regimes gave exact costs $135/352$ and $10297/26368$. A full adversarial pass, independent audit and Gate 3 remain pending. No external peer review.
