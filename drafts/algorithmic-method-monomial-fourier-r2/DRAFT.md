---
slug: algorithmic-method-monomial-fourier-r2
title: "Sharp weighted Fourier growth from the monomials of a binary polynomial"
arena: algorithmic-method
rung: Rung 2
status: drafting
owner: coordinator
updated: "2027-01-01T02:47:22Z"
recalibrations: 0
links_to: [algorithmic-method-poly6-fourier-r1]
label: null
verify_cmd: ".venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/verify.py"
identifiers: ["Fourier growth", "weighted Fourier mass", "Bohr radius", "binary polynomial", "coin problem", "Błasiok", "Becker", "Slote", "Viola", "2107.10797", "2412.10842", "2609.28839", "TR26-251"]
---

# Sharp weighted Fourier growth from the monomials of a binary polynomial

**Unproved.** How much weight can we put on the Fourier coefficients of a parity of AND gates before their absolute sum exceeds one? The proposed answer tests each AND gate separately. This would give an optimal exponential base for the absolute Fourier levels of binary polynomials and an obstruction to distinguishing nonidentical biased bits with a sparse circuit.

## Formal definitions

Fix $n\ge1$ and $[n]=\{1,\ldots,n\}$. Let $\mathcal H$ be any subset of the power set of $[n]$. For uniform $x\in\{0,1\}^n$, write
$$
P(x)=\bigoplus_{A\in\mathcal H}\prod_{i\in A}x_i,\quad F(x)=(-1)^{P(x)},\quad
\widehat F(S)=2^{-n}\sum_{x\in\{0,1\}^n} F(x)(-1)^{\sum_{i\in S}x_i}.
$$
The sum in $P$ is in $\mathbb F_2$. All other displayed sums here are real unless stated otherwise. This is the unique multilinear representation, since evaluating on each subset's indicator in order of increasing size determines its coefficient. The empty family represents zero, the empty monomial is one, and the degree is the largest monomial size, taken to be zero for either constant.

For $z\in[0,1]^n$ put $z_S=\prod_{i\in S}z_i$, $z_\varnothing=1$, and define
$$
D(P,z)=\max_{A\in\mathcal H\cup\{\varnothing\}}\prod_{i\in A}(1+z_i),\qquad
A(F,z)=\sum_{\varnothing\ne S\subseteq[n]}|\widehat F(S)|z_S,\qquad \mu=\widehat F(\varnothing).
$$

## Conjecture

For **every** $n,\mathcal H,z$ as above,
$$D(P,z)\le 2\quad\Longrightarrow\quad |\mu|+A(F,z)\le1.$$

Equivalently, under exactly the same hypotheses,
$$\boxed{A(F,z)\le (1-|\mu|)(D(P,z)-1).}$$

To see the implication to this second form, complement $P$ if necessary to arrange $\mu\ge0$. This preserves $D$ and absolute coefficients. Introduce a fresh bit $y$ with weight $w=2/D(P,z)-1\in[0,1]$ and apply the first form to $yP$. Its phase is $(1+F)/2+(-1)^y(1-F)/2$. Thus
$$1+\mu+w(1-\mu)+(1+w)A(F,z)\le2.$$
Rearrange using $(1-w)/(1+w)=D(P,z)-1$. The reverse implication follows from $D\le2$. This equivalence is over all input lengths.

## Direct falsification criterion

Exhibit a finite family, rational weights $z_i\in[0,1]$ satisfying every monomial constraint, and a Walsh table with
$$\sum_S \left|\sum_x F(x)(-1)^{\sum_{i\in S}x_i}\right| z_S >2^n.$$
Rationals suffice. Rounding weights down preserves feasibility and eventually preserves any strict violation by continuity. A violation of the second form also suffices by the fresh-bit construction. No asymptotic limiting example is required.

## Context and conditional implications

