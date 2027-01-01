---
slug: algebraic-gct-rof-distinct-factors-r2
title: "Logarithmic dependence on distinct factors in sums of products of read-once formulas"
arena: algebraic-gct
rung: Rung 2
status: drafting
owner: scout_deborder
updated: "2027-01-01T02:28:49Z"
recalibrations: 1
links_to:
  - algebraic-gct-sum-prod-rof-hor-r2
label: null
verify_cmd: ".venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/verify.py"
identifiers:
  - "read-once formulas"
  - "read-once polynomials"
  - "sums of products of read-once"
  - "sums of powers"
  - "hardness of representation"
  - "0-justified"
  - "0-irreducible"
  - "distinct factors"
  - "low-support concentration"
  - "linearized polynomial"
  - "Shpilka"
  - "Kaplan"
  - "Tal"
  - "Bisht"
  - "Gupta"
  - "Volkovich"
  - "Minahan"
  - "Mahajan"
  - "Saxena"
  - "Seshadhri"
  - "Kayal"
  - "Muhammed Kurt"
  - "0811.3161"
  - "10.5281/zenodo.24785564"
  - "TR10-011"
  - "TR15-202"
  - "TR16-171"
  - "TR23-109"
  - "TR24-041"
  - "TR26-076"
  - "TR26-377"
  - "1512.04386"
  - "1512.03607"
  - "2010.01385"
  - "1603.02605"
  - "2608.00081"
  - "2102.05632"
  - "2611.07106"
  - "2211.01062"
---

# Logarithmic dependence on distinct factors in sums of products of read-once formulas

