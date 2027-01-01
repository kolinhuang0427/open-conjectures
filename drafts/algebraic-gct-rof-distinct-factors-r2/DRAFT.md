---
slug: algebraic-gct-rof-distinct-factors-r2
title: "Logarithmic dependence on distinct factors in sums of products of read-once formulas"
arena: algebraic-gct
rung: Rung 2
status: drafting
owner: scout_deborder
updated: "2027-01-01T02:40:55Z"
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
  - "Filip Majchrzak"
  - "Qian Peng"
  - "Peiwei Wu"
  - "coordinate slices"
  - "rank of linear factors"
  - "depth-three identities"
  - "10.1007/s00037-007-0226-9"
  - "10.5281/zenodo.25538775"
  - "10.5281/zenodo.25703538"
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

> **Recalibration 1 in progress.** [Triage](notes/triage.md) authorized $J$ after the [first version](https://github.com/kolinhuang0427/open-conjectures/blob/f40d77b/drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md) was [refuted](REDTEAM.md). Revised drafting started 2027-01-01T02:28:49Z. The revised conjecture is unproved and awaits independent checks.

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

The numerical bound uses two positive integers $a,b$ with $2\le b\le a$. Think of $a$ as a row budget and $b$ as a number of possible parameter values per column. For an integer $u\ge0$ define
$$
 D_b(u)=u-\lceil u/b\rceil=\left\lfloor\frac{(b-1)u}{b}\right\rfloor,
 \qquad h_b(a)=\max\{r\ge0:D_b^{\circ r}(a)\ge1\},
$$
where $r$ is an integer and the zeroth iterate is the identity. Each positive step removes at least one row, so $1\le h_b(a)\le a-1$. In particular $h_b(b)=b-1$. For $r\ge0$ an integer put
$$
 T_r(b,k)=\max\{v\in\mathbb Z_{\ge0}: b^v\le(bk)^{2r}\}
         =2r+\lfloor r\log_b k^2\rfloor,
 \qquad T(b,k)=T_{b-1}(b,k).
$$
Use the following exact integer function for the conjecture.
$$
 J(m,k)=
 \max_{\substack{d\ge0,\ 2\le b_j\le a_j\ (1\le j\le d)\\
                  a_1\cdots a_d\le m}}
       \sum_{j=1}^d T_{h_{b_j}(a_j)}(b_j,k),
$$
where all choices are integers. The empty tuple gives zero. The maximum is finite since $d\le\lfloor\log_2 m\rfloor$ and all $a_j\le m$. Separating the first choice gives $J(1,k)=0$ and, for $m\ge2$,
$$
 J(m,k)=\max_{2\le b\le a\le m}
        \{T_{h_b(a)}(b,k)+J(\lfloor m/a\rfloor,k)\}.
$$

The function is nondecreasing in $m,k$. Concatenating tuples gives $J(m_1m_2,k)\ge J(m_1,k)+J(m_2,k)$, as required by multiplying examples on disjoint variables. Choosing $b=a=m$ gives $J(m,k)\ge T(m,k)$ for $m\ge2$. Since $\sum_j h_{b_j}(a_j)\le\sum_j(a_j-1)\le\prod_j a_j-1$, we have
$$
 J(m,k)\le 2(m-1)(1+\log_2 k),\qquad J(m,1)=2(m-1).
$$
The calibrations below explain the elimination rule $D_b$, and prove $J(m,k)=T(m,k)$ for $m\ge18$.

## Conjecture

For every field $K$, all integers $n,m,k\ge1$, every nonzero $F\in\mathcal C_{m,k}(K,n)$, and every $I\subseteq[n]$,
$$
 \boxed{\quad P_I\mid F\quad\Longrightarrow\quad |I|\le J(m,k).\quad}
$$
Equivalently, every monomial of inclusion-minimal support in any such nonzero $F$ has support size at most $J(m,k)$. For one direction, restricting to that support leaves a nonzero polynomial divisible by the corresponding $P_I$. For the other, any dividing set lies inside the support of every monomial.

## Context & Conditional Implications

### A hitting set for sums of products without a normalization promise

A hitting set is a set of input points on which each nonzero polynomial in the class has some nonzero evaluation. **Conditional theorem.** Assume the conjecture. Let $f\in K[x_1,\ldots,x_n]$ be a sum of at most $m$ scalar multiples of products of arbitrary ROPs. For each nonzero product, assume each variable occurs in at most $k$ distinct nonconstant irreducible factors over $K$, counted up to scalars, regardless of multiplicity. Suppose $\deg f\le D$ for a supplied integer $D\ge1$, allowing also $f=0$. There is an explicit hitting set of size at most
$$
 (nD+1)^{2h},\qquad h=1+\min\{n,J(m,k)\}.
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

Generate the list using at most $O(h n^2)$ field operations per point by direct evaluation, with at most $(nD+1)^{2h}$ oracle calls. Repetitions do no harm. Computing the capped integer $h$ needs polynomial time in $n$ and the bit lengths of $m,k$. If $2(m-1)\ge n$ take $h=n+1$. Otherwise $m\le n+1$ and one can tabulate all $h_b(a)$ with at most $m$ integer updates per pair $(a,b)$. The recursion over increasing row budgets uses integer powers of bit length $O(m\log(2mk))$ with direct division to obtain each $T_r$. Degree bound zero needs just one evaluation. For $n=1$ take $L_1=1$.

* For fixed $m,k$ the list size is polynomial in $n,D$. This includes $\sum_{a=1}^m c_a f_a^{e_a}$ for arbitrary ROPs $f_a$ and arbitrary positive exponents. Each variable occurs in at most one distinct irreducible factor per row by multilinearity of the base. Applying the theorem to differences with $2m$ terms gives a set of evaluations distinguishing unequal members of the original class.
* For fixed $m$, $J(m,k)=O_m(1+\log k)$. If each individual product has degree at most $D$, we may take $k=D$ and get $(nD+1)^{O_m(1+\log D)}$. This is quasipolynomial for $D$ polynomial in $n$. An output-degree promise alone does not justify taking $k=D$.
* Over $\mathbb F_q$ an extension of least positive degree $\ell$ with $q^\ell\ge nD+1$ suffices. If $\ell>1$ then $q^\ell<q(nD+1)<(nD+1)^2$. With an explicit base field and efficient enumeration, one may even enumerate monic degree-$\ell$ polynomials and trial-divide by monic polynomials of degrees up to $\lfloor\ell/2\rfloor$ until finding an irreducible one. Existence follows in the splitting field of $X^{q^\ell}-X$. Its $q^\ell$ distinct roots form a field, and elements of smaller degree lie among roots of $X^{q^d}-X$ for $1\le d\le\ell/2$ by the tower law. Their total count is at most $\sum_{d=1}^{\lfloor\ell/2\rfloor}q^d<q^\ell$. This construction costs polynomially many operations in $n,D$ for $\ell>1$. The oracle must support extension inputs. Base-field function values alone cannot distinguish $x^q-x$ from zero.
* Over $\mathbb Q$ consecutive integer grid elements $0,\ldots,nD$ give points of polynomial bit length. Each Lagrange term has a representation with numerator and denominator of $O(n\log(nD+1))$ bits and each coordinate sums at most $n+1$ such scaled terms. The theorem prices black-box evaluations as queries. It gives no bit bound on evaluating a circuit with huge intermediate constants, and its polynomial dependence on $D$ is in the numerical degree bound.

**Route to lower bounds.** This removes the multiplicity dependence from a restricted identity-testing problem in [#23](../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md). The next target is general arithmetic circuit identity testing (ACIT) over the integers with a bit-cost bound on the entire computation. Kabanets–Impagliazzo [KI, §4.1, Theorem 4.1] show that ACIT over $\mathbb Z$ in nondeterministic subexponential time would imply either $\mathsf{NEXP}\not\subseteq\mathsf P/\mathrm{poly}$ or the absence of polynomial-size arithmetic circuits over $\mathbb Q$ with divisions for the permanent. General circuits have no established conversion preserving the parameters required here, and their degrees can be exponential. The field-operation bound here leaves that general ACIT hypothesis open. Even the stated disjunction would leave a further lower-bound transfer to reach $\mathsf P\ne\mathsf{NP}$.

### An output-factor rank bound at a common point

**Conditional corollary.** Assume the conjecture. Let $H$ be a nonzero sum of at most $m$ scalar multiples of products of powers of affine linear forms in $N\ge1$ variables over $K$. Absorb constants and suppose each row uses at most $k$ distinct nonconstant forms up to scaling. Fix $p\in K^N$ at which all input forms are nonzero. Consider all affine linear factors of $H$ that vanish at $p$. Their rank, meaning the dimension over $K$ of their linear span as polynomials, is at most
$$
 \left\lfloor\frac{J(m,k+1)}{2}\right\rfloor .
$$
If the formal row degrees are equal, replace $k+1$ by $k$. The same assertion works over any extension containing the factors and point, by taking that extension as the field throughout.

Choose $r$ independent such factors and extend them to affine coordinates $y_1,\ldots,y_N$ vanishing at $p$. Each input form normalizes to $1+\sum_i a_i y_i$. Write $D$ for the largest row degree. Over $K(z)$ with $z$ transcendental introduce independent pairs $u_i,v_i$ and set
$$
 Z=1+\sum_i(zu_i+v_i),\qquad Y_i=u_iv_i,\qquad
 \widetilde H=Z^D H(Y_1/Z,\ldots,Y_N/Z).
$$
Each row of degree $d$ acquires $Z^{D-d}$ and replaces each normalized form by $Z+\sum_i a_iY_i$. These are valid factors, including $Z$ itself. Within a pair $zu+v+a uv$ is read-once, since for $a\ne0$ it equals $((z+a v)(1+a u)-z)/a$. Its pair coefficient $a$ differs from $z$ and cross-pair coefficients vanish. Thus only padding can add a distinct factor. Since $Z$ has constant 1 and the monomials in the $Y_i$ are distinct, the lowest nonzero homogeneous part of $H$, evaluated at the $Y_i$, is the lowest homogeneous part of $\widetilde H$. In particular $\widetilde H\ne0$. As $y_1\cdots y_r\mid H$, the polynomial $\widetilde H$ has at least $2r$ dividing variables. The conjecture now gives the bounds. This is a formal use of $z$ even for finite $K$.

For homogeneous input forms, the common point condition can also be tested for any chosen independent output forms by asking that their span contain no input form. Each input is then nonzero on their common kernel as a linear functional. A generic point of the kernel over a rational function extension avoids their finitely many zeros. The rank bound applies to that independent set. Without a common point the proof gives no bound on the rank of all output factors.

## Known Regimes & Calibrations

The following arguments are independent of the conjecture. For $m=1$ the nonzero summand has nonzero constant, giving $J(1,k)=0$. For $n\le J(m,k)$ or $\deg F\le J(m,k)$ the inequality is automatic. The bounds below use the original formal polynomials, including over finite fields.

### The formula at fan-in at least 18

We give an integer certificate for the small base of the following numerical argument. It does not depend on the polynomial conjecture.

Associate a sorted list of widths to each feasible tuple in $J$ by including $h_{b_j}(a_j)$ copies of $b_j$. Starting at $m$, applying the $D_b$ for these widths in sorted order leaves a positive integer. Indeed this holds in any order. Maintain one separate count for each $a_j$ and update that count when using its copy. The overall count stays at least the product of the separate counts by monotonicity and $D_b(xy)\ge yD_b(x)$ for nonnegative integers $x,y$.

For $m\ge18$ we claim that every nondecreasing list of widths in $[2,m]$ whose updates leave a positive count satisfies
$$
 \sum_{b\text{ in the list}}\frac{1}{\ln b}\le f(m),
 \qquad f(x)=\frac{x-1}{\ln x}.
$$
Each occurrence contributes to the sum. This suffices since the list length is at most $m-1$ and the score in $J$ is an integer bounded by twice the length plus $2\ln k$ times the displayed sum.

For $18\le m\le35$ put $B=8192$ and $q_b=\max\{v\in\mathbb Z_{\ge0}: b^v\le2^B\}$. Then $B\ln2/\ln b$ lies between $q_b$ and $q_b+1$. For fixed $m$ let $M(x,b)$ be the maximum sum of the upper integers $q_c+1$ over sorted lists using $b\le c\le m$ that leave a positive count from $x\ge1$. The value is zero for $x=1$ or $b>m$. Otherwise skipping or taking the smallest width gives
$$
 M(x,b)=\max\{M(x,b+1),\,q_b+1+M(D_b(x),b)\}.
$$
For a nonempty list starting below $m$ the lower integer estimate for $B\ln 2\cdot f(m)$ suffices. In increasing order of $m$, the integers
$$
 (m-1)q_m-\max_{2\le b<m}\{q_b+1+M(D_b(m),b)\}
$$
are $68,157,133,209,184,214,194,280,235,260,281,313,269,305,299,311,316,365$. These can be reproduced by the recurrence with $x$ increasing and $b$ decreasing. Lists starting at $m$ contain at most $m-1$ copies of $m$, as needed for all $m$.

For $m\ge36$ take a first entry $b<m$ and set $d=\lceil m/b\rceil$. The tail starts at $m-d\ge18$. Capping widths there at $m-d$ leaves the updates unchanged and can only increase the sum of reciprocal logarithms. By induction the tail contributes at most $f(m-d)$. Concavity of $f(x)=\int_0^1 x^t\,dt$ gives $f(m)-f(m-d)\ge d f'(m)$. We have $d\ln b\ge2\ln(m/2)$. For $b\ge m/2$ use $d\ge2$. For $2\le b\le m/2$ the lower bound $m(\ln b)/b$ takes its minimum at an endpoint, and $m\ln2/2\ge2\ln(m/2)$ by the value and derivative at and above 32. With $L=\ln m>3$,
$$
 2\ln(m/2) f'(m)=\frac{2(L-\ln2)(L-1+1/m)}{L^2}
 \ge\frac{2(L-3/4)(L-1)}{L^2}\ge1.
$$
Therefore $f(m)-f(m-d)\ge1/\ln b$, proving the claim. Thus $J(m,k)=T(m,k)$ for $m\ge18$.

### Small factors in characteristic zero

Let $w\ge1$ bound the number of variables in each valid factor. In characteristic zero [Maj, §1 Theorem 1 and §2 Corollary 5] give $|I|\le w(m-1)$. Indeed, each $Q^e$ is regular and nonzero at the origin and depends on at most $w$ variables. For at least two nonzero rows, the theorem preserves the nonvanishing of
$$
 c_1+\sum_{a=2}^{m'} c_aG_a/G_1
$$
on a coordinate slice through zero with at most $w$ times the transcendence degree of the ratios many free variables. That transcendence degree is at most $m'-1$. Since $G_1(0)=1$, the restricted $F$ is nonzero. Every dividing index must be free. A lone summand has nonzero constant. This proves the conjectured bound whenever $w(m-1)\le J(m,k)$, in particular for $w\le2$. There is no bound on $w$ from $k$ alone, since $1+\sum_i x_i$ is valid at $k=1$. The sharpness example of [Maj, §2] with $1\pm X$ and $1\pm Y$ for products of disjoint variable blocks lacks the required linear coefficients when the blocks have size greater than one.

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

### Deletions balanced by groups, with overlaps allowed

Suppose for each $j\in I$ the weights sum to zero separately in each class of rows sharing the same deleted product $(G_a)_{-j}$. The classes can vary with $j$. This condition implies $P_I\mid F$. For a nonzero $F$ under this additional condition,
$$
 |I|\le\lfloor\log_2 m\rfloor(2+2\lfloor\log_2 k\rfloor)\le J(m,k).
$$
The second inequality uses separate choices $a=b=2$ in the maximum.

Combine identical rows, discarding those with zero net weight. While at least two rows remain, pick two distinct products. Their nonzero difference has a monomial of inclusion-minimal support $S$. Restricting the difference to $S$ and using the two-product theorem gives $|S|\le2+2\lfloor\log_2 k\rfloor$. Partition all remaining rows by restriction to $S$ and retain a smallest nonempty class, containing at most half the rows. For any $j\in I$ outside $S$, equality after deleting $j$ implies equality on $S$. Thus each deletion class is retained in full or discarded in full, preserving the condition for every still-designated index after dropping $S$. This does not require the retained sum to stay nonzero. After at most $\lfloor\log_2 m\rfloor$ steps a single row remains, so no index can still be designated. This proves the bound.

### Affine families on disjoint variable blocks

Here is an unconditional case supporting the rule $T_{h_b(a)}(b,k)$. It allows different parameter choices across the columns, as in the counterexample below.

First suppose $b\ge2$ distinct normalized products of the allowed kind lie on an affine line $A+tB$ with distinct parameters $t$. Suppose $0\ne B$ has $r$ dividing variables. Then
$$
 r\le 2\log_b(bk).
$$
It suffices to consider $r\ge3$. Cancel the common gcd, normalized to have constant 1. Any factor common to two members, with the minimum of its two multiplicities, divides both $A$ and $B$ to that multiplicity by subtraction. Hence the resulting products are pairwise coprime. Upon deletion of any designated variable the products still coincide, since the cancelled divisor has nonzero constant. In particular at least one valid factor remains.

Use entropy in bits. Choose uniformly one of the $N$ distinct remaining factors. Let $X$ be its vector of linear and pair coefficients, which determines the factor as above, and $X_{-j}$ the vector with entries involving $j$ dropped. Write $L_j$ for the linear coefficient at $j$, $p_j=\Pr[L_j=0]$, and $t_j$ for the probability of a factor supported on $j$ alone. Each fibre of $X_{-j}$ corresponding to a nonconstant restriction has size $v\ge b$ by unique factorization and pairwise coprimality before deletion. At most one element of such a fibre omits $j$. The remaining possible fibre, over 1, consists of the singleton factors at $j$. Therefore $p_j\le1/b$ and
$$
 H(X\mid X_{-j})\ge(1-t_j)\log_2 b,\qquad
 H(L_j\mid X_{-j})\ge p_j(\log_2 b+1).
$$
For the second bound, if the fibre contains an element omitting $j$, the indicator of $L_j=0$ has entropy at least $(\log_2 b+1)/v$. Indeed multiplying its entropy by $v$ gives $\log_2 v+(v-1)\log_2(1+1/(v-1))\ge\log_2 b+1$ by the binomial theorem.

Order the linear entries first and then the pairs. In the chain rule for $H(X\mid X_{-j})$, retained entries contribute zero, and a dropped entry contributes at most its chain-rule term in $H(X)$. Each pair is dropped at most twice, each linear entry at most once. The extra $H(L_j\mid X_{-j})$ is at most the chain-rule term of $L_j$ since every preceding linear entry survives. Summing over the $r$ designated variables therefore costs at most $2H(X)=2\log_2 N$. Since $(r-1)\sum t_j\le\sum p_j$ by counting omitted variables, with $p=\min p_j$ we obtain
$$
 2\log_2 N\ge r\log_2 b+
 \left(1+\frac{r-2}{r-1}\log_2 b\right)\sum_j p_j
 \ge r\log_2 b+4p.
$$
At a minimizing variable $N(1-p)\le bk$. The chord bound $\log_2(1-p)\ge-2p$ for $0\le p\le1/2$ now gives $r\log_2 b\le 2\log_2(bk)$.

Next take $d$ disjoint blocks of variables. In block $j$ choose $b$ such products $A_j+tB_j$ and $r_j\ge1$ dividing variables of $B_j\ne0$. The products need only obey the same budget $k$, with parameters allowed to differ across blocks. Suppose
$$
 F=\sum_{i=1}^a w_i\prod_{j=1}^d(A_j+t_{ij}B_j)
$$
is nonzero and divisible by all the designated variables. Use $2\le b\le a$. The moments $\sum_i w_i\prod_{j\in S}t_{ij}$ vanish for every proper subset $S$ of blocks and are nonzero for the full set. Indeed $A_j(0)=1$ and $B_j(0)=0$, so the two polynomials in each block are independent. Their tensor products are independent because the blocks are disjoint. Deleting a designated variable kills $B_j$ and leaves $A_j$ nonzero, forcing all moments omitting $j$ to vanish.

With $u$ nonzero weights, choose a most frequent active value $t$ of column $j$. Drop that column and replace each $w_i$ by $w_i(t_{ij}-t)$. The new proper moments vanish and the top one is unchanged, by taking the difference of the two corresponding old moments. At most $D_b(u)$ weights survive. Iterating shows $d\le h_b(a)$, since the last moment must still be nonzero. Consequently
$$
 \sum_j r_j\le \lfloor2d\log_b(bk)\rfloor\le T_{h_b(a)}(b,k).
$$
The full sum is a nonzero scalar multiple of $\prod_j B_j$, so the argument can take all dividing variables in each block. This justifies a single choice in $J$ for this construction. Independent products of such examples motivate concatenation. A general additive identity after a deletion need not come from independent columns.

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
It extracts the coefficient of $t^{q-1}$ by the zero-th moment and the power sums in the cyclic multiplicative group. Thus $m=q$, $k=q^{s-1}$ and $2s(q-1)=T(q,k)$ variables divide a nonzero output. This attains $J$ for every $q\ge18$ by the formula above and also for $q=2,3$ directly from the recurrence. In particular $q=2$ and $s=1+\lfloor\log_2 k\rfloor$ attain the sharp two-product bound for every budget $k$.

For the prime-field ingredients see Kayal–Saxena [KS07, §2.1, Lemmas 2.3–2.4]. With their $m=s$, $x_j=Y_j$ and $y=Z$, the binary identity is $H_0+B+H_1=0$, also attributed to them in [SS, §2, p. 4]. In odd prime characteristic their display gives $\sum_t H_t=0$. The calculation here uses $q-1$ disjoint copies to obtain the nonzero top coefficient. For the additive subspace-polynomial recurrence in prime characteristic see also [PW, §9, p. 19]. No priority for these ingredients or examples is claimed.

For another sharp two-product example, work over $K(z)$ in any characteristic. Use $a\in\{0,1\}^s$ and group the $Q_a$ by the parity of the number of ones. The two products are unequal by unique factorization but agree after deleting either variable of any pair, by flipping that bit. This uses the even and odd lists of [SS, §3.3, Remark 17, p. 12] with the coordinate matchings alone. The proof works at every positive bit length.

There is also equality in the conditional estimate $\lfloor J(m,k)/2\rfloor$ for the rank of affine output factors through a point where all affine input factors are nonzero, for equal row degrees with $m=2$ and $k=2^{s-1}$. Replace $Z$ in these parity products by $1+w$ and the $Y_j$ by independent variables $y_j$. Every affine input is nonconstant and nonzero at the origin. Both products have degree $k$, their difference is nonzero by unique factorization, and each $y_j$ divides the difference by the same bit flip. These $s$ forms are independent and $J(2,k)=2s$.

**Five terms and the failed threshold.** The earlier version used the same maximum as $J$ but required $a_j=b_j$ throughout. Write $R_{\rm old}$ for that bound. This restriction allowed diagonal interpolation and products of independent examples. It missed a mixed choice of slopes within a five-term sum.

Use three disjoint copies of the construction for $q=3$. In $\mathbb F_3(z)$ form
$$
 \sum_{\epsilon,\delta\in\{1,-1\}}
 H^{(1)}_\epsilon H^{(2)}_\delta H^{(3)}_{\epsilon\delta}
 -H^{(1)}_0H^{(2)}_0H^{(3)}_0
 =B^{(1)}B^{(2)}B^{(3)} .
$$
For the four positive rows the product on any nonempty proper subset of the three slopes is $\epsilon$, $\delta$ or $\epsilon\delta$, each summing to zero. The empty and full products each sum to $4=1$ in this field, and the subtracted row cancels exactly the empty product. The right side is nonzero with $6s$ dividing variables. Every original exponent is one and the budget is $k=3^{s-1}$. After one designated deletion the five rows on the two other blocks have distinct slope pairs. Thus their cancellation does not satisfy the separate group condition above.

At $m=5$ the only two-entry possibility in the old maximum is $(2,2)$. For the new maximum $h_2(5)=2$, $h_3(5)=3$ via $5\mapsto3\mapsto2\mapsto1$, and $h_4(5)=3$, $h_5(5)=4$. For each fixed $b$, $h_b(a)$ is nondecreasing in $a$ by monotonicity of $D_b$, and the two-entry option is bounded by $T_2(2,k)$ using $2\lfloor x\rfloor\le\lfloor2x\rfloor$. Also $T_3(4,k)\le T_3(3,k)$ by monotonicity in the base of the logarithm. Hence
$$
 J(5,k)=\max\{T_2(2,k),T_3(3,k),T_4(5,k)\}.
$$
The comparisons use only integer powers.

| $s$ | $k$ | $T(2,k),T(3,k),T(4,k),T(5,k)$ | $R_{\rm old}(5,k)$ | $T_2(2,k),T_3(3,k),T_4(5,k)$ | $J(5,k)=6s$ |
| ---: | ---: | --- | ---: | --- | ---: |
| 5 | 81 | 14, 20, 25, 29 | 29 | 29, 30, 29 | 30 |
| 6 | 243 | 17, 24, 29, 35 | 35 | 35, 36, 35 | 36 |

Thus the earlier threshold is false at both budgets. These examples attain the revised threshold. They do not establish its optimality for other budgets.

**Two false simplifications.** The $q-1$ copy example at $q=3,s=2$ gives eight dividing variables at $(m,k)=(3,3)$, exceeding $2(m-1)+2\lfloor\log_2m\rfloor\lfloor\log_2 k\rfloor=6$. Also two disjoint $(2,8)$ examples with eight variables each multiply to a $(4,8)$ example with sixteen dividing variables. This exceeds $T(4,8)=15$ and attains $J(4,8)=16$. These examples use no repeated factors within a row. They do not force optimality at every intermediate parameter.

If one keeps irreducibility and constant 1 alone, $Q=1+x_1(1+\prod_{i=2}^n x_i)$ and $Q'=1+x_1$ are irreducible ROPs for $n\ge3$, since each is linear in $x_1$ with constant coefficient 1. Yet $Q-Q'=P_{[n]}$ with two terms and one factor per variable per row. The missing linear coefficients of $Q$ at $i>1$ violate the hypotheses.

## Barrier Analysis

* **Relativization.** Black-box access here means exact field evaluations of a polynomial with a specified representation. A free oracle in a formula need not factor into ROPs or respect coordinate restrictions. In particular an arbitrary oracle can vanish on the constructed finite set and be nonzero elsewhere. The proof uses formal identities, disjoint leaves and unique factorization, so it gives no relativizing separation of Boolean complexity classes.
* **Natural proofs.** Testing an identity from an evaluation oracle does not exhibit a dense, efficiently recognizable property of Boolean truth tables excluding all small Boolean circuits. In algebraic terms, a sufficiently large ambient coefficient space can contain nonzero forms annihilated by every evaluation in a small hitting set. The resulting linear equations hold on those exceptional forms, whereas the small-model inputs satisfy the implication that zero evaluations force the zero polynomial. No efficient equation vanishing on the entire general circuit class, or lower bound against that class, follows.
* **Algebrization.** Low-degree extensions of an oracle can have dense interactions between variables. A gate for such an extension need not have a read-once tree, and its commutators need not be products hit by $G$. The argument gives no invariance under adding algebraic oracles and no claimed escape from the algebrization barrier for general separations.
* **PIT-specific limits.** In a two-term cancellation, restrictions equate two products and allow unique factorization. With at least three terms the restricted products satisfy only an additive relation. Differentiating a product can create several summands per original term, and ordinary differentiation can erase a power in small characteristic. The proof of the implication only differentiates individual multilinear factors. It leaves precisely this cancellation problem for the conjecture. The output bound on seed degree does not control general circuit evaluation cost, and a general depth reduction can increase both the top fan-in and the number of distinct factors.

## Closest Published Relatives

* **[Internal #23](../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md).** Its read budget counts multiplicity. For $m\ge2$ it proposes at most $3m+2k-3$ dividing variables. The proposal here gives logarithmic growth in the distinct-factor bound for each fixed $m$, even for unbounded powers. The two numerical inequalities are incomparable on the common class. At $(m,k)=(3,3)$ they give 12 and 8 respectively. At $(1024,128)$ they give 3,325 and 3,478, since $\log_{1024}128=7/10$. The Rung 2 link is the generalization of the PIT consequence. These comparisons give no complete implication to #23.
* **[Maj, §§1–2] and [PW, §1 Theorem 1, §§5–6].** The former gives the small-factor case above. The latter uses a moving affine section for products of bounded-degree factors over arbitrary fields. Its theorem states a query count using a formal product-degree bound, but the survival map in §§5–6 is independent of that bound. An output degree bound can be used at the final grid step since only the degree after substituting the map into the output matters there. The section need not keep coordinate directions or pass through zero, and the maximum factor degree is a separate parameter. Even $2\prod_i(1+x_i)-1$ over $\mathbb Q$ is one valid degree-$n$ factor at $k=1$.
* **[KS07, §2.1] and [SS, §1.1 Theorem 5].** The first source supplies prime-field product identities for the examples above. The second bounds the rank of linear output factors of simple minimal nonzero depth-three circuits as a function of fan-in and degree. The conditional rank corollary counts output factors through a common point where all input forms are nonzero. It allows arbitrary multiplicities, does not require simplicity or minimality, and its bound is independent of the formal degree at fixed distinct count. No comparison for unrestricted rank is claimed.
* **[BGV, §§1.2, 5.2 and 6].** Theorems 1 and 2 hit two arbitrary products and three powers of ROPs. Theorem 5.6 gives a hardness transfer for three powers. Conjecture 6.1 asks for some monotone function of the number of powered, 0-justified ROPs. Here the factorwise normalization need not hold for every 0-justified ROP. Conversely the proposal treats many overlapping bases per row, with an explicit dependence on their distinct count. The two statements therefore address different parameter ranges. For the first question in their §6 the conditional bound here is quasipolynomial at fixed top fan-in and polynomial product degrees, and polynomial at fixed distinct-factor budget.
* **[SV, §7.1] and [MV, §5, Corollary 5.2].** These concern sums of ordinary or preprocessed ROPs. Replacing individual inputs by univariates does not model arbitrary powers of interacting factors. **[KS, §§1, 2.2, 7].** Theorems 1.1–1.2 address read-four formulas in characteristic zero or at least five. For nonzero sums, Lemma 7.13 gives the two-product comparison of at most $2k$ dividing variables when charging repeated factors.
* **[Kurt, §2, Lemma 1 and §3].** This preprint states a bound over any field on the number of dividing variables of a nonzero read-$t$ formula when every proper rooted subformula has nonzero constant. Its bound uses a height-$t$ exponential tower, and $t$ counts leaves per variable across the whole formula. For example, $(1+x)^e-1$ has $(m,k)=(2,1)$ here for every positive $e$, whereas any formula in that model needs at least $e$ reads by its degree in $x$. Thus the stated estimate gives no uniform bound in the multiplicity. The arguments here do not depend on that result.
* **[KST, §7.3, Theorem 7.11, Table 7].** Their ROP hit uses a common exponent $d$ with $d+1\ge(r-1)^2$ at fan-in $r$, in the stated sufficiently large characteristic regime. Here even the exponents within a row may differ. **[G, §1, Theorem 1.2].** Guo obtains polynomial-size hitting sets at constant top fan-in and constant bottom degree in characteristic zero. A single ROP here can have unbounded degree and depth.

## Direct Falsification Criterion

Exhibit one field, integers $n,m,k\ge1$, an explicit representation satisfying the factor tests and budgets, and a set $I\subseteq[n]$ with $|I|>J(m,k)$. Certify a nonzero coefficient of the full sum and show by formal polynomial identities that $F_{-i}=0$ for every $i\in I$. The integer recursion decides the strict threshold exactly. A witness may always be restricted to an inclusion-minimal support, so it suffices to find a nonzero $F$ with $n>J(m,k)$ divisible by $P_{[n]}$. Checking vanishing only as a function on a small field is insufficient.

## References

Numbering refers to the indicated report, preprint or journal edition.

* **[KS07]** Neeraj Kayal and Nitin Saxena, [Polynomial Identity Testing for Depth 3 Circuits](https://doi.org/10.1007/s00037-007-0226-9), *computational complexity* 16 (2007), 115–138, §2.1, Lemmas 2.3–2.4, pp. 119–121.
* **[Maj]** Filip Majchrzak, [Sharp Coordinate Slices for Products of Few-Variable Factors](https://doi.org/10.5281/zenodo.25538775), Zenodo preprint v1.0, 22 December 2026, §1 Theorem 1 p. 1 and §2 Corollary 5 p. 3.
* **[PW]** Qian Peng and Peiwei Wu, [Specializing products of bounded-degree polynomials over arbitrary fields](https://doi.org/10.5281/zenodo.25703538), Zenodo preprint v2.0.1, 28 December 2026, §1 Theorem 1 pp. 1–2, §§5–6 pp. 10–12 and §9 p. 19.
* **[SS]** Nitin Saxena and C. Seshadhri, [An Almost Optimal Rank Bound for Depth-3 Identities](https://arxiv.org/abs/0811.3161v1), arXiv:0811.3161v1, 19 November 2008, §1.1 Theorem 5 p. 3, §2 first display on p. 4 and attribution to [KS07] there, §3.3 Remark 17 p. 12.
* **[Kurt]** Muhammed Kurt, [Deterministic White-Box Identity Testing for Read-5 Arithmetic Formulas over the Rationals](https://doi.org/10.5281/zenodo.24785564), Zenodo preprint v1, 3 December 2026, §2, Lemma 1 and §3, pp. 1–4.
* **[SV]** Amir Shpilka and Ilya Volkovich, [Read-Once Polynomial Identity Testing](https://eccc.weizmann.ac.il/report/2010/011/download), ECCC TR10-011, Definition 2.2, §§5.3 and 7.1, Lemmas 5.10–5.13 and Theorems 7.1–7.2.
* **[MV]** Daniel Minahan and Ilya Volkovich, [Complete Derandomization of Identity Testing and Reconstruction of Read-Once Formulas](https://eccc.weizmann.ac.il/report/2016/171/download), ECCC TR16-171, §4 Theorem 4.2 and §5 Corollary 5.2.
* **[BGV]** Pranav Bisht, Nikhil Gupta and Ilya Volkovich, [Towards Identity Testing for Sums of Products of Read-Once and Multilinear Bounded-Read Formulae](https://eccc.weizmann.ac.il/report/2023/109/download), ECCC TR23-109, 21 July 2023. See §§1.2, 2.3, 2.4.1, 3.1, 5.2 and 6, especially Facts 2.20, 3.2, 3.9, Corollary 3.7 and Conjecture 6.1.
* **[KS]** Nimrod Kaplan and Amir Shpilka, [Polynomial Identity Testing for Read-4 Arithmetic Formulas](https://eccc.weizmann.ac.il/report/2026/076/download), ECCC TR26-076, Theorems 1.1–1.2, Definitions 2.1–2.2 and Lemma 7.13.
* **[KST]** Nimrod Kaplan, Amir Shpilka and Yann Tal, [PIT and Reconstruction for Sums of Powers](https://arxiv.org/abs/2611.07106v1), arXiv:2611.07106v1, §7.3, Theorem 7.11, Table 7.
* **[G]** Zeyu Guo, [Deterministic Depth-4 Polynomial Identity Testing I: Logarithmic Differentials and Residues](https://eccc.weizmann.ac.il/report/2026/377/download), ECCC TR26-377, 16 December 2026, §1, Theorem 1.2.
* **[KI]** Valentine Kabanets and Russell Impagliazzo, [Derandomizing Polynomial Identity Tests Means Proving Circuit Lower Bounds](https://www.cs.sfu.ca/~kabanets/papers/poly_derand.pdf), *Computational Complexity* 13 (2004), pp. 1–46, §2.4 Definition 2.19 and §4.1 Theorem 4.1, pp. 15 and 22.

This revised conjecture remains unproved and has not received external peer review.

## Research record

**First version, refuted.** The [original pitch](PITCH.md#gate-1-receipt), [boundary arguments](notes/boundary-review.md), [independent check](CHECK.md), [Gate 2 search](../../watch/GATE2-rof-distinct.md), [revision screen](../../watch/GATE2-rof-revision.md) and [supplementary source review](notes/revision-sources.md) document earlier work. The [pre-attack manuscript at f40d77b](https://github.com/kolinhuang0427/open-conjectures/blob/f40d77b/drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md) has SHA-256 beginning `ccc46766`. The [adversarial review](REDTEAM.md) and [witness check](notes/redteam-parity.py) disprove its bound. The earlier finite tests covered selected constructions and missed the five-row extraction in the calibrations. The refuted statement earned no adversarial survival or audit.

**Recalibration 1.** [Triage](notes/triage.md) authorized the revised function $J$. The [supplementary Gate 1 search](notes/21-gate1-supplement.md) records the 2027-01-01 screen at 02:25:14–02:27:07 UTC, including literal queries, internal comparisons, watch sources, Crossref and Semantic Scholar, and the limits of the search. I found no duplication or settlement within that screen. The [drafting ledger](notes/drafting-log.md) records the new drafting interval separately. The [owner’s integer checks](notes/22-owner-checks.md) and [output-rank calculations](notes/23-output-rank.md) are supplementary. The old verification and search receipts do not clear the new statement. Independent checking of the revised bound and citations, a new Gate 2, a full adversarial review, an independent audit, Gate 3 and the coordinator's final check are pending.

**Stop conditions.** Return any exact counterexample to triage. Stop this route if logarithmic growth at fixed top fan-in fails, a known result preempts the claim, or the formal shift fails with arbitrary powers. A further numerical change requires authorization and renewed checks. A correction to #23's calibration alone does not settle either statement.