**Optimal uniform base.** For any integer $d\ge1$ and $\deg P\le d$, take every $z_i=\rho_d=2^{1/d}-1$. Then $D\le2$ and each $k\ge1$ satisfies
$$\sum_{|S|=k}|\widehat F(S)|\le (1-|\mu|)\rho_d^{-k}\le(d/\ln 2)^k.$$
Here $\exp(u)-1\ge u$. This implies Błasiok et al., Conjecture 7, since their Definition 1 uses the indicator $(1-F)/2$, halving every nonconstant magnitude. Moreover for fixed $d$ no bound $C_d b^k$ with $0<b<\rho_d^{-1}$ and $C_d$ independent of $n,k$ can hold. When $d=1$, parity on $k$ bits has level mass one. Otherwise choose $\rho_d<z<\min(1,1/b)$. A single degree-$d$ monomial has total weighted mass greater than one, as calculated below. XOR of $m$ copies on disjoint coordinates takes its $m$th power by factorization of expectations. This is unbounded, contradicting the uniform bound $1+C_d\sum_{k\ge1}(bz)^k$. Sharpness here refers to the exponential base over all levels together.

**Nonidentical coins.** Let $X$ have independent bits with $\mathbb E(-1)^{X_i}=b_i\in[-1,1]$. Let $U$ be uniform. Define the distinguishing advantage $\Delta(P)=|\Pr[P(X)=1]-\Pr[P(U)=1]|$. For any $0\le\eta\le1$ with $|b_i|\le\eta z_i$ on all used variables and $D(P,z)\le2$,
$$2\Delta(P)\le\eta(1-|\mu|)(D(P,z)-1).$$
Indeed, the characters are an orthonormal basis by pairwise cancellation and dimension. Fourier inversion gives $\mathbb E F(X)-\mu=\sum_{S\ne\varnothing}\widehat F(S)\prod_{i\in S} b_i$. Unused variables have vanishing coefficients, and $\eta^{|S|}\le\eta$ on the remaining summands. Apply the second form. This allows a high-degree monomial concentrating on nearly unbiased coordinates alongside low-degree terms on heavily biased coordinates.

**A lower bound on circuit size.** Suppose $P$ is the XOR of $s$ AND gates on subsets of literals, possibly negated, plus an optional constant. Within gates remove duplicated literals and discard contradictory gates. Fix $0<\eta\le1$ with $\max_i|b_i|\le\eta$. Call a gate on $B$ large if $\prod_{i\in B}(1+|b_i|/\eta)>2$. Dropping all large gates leaves a polynomial $Q$ satisfying $D(Q,|b|/\eta)\le2$, since replacing a negated literal by $1+x_i$ introduces only submonomials. By the triangle inequality, a union bound on dropped gates firing, and the coin bound,
$$
\Delta(P)\le\frac{\eta}{2}+
\sum_{B\text{ large}} 2^{-|B|}\Big(1+\prod_{i\in B}(1+|b_i|)\Big).
$$
Count gates with multiplicities. This estimate makes no independence assumption between gates.

