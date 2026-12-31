---
slug: proof-complexity-parity-argmax-r2
title: "Block parity as a unique maximizer with bounded mixed degree"
arena: proof-complexity
rung: Rung 2
status: redteaming
owner: scout_proof
updated: "2026-12-31T21:35:57Z"
recalibrations: 0
links_to:
  - proof-complexity-ptfk-parity-cover-r2
label: "conjecture, exact finite checks only, pending adversarial review and audit"
verify_cmd: ".venv/bin/python drafts/proof-complexity-parity-argmax-r2/verify.py"
identifiers: ["TR26-219", "2511.08050", "Beyersdorff", "Kasche", "Spachmann", "k-Equality", "Q-PTF", "parity-covering", "argmax", "mixed degree", "block parity", "semantic QBF"]
---

# Block parity as a unique maximizer with bounded mixed degree

How often can a score with low-degree interactions predict **every** parity bit in a vector correctly? Every possible answer gets an arbitrary offset. The conjecture says the best success rate still comes from solving the blocks separately. It would give the exact exponential growth rate of the minimum number of lines needed to refute $k$-Equality, even allowing arbitrary terms on either side of the quantifier partition.

## Formal Definitions

Let $k,n\ge1$ be integers. Write $[m]=\{1,\ldots,m\}$ for $m\ge1$ and $[0]=\varnothing$. A row $x=(x_i^j)_{i\in[n],\,j\in[k]}$ consists of $n$ strings $x_i\in\{0,1\}^k$. Its target answer $p(x)\in\{0,1\}^n$ has coordinates
$$p_i(x)=x_i^1\oplus\cdots\oplus x_i^k,$$
where $\oplus$ is addition modulo two. Set $q=2^k$ and $r=q/(q-1)$.

Given disjoint sets of Boolean variables $E,U$, a polynomial has **mixed degree at most $d$** if each monomial containing at least one variable of each set has total degree at most $d$. We use multilinear polynomials over $\mathbb Z$. The zero polynomial and all polynomials without mixed monomials satisfy this condition for every $d\ge0$.

With $E=X=\{x_i^j\}$, $U=\{u_i\}_{i\in[n]}$, a score of mixed degree at most $k$ has the form
$$
s(x,u)=A(x)+B(u)+
\sum_{\substack{\varnothing\ne I\subseteq[n]\times[k],\ \varnothing\ne J\subseteq[n]\\ |I|+|J|\le k}}
c_{I,J}\prod_{(i,j)\in I}x_i^j\prod_{a\in J}u_a .
$$
The coefficients are arbitrary integers, and $A,B$ are arbitrary integer-valued functions on their respective Boolean cubes. Such functions have multilinear integer representations by expanding point indicators. The sum is empty for $k=1$. Define
$$
W(s)=\{x:\ s(x,p(x))\ge s(x,v)+1\text{ for every }v\in\{0,1\}^n\setminus\{p(x)\}\}.
$$
The response domain is finite and nonempty, so a maximum exists. A tie for first place excludes the row. The term $A(x)$ cancels from all comparisons.

## Conjecture

For **every** $k,n\ge1$ and every score $s$ as above,
$$
\boxed{|W(s)|\le (2^k-1)^n.}
$$

A fixed set of strict wins achievable with real coefficients is achievable over the integers. There are finitely many strict comparisons with positive margins. Rational perturbations preserve all of them, after which one positive common denominator clears all coefficients. The empty set needs no perturbation. Thus the integer formulation loses no candidate counterexample.

## Context & Conditional Implications

### The response model strictly extends #22