> **Recalibration 1 in progress.** [Triage](notes/triage.md) authorized $J$ after the [first version](https://github.com/kolinhuang0427/open-conjectures/blob/f40d77b/drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md) was [refuted](REDTEAM.md). Revised drafting started 2027-01-01T02:28:49Z. The old formulas below are being replaced. No new independent review yet.

How many coordinate hyperplanes can a nonzero sum of products vanish on? The proposed bound counts the distinct factors containing a variable, even when each is raised to an arbitrarily large power. A proof would give polynomial-size hitting sets for constant sums of arbitrary powers of read-once formulas over every field, with the output degree as a parameter.

## Formal Definitions

Work in the formal polynomial ring $K[x_1,\ldots,x_n]$ over any field $K$, with integers $n,m,k\ge1$. Write $[n]=\{1,\ldots,n\}$, $[M]f$ for a monomial coefficient and $\operatorname{var}(f)=\{i:\deg_{x_i}f>0\}$ for nonzero $f$, with $\operatorname{var}(0)=\varnothing$. For $I\subseteq[n]$ set $P_I=\prod_{i\in I}x_i$ and $f|_I=f(x_i\leftarrow0\text{ for }i\notin I)$. Write $f_{-i}=f|_{[n]\setminus\{i\}}$. Divisibility by $P_I$ is equivalent to $f_{-i}=0$ for all $i\in I$. A monomial's support is its set of indices with positive exponent.

A **read-once polynomial** (ROP) is computed by a binary arithmetic formula using field constants, addition and multiplication, with each variable occurring at most once. It is multilinear. Affine transformations at gates and leaves can be implemented with constants. A **valid factor** is a nonconstant ROP $Q$ with $Q(0)=1$ and
$$
 a_i=[x_i]Q\ne0\quad (i\in\operatorname{var}(Q)),\qquad
 [x_i x_j]Q\ne a_i a_j\quad(i\ne j\text{ in }\operatorname{var}(Q)).
$$
Every restriction $Q|_I$ is either 1 or a valid factor on $\operatorname{var}(Q)\cap I$, since all retained coefficients in these tests are unchanged. Valid factors are irreducible, even over extensions. Degrees in each variable add under multiplication, so a proper factorization would split the variables between disjoint nonconstant factors. After normalizing their constants to 1, a pair from opposite sides would violate the displayed inequality.

Let $\mathcal C_{m,k}(K,n)$ consist of sums
$$
 F=\sum_{a=1}^{m'} c_a G_a,\qquad
 G_a=\prod_{Q\in S_a}Q^{e_{a,Q}},\qquad
 0\le m'\le m,\quad c_a\in K^\times,\quad e_{a,Q}\in\mathbb Z_{\ge1}.
$$
Each $S_a$ is a finite set of distinct valid factors satisfying
$$
 \#\{Q\in S_a:i\in\operatorname{var}(Q)\}\le k
 \quad\text{for every }a,i .
$$
The budget is per summand. The same factor may occur in several summands. Repeated summands are allowed. Empty products and sums are 1 and 0 respectively. Restrictions preserve the class, since factors that become identical can be merged by adding exponents. No degree bound is imposed here.

For integers $b\ge2$ define
$$
 T(b,k)=\max\{u\in\mathbb Z_{\ge0}: b^u\le (bk)^{2(b-1)}\}
       =\lfloor 2(b-1)\log_b(bk)\rfloor .
$$
This maximum exists since $b>1$ and $u=0$ is feasible. Put
$$
 R(m,k)=\max_{\substack{d\ge0,\ b_1,\ldots,b_d\ge2\\
                  b_1\cdots b_d\le m}}
            \sum_{j=1}^d T(b_j,k)
$$
over integers. The empty tuple is feasible, $d\le\lfloor\log_2 m\rfloor$, and each $b_j\le m$. Thus $R(1,k)=0$ and for $m\ge2$ the first entry gives the exact recursion
$$
 R(m,k)=\max_{2\le b\le m}\{T(b,k)+R(\lfloor m/b\rfloor,k)\}.
$$
The bound is nondecreasing in both arguments. Concatenating tuples shows $R(m_1m_2,k)\ge R(m_1,k)+R(m_2,k)$. It is the least bound nondecreasing in $m$ that majorizes $T$ for $m\ge2$, is nonnegative at $m=1$, and has this concatenation property. Indeed, apply these requirements to any feasible tuple. This construction accounts for independent products of examples on disjoint variables. The simpler formula $R=T$ holds whenever $m\ge32$, as shown below.

## Conjecture

**Refuted.** The original statement is retained below for reference.

For every field $K$, all integers $n,m,k\ge1$, every nonzero $F\in\mathcal C_{m,k}(K,n)$, and every $I\subseteq[n]$,
$$
 \boxed{\quad P_I\mid F\quad\Longrightarrow\quad |I|\le R(m,k).\quad}
$$
Equivalently, every monomial of inclusion-minimal support in any such nonzero $F$ has support size at most $R(m,k)$. For one direction, restricting to that support leaves a nonzero polynomial divisible by the corresponding $P_I$. For the other, any dividing set lies inside the support of every monomial.

## Context & Conditional Implications

### A hitting set for sums of products without a normalization promise

A hitting set is a set of input points on which each nonzero polynomial in the class has some nonzero evaluation. **Conditional theorem.** Assume the conjecture. Let $f\in K[x_1,\ldots,x_n]$ be a sum of at most $m$ scalar multiples of products of arbitrary ROPs. For each nonzero product, assume each variable occurs in at most $k$ distinct nonconstant irreducible factors over $K$, counted up to scalars, regardless of multiplicity. Suppose $\deg f\le D$ for a supplied integer $D\ge1$, allowing also $f=0$. There is an explicit hitting set of size at most
$$
 (nD+1)^{2h},\qquad h=1+\min\{n,R(m,k)\}.
$$
The degree promise concerns the final polynomial. Individual product degrees may be larger than $D$. We count field operations and evaluations by a black box that accepts points over the chosen evaluation field. No access to factors or to intermediate gates is required.

**Generator.** Choose an extension $E/K$ (possibly $K$ itself) and a supplied set $W\subset E$ of $nD+1$ distinct elements. Choose distinct nodes $\alpha_1,\ldots,\alpha_n$ in $W$. Let
$$
 L_i(Y)=\prod_{j\ne i}\frac{Y-\alpha_j}{\alpha_i-\alpha_j},\qquad
 G(Y,Z)=(Z L_i(Y))_{i=1}^n,\qquad
 G^{[h]}=\sum_{\nu=1}^{h}G(Y_\nu,Z_\nu)
$$
with disjoint pairs of seed indeterminates. Take $G^{[h]}(W^{2h})$. This uses the Shpilka–Volkovich generator, in the notation of [BGV, §2.4.1, Definition 2.30]. Here is a direct proof of the facts needed about this construction.

**Step 1.** Every nonzero ROP stays formally nonzero on $G$ [MV, §4, Theorem 4.2]. In fact a nonconstant ROP remains nonconstant in $Z$. Let $A(Y)=\prod_j(Y-\alpha_j)$ and replace $Z$ by $t/A(Y)$ over $E(Y)$. The input for $x_i$ is now $t/(A'(\alpha_i)(Y-\alpha_i))$. A nonzero coefficient of $t^d$ for $d>0$ is a proper rational function of $Y$, with possible poles only at nodes of variables involved. It has at least one pole, since each contributing monomial vanishes at infinity and the denominator splits over $E$. Induct on the formula, pruning constant subtrees into affine transformations with nonzero scale. Leaves are immediate. At a product of nonconstant children the degrees in $t$ add. At a sum, a nonzero positive-degree coefficient of one child has a pole that the other child cannot have, since the variables are disjoint. Nonzero affine scales and added constants preserve this conclusion. The substitution for $Z$ is invertible over $E(Y)$.

**Step 2.** Factor nonzero summands only for the proof. Every irreducible factor $Q$ comes from an input ROP by unique factorization and is itself a ROP [BGV, §3.1.1, Fact 3.2]. Indeed the other factors in that ROP have disjoint variables by multilinearity. Give them a joint assignment on which their product is nonzero, possible even on the Boolean cube by multilinearity. This exhibits $Q$ up to a scalar as a restriction of a ROP.

For any essential variable, $\partial_i Q$ is nonzero and read-once. Differentiation gives a scalar times the product of siblings along the path at multiplication gates. For distinct essential $i,j$ set
$$
 \Delta_{ij}Q=Q\,\partial_i\partial_j Q-(\partial_iQ)(\partial_j Q).
$$
This is the multilinear commutator of [BGV, §2.3, Definition 2.19 and Observation 2.24]. It is a nonzero scalar times a product of ROPs, allowing nonzero constants. To see this, at the lowest common ancestor of $i,j$ write $Q=B+C(U\circ V)$ with $i$ in $U$, $j$ in $V$ and $\circ$ addition or multiplication. The sibling subtrees above this gate use variables outside $U,V$. The coefficient $C$ is a nonzero scalar times a product of such siblings. The intercept $B$ is a ROP by replacing the operation's result by zero. For addition the commutator is $-C^2(\partial_i U)(\partial_j V)$. For multiplication it is $BC(\partial_i U)(\partial_j V)$ and $B\ne0$ by irreducibility. This also follows from [BGV, Fact 2.20 and Corollary 3.7].

Use the first seed pair as a formal shift $\sigma=G(Y_1,Z_1)$ over $E(Y_1,Z_1)$. By Step 1, $Q(\sigma)$, every essential $\partial_i Q(\sigma)$ and every indicated $\Delta_{ij}Q(\sigma)$ are nonzero simultaneously, as identities in the same field. The polynomial
$$
 \widehat Q(x)=Q(x+\sigma)/Q(\sigma)
$$
is read-once, has nonzero essential linear coefficients and satisfies the pair inequality since its commutator at zero is $\Delta_{ij}Q(\sigma)/Q(\sigma)^2$. Its variable set is unchanged. Normalizing all factors and absorbing the scalar powers gives $f(x+\sigma)\in\mathcal C_{m,k}(E(Y_1,Z_1),n)$. This uses the all-fields quantifier and differentiates only the multilinear bases, so powers divisible by the characteristic cause no loss.

**Step 3.** Suppose $f\ne0$. Translation preserves nonzeroness. By the conjecture a monomial of inclusion-minimal support in $f(x+\sigma)$ uses at most $h-1$ variables. Its restriction to that support is nonzero. Since $G(\alpha_i,Z)=Z\,\mathbf e_i$ for the $i$-th coordinate vector, the remaining seed pairs can realize this coordinate subspace with independent indeterminates, setting unused $Z_\nu$ to zero. Thus $f(G^{[h]})$ is formally nonzero. Its individual degrees are at most $(n-1)D$ in each $Y_\nu$ and at most $D$ in each $Z_\nu$. Both bounds are at most $nD$. Repeated univariate interpolation guarantees a nonzero evaluation on $W^{2h}$. The zero polynomial vanishes everywhere. One need never find a numerical shift good for every factor, so the grid size does not depend on the degrees before cancellation.

### Cost and consequences

Generate the list using at most $O(h n^2)$ field operations per point by direct evaluation, with at most $(nD+1)^{2h}$ oracle calls. Repetitions do no harm. Computing the capped integer $h$ needs polynomial time in $n$ and the bit lengths of $m,k$. If $2(m-1)\ge n$ take $h=n+1$. Otherwise $m\le n+1$ and the recursion uses integer powers of bit length $O(m\log(2mk))$ with direct division to obtain each $T$. Degree bound zero needs just one evaluation. For $n=1$ take $L_1=1$.

* For fixed $m,k$ the list size is polynomial in $n,D$. This includes $\sum_{a=1}^m c_a f_a^{e_a}$ for arbitrary ROPs $f_a$ and arbitrary positive exponents. Each variable occurs in at most one distinct irreducible factor per row by multilinearity of the base. Applying the theorem to differences with $2m$ terms gives a set of evaluations distinguishing unequal members of the original class.
* For fixed $m$, $R(m,k)=O_m(1+\log k)$. If each individual product has degree at most $D$, we may take $k=D$ and get $(nD+1)^{O_m(1+\log D)}$. This is quasipolynomial for $D$ polynomial in $n$. An output-degree promise alone does not justify taking $k=D$.
* Over $\mathbb F_q$ an extension of least positive degree $\ell$ with $q^\ell\ge nD+1$ suffices. If $\ell>1$ then $q^\ell<q(nD+1)<(nD+1)^2$. With an explicit base field and efficient enumeration, one may even enumerate monic degree-$\ell$ polynomials and trial-divide by monic polynomials of degrees up to $\lfloor\ell/2\rfloor$ until finding an irreducible one. Existence follows in the splitting field of $X^{q^\ell}-X$. Its $q^\ell$ distinct roots form a field, and elements of smaller degree lie among roots of $X^{q^d}-X$ for $1\le d\le\ell/2$ by the tower law. Their total count is at most $\sum_{d=1}^{\lfloor\ell/2\rfloor}q^d<q^\ell$. This construction costs polynomially many operations in $n,D$ for $\ell>1$. The oracle must support extension inputs. Base-field function values alone cannot distinguish $x^q-x$ from zero.
* Over $\mathbb Q$ consecutive integer grid elements $0,\ldots,nD$ give points of polynomial bit length. Each Lagrange term has a representation with numerator and denominator of $O(n\log(nD+1))$ bits and each coordinate sums at most $n+1$ such scaled terms. The theorem prices black-box evaluations as queries. It gives no bit bound on evaluating a circuit with huge intermediate constants, and its polynomial dependence on $D$ is in the numerical degree bound.

**Route to lower bounds.** This removes the multiplicity dependence from a restricted identity-testing problem in [#23](../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md). The next target is general arithmetic circuit identity testing (ACIT) over the integers with a bit-cost bound on the entire computation. Kabanets–Impagliazzo [KI, §4.1, Theorem 4.1] show that ACIT over $\mathbb Z$ in nondeterministic subexponential time would imply either $\mathsf{NEXP}\not\subseteq\mathsf P/\mathrm{poly}$ or the absence of polynomial-size arithmetic circuits over $\mathbb Q$ with divisions for the permanent. General circuits have no established conversion preserving the parameters required here, and their degrees can be exponential. The field-operation bound here leaves that general ACIT hypothesis open. Even the stated disjunction would leave a further lower-bound transfer to reach $\mathsf P\ne\mathsf{NP}$.

## Known Regimes & Calibrations

The following arguments are independent of the conjecture. For $m=1$ the nonzero summand has nonzero constant, giving $R(1,k)=0$. For $n\le R(m,k)$ or $\deg F\le R(m,k)$ the inequality is automatic. The bounds below use the original formal polynomials, including over finite fields.

### The formula for large fan-in

Let $m\ge2$, $x=\log_2 m$, $L=\log_2 k$, and $f(u)=(2^u-1)(1+L/u)$ for $u\ge1$. This function is convex, since $(2^u-1)/u=\int_0^{\ln 2} e^{tu}\,dt$. The line $u\max\{f(1),f(x)/x\}$ majorizes $f$ at both endpoints of $[1,x]$ and thus everywhere on that interval. For a feasible tuple, $\sum_j\log_2 b_j\le x$. Consequently
$$
 T(m,k)\le R(m,k)\le 2\max\{x f(1), f(x)\}.
$$
For $x\ge5$, $2^x-1\ge x^2$ by the value and first derivative at 5 and positivity of the second derivative of the difference thereafter. This gives $f(x)\ge x f(1)$, hence $R(m,k)=T(m,k)$ by integrality. Also $R(m,1)=2(m-1)$ for every $m$, since $\sum_j(b_j-1)\le\prod_j b_j-1$.

### Ordinary one-read summands

When $k=1$ and every exponent equals 1, the maximum number of dividing variables over all fields is $2(m-1)$. This section gives the upper bound, sharpening the $3m$ hardness comparison of [SV, §7.1, Theorems 7.1–7.2]. The lower example follows in the next section.

Call a ROP **weakly justified** if setting any single essential variable to zero preserves dependence on every other essential variable. A **strongly justified** ROP has nonzero constant and nonzero coefficient on each essential linear term. It remains strongly justified on every zero restriction, hence weakly justified there. Each unpowered one-read summand is such a ROP by disjointness. A zero term is allowed when counting weakly justified ROPs.

We show by induction on $m\ge2$ that $P_{[2m-1]}$ cannot be a sum of $m$ weakly justified ROPs in those variables. This suffices. If a nonzero sum of strongly justified terms had at least $2m-1$ dividing variables, restricting to an inclusion-minimal monomial support would leave a nonzero scalar times a squarefree monomial by multilinearity. Differentiate away excess variables and rescale.

We give the needed tree facts, in the setting of [SV, Definition 2.2 and §5.3, Lemmas 5.10–5.13]. Prune constant subtrees and absorb scalars so each remaining internal gate computes an affine function with nonzero slope of its two children's sum or product. Leaves then have nonzero slope.

1. A nonempty set of leaves lies in the support of some monomial exactly when every pair in the set has multiplication as its lowest common ancestor. Induct up the tree. At sums nonconstant terms on disjoint variable sets cannot cancel, and at products supports combine independently. A deletion preserving the other leaves keeps their pair labels, since only unary operations with constants collapse. Thus any mixed derivative $\partial_J$ in a set of distinct variables preserves weak justification. Dependence of $\partial_J F$ on $x_i$ means some monomial contained $J\cup\{i\}$. That containment still holds after deleting any further variable, and differentiation maps such monomials injectively. Derivatives remain ROPs by the disjoint product rule.
2. If all pairs occur together, every internal gate multiplies. For a weakly justified such tree on $n\ge2$ variables, write the leaves as scalar multiples of $x_i+b_i$ and the full monomial coefficient as $c\ne0$. All offsets $b_i$ are nonzero or deleting $i$ would erase its sibling. The reciprocal polynomial $P_{[n]}F(1/x_1,\ldots,1/x_n)$ has constant $c$, linear coefficients $c b_i$, and pair coefficients $c b_i b_j$ unless the leaves are siblings. A contribution from an internal additive shift omits every variable below that gate.
3. Fix $i$ in such a tree and put $\alpha=-b_i$. For any $j$ in the sibling subtree $H$, $\partial_j F$ has the factor $x_i-\alpha$. Among $\beta\ne\alpha$ at most one makes $F|_{x_i=\beta}$ fail weak justification, and no such value exists if $H$ has at least two leaves. Indeed the parent of $i$ after substitution is a nonconstant affine image of $H$. A further deletion inside $H$ leaves this nonconstant if $H$ has other leaves, by inherited weak justification. A deletion outside the parent preserves all other variables by the original weak justification and disjointness. Replacing the nonconstant parent in that remaining tree by a different nonconstant polynomial on its own variables cannot erase a variable outside it, since substitution into a fresh indeterminate is injective over the outside polynomial ring. If $H$ is one leaf and it is deleted, the parent becomes an affine scalar in $\beta$ with nonzero slope. Only a zero of that scalar can erase its next sibling. This accounts for at most one value.

In an all-multiplicative representation write $c_a,b_{a,i}$ for the corresponding coefficients and offsets. Comparing reciprocals against the constant polynomial 1 gives
$$
 \sum_a c_a=1,\qquad \sum_a c_a b_{a,i}=0,\qquad
 \sum_a c_a b_{a,i}b_{a,j}=0
$$
where the last identity is used only for a pair never siblings in any tree. At such an $i$ all offsets cannot agree, since they are nonzero. Nor can all but one agree. If $b_{a,i}=b$ except in row $d$, subtracting $b$ times the linear identity for $j$ from the pair identity gives $c_d(b_{d,i}-b)b_{d,j}=0$, impossible.

For $m=2,n=3$ one row has the full monomial, hence is multiplicative with all degree-two coefficients nonzero by the linear reciprocal formula. The other must cancel them and is multiplicative too. At least one pair is never siblings, since two three-leaf trees cover at most two pairs. The preceding offset argument is impossible with two rows. This proves the base case.

For $m\ge3$, put $n=2m-1$. If any pair fails to occur in one row, differentiating in the pair removes at least that row and gives the forbidden representation for $m-1$, padding with zero terms if needed. Otherwise every tree is multiplicative, and each $i$ has some never-sibling partner because $n-1>m$. The offset argument bounds the multiplicity of any offset at a leaf by $m-2$.

By oddness, some leaf $i$ in the first tree has a sibling with at least two leaves. Group rows into nonempty sets $E_\alpha$ according to $\alpha=-b_{a,i}$. Let $B_\alpha$ be rows outside $E_\alpha$ that lose weak justification when $x_i=\alpha$. By tree fact 3, $\sum_\alpha |B_\alpha|\le m-1<\sum_\alpha |E_\alpha|$. Pick $\alpha$ with $|B_\alpha|<|E_\alpha|=e$. For each row in $E_\alpha\cup B_\alpha$ choose one leaf in the sibling of $i$, and let $J$ be the set of these leaves. Then $|J|\le2e-1$.

Differentiate in $J$ and set $x_i=\alpha$. The rows of $E_\alpha$ vanish. For each bad row the derivative contains the factor $x_i+b_{a,i}$, so the specialization is a scalar times its derivative in $J\cup\{i\}$, weakly justified by fact 1. In every other row substitute first and then differentiate. The result represents a nonzero scalar times the product of at least $n-2e=2(m-e)-1$ variables using at most $m-e$ weakly justified terms. Differentiate away excess variables, rescale and pad as before. Since $2\le m-e<m$ this contradicts induction.

### Sharp two-product bound with arbitrary multiplicities

For $m=2$ we can sharpen the proposed bound to $2+2\lfloor\log_2 k\rfloor$. We use one consequence of the preceding base case, also [BGV, §3.1.3, Fact 3.9]. A normalized strongly justified ROP is determined by its linear and squarefree quadratic coefficients. Otherwise on a smallest subset of variables where two such ROPs differ, their difference is a scalar times a full squarefree monomial of degree at least three. Differentiating down to three variables contradicts the base case.

Suppose $r=|I|\ge2$ variables divide a nonzero two-term sum. The coefficients are opposite by evaluation at zero. Cancel the gcd of the normalized products, which has constant 1 after normalization and absorbs no variable. The remaining products are coprime, and their restrictions after deleting any $j\in I$ coincide. Think of each distinct remaining factor as its vector of linear and quadratic coefficients, with positive multiplicity on the first side and negative multiplicity on the second. The weights are integers from unique factorization, irrespective of the characteristic. Deleting $j$ drops precisely the vector coordinates involving $j$. By unique factorization after restriction, every class of vectors with a fixed nonconstant deletion has total signed weight zero.

Choose $i\in I$ present in some factor, possible because otherwise deletion would leave the products unchanged. Consider the nonempty set of vectors containing $i$. As long as a cell is determined by tests on coordinates using fewer than $r$ indices of $I$ and requires the presence of $i$, it has weight zero. Delete an unused index, observing that $i$ survives and no such factor becomes 1. Each nonempty balanced cell contains both signs and can be split in two on some differing coordinate, at a cost of at most two more indices.

If $r=2s$, start with presence of $i$ and make $s-1$ successive levels of splits. Each terminal cell uses at most $1+2(s-1)<r$ indices. There are at least $2^{s-1}$ positive factors containing $i$, so $k\ge2^{s-1}$. If $r=2s+1$ and among vectors containing some $i$ the presence of some $j\in I$ varies, first split by that presence and then make $s-1$ more levels. This uses at most $2s$ indices and gives $k\ge2^s$.

In the remaining odd case all factors containing a given $i\in I$ have the same presence pattern on $I$. They cannot always omit some $j\in I$, since after deleting $j$ a matching partner on the other side would contain $i$, hence omit $j$ too, giving identical factors before deletion. Thus every factor meeting $I$ contains $I$. Any disjoint factor would still be disjoint after deletion and could match only an identical disjoint partner. There are no such factors. Now begin with the entire set and make $s$ levels of splits. No deletion gives 1 and every nonempty terminal cell is balanced, giving $k\ge2^s$ again. This proves the stated integer bound.

### Equality examples and nearby failures

**One read.** For $m\ge2$ in a field of size at least $m$, interpolate the leading coefficient in $t$ of
$$
 \prod_{j=1}^{m-1}(1+x_{2j-1}+x_{2j}+t x_{2j-1}x_{2j})
$$
at $m$ distinct values. It is $P_{[2m-2]}$. At $t=1$ split each factor into $(1+x_{2j-1})(1+x_{2j})$. For other $t$ each factor is valid and read-once, using $1+((1+tu)(1+tv)-1)/t$ for $t\ne0$ and the affine expression at zero. In particular over $\mathbb F_3$ the three weights are all $-1$, since $\sum_t 1=\sum_t t=0$ and $\sum_t t^2=-1$. This gives the four-variable example even over that field.

**Arbitrary reads.** Let $q$ be any prime power and $s\ge1$. Work in $\mathbb F_q(z)$ for an indeterminate $z$. Put $Y_j=x_{2j-1}x_{2j}$, $Z=1+\sum_{j=1}^s(zx_{2j-1}+x_{2j})$, and
$$
 Q_a=Z+\sum_{j=1}^s a_jY_j,\qquad
 H_t=\prod_{a\in\mathbb F_q^s:\,\sum_j a_j=t}Q_a .
$$
The factors are distinct and valid. Each block $zu+v+a uv$ is affine for $a=0$ and equals $((z+a v)(1+a u)-z)/a$ otherwise. Within a block the coefficient difference is $a-z\ne0$, and between blocks it is the negative product of two nonzero coefficients. Each variable thus meets $q^{s-1}$ factors in a product.

For the $\mathbb F_q$-space $U=\{\sum_j a_jY_j:\sum_j a_j=0\}$ define $L_U(W)=\prod_{u\in U}(W+u)$. This is $\mathbb F_q$-linear in its argument. Start with $L_{\{0\}}(W)=W$ and adjoin one basis vector $v$ at a time, using the coset identity
$$
 L_{U+\mathbb F_q v}(W)=L_U(W)^q-L_U(v)^{q-1}L_U(W).
$$
Indeed the product over cosets reduces by the induction hypothesis to $\prod_{c\in\mathbb F_q}(L_U(W)+cL_U(v))$. Since the $Y_j$ are linearly independent, $H_t=A+tB$ where $A=L_U(Z)$ and $B=L_U(Y_1)$. The factors of $B$ correspond to coefficient vectors with coordinate sum 1. They are all nonzero and include all $Y_j$.

On $q-1$ disjoint copies, indexed by $b$, the negative sum over all $t\in\mathbb F_q$ gives
$$
 -\sum_{t\in\mathbb F_q}\prod_{b=1}^{q-1}H_t^{(b)}
   =\prod_{b=1}^{q-1} B^{(b)}.
$$
It extracts the coefficient of $t^{q-1}$ by the zero-th moment and the power sums in the cyclic multiplicative group. Thus $m=q$, $k=q^{s-1}$ and $2s(q-1)=T(q,k)$ variables divide a nonzero output. This attains $R$ for every $q\ge32$ and also $q=2,3$, which admit no nontrivial splitting. In particular $q=2$ and $s=1+\lfloor\log_2 k\rfloor$ attain the sharp two-product bound for every budget $k$.

The binary case uses the identity attributed to Kayal and Saxena in [SS, §2, p. 4]. In that display take $r=s+1$ and substitute $Y_1,\ldots,Y_s,Z$ for the variables in order. The three products become $B,H_0,H_1$, respectively. The substitution makes the last two products units at the origin and gives the first product the coordinate divisors used here. The examples serve to calibrate the proposed bound. No priority claim is made for them.

**Two false simplifications.** With $q=3,s=2$ this gives eight dividing variables at $(m,k)=(3,3)$, exceeding $2(m-1)+2\lfloor\log_2m\rfloor\lfloor\log_2 k\rfloor=6$. Also two disjoint $(2,8)$ examples with eight variables each multiply to a $(4,8)$ example with sixteen dividing variables. This exceeds $T(4,8)=15$ and attains $R(4,8)=16$. These examples use no repeated factors within a row. They do not force optimality at every intermediate parameter.

If one keeps irreducibility and constant 1 alone, $Q=1+x_1(1+\prod_{i=2}^n x_i)$ and $Q'=1+x_1$ are irreducible ROPs for $n\ge3$, since each is linear in $x_1$ with constant coefficient 1. Yet $Q-Q'=P_{[n]}$ with two terms and one factor per variable per row. The missing linear coefficients of $Q$ at $i>1$ violate the hypotheses.

## Barrier Analysis

* **Relativization.** Black-box access here means exact field evaluations of a polynomial with a specified representation. A free oracle in a formula need not factor into ROPs or respect coordinate restrictions. In particular an arbitrary oracle can vanish on the constructed finite set and be nonzero elsewhere. The proof uses formal identities, disjoint leaves and unique factorization, so it gives no relativizing separation of Boolean complexity classes.
* **Natural proofs.** Testing an identity from an evaluation oracle does not exhibit a dense, efficiently recognizable property of Boolean truth tables excluding all small Boolean circuits. In algebraic terms, a sufficiently large ambient coefficient space can contain nonzero forms annihilated by every evaluation in a small hitting set. The resulting linear equations hold on those exceptional forms, whereas the small-model inputs satisfy the implication that zero evaluations force the zero polynomial. No efficient equation vanishing on the entire general circuit class, or lower bound against that class, follows.
* **Algebrization.** Low-degree extensions of an oracle can have dense interactions between variables. A gate for such an extension need not have a read-once tree, and its commutators need not be products hit by $G$. The argument gives no invariance under adding algebraic oracles and no claimed escape from the algebrization barrier for general separations.
* **PIT-specific limits.** In a two-term cancellation, restrictions equate two products and allow unique factorization. With at least three terms the restricted products satisfy only an additive relation. Differentiating a product can create several summands per original term, and ordinary differentiation can erase a power in small characteristic. The proof of the implication only differentiates individual multilinear factors. It leaves precisely this cancellation problem for the conjecture. The output bound on seed degree does not control general circuit evaluation cost, and a general depth reduction can increase both the top fan-in and the number of distinct factors.

## Closest Published Relatives

* **[Internal #23](../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md).** Its read budget counts multiplicity. For $m\ge2$ it proposes at most $3m+2k-3$ dividing variables. The proposal here gives logarithmic growth in the distinct-factor bound for each fixed $m$, even for unbounded powers. The two numerical inequalities are incomparable on the common class. At $(m,k)=(3,3)$ they give 12 and 8 respectively. At $(1024,128)$ they give 3,325 and 3,478, since $\log_{1024}128=7/10$. The Rung 2 link is the generalization of the PIT consequence. These comparisons give no complete implication to #23.
* **[BGV, §§1.2, 5.2 and 6].** Theorems 1 and 2 hit two arbitrary products and three powers of ROPs. Theorem 5.6 gives a hardness transfer for three powers. Conjecture 6.1 asks for some monotone function of the number of powered, 0-justified ROPs. Here the factorwise normalization need not hold for every 0-justified ROP. Conversely the proposal treats many overlapping bases per row, with an explicit dependence on their distinct count. The two statements therefore address different parameter ranges. For the first question in their §6 the conditional bound here is quasipolynomial at fixed top fan-in and polynomial product degrees, and polynomial at fixed distinct-factor budget.
* **[SV, §7.1] and [MV, §5, Corollary 5.2].** These concern sums of ordinary or preprocessed ROPs. Replacing individual inputs by univariates does not model arbitrary powers of interacting factors. **[KS, §§1, 2.2, 7].** Theorems 1.1–1.2 address read-four formulas in characteristic zero or at least five. For nonzero sums, Lemma 7.13 gives the two-product comparison of at most $2k$ dividing variables when charging repeated factors.
* **[Kurt, §2, Lemma 1 and §3].** This preprint states a bound over any field on the number of dividing variables of a nonzero read-$t$ formula when every proper rooted subformula has nonzero constant. Its bound uses a height-$t$ exponential tower, and $t$ counts leaves per variable across the whole formula. For example, $(1+x)^e-1$ has $(m,k)=(2,1)$ here for every positive $e$, whereas any formula in that model needs at least $e$ reads by its degree in $x$. Thus the stated estimate gives no uniform bound in the multiplicity. The arguments here do not depend on that result.
* **[KST, §7.3, Theorem 7.11, Table 7].** Their ROP hit uses a common exponent $d$ with $d+1\ge(r-1)^2$ at fan-in $r$, in the stated sufficiently large characteristic regime. Here even the exponents within a row may differ. **[G, §1, Theorem 1.2].** Guo obtains polynomial-size hitting sets at constant top fan-in and constant bottom degree in characteristic zero. A single ROP here can have unbounded degree and depth.

## Direct Falsification Criterion

Exhibit one field, integers $n,m,k\ge1$, an explicit representation satisfying the factor tests and budgets, and a set $I\subseteq[n]$ with $|I|>R(m,k)$. Certify a nonzero coefficient of the full sum and show by formal polynomial identities that $F_{-i}=0$ for every $i\in I$. The integer recursion decides the strict threshold exactly. A witness may always be restricted to an inclusion-minimal support, so it suffices to find a nonzero $F$ with $n>R(m,k)$ divisible by $P_{[n]}$. Checking vanishing only as a function on a small field is insufficient.

## References

Numbering refers to the indicated report, preprint or journal edition.

* **[SS]** Nitin Saxena and C. Seshadhri, [An Almost Optimal Rank Bound for Depth-3 Identities](https://arxiv.org/abs/0811.3161v1), arXiv:0811.3161v1, 19 November 2008, §2, first display on p. 4 and attribution to [KS07] there.
* **[Kurt]** Muhammed Kurt, [Deterministic White-Box Identity Testing for Read-5 Arithmetic Formulas over the Rationals](https://doi.org/10.5281/zenodo.24785564), Zenodo preprint v1, 3 December 2026, §2, Lemma 1 and §3, pp. 1–4.
* **[SV]** Amir Shpilka and Ilya Volkovich, [Read-Once Polynomial Identity Testing](https://eccc.weizmann.ac.il/report/2010/011/download), ECCC TR10-011, Definition 2.2, §§5.3 and 7.1, Lemmas 5.10–5.13 and Theorems 7.1–7.2.
* **[MV]** Daniel Minahan and Ilya Volkovich, [Complete Derandomization of Identity Testing and Reconstruction of Read-Once Formulas](https://eccc.weizmann.ac.il/report/2016/171/download), ECCC TR16-171, §4 Theorem 4.2 and §5 Corollary 5.2.
* **[BGV]** Pranav Bisht, Nikhil Gupta and Ilya Volkovich, [Towards Identity Testing for Sums of Products of Read-Once and Multilinear Bounded-Read Formulae](https://eccc.weizmann.ac.il/report/2023/109/download), ECCC TR23-109, 21 July 2023. See §§1.2, 2.3, 2.4.1, 3.1, 5.2 and 6, especially Facts 2.20, 3.2, 3.9, Corollary 3.7 and Conjecture 6.1.
* **[KS]** Nimrod Kaplan and Amir Shpilka, [Polynomial Identity Testing for Read-4 Arithmetic Formulas](https://eccc.weizmann.ac.il/report/2026/076/download), ECCC TR26-076, Theorems 1.1–1.2, Definitions 2.1–2.2 and Lemma 7.13.
* **[KST]** Nimrod Kaplan, Amir Shpilka and Yann Tal, [PIT and Reconstruction for Sums of Powers](https://arxiv.org/abs/2611.07106v1), arXiv:2611.07106v1, §7.3, Theorem 7.11, Table 7.
* **[G]** Zeyu Guo, [Deterministic Depth-4 Polynomial Identity Testing I: Logarithmic Differentials and Residues](https://eccc.weizmann.ac.il/report/2026/377/download), ECCC TR26-377, 16 December 2026, §1, Theorem 1.2.
* **[KI]** Valentine Kabanets and Russell Impagliazzo, [Derandomizing Polynomial Identity Tests Means Proving Circuit Lower Bounds](https://www.cs.sfu.ca/~kabanets/papers/poly_derand.pdf), *Computational Complexity* 13 (2004), pp. 1–46, §2.4 Definition 2.19 and §4.1 Theorem 4.1, pp. 15 and 22.

This statement has been refuted internally and has not received external peer review.

## Research record

The [Gate 1 receipt](PITCH.md#gate-1-receipt) records the UTC search on 2026-12-31 from 22:13:56 to 22:30:30, all literal queries, identifiers, internal folders, prior comparisons and coverage gaps. It screened 107 local files, 25,413 watch records, selected ECCC and arXiv PDFs, Crossref and GitHub, with rate limits on several arXiv and all OpenAlex searches. I found no duplication or settlement within that search. The formal statement and integer bound are unchanged from that pitch. The [boundary review](notes/boundary-review.md) addresses the two-product and unpowered single-read arguments only.

The [independent computational and citation check](CHECK.md) passed on the 22:52:10 UTC manuscript of 2026-12-31. The [Gate 2 watch record](../../watch/GATE2-rof-distinct.md) for the same version reports no duplicate or settlement in its bounded search begun at 23:00 UTC. Both records identify the reviewed file by SHA-256 beginning `2dd9065f`. The watch identified the binary antecedent and Kurt's comparison, now cited above. These editorial additions leave the conjecture, proofs and numerical thresholds unchanged.

**Earlier handoff to adversarial review.** The [independent check addendum](CHECK.md#addendum-on-the-two-new-source-comparisons) and [Gate 2 revision screen](../../watch/GATE2-rof-revision.md) cover the 2026-12-31 23:09:45 UTC revision, SHA-256 beginning `89d54648`. The latter records a further special case and priority comparisons for the examples. These comparisons are outside the proof. They require separate citation checks before use in a public account. This handoff changes only the status, label, timestamp and research record. The [drafting ledger](notes/drafting-log.md) records 60 credited minutes through 2027-01-01 00:59:30 UTC. The earlier handoff preceded adversarial review.

**Refutation and return to triage at 2027-01-01T02:13:22Z.** The [adversarial review](REDTEAM.md) of the handoff beginning `ccc46766` exhibits five-term sums with 30 dividing variables at $k=81$ and 36 at $k=243$. The stated limits are 29 and 35, respectively. I reran the [exact witness check](notes/redteam-parity.py) on 2027-01-01 at 02:13:09 UTC and reproduced both violations. The earlier finite checks and novelty searches did not rule out these constructions. The implication argument remains conditional on a false premise. Neither example excludes logarithmic growth in $k$ at fixed $m$. Triage is assessing possible repairs. The numerical statement and recalibration count remain unchanged pending authorization. No adversarial survival or audit is claimed.

**Stop conditions.** Return any exact counterexample to triage. Stop the proposed route if a construction excludes logarithmic growth for fixed fan-in, a prior result preempts the statement, or the formal shift fails with arbitrary powers. Any numerical revision requires authorization and renewed checks. A correction to #23's calibration alone does not settle either statement.