In particular, suppose $0<\delta<2a<2\Delta_0\le1$, $|b_i|\le\delta$ and the advantage is at least $\Delta_0$. Set $\eta=2a$ and $h=\lfloor\ln 2/\ln(1+\delta/(2a))\rfloor$. Every large gate has at least $h+1$ literals, so
$$ s\ \ge\ \frac{\Delta_0-a}{2}\left(\frac{2}{1+\delta}\right)^{h+1}.$$
For any sequence with $\delta\downarrow0$ and fixed advantage threshold, taking $\liminf$ first and then $a\uparrow\Delta_0$ gives
$$\liminf_{\delta\downarrow0}\delta\log_2 s\ \ge\ 2\Delta_0\ln 2.$$
Indeed $\delta(h+1)\to 2a\ln 2$. The coefficient is illustrative. In fact, the [independent check](CHECK.md#implication-arithmetic-and-scope) derives the stronger constant $2\Delta_0$ using just the level-one result stated by Correia. The research target is the full weighted sum. The exponential scale is necessary for some constant advantages. Take $m=2^{d-2}$ disjoint width-$d$ AND gates, $d\ge2$, and XOR them. If bits are independently one with probability $(1+1/d)/2$, the phase expectation is $(1-2^{1-d}(1+1/d)^d)^m\to e^{-e/2}$. With uniform bits it tends to $e^{-1/2}$. This gives a positive limiting advantage with $\delta=1/d$ and $\delta\log_2 m\to1$.

**Scope of the complexity implication.** This is a depth-two lower bound for a distributional task and a growth bound for one component of [#5](../../conjectures/algorithmic-method-poly6-fourier-r1/CONJECTURE.md). Substituting $3P$ in #5 yields the binary phase, with a quadratic degree loss in its level base. The conjecture here would give linear dependence for that entire subclass and additionally control nonuniform weights. It does not settle the ternary factor, arbitrary products of the phases, or general Boolean circuit lower bounds. The restricted model is part of the program of proving lower bounds and constructing generators for circuits with modular counting gates. Proving superpolynomial lower bounds for a language in NP against unrestricted Boolean circuits would suffice to separate P and NP. No such transfer is claimed.

## Known regimes and calibrations

**Individual constraints are necessary.** A single monomial of size $d>0$ is one on a codimension-$d$ subcube. All nonempty Fourier subsets of its variables have magnitude $2^{1-d}$ and the constant is $1-2^{1-d}$. Total weighted mass is $1+2^{1-d}(D-2)$. Thus for all polynomials supported on subfamilies of any fixed family, one violated monomial constraint already excludes that weight vector. Either constant has total mass one. Multiplying phases for overlapping gates does not immediately prove sufficiency. Squaring a singleton character removes its variable and replaces weight $z_i^2$ by one.

**Quadratics.** The alternating binary matrix $B$ with $B_{ij}$ the coefficient of $x_ix_j$ for $i\ne j$ and zero diagonal has rank $r$. Squaring a Fourier coefficient and writing the two inputs as $x,x+h$ yields
$$|\widehat F(S)|^2=2^{-n}\sum_{h\in\ker B}(-1)^{P(h)+P(0)+S\cdot h},$$
where $S$ denotes its indicator. The average over $x$ kills all other $h$. Since $P(h)+P(0)$ is linear on the kernel, the Fourier support is a coset of $\operatorname{im}B$ with common magnitude $2^{-r/2}$. Select $r$ coordinate vectors forming a basis modulo the kernel. Their principal minor is nonsingular by nondegeneracy of the form on the quotient, so projection onto those coordinates is a bijection on the coset. The minor has a perfect matching of nonzero entries. In the determinant, permutations distinct from their inverses cancel in pairs and diagonal terms vanish. Dropping weights outside the minor bounds total mass by $2^{-r/2}$ times the product of $1+z_i$ on it, at most one by the matching. This covers rank zero too.

The boxed form also follows directly, since adjoining a bit can increase the degree. Put $h=r/2$. The matching argument bounds the contribution from all **nonzero projections** by $2^{-h}(D^h-1)\le(1-2^{-h})(D-1)$, using $1+D+\dots+D^{h-1}\le2^h-1$ (empty for $h=0$). If $\mu\ne0$, the unique zero projection is the constant term and $|\mu|=2^{-h}$. Otherwise its index is nonempty and includes a used variable $i$, so its weight is at most $z_i\le D-1$. This adds at most $2^{-h}(D-1)$, as required.

**A necessary condition on a smallest counterexample.** Every used variable would occur in a monomial of degree at least three. In addition, no quadratic term $xy$ of cost exactly $D$ could occur unless a higher term also contained $xy$.

To prove this, minimize the number of variables of a violation of the boxed bound. Discard dummies. Write $h=D-1$, $J_w(G)=w|\mathbb E G|+A(G,z)$. All remaining variable weights are at most $h$. On fewer variables every phase of monomial cost at most $D$ satisfies $J_h\le h$ and $J_1\le1$ by minimality, including a constant on zero variables. An isolated linear variable multiplies the remaining phase by a character of weight at most $h$, so it cannot occur.

If $xy$ occurs with no higher term containing both variables, write $P=xy+xU+yV+W$, with $U,V,W$ on the other bits. At frequency $(a,b)$ on $(x,y)$ the partial transform of $F$ is
$$
\tfrac12 (-1)^{W+(U+a)(V+b)}.
$$
Indeed summing first over $x$ fixes $y=U+a$. If $(1+z_x)(1+z_y)=D$, all four new phases have monomial cost at most $D$, since $U,V$ have costs at most $D/(1+z_x),D/(1+z_y)$. The same conclusion holds when $x$ appears only in terms of degree at most two and $y$ is a neighbour of maximum weight. Then $U$ is affine with cost at most $1+z_y$. In either case the zero frequency on the pair contributes at most $h/2$ by the smaller $J_h$ bound. The other three contribute at most $(z_x+z_y+z_xz_y)/2\le h/2$ by the smaller $J_1$ bound. This contradicts minimality.

The [simultaneous elimination](notes/quadratic-tail.md) also bounds the dimension of the residual problem in terms of the variables in higher terms under a pairwise weight hypothesis. The [shared-input rule](notes/shared-bit.md), [shifted AND induction](notes/and-gluing.md) and [address selection](notes/addressing.md) treat structured overlaps. These supplementary arguments are outside the earlier independent check.

**Arbitrary binary read-once formulas.** Suppose each variable occurs at most once in a Boolean formula with fan-in at most two. Then the boxed inequality holds. Remove constants and unused arguments by simplification. Each remaining binary gate is XOR or AND up to input and output negations, by listing the truth tables (adjacent pairs of ones would ignore one input). Negations preserve $D$, $A$ and the absolute mean. A single variable satisfies the claim with equality.

For disjoint nonconstant subformulas with parameters $D_1,D_2$, XOR gives $D=\max(D_1,D_2)$ and AND gives $D=D_1D_2$. Indeed the nonempty monomials do not cancel across disjoint blocks under XOR. A maximizing nonempty monomial on each side exists even if all weights vanish, and the product of these monomials occurs uniquely under AND. Thus $D\le2$ propagates to both branches. Put $u_i=D_i-1$.

* At XOR let $c_i$ be the two absolute phase means and $u=\max(u_1,u_2)$. Independence makes total weighted masses multiply. The result is at most
$$(c_1+u(1-c_1))(c_2+u(1-c_2))\le c_1c_2+u(1-c_1c_2),$$
since the difference is $u(1-u)(1-c_1)(1-c_2)\ge0$.
* At AND use the $0,1$ indicators of the two outputs, with means $a,b$. For an indicator of mean $a$ the desired bound is equivalently that its nonconstant weighted mass is at most $u_1 m(a)$ with $m(a)=\min(a,1-a)$, because passing to a phase doubles nonconstant magnitudes. The mass of their product off the constant is at most
$$b u_1 m(a)+a u_2 m(b)+u_1u_2 m(a)m(b).$$
Each of $b m(a),a m(b),m(a)m(b)$ is at most $m(ab)$, since each is at most $ab$ and the first two are bounded by $b-ab,a-ab$, respectively. The resulting multiplier is $u_1+u_2+u_1u_2=D-1$.

This argument permits overlapping monomials after expansion, such as a common factor times a disjoint XOR. It leaves arbitrary reuse of the input variables unresolved.

**Finite scouting.** The [probe](notes/probe.py) uses integer Walsh transforms with rational weights. The four-bit profiles were $(1/5,1/4,1/3,r)$ for $r=1/3,1/2,2/3$, then uniform $2599/10000$ and $1892/10000$, then $(1/100,1/33,1/10,17/24)$. Exhaustion up to complementation gave 4,096, 2,048, 512, 16,384, 32,768 and 32,768 admissible polynomials, with 45, 37, 29, 61, 77 and 77 equalities in the boxed inequality. These counts were [independently reproduced](CHECK.md). The checker also ran its own 12,000 overlap-biased samples on six, eight and ten bits, independently of the exploratory sample in the scout probe. No violation was observed.

## Barrier analysis

* **Relativization.** The proof uses an explicit expansion in input literals. Adding arbitrary oracle gates need not preserve this representation or the size argument.
* **Natural proofs.** The weighted sum is computable from the full truth table. The claim gives usefulness against one restricted class only. Neither largeness nor an obstruction to general small circuits is asserted.
* **Algebrization.** The argument uses an ordered real absolute value and the Fourier characters of the Boolean cube. It establishes no separation relative to low-degree extensions of oracles.
* **Specific obstacle.** A signed level estimate allows cancellations within a level. The absolute sum forbids this. Disjointness of variable sets was essential to the factorization in the read-once calculation. Expansion into a product of many intersecting phases can increase low-order mass when high-order Fourier supports cancel by symmetric difference. A promising attack is to impose many nearly saturated constraints sharing a few high-weight coordinates, with independent low-weight overlaps elsewhere.

## Closest published relatives and references

* [Błasiok et al., arXiv:2107.10797v2, §1, Conjecture 7 and Theorem 8](https://arxiv.org/abs/2107.10797v2) ask for an unspecified linear-in-degree base and prove bounds for symmetric polynomials. Our candidate specifies the best uniform base and a separate region depending on all monomials.
* [Becker et al., arXiv:2412.10842v2, Theorems 1–2 and §6](https://arxiv.org/abs/2412.10842v2) give an induction proof of the quadratic level bound with base $1+\sqrt2=\rho_2^{-1}$ in §2. Treat Theorem 2's sharper prefactor as a statement of the paper. As Correia points out, §3.1 Lemma 5 fails for the affine plane $(a,b,1+a,1+b)$ over $\mathbb F_2$. All four points have weight two, exceeding $\binom{3}{2}=3$. This issue concerns the proof, and does not itself refute Theorem 2.
* [Tomás Correia, public manuscript, 16 December 2026, Theorems 1–2 and §§3.1–3.2](https://github.com/Toolbloxindex/solved-problems/blob/1f43f2f56d7e04782698f1c5e02177b4b6489d57/research/fourier-growth-f2-polynomials/paper.tex#L76-L102) states the sharp level-one bound $d(1-|\mu|)$, and a uniform series bound with cubic base $5731/1000$, doubling and adding one per further degree. The information-coordinate argument for uniform quadratics, tensor amplification and the AND lower obstruction are already there. The proposed new content is the full monomial region, which in particular would attain the smaller cubic base $(2^{1/3}-1)^{-1}$ and the corresponding optimal bases in all higher degrees. This comparison concerns the reported results only.
* [Chattopadhyay et al., arXiv:2609.28839v2, Corollary 4.2 and §5](https://arxiv.org/abs/2609.28839v2) distinguish signed level growth, including after shifts, from absolute growth. Shifting inputs only chooses signs realizable as one character on the level.
* [Lee et al., ECCC TR26-251, 14 October 2026, Theorem 1.2 and Corollary 1.3](https://eccc.weizmann.ac.il/report/2026/251/) give exponential dependence on degree for modular polynomials and their coin test. The result applies to other moduli too. No external reduction is needed for the size implication here.

## Review record

Scouting started at 21:13 UTC on 2026-12-31 and drafting at 21:25 UTC. The [Gate 1 receipt](PITCH.md) records internal entries, exact queries and coverage limits. The boxed refinement is equivalent to the screened statement by adjoining one variable. [Independent verification](CHECK.md) passed on finite tests. The [Gate 2 receipt, 21:27–21:32 UTC](../../watch/GATE2-monomial-fourier.md) gives queries, snapshots, comparisons and limitations. In particular, the prior uniform bound $1/(11d^2)$ and the quadratic-slice criterion leave a gap for sparse cubic supports like $123,345,561$ at $z_i=2^{1/3}-1$. At least two controls are needed to lower all three degrees by one, so the control criterion would test at least four factors. The conjecture tests three. This is a difference of hypotheses. Neither the bounded literature search nor the tests establish openness. The [supplemental scout](PITCH.md#supplemental-gate-1-screen--2027-01-01-utc) now returns this unchanged statement to [timed drafting](notes/drafting-log.md). Independent review of the additional probes is pending. No full adversarial verdict, audit or final novelty clearance yet.

The [owner ledger](notes/drafting-log.md) records the resumed work. The earlier check, second literature screen and opening attack apply to an earlier manuscript. Fresh independent checking and novelty review of the revised text remain outstanding.