Each row uniquely accepted at its target by an ordinary degree-$k$ polynomial threshold function belongs to $W(s)$ for its defining polynomial. Thus this conjecture implies [#22](../../conjectures/proof-complexity-ptfk-parity-cover-r2/CONJECTURE.md). In the other direction, every $W(s)$ is exactly the set of uniquely target-accepted rows of the mixed-degree threshold
$$[s(x,u)-s(x,p(x))\ge0].$$
Here $s(x,p(x))$ is an allowed function of $x$ alone. Brackets indicate truth values.

To see the strict gain in coverage possibilities, take $k=2,n=3$ and the score
$$s(x,u)=-10(u_1\oplus u_2\oplus u_3)+\sum_{i=2}^3 u_i(2x_i^1-1).$$
Its unique optimum sets $u_2=x_2^1$, $u_3=x_3^1$, then $u_1=u_2\oplus u_3$. These choices individually maximize the last two summands and avoid the penalty. This wins on the eight rows
$$x_2^2=x_3^2=0,\qquad x_1^1\oplus x_1^2=x_2^1\oplus x_3^1.$$
No total-degree-two polynomial can win on that entire subset, even with arbitrary row thresholds. The difference between its values at $u_1=1$ and $u_1=0$, with $u_2=p_2,u_3=p_3$, is affine in $(x,p_2,p_3)$. It must have strict sign $2p_1-1$. Under the uniform measure on the eight rows, each of the four nonconstant input bits is individually independent of $p_1$ and $p_1$ is balanced. Indeed, conditional on $p_1$, each of the two pairs is uniform on its prescribed parity class. Thus the affine difference has zero inner product with $2p_1-1$, a contradiction. This distinguishes the admissible row sets even though the conjectured maximum is unchanged.

### The formula and proof systems

Use the semantic rules of [Beyersdorff, Kasche and Spachmann, TR26-219](https://eccc.weizmann.ac.il/report/2026/219/download/), Definitions 3.1–3.2, and their Definition 4.2 with $\ell=k$. The false formula $\Phi_{k,n}$ is
$$
\exists X\ \forall U\ \exists T\ .\quad\left[
\left(\bigwedge_{i=1}^n ((p_i(x)=u_i)\ \Longrightarrow\ t_i)\right)
\ \land\ \left(\bigvee_{i=1}^n \neg t_i\right)\right] ,
$$
where $T=\{t_1,\ldots,t_n\}$ is disjoint from $X,U$. Use the CNF with one clause forbidding $(x_i,u_i,t_i)=(a,\bigoplus_j a_j,0)$ for each $i$ and each $a\in\{0,1\}^k$, and the final clause $\bigvee_i\neg t_i$. There are $nq+1$ clauses. At any fixed $x$, a response $u$ has a satisfying extension $t$ precisely when $u\ne p(x)$. If $u=p(x)$ all $t_i$ are forced to one. Otherwise some mismatch allows its $t_i$ to be zero and all others one.

For an integer $d\ge1$, use two classes of lines $[P\ge0]$ on the formula variables.

- The ordinary system $\mathsf Q\text{-}\mathsf{PTF}_d$ uses total degree at most $d$, as in TR26-219 Definition 5.1 and Remark 5.2.
- The enlarged system uses mixed degree at most $d$ across **all existential variables** $E=X\cup T$ versus **all universal variables** $U$. Both pure parts are unrestricted. For a general prenex CNF, take the same partition by quantifier type.

Represent a line by an explicit finite sum of multilinear monomials with signed binary integer coefficients, combining like terms and dropping zero terms. The constant $[-1\ge0]$ denotes false. A proof is a finite sequence ending in an identically false line. Each line is obtained by one of the following rules.

1. **Axiom.** Take a matrix clause, written as the sum of its literal values minus one, thresholded at zero. A negative literal on $v$ has value $1-v$.
2. **Semantic entailment.** From earlier lines infer any allowed line true under every full Boolean assignment satisfying all the chosen premises.
3. **Universal reduction.** In an earlier line, substitute a bit $b\in\{0,1\}$ for one universal variable from the rightmost quantifier block appearing in that line. Both choices may be used in separate steps. Occurrence refers to variables in the polynomial representation. A reduction in $\Phi_{k,n}$ therefore requires a $T$-free premise.

Substitution can only delete variables, so it preserves the degree restrictions and can be computed by collecting terms. Both classes encode clauses efficiently. Soundness follows by induction along plays of any existential winning strategy for a true formula. Semantic entailment preserves truth on all such plays. For a reduction, change the selected universal bit to $b$ and follow the strategy. All existential variables in the premise precede the changed bit and keep their values. Thus the restricted line holds on the original play as well. An identically false last line is impossible. The lower bound below even tolerates reductions justified by semantic independence of the premise from $T$, since one can evaluate the score at $T=0$ without changing that premise's truth values.

Write $L_d(k,n)$ and $L_d^{\rm mix}(k,n)$ for the minimum **line counts** for $\Phi_{k,n}$ in the ordinary and enlarged systems. These minima exist. For example, for each $a\in\{0,1\}^{kn}$ the matrix entails the clause forbidding $(X,U)=(a,p(a))$. Restrict its universal bits to $p(a)$ one at a time, obtaining the clause excluding $a$. The conjunction of all these clauses entails false. All these clause lines have degree at most one. Nonempty sets of possible line counts have least elements.

### Conditional theorem

Set $m=\lceil(kn+1)r^n\rceil$. The conjecture implies
$$
\left\lceil r^n\right\rceil
\ \le\ L_k^{\rm mix}(k,n)
\ \le\ L_k(k,n)
\ \le\ nq+2+(3n+1)m .
$$
Independently of the conjecture,
$$
L_{k+1}^{\rm mix}(k,n)\le L_{k+1}(k,n)\le nq+3n+2.
$$
Thus for every **fixed** $k\ge1$, the conditional limits of both degree-$k$ line counts raised to the power $1/n$ equal $r$. The next level has polynomial-size proofs for the same family. The parameters in the finite bounds apply also when $k$ grows. The base $r=1+1/(2^k-1)$ approaches one in that regime.

**Lower bound.** Fix a refutation and a row $x$. Let $D_x$ be all pairs $(u,t)$ satisfying the matrix at that $x$. This set is nonempty because $n\ge1$. Choose the earliest line false at some pair in $D_x$. Such a line exists by the last line condition. All axioms hold on $D_x$, and every earlier line holds on every pair in $D_x$. Semantic entailment cannot be the first failure, even for a proof reusing lines with many premises.

The failing line is therefore a universal reduction of an earlier $T$-free premise $[P(X,U)\ge0]$. Let $(u,t)\in D_x$ witness the failure and let $v$ result from replacing the reduced bit of $u$ by the specified value. Then $P(x,v)<0$. For every $w\ne p(x)$ some $(w,t')\in D_x$ exists, so $P(x,w)\ge0$ by earliness and the absence of $T$. Consequently $v=p(x)$, and $x\in W(-P)$. The proof accommodates either reduction branch, and the same argument would work for substituting any nonempty set of bits at once.

The reduction **premises** therefore cover all $q^n$ rows. Each contributes at most $(q-1)^n$ by the conjecture, so at least $\lceil r^n\rceil$ distinct premise lines are necessary. A premise used on several branches contributes the same set each time. Every ordinary line is an enlarged line, giving the middle inequality.

**Upper bound at degree $k$.** For $a=(a_1,\ldots,a_n)\in(\{0,1\}^k)^n$, let $G_a=\{x:x_i\ne a_i\ \forall i\}$. Denote by $\delta_i$ the multilinear indicator of $x_i=a_i$, the product of the $k$ matching literals. Write $\pi(b)=\bigoplus_{j=1}^k b_j$. Define
$$
D_i(x_i)=\prod_{j=1}^k(1-2x_i^j)-q(-1)^{\pi(a_i)}\delta_i,\qquad
H_i=(1-2u_i)D_i(x_i).
$$
The coefficient of the full $k$-variable monomial in the product is $(-2)^k$. In the correction it is $q(-1)^{\pi(a_i)}(-1)^{k-\sum_j a_i^j}=(-2)^k$. Hence $\deg D_i\le k-1$ and $\deg H_i\le k$.

For $0\le j\le n$ take the ordinary degree-$k$ line
$$
F_{a,j}=\left[j-1-\sum_{i=1}^j H_i+(q+2)\sum_{i=1}^n\delta_i\ \ge0\right].
$$
On $G_a$ the $H_i$ equal $1$ at a match and $-1$ at a mismatch. Elsewhere, putting $h=\sum_i\delta_i\ge1$, the partial sum is at most $j+(q-2)h$ since a corrected term has magnitude $q-1$. The threshold expression is then at least $4h-1$. Thus
$$F_{a,j}\quad\equiv\quad (x\notin G_a)\ \lor\ \bigvee_{i\le j}[u_i\ne p_i(x)].$$
The matrix entails $F_{a,n}$. For each $j=n,\ldots,1$ derive both restrictions at $u_j=0,1$ and infer $F_{a,j-1}$ by semantic entailment. Indeed, the two restrictions cannot both be true solely from the $j$th mismatch. This uses $3n+1$ lines per box and concludes $x\notin G_a$.

Choose $m$ independent uniform choices of $a$. A fixed row lies in one box with probability $r^{-n}$. The expected number of uncovered rows is
$$q^n(1-r^{-n})^m\le 2^{kn}e^{-(kn+1)}<1.$$
There exists a cover by at most $m$ boxes since the number uncovered is a nonnegative integer. From all $nq+1$ axioms and these derivations, one final semantic step infers false. This gives the stated upper bound, with no need to find a minimum cover.

**Upper bound at degree $k+1$.** Omit all $\delta_i$ corrections in both $H_i$ and $F_{a,j}$, keeping $j-1$ unchanged. The resulting line expresses just the first $j$ mismatches in disjunction. The same two restrictions and entailment per index end at $[-1\ge0]$ after the initial line entailed by the matrix. This gives $nq+1+1+3n$ lines, following the construction of TR26-219 Lemma 4.3 directly in threshold notation.

**Consequences.** For fixed $k$, the upper bounds have polynomial encoding overhead per line. Each polynomial used for the upper bounds has $O_k(n)$ monomials with coefficients of $O_k(\log(n+1))$ bits, and the total number of premise indices in the explicit derivations is at most polynomial in $n$ times the line count. Thus the fixed-$k$ exponential rates apply to the usual explicit encoding as well. Inclusion gives a literal line-by-line simulation from level $k$ into $k+1$ within either hierarchy. The two bounds give a conditional exponential separation in each, even comparing the enlarged lower level with the ordinary upper level on this family.

In TR26-219 Definition 4.4, every response accepted by a Boolean relation on a given row is a possible output on that row. Under Definitions 3.7–3.8 and the unit-cost convention of Section 5, the relation selected for that row must offer at least one answer and every offered answer must win. The only possible winning answer is $p(x)$. Each distinct degree-$k$ relation in the range can thus serve at most $(q-1)^n$ rows, giving cost at least $\lceil r^n\rceil$ under the unit-cost convention. This resolves their Conjecture 5.6 conditionally. The direct proof above establishes the hierarchy consequence of their Corollary 5.7 without needing a capacity theorem for the enlarged model.

## Known Regimes & Calibrations

### Sharpness, first cases and independent blocks

The upper-bound construction supplies an exact extremizer. Set $s=\sum_i H_i$. On $G_a$ every incorrect response loses at least two points. Outside $G_a$, any corrected coordinate has its preference reversed because $D_i=(1-q)(-1)^{p_i(x)}$ there. Flipping that output improves the target score. Therefore $W(s)=G_a$ has size $(q-1)^n$.

If $k=1$ only $B$ can affect the winner. It has either a single favorite or no unique favorite, and $p$ is the identity. At most one row wins. For $n=1$ the score difference $s(x,1)-s(x,0)$ has degree at most $k-1$. Its average is identical on even and odd inputs, since each proper monomial omits a bit that can be flipped. It cannot strictly predict parity everywhere. Fixing all other blocks at arbitrary values and their responses at the prescribed parities gives this same one-omission obstruction in each fiber. Counting one family of fibers gives just $(q-1)q^{n-1}$.

There is a stronger unconditional case with arbitrary $A,B$ and
$$s(x,u)=A(x)+B(u)+\sum_i u_i D_i(x_i),\qquad \deg D_i\le k-1.$$
For each $i$, equal parity-class averages give an odd string $a_i$ and an even string $b_i$ with $D_i(a_i)\le D_i(b_i)$. Identify those two strings in each block, leaving $q-1$ symbols. Two distinct rows $x,y$ with the same reduced word differ only on such pairs and have distinct parities. If both win, adding their strict comparisons against one another's targets gives
$$0<\sum_i(p_i(x)-p_i(y))(D_i(x_i)-D_i(y_i))\le0.$$
The offsets cancel, and the last inequality holds separately for each coordinate. Thus reduction to the smaller alphabet is injective on winners. Terms involving other input blocks or multiple outputs need not have this sign property.

### An obstruction for coupled scores

The following finite argument allows **all** mixed coefficients and response offsets. It proves exact maxima in three small cases by exhaustive combinatorial checks.

Treat a row as a bit vector. Choose $k$ nonzero masks $a^1,\ldots,a^k$ of length $kn$ with pairwise disjoint supports. For a starting row $b$ let
$$x(t)=b\oplus\bigoplus_{\ell=1}^k t_\ell a^\ell,\qquad t\in\{0,1\}^k .$$
These $2^k$ rows are distinct. Put $S_\ell=\{i:p_i(a^\ell)=1\}$. Assume that $S=\bigcap_\ell S_\ell$ is nonempty, some $S_h=S$, and every $i\notin S$ belongs to at most one $S_\ell$. Call this set of rows a forbidden cube.

**Lemma.** No forbidden cube is contained in $W(s)$.

**Proof.** Compare the target $u(t)=p(x(t))$ on each row with $u(t\oplus e_h)$, where $e_h$ toggles the distinguished switch. These answers differ on exactly $S$. The sum of all score differences has zero contribution from $A$ pointwise, and zero from $B$ since the comparison permutes the answers with multiplicity.

Expand mixed terms in the output characters $\prod_{i\in J}(1-2u_i)$ by using $u_i=(1-(1-2u_i))/2$. For nonempty $J$ its coefficient is a polynomial in $x$ of degree at most $k-|J|$. Terms with $J=\varnothing$ cancel. Only odd $|J\cap S|$ can contribute. Each output in $S$ is the parity of all $k$ switches up to a constant. Every other output depends on at most one switch. Thus a contributing character equals a constant sign times a switch character on at least $k-(|J|-1)$ switches. The coefficient evaluated at $x(t)$ has degree at most $k-|J|$ in $t$ because each input bit is a constant or a literal of one switch. Its product with that character sums to zero by pairing on a missing switch in each monomial. This proves zero total difference, contradicting strictly positive differences everywhere. $\square$

### Finite certifications

The counts below are small enough for exact checks without searching over coefficient magnitudes. They certify the upper bounds using a necessary condition only. The box scores above attain all the listed bounds.

| $k$ | $n$ | Distinct forbidden cubes | Exact maximum of $\lvert W(s)\rvert$ |
|---|---|---|---|
| 2 | 2 | 64 | 9 |
| 2 | 3 | 2,704 | 27 |
| 3 | 2 | 688 | 49 |

For reproducibility, encode each row by an integer with consecutive groups of $k$ bits. Enumerate every unordered choice of $k$ nonzero pairwise disjoint masks. Retain precisely the masks satisfying the lemma's hypotheses, translate by each possible starting row, sort each resulting tuple of vertices and deduplicate. The set of cubes is invariant under translations, permutations of blocks and independent bit permutations within each block. This is symmetry of the **obstruction family**, so the test imposes no symmetry on a candidate score or winning set.

**Two bits per block.** For two blocks, test all $2^{16}$ subsets for avoidance of the 64 forbidden rectangles. The counts at sizes 0 through 9 are respectively
$$1,\ 16,\ 120,\ 560,\ 1756,\ 3600,\ 4224,\ 2320,\ 448,\ 32,$$
with no larger subset. For three blocks, each of the twelve slices fixing a single block inherits these two-block constraints by embedding the directions with zeroes on the fixed block. A set with at least 28 winners has a largest such slice of size $d\in\{7,8,9\}$. Move it to the last block fixed at $00$. On this slice use all 16 translations of the remaining four bits, independent swaps of each bit pair, and exchange of the two blocks. Keep the least subset mask per orbit among the two-block possibilities. This leaves 31, 9 and 2 representatives for $d=7,8,9$, respectively.

For each representative, use 64 Boolean membership variables $w_x$, fix the first slice exactly, require $\sum_x w_x\ge28$ and impose $\sum_{x\in C}w_x\le3$ on every forbidden rectangle $C$. For every slice $H$ also require
$$28-3d\le\sum_{x\in H}w_x\le d.$$
The lower bound follows by taking the complementary three parallel slices. The upper bound uses the choice of a largest slice across all three orientations. All 42 Boolean systems are infeasible in the scout calculation. A second exhaustive enumeration without a solver also found no survivor. For this second check, delete surplus members outside the fixed slice to reduce to exactly 28. Enumerate the other three slices among the two-block possibilities. Pairwise slice constraints remove forbidden rectangles meeting two slices. The remaining checks remove those meeting four, which exhausts the cases because the projection of a two-dimensional affine binary cube has one, two or four points.

**Three bits per block.** Regard a set of at least 50 winners as an $8\times8$ array with at most 14 holes. Every row and column has a hole by the single-block case. Hence at least two rows and at least two columns have one hole each.

For any two different rows and any one of the three column bits, there must be a hole in each of the two complementary selections taking one row at bit zero and the other at bit one. Each selection is a forbidden cube. Vary the three column bits freely and toggle the difference of the two row indices along with the chosen column bit. The other two switches affect only the column parity. Thus the column indices of holes in those two rows must overlap in their sets of values at that bit. In particular all one-hole rows miss the same column $c$, and every row's holes attain each of the three bits of $c$ separately. The transposed statement gives a common missed row $b$ for the one-hole columns. Translate to $b=c=000$.

Let $s_0,t_0$ count the one-hole rows and columns, and let $\varepsilon$ indicate a hole at the origin. Row zero has at least $t_0\ge2$ holes and column zero at least $s_0\ge2$, so neither is a singleton. Counting holes first by rows, then by columns, gives lower bounds
$$
s_0+2(7-s_0)+t_0+\varepsilon,\qquad
t_0+2(7-t_0)+s_0+\varepsilon .
$$
Both must be at most 14. Hence $\varepsilon=0$, $s_0=t_0$, and both counts are exact. Away from the one-hole rows and columns and the two distinguished axes, an $\ell\times\ell$ array remains with $\ell=7-s_0\in[0,5]$, exactly two holes per row and column. The two indices of a row's holes have bitwise AND zero, since at every bit at least one must attain zero. The same holds in each column.

Enumerate both residual index sets as $\ell$-subsets of $\{1,\ldots,7\}$. Assign a pair of distinct residual columns with bitwise AND zero to each residual row. Keep assignments in which every residual column is used twice with its two row indices having bitwise AND zero. Complete the one-hole rows and columns on the axes. The counts for $\ell=0,\ldots,5$ are
$$1,\ 0,\ 36,\ 6,\ 72,\ 0.$$
Each of these 115 patterns leaves at least one of the 688 forbidden cubes entirely occupied, a contradiction. No assumption about a relationship between $x$ and $u$ beyond the mixed degree restriction entered the obstruction.

### Boundaries and surviving attacks

- **One more degree.** The score $\sum_i(1-2u_i)\prod_j(1-2x_i^j)$ has mixed degree $k+1$ and wins on every row. Allowing ties to count would let the zero score win everywhere already at degree one.
- **Bounding input degree alone fails.** At $k=n=2$ write $x=(a,b,c,d)$ in block order and outputs $(u,v)$. The score
  $$
  u(-1-3a+3b+c+d)+v(-1+2c+2d)+uv(1+5a-5b-2c-2d)
  $$
  has input degree one and wins on the ten rows
  `0000 0001 0010 0100 0111 1001 1010 1100 1101 1110`.
  Its cubic terms violate the mixed budget. Thus independent affine scores for each possible output already defeat the proposed bound of nine.
- **Where to attack next.** At $(2,4)$ the score has arbitrary offsets on sixteen labels and an arbitrary $4\times8$ matrix of coefficients of $u_i x_j$. At $(3,3)$ there are also two-output interactions with an input bit and single-output interactions with two input bits. Avoidance of the forbidden cubes is only a necessary condition. Any proposed set surviving that filter must still pass all strict score comparisons. The sampled coupled scores in the scout work give no general upper bound.

## Barrier Analysis

**Proof complexity.** The lower bound counts how many rows one reduction premise covers on a fixed false formula. A strategy computing the vector of parities itself is easy. The ordinary next level even expresses its mismatch relation in one line, so extending this family unchanged to unrestricted QBF Frege would lose the obstruction. Semantic entailment can be computationally expensive. The proof gives no automatability guarantee, no feasible interpolation theorem and no lower bound for arbitrary propositional proof systems.

**Relativization and algebrization.** The argument concerns exact Boolean restrictions of explicitly represented lines. Independent functions of only one side already have unlimited freedom. An unrestricted oracle gate reading both sides could test $u=p(x)$, a capability already excluded by the single-block obstruction. The character cancellation uses exact multilinear degrees on Boolean inputs and gives no control over general algebraic oracle computations. No separation of relativized or algebrized complexity classes follows.

**Natural proofs.** This is a restriction on the representation of a response by a single score. Neither a large constructive property useful against general circuits nor hardness of the parity vector as a general circuit is asserted.

**Remaining steps toward $\mathsf P\ne\mathsf{NP}$.** The conditional milestone is the semantic QBF hierarchy above cutting planes identified in TR26-219 Section 5. A substantially different argument and family would be needed to reach propositional Frege lower bounds. Even those would leave open arbitrary polynomially verifiable proof systems. To finish by the $\mathsf{NP}$ versus $\mathsf{coNP}$ route one would need, for example, a language in $\mathsf{coNP}$ admitting no sound polynomial-time verifier with polynomially bounded witnesses for every member. Such a language is outside $\mathsf{NP}$ by definition and rules out $\mathsf P=\mathsf{NP}$ by closure of $\mathsf P$ under complement. This conjecture provides no such transfer.

## Closest Published Relatives

- **TR26-219, Sections 4–5.** Lemma 4.6 bounds a $k$-CNF relation. Proposition 5.5 separates degrees one and two. Conjecture 5.6 asks for exponential ordinary PTF strategy cost, with a conditional hierarchy in Corollary 5.7. Here the inequality controls one score with unbounded pure terms. It would determine an exact growth rate at every fixed degree.
- **[Repository #22](../../conjectures/proof-complexity-ptfk-parity-cover-r2/CONJECTURE.md).** The same proposed numerical optimum holds there for unique threshold acceptance under total degree $k$. The eight-row example isolates a set excluded even if one only requires winning comparisons from such a total-degree score.
- **Beyersdorff et al., arXiv:2511.08050v2.** Section 3.1 uses scores in a sequential game. Theorem 4.3 extracts individual threshold decisions in algebraic systems. Corollary 4.4 treats a single parity output and Theorem 5.3 treats ordinary Equality in Q-SOS.
- **Beyersdorff, Blinkhorn and Hinde, LMCS 2019.** Theorem 5.12 uses cost divided by capacity. Proposition 6.2 establishes unit capacity for cutting planes. An arbitrary mixed term can favor different responses on different rows, so the fixed minimizing response argument for linear inequalities cannot be applied directly.

## Direct Falsification Criterion

Give positive integers $k,n$, the integer table $B$, all mixed integer coefficients $c_{I,J}$ meeting the stated budget, and $(2^k-1)^n+1$ distinct rows. Set $A=0$. For each supplied row $x$ and each of the $2^n-1$ wrong responses $v$, verify $s(x,p(x))-s(x,v)\ge1$. This finite integer witness refutes the conjecture. For fixed rows the comparisons are linear inequalities in the unknown coefficients and offsets, so a feasible rational solution can be scaled to a witness.

## References

1. O. Beyersdorff, L. Kasche and L. N. Spachmann, [Fine-Grained Size-Cost-Capacity for Strong Semantic QBF Proof Systems](https://eccc.weizmann.ac.il/report/2026/219/download/), ECCC TR26-219, 28 September 2026. Definitions 3.1, 3.2, 3.7, 3.8, 4.2, 4.4 and 5.1, Lemmas 4.3 and 4.6, Remark 5.2, Proposition 5.5, Conjecture 5.6 and Corollary 5.7.
2. O. Beyersdorff, I. Bonacina, L. Kasche, M. Mahajan and L. N. Spachmann, [Semi-Algebraic Proof Systems for QBF](https://arxiv.org/abs/2511.08050v2), v2, 16 December 2026. Sections 3.1, 4 and 5.
3. O. Beyersdorff, J. Blinkhorn and L. Hinde, [Size, Cost, and Capacity: A Semantic Technique for Hard Random QBFs](https://lmcs.episciences.org/5184/pdf), LMCS 15(1:13), 2019. Sections 3, 5 and 6.1.

The general conjecture remains unproved. The draft has no external peer review.

## Draft record

Scouting started 2026-12-31 21:03 UTC and drafting began at 21:18 UTC. [Gate 1 receipt](PITCH.md) gives exact queries, source limitations and the comparison against all prior repository entries. The scout scripts are `notes/scout.py`, `notes/cubes.py` and `notes/enumerate_slices.py`. The last repeats the $(2,3)$ search with integer bit sets, sharing the cube generator and slice representatives.

**Independent check, 31 December 2026.** The [verification report](CHECK.md) records a pass for the finite calibrations, implication checks and citations. The [independent verifier](verify.py) reproduced exact maxima of 9, 27 and 49 at $(k,n)=(2,2),(2,3),(3,2)$, respectively. Its larger cases at $(2,4)$ and $(3,3)$ cover only selected families of scores. Run from the repository root with `.venv/bin/python drafts/proof-complexity-parity-argmax-r2/verify.py`.

**Gate 2, 31 December 2026, 21:27–21:29 UTC.** The [independent search receipt](../../watch/GATE2-parity-argmax.md) records the reviewed version, exact queries and comparisons. It covers all 67 text files across #1–32 and the four then-current draft folders, watch listings, 42 GitHub snapshots, GitHub code search, arXiv and Crossref. No equivalent proposal, proof or disproof surfaced. The closest match, #22, restricts the total degree of the whole threshold. The eight-row example above separates its attainable sets from those with arbitrary output offsets. TR26-219 Conjecture 5.6 asks for an exponential strategy cost and does not give the individual score bound. The search used limited result sets and selected full texts. One cs.DS row was missing, and OpenAlex and Semantic Scholar returned HTTP 429. Unindexed work, alternate terminology, revisions and private material may have been missed. This search establishes no priority claim.

**Queued for full adversarial review.** The required red-team pass has yet to begin. Independent audit, Gate 3 and the coordinator's final check remain pending.
