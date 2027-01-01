---
slug: non-relativizing-border-determinant-logjets-r2
title: "Logarithmic vanishing order for border determinants with prescribed coefficient ranks"
arena: non-relativizing
rung: Rung 2
status: redteaming
owner: scout_structural
updated: "2027-01-01T02:54:57Z"
recalibrations: 0
links_to:
  - non-relativizing-abp-logseries-ord0-r2
  - non-relativizing-depth3-logseries-ord0-r1
  - non-relativizing-vp-logseries-ord0-r3
label: null
verify_cmd: ".venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/verify.py"
identifiers: ["2609.34436", "TR26-035", "TR26-377", "2612.39306", "2305.09973", "2610.31922", "Cayley hyperdeterminant", "border determinantal complexity", "rank-one symbolic determinant", "read-once determinant", "logarithmic vanishing order", "coefficient ranks", "Shamsuddin", "border ABP", "Wronskian", "principal minor assignment", "TR26-217", "Bhardwaj", "Lakhani", "Mukhopadhyay", "Saptharishi", "Shastri", "Sinhababu", "Chatterjee", "Ghosh", "Gurjar", "Aravind", "Guo", "Lempers"]
---

# Logarithmic vanishing order for border determinants with prescribed coefficient ranks

**Unproved conjecture.** This is a Rung 2 proposal in non-relativizing structural bridges. The main consequence would be a specific polynomial-size rational hitting set for all commutative algebraic branching programs and their coefficient limits. The conjecture charges a variable by the number of free parameters in a matrix of its allowed rank. The leading constant is necessary even when every cap is one. In size two, a symmetry of the chosen logarithms can push the order above the projective dimension of the class. A concrete unresolved test is the closure for three-by-three pencils in five variables at full caps, where the linear vanishing conditions alone still leave ten free coefficients.

## Formal Definitions

Work over $\mathbb C$ with commuting indeterminates. Fix positive integers $n,m$ and a vector $r=(r_1,\ldots,r_n)\in\{0,\ldots,m\}^n$. Write $V_{n,m}=\mathbb C[x_1,\ldots,x_n]_{\le m}$, with coordinates the coefficients of **all** monomials of total degree at most $m$, including the constant monomial. Set
$$
\begin{aligned}
\mathcal D_{m,r}
&=\left\{\det\left(A_0+\sum_{i=1}^n x_i A_i\right):
 A_0,\ldots,A_n\in\mathbb C^{m\times m},\
 \operatorname{rank}(A_i)\le r_i\ \text{for }1\le i\le n\right\},\\
X_{m,r}&=\overline{\mathcal D_{m,r}}^{\mathrm{Zar}}\subseteq V_{n,m},\\
D_m(s)&=s(2m-s),\qquad B=B(m,r)=\sum_{i=1}^n D_m(r_i).
\end{aligned}
$$
Here $X_{m,r}$ is the common zero set of all polynomial equations in the coefficient coordinates that vanish on $\mathcal D_{m,r}$. The caps apply to the pencils **before taking closure**. There is no cap on $A_0$ and no bound on approximation order. This includes all limits of convergent coefficient vectors, by polynomial continuity. High-degree terms cannot be discarded in defining membership.

Column multilinearity gives total degree at most $m$. Each monomial of exponent greater than $r_i$ at $x_i$ vanishes, as selecting that many columns from $A_i$ gives dependence. These coefficient equations persist on $X_{m,r}$. Call $i$ active if $r_i>0$ and let $k$ be the number of active indices. In particular, inactive variables are absent. Active indices retain their given integer values.

Homogenization to degree $m$ sends $x^a$ to $x_0^{m-|a|}x^a$ and has inverse $x_0=1$. It is a linear isomorphism from $V_{n,m}$ to the homogeneous degree-$m$ space in $n+1$ variables, taking the closure to the closure of $\det(\sum_{i=0}^n x_i A_i)$ with the same caps. This holds also when the final polynomial drops degree.

Use the rational series
$$
P_i(t)=-\log(1-it)=\sum_{j\ge1}\frac{i^j t^j}{j},\qquad 1\le i\le n,
$$
where $i$ is an integer. Define the jet $J_j(f)=[t^j]f(P_1(t),\ldots,P_n(t))$ for $j\ge0$. Each $J_j$ is a linear functional on $V_{n,m}$. The order of a nonzero series is the least index of a nonzero coefficient. For $f\ne0$, its series $f(P)$ is nonzero. Indeed a polynomial relation between these analytic germs would survive continuation around the points $1/i$. A loop around just one such point translates that logarithm by a nonzero constant and fixes the others. Repetition gives vanishing on a Cartesian product of infinite sets at the base point. Successive univariate root bounds force the relation to be zero. The Taylor series and the analytic germs agree near zero.

## Conjecture

For **every** $n,m,r$ as above and **every** $0\ne f\in X_{m,r}$,
$$
\boxed{\displaystyle \operatorname{ord}_0 f(P_1,\ldots,P_n)\ \le\ \sum_{i=1}^n r_i(2m-r_i).}
$$
Equivalently $X_{m,r}\cap\bigcap_{j=0}^B\ker J_j=\{0\}$. Both endpoints occur in the test. Rank one costs $2m-1$ and a full cap costs $m^2$. If all caps are zero, the class consists of constants and the cutoff is zero.

## Context & Conditional Implications

The conjecture uses the curve of [#17](../../conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md), [#20](../../conjectures/non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md) and [#25](../../conjectures/non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md). Its new requirements are control of arbitrary coefficient limits and the separate rank charges. The following implications are conditional only on the displayed conjecture. None uses a conjectural bound from those entries.

### 1. A prescribed hitting set

For a degree promise $0\le d\le m$, take
$$
G_i(T)=\sum_{a=1}^B\frac{i^a T^a}{a},\qquad
\mathcal H_{m,r,d}=\{(G_1(j),\ldots,G_n(j)):j=0,\ldots,dB\}.
$$
Use $d=m$ without a sharper promise. A hitting set for a class is a list of points containing a nonzero evaluation of every nonzero member. Here $f(G)\equiv f(P)\pmod{T^{B+1}}$, using the same formal parameter. For $0\ne f\in X_{m,r}$ of degree at most $d$, the conjecture implies $f(G)\ne0$. It is a polynomial of degree at most $dB$. It cannot vanish at all $dB+1$ distinct arguments. For $dB=0$ the origin suffices, including the empty-sum convention for the $G_i$.

When $dB>0$ the coordinates have common denominator $B!$ and nonnegative numerators at most $B\cdot B!\,(ndB)^B$. Their bit lengths are $O(1+B\log(2+ndB^2))$. Integer powering, multiplication and addition produce the whole list in time polynomial in the numerical parameters $n,m$ since $B\le nm^2$. This gives deterministic black-box polynomial identity testing (PIT), counting exact zero tests on evaluations and bit operations to construct the queries. The size bound $m$ is given. No bit bound on an arbitrary complex oracle response is assumed.

For a rational input pencil, the evaluations also take polynomial bit time in the input length and $n,m$. Multiply the evaluated matrix by $B!$ times the product of the input denominators. Entries of this integer matrix have polynomial bit lengths. For entries of magnitude at most $H\ge1$, all minors are bounded by $m!H^m$ by expansion. Gaussian elimination with rational reduction has polynomial bit complexity, since each trailing entry after pivoting is a bordered pivot minor divided by the pivot minor, by block elimination. The unreduced numbers in a single update increase the reduced bit lengths by only a constant factor.

### 2. The main milestone, PIT for border algebraic branching programs

A commutative algebraic branching program (ABP) is a finite directed acyclic graph with distinct designated source $s$ and sink $t$ and affine-linear edge labels over $\mathbb C$. It computes the sum of the products of labels along directed paths from $s$ to $t$. Parallel labels can be added, an empty path set gives zero, and a single edge suffices for a constant. Size here counts vertices. For $v\ge2$ define the border class by taking the Zariski closure of outputs on at most $v$ vertices in $V_{n,v-1}$, the common degree bound from path lengths.

For a graph on $v'\le v$ vertices let $A$ be its adjacency matrix in topological order, with labels as entries. Then $A^{v'}=0$ and $\det(I-A)=1$. Its output is
$$
\left(\sum_{j=0}^{v'-1}A^j\right)_{s,t}
=(I-A)^{-1}_{s,t}
=(-1)^{s+t}\det (I-A)_{\widehat t,\widehat s}.
$$
The powers count paths by length. The cofactor deletes row $t$ and column $s$. Absorb the sign into a row and append an identity block to obtain a size $v-1$ affine pencil. If variable $x_i$ occurs on at most $e_i$ edges then its coefficient has rank at most $\min(v-1,e_i)$ since it is a sum of at most $e_i$ one-entry matrices. Padding preserves these ranks. One may instead bound the rank by the maximum matching size between rows and columns of the minor, joining a pair if that entry has a nonzero $x_i$ coefficient. Any nonzero subdeterminant of the coefficient matrix has at least one nonzero permutation term giving such a matching. For example, arbitrarily many occurrences in one row still cost at most a rank-one charge.

For common cap bounds on the approximants, inclusion of the exact images implies inclusion of their closures in the same coefficient space. No fixed graph or bound on its coefficients is needed. With unrestricted caps $r_i=v-1$ this gives
$$
\operatorname{ord}_0 f(P)\le n(v-1)^2,\qquad
|\mathcal H|\le dn(v-1)^2+1\le n(v-1)^3+1
$$
for every nonzero border ABP output of final degree at most $d\le v-1$. Thus the generator is polynomial time at every polynomial vertex bound, including for limits of families of polynomial-size ABPs (the border of VBP). For rational ABP input the same rational evaluation argument applies after forming the cofactor.

The exact unlayered corollary of #20 would give $nv^2d$ for path length at most $d\ge1$. On a layered product of length $d$ and width $w$, endpoint vectors can be incorporated into the first and last labels, using at most $2+(d-1)w$ vertices (a single affine form for $d=1$). Then #20's $nw^2d$ can be smaller than the new vertex estimate. Hence no implication between the two full order statements is asserted.

### 3. The remaining size loss for general circuits

For precision consider a division-free commutative circuit with at most $s\ge1$ nodes counting affine leaves and binary additions and multiplications. For $d\ge1$, put
$$
H=8s(d+1)^2,\qquad M=(d+1)(5H^2)^{\lfloor\log_2 d\rfloor}.
$$
The sum of its output terms of degrees zero through $d$ has an ABP on at most $M+1$ vertices. Here is a direct proof of this coarse balancing estimate, including nonhomogeneous inputs.

At every node compute the homogeneous parts of degrees $0,\ldots,d$. At a sum add corresponding parts. At a product use convolution for each degree $e$, absorbing the degree-zero parts into scalar weights on additions. Thus every remaining product multiplies two positive degrees. For a fixed original node and degree $e>0$ at most $2e+1$ new nodes suffice, allowing weighted binary sums. Together with constants this fits $H$. Attach the indicated degree even to a zero part. Zero leaves of higher degree may be retained.

Direct arcs from each positive-degree node to its inputs. From a weighted sum keep both arcs with their scalar weights. From a product keep only the arc to the larger-degree child $h$ (choose one in a tie), weighted by the polynomial $f_\ell$ of its other child. Write $f_u$ for the polynomial at node $u$, $a(u)$ for its degree label and $C(u,v)$ for the sum of products of weights of all retained paths from $u$ to $v$, including weight one for the empty path when $u=v$. Each nonzero path weight is homogeneous of degree $a(u)-a(v)$ by telescoping. In particular gaps zero and one give constants and linear forms, including zero.

We bound the number of leaves of an unshared binary formula for any gate of degree at most $D$ or path sum of nonnegative degree gap at most $D$. Affine forms are single leaves. We show that $T(D)=(5H^2)^{\lfloor\log_2 D\rfloor}$ suffices, with $T(1)=1$ by the preceding observations. For $D\ge2$ write $T'=T(\lfloor D/2\rfloor)$.

* For $1<a(u)\le D$, expand $f_u$ along retained arcs until the degree first drops to at most $\lfloor a(u)/2\rfloor$. The contributing terms are $C(u,g)f_\ell f_h$, one per reachable crossing product arc $g\to h$, with $\ell$ its other child. This expansion follows by substitution at sums and products, with any higher-degree zero leaf contributing zero. Both children have degree at most $\lfloor a(u)/2\rfloor$ and the prefix gap is also at most this value. Thus $3HT'$ leaves suffice.
* For a path sum of gap $\delta>1$ up to $D$, cut each path at the unique first drop from above $\lfloor(a(u)+a(v))/2\rfloor$ to at most that value. The terms are $C(u,g)f_\ell C(h,v)$. Only arcs on paths to $v$ matter. Both path gaps are at most $\lfloor\delta/2\rfloor$. The arc weight has degree at most $\delta$, so the **gate** bound just proved applies even if its degree equals $\delta$. There are at most $H$ crossing arcs. Thus $H(2+3H)T'\le5H^2T'$ leaves suffice.

An empty sum is a zero leaf. This completes the induction since $5H^2T^\prime=T(D)$ for $D\ge2$. Sum the $d+1$ output parts. A formula of $L$ leaves gives an ABP on at most $L+1$ vertices by using a single edge at a leaf, placing graphs in series at a product and in parallel with common endpoints at a sum. This proves the claimed bound.

Taking closures of these truncated outputs gives the same ABP inclusion in $V_{n,M}$. In particular any limit of degree at most $d$ of unrestricted circuit outputs of size at most $s$ belongs to that closure. Indeed the unrestricted outputs have degree at most $2^s$, and projection onto degrees through $d$ is a fixed linear map fixing the limit. A linear map sends the closure of any set into the closure of its image, since polynomial equations pull back to polynomial equations. This proves the inclusion for **projected circuits**. The conjecture itself takes no projection of a determinant.

It follows that such general circuit outputs and limits have a rational hitting set of at most $dnM^2+1$ points with construction time $(n+s+d)^{O(\log(d+1))}$. This is a quasipolynomial guarantee when $s,d$ are polynomially bounded. A polynomial bound for the general circuit target of #25 would remove the size loss. There is no such removal here.

### 4. A quantitative lower bound and its coefficient cost

For each integer $n\ge2$ let
$$
q=2^n,\quad m=\left\lfloor\sqrt{(q-2)/n}\right\rfloor,\quad L=nm^2.
$$
Here $m\ge1$ since $2^n\ge n+2$, and $L+1<q$. Take the $(L+1)\times q$ rational matrix of jets $J_0,\ldots,J_L$ on all squarefree monomials $x_S=\prod_{i\in S}x_i$, in increasing order of $\sum_{i\in S}2^{i-1}$. In reduced row echelon form set the first free variable to one and every other free variable to zero, solve for the pivots and multiply by the least common denominator. Let $F_n$ have this coefficient vector. It is nonzero, multilinear and has order greater than $L$.

The conjecture excludes $F_n$ from the full-cap border determinant class of size $m$, since every member has degree at most $m$ and every nonzero one has order at most $L$. Thus its border determinantal complexity exceeds $m$ and its border ABP vertex complexity exceeds $m+1$. These complexities are the least positive pencil size and the least vertex count in their respective border models. Pad smaller pencils by identity and embed coefficient spaces of different degrees by zero extension. The embedding of any such space is a closed linear subspace of the larger one, so closure there gives the same border notion. The minima exist because any polynomial is a finite sum of monomials and therefore has an ABP and a pencil. By the circuit conversion with $d=n$, even general circuit approximants must have $M>m$. As $\log m=\frac12(n\log 2-\log n)+O(1)$ and $\log M=O((\log n)(\log s+\log n))$, this gives $s=2^{\Omega(n/\log n)}$ as a lower bound on their sizes for large $n$.

To specify the cost, multiply the jet matrix by $D_0=(L!)^n$. The resulting integer entries have magnitude at most
$$
H_0=D_0 (L+1)^n n^L .
$$
Each product of at most $n$ truncated logarithms has at most $(L+1)^n$ summands per coefficient, each denominator dividing $D_0$ and total index sum at most $L$ for retained terms. Scale each factor by $L!$, multiply modulo $t^{L+1}$ and include the unused factors of $L!$ to reach scale $D_0$. This takes $O(qn(L+1)^2)$ integer operations by naive convolution. Nonnegative summands bound intermediate bit sizes by $O(1+\log H_0)$.

If the first dependent column is numbered $a+1$ starting from one, then $1\le a\le L+1$. Take $a$ rows independent on the preceding columns. Signed maximal minors on this prefix of $a+1$ columns give its unique relation up to scaling, valid on all rows by rank. It extends by zeros. Dividing by the common gcd and making the last participating coefficient positive yields exactly the integer vector specified above, since clearing by the least common denominator produces a primitive vector. Its entries have magnitude at most $a!H_0^a$. A signed representation thus needs at most
$$
2+\left\lceil(L+1)\left[\log_2(L+1)+n L\log_2 L+n\log_2(L+1)+L\log_2 n\right]\right\rceil
$$
bits per coefficient. This is $O(n^2 4^n)$. Computing the pivots and minors uses polynomially many operations in $q$, on bit sizes polynomial in $q$ by the earlier minor bound. The **whole coefficient table** is constructible in $2^{O(n)}$ bit time. The construction gives no polynomial-time coefficient algorithm in $n$ and establishes no membership in VNP.

## Known Regimes & Calibrations

### Elementary regimes

A nonzero affine form on $k$ active variables has order at most $k$. After the constant term, use rows $j=1,\ldots,k$ of the matrix $i^j/j$ on the active indices. It is invertible by the Vandermonde determinant and the indices are distinct and nonzero. This proves the claim at $m=1$, with equality at $k=0$ for nonzero constants. For $k>0$, set the constant term to zero and null the first $k-1$ positive orders with a nonzero vector of linear coefficients. This achieves equality. A product of at most $m$ nonzero affine forms in the active variables has order at most $mk\le B$ by addition of orders. For one active variable a polynomial of individual degree at most $r_i$ has order at most $r_i$, since $P_i$ starts in degree one.

Here is another unconditional regime. Take two active variables with at least one cap one. Write $x=P_a(t)$ for the other variable, $y=P_b(t)$ for the capped one, and $\beta=b/a$. In this invertible local parameter,
$$
y=g(x)=-\log(1-\beta+\beta e^{-x}),\qquad
g'(x)=\frac{\beta}{(1-\beta)e^x+\beta}.
$$
The polynomial is $A(x)y+C(x)$. If $A=0$ the order is at most $m$. Otherwise put $p=\operatorname{ord}_0 A$. If $x^p$ does not divide $C$, the order is below $p$. In the remaining case divide out $x^p$, reusing $A,C$ and putting $d=m-p\ge1$. Now $A(0)\ne0$, $\deg A\le d-1$, $\deg C\le d$. For $R=-C/A$ and $N=C A'-A C'$, the order of $g'-R'$ equals that of
$$
\beta A^2-\bigl((1-\beta)e^x+\beta\bigr)N.
$$
This is nonzero because $1-\beta\ne0$ and $e^x$ cannot be rational, by growth on the positive real axis. It is a polynomial plus $e^x$ times a polynomial, both polynomial degrees at most $2d-2$. Hence it satisfies the constant-coefficient equation with operator $\partial^{2d-1}(\partial-1)^{2d-1}$, $\partial=d/dx$. Its order is at most $4d-3$ since this monic equation determines all higher derivatives from the first $4d-2$. Returning to $g-R$ and restoring $x^p$ bounds the original order by $p+4d-2\le4m-2\le B$.

### Why the leading constant cannot decrease

The determinant image is the polynomial image of an affine parameter space by writing $A_i=U_iV_i$ with inner dimension $r_i$, using the zero matrix for a zero cap. This represents every allowed matrix. Its closure is irreducible because an affine space cannot be covered by two proper algebraic subsets and polynomial maps are continuous in the Zariski topology. The image and closure are cones by scaling a common row. The vanishing ideal of a cone is homogeneous by extracting powers of this scalar. We measure its dimension by the transcendence degree of its coordinate field, and projective dimension by subtracting one for the freely varying scale. Here the cone contains the constant one.

Let $D$ be the projective dimension of $X_{m,r}$. Then
$$
D\le B,\qquad
D=B-m^2+1\quad\text{if }k\ge m^2-1.
$$
To obtain the upper bound use the dense parameter locus where $A_0$ is invertible. Normalize to $A_0=I$ by left multiplication, preserving each rank and changing only the output scale. This computes the projective image dimension on the dense chart where the constant coefficient is one, even though high-order points may lie outside it. For each positive cap $s$, the chart with an invertible leading $s$-by-$s$ block fixes the opposite block by the Schur complement, leaving $D_m(s)$ entries free. The chart is dense by the outer-factor parametrization. These charts give $B$ independent parameters in the normalized map. Conversely a scalar multiple of any normalized output is attainable by scaling a common row, so the normalized image indeed measures the dimension modulo this one scale.

For the equality, the homogenized linear map $L(x)=x_0 I+\sum_i x_i A_i$ generically spans $M_m(\mathbb C)$ once $k\ge m^2-1$. Use distinct active positions for all matrix units except $E_{mm}$, with $I$ completing a basis. The spanning condition is open and therefore meets the dense rank charts. On these charts the parameter coordinates themselves are matrix entries, so a tangent vector is determined by the variations of the matrices. A tangent variation $T(x)=\sum_i x_i\dot A_i$ in the kernel of the coefficient differential satisfies
$$
\operatorname{tr}(\operatorname{adj}(L(x))T(x))=0
\qquad\text{for all }x .
$$
Replace $x$ by $x+y$ for $y\in\ker L$. Subtraction gives $\operatorname{tr}(\operatorname{adj}(M)T(y))=0$ for all $M$. Invertible $M$ suffice by dividing by $\det M$, since invertible matrices span and the trace pairing is nondegenerate. Thus $T=S\circ L$ for a linear map on matrices with $S(I)=0$.

At $M=I+tZ$ expand its inverse. We get $\operatorname{tr}(Z^j S(Z))=0$ for every $j$. Polarizing $j=1$ gives skew adjointness for the trace pairing. Taking the linear term at $Z+sY$ for $j=2$ then gives
$$
S(Z^2)=Z S(Z)+S(Z)Z
$$
by varying $Y$. This forces $S$ to be a commutator, as follows. For $e_i=E_{ii}$, the square identity confines $S(e_i)$ to row and column $i$ with diagonal zero. Since $\sum_i S(e_i)=0$, subtracting $[C,\cdot]$ for $C_{ij}=S(e_j)_{ij}$ off diagonal and zero diagonal kills all $S(e_i)$. For the residual map, polarize the square identity with $E_{ij}$ and each of $e_i,e_j$. For $i\ne j$ this confines $S(E_{ij})$ to $E_{ij},E_{ji}$. The square of $E_{ij}$ is zero, killing the second coefficient. Write $S(E_{ij})=c_{ij}E_{ij}$. Polarizing with $E_{ij},E_{ji}$ and with $E_{ij},E_{jl}$ for distinct indices gives $c_{ji}=-c_{ij}$ and $c_{il}=c_{ij}+c_{jl}$. Hence $c_{ij}=d_i-d_j$ with $d_1=0,d_i=c_{i1}$ for $i>1$. This is a diagonal commutator, including the vacuous cases of few indices.

Conversely simultaneous conjugation preserves every rank and the determinant. Its commutator directions have dimension $m^2-1$ since only scalars commute with a spanning tuple. Thus the generic differential rank is $B-m^2+1$. For a rational parametrization in characteristic zero the generic Jacobian rank equals the transcendence degree of its output functions. Indeed extend a maximal independent subcollection of outputs to a transcendence basis of the parameter field. Differentiating minimal polynomials expresses all parameter differentials in the span of this basis's differentials, using separability. The lists have the same length, proving independence. Every other output differential is in the span of the original subcollection by the same argument. The coordinate field of the image closure is the field generated by the outputs, since the equations of the closure are precisely the relations among them. This proves the dimension formula.

Finally, on an irreducible closed cone with graded coordinate ring $R$ generated in degree one, if $a$ linear forms vanish simultaneously only at the origin, the Nullstellensatz puts a power of each coordinate in their ideal. Thus every high enough homogeneous piece of $R$ is the sum of products of those linear forms with the preceding piece. Induction makes $R$ a finite module over the subalgebra generated by the forms. Its fraction field therefore has transcendence degree at most $a$. Applying the contrapositive with $a=D$ and jets $0,\ldots,D-1$ gives a nonzero member of order at least $D$, with the empty list allowed. For each fixed $m$ and each fixed positive uniform cap, taking $n\to\infty$ rules out **every uniform factor strictly below one** multiplying $B$.

### Quadratic reflection can beat dimension

For $m=2$ the homogeneous class consists exactly of quadrics in the active variables and $x_0$ of symmetric rank at most four with $x_i^2$ absent at each cap one. A determinant is a difference of products of two linear forms. Conversely diagonalize a rank-at-most-four form over $\mathbb C$ and pair its squares into two such products, allowing zeros. The coefficient of $x_i^2$ equals $\det A_i$, which realizes the cap automatically. These conditions are closed, so the entire border class has exact representations.

Take all caps two and $n\ge3$. Put $P_0=0$ and
$$
\rho(t)=-\frac{t}{1-nt},\qquad z=\frac{t}{1-nt/2}.
$$
Then $P_i(\rho(t))=P_{n-i}(t)-P_n(t)$ by substitution, and $\rho$ negates $z$. This is a change of local coordinate preserving order. The corresponding involution on linear forms fixes $x_0$, negates $x_n$ and interchanges $x_i-x_n/2$ with $x_{n-i}-x_n/2$ for $1\le i<n$. The eigenspaces have dimensions $a=1+\lceil(n-1)/2\rceil$ and $b=1+\lfloor(n-1)/2\rfloor$, both at least two.

Sum a rank-at-most-two quadratic on each eigenspace. This invariant family is a closed irreducible cone of dimension $(2a-1)+(2b-1)=2n$. Indeed each symmetric rank-two cone in $s$ coordinates is parametrized by products of linear forms, and the dense invertible leading two-by-two block leaves $3+2(s-2)$ parameters by the symmetric Schur complement. The sum is direct in disjoint coordinates. Its members have rank at most four. All odd coefficients in $z$ vanish. Imposing the first $2n-1$ even coefficients leaves a nonzero point by the cone argument. Thus order at least $4n-2=B-2$ is forced, one higher than the projective dimension of the full class.

The same lower bound $B-2$ holds for some mixed profiles. Take $k\ge3$ active indices with largest $q$ of cap two. Suppose the others are pairs $i,q-i$ of equal caps, with an optional midpoint $q/2$ of cap two. In the formulas above replace $n$ in the change of variable by $q$, and count eigenspace dimensions using $k$ in place of $n$. The forms $x_0,x_q$ supply one dimension of each sign. Each genuine pair also supplies one of each sign and the possible midpoint adds one positive dimension. In particular both dimensions are at least two. For an invariant quadric the coefficients of $x_i^2,x_{q-i}^2$ agree by reflection, so it takes just one linear equation per cap-one pair to make both absent. With $p$ such pairs, impose those $p$ equations and the first $2k-1-p$ even jets on the dimension-$2k$ cone. This leaves a nonzero point of order at least $4k-2-2p=B-2$.

One cannot freely impose this symmetry on arbitrary profiles. On a pencil, reflection replaces the coefficient at $x_n$ by $-\sum_{i=1}^n A_i$, possibly exceeding its cap. For instance with $m=n=2$ and caps one, reflection sends $(1+x_1)(1+x_2)$ to $(1+x_1-x_2)(1-x_2)$, which has a forbidden $x_2^2$ term. Even at full caps averaging need not preserve size. For $n=5$ choose bases $e_i,o_i$ of the two three-dimensional eigenspaces. The rank-three quadratic $\sum_{i=1}^3(e_i+o_i)^2$ averages with its reflection to $\sum_{i=1}^3(e_i^2+o_i^2)$ of rank six. Its odd projection $2\sum_{i=1}^3 e_i o_i$ also has rank six.

For example, at $(m,r)=(2,(1,1,2))$ the polynomial
$$
450(x_1+x_2-x_3)-837x_1x_2+864x_1x_3-27x_2x_3+16x_3^2
$$
belongs to the class by the rank criterion in four homogeneous coordinates. More explicitly it is the determinant
$$
\det\begin{pmatrix}
 -837x_1+450-27x_3& x_3-c \\
 (368/31)(x_3+c)& x_2-(450+864x_3)/837
\end{pmatrix},
\qquad c^2=1875/92 .
$$
Indeed the product of the off-diagonal entries is $(368x_3^2-7500)/31$, and $x_1,x_2$ appear once each. Using $J_a(x_i x_j)=\sum_{v=1}^{a-1}i^v j^{a-v}/(v(a-v))$ for $a\ge1$ gives $369t^8/35+O(t^9)$ after substitution. The order eight exceeds the projective dimension seven. Here $B=10$.

### An unconditional estimate from local derivative ranks

Let $V_f$ be the span of all partial derivatives of $f$, including $f$ itself, and put $R=\dim V_f$. Use $D_i=\partial/\partial x_i$ on $V_f$, and $D_\infty=\sum_i D_i$. For a nilpotent operator $D$ on this space put
$$
b_j(D)=\dim D^j V_f-\dim D^{j+1} V_f,\qquad
c(D)=\frac{R^2-\sum_{j\ge0} b_j(D)^2}{2}.
$$
Then for **every** nonzero polynomial,
$$
\operatorname{ord}_0 f(P)\le
\sum_i c(D_i)+c(D_\infty)-(R-1)^2.
$$

To prove this, substitute the logarithms in a basis of $V_f$ containing $f$. The functions are independent by algebraic independence of the logarithms. Their ordinary Wronskian $W_t$, the determinant with rows of derivatives of orders $0,\ldots,R-1$, is nonzero. Eliminating leading terms gives distinct initial orders. The leading determinant is then a Vandermonde in these orders times nonzero coefficients, since successive falling factorials are monic polynomials of successive degrees. The Wronskian is rational with finite poles only at the active logarithmic poles. Indeed compute it with formal logarithm symbols and derivatives $P_i'=i/(1-it)$. Additive shifts of the symbols commute with differentiation and act on the basis by exponentials of nilpotent partial derivatives, of determinant one. Translation invariance removes all dependence on the symbols.

At a finite active pole use the local coordinate $z=t-1/i$. One logarithm equals $-\log z$ plus an analytic germ, and the others are analytic. At infinity use $z=1/t$, where all logarithms equal $\log z$ plus analytic germs. Thus the substituted functions are polynomials in $\ell=\log z$ with analytic coefficients in $z$. This representation is injective by continuation and independence. The operator $\partial_\ell$ acts as $-D_i$ or $D_\infty$ respectively. Write $D$ for that operator, ignoring sign.

Filter $V_f$ by the subspaces $V_{\ge q}$ for which every analytic coefficient is divisible by $z^q$. For $q\ge1$ the quotient $V_f/V_{\ge q}$ embeds by coefficients into $q$ copies of $\mathbb C[\ell]$ with operator $\partial_\ell$. Thus on this quotient the kernel of $D$ has dimension at most $q$. This is also the dimension of the cokernel. Each subsequent difference of image dimensions on the quotient is bounded by this first one, by the surjections from the $j$th image modulo the next image to the corresponding space for $j+1$. Each difference is also at most $b_j(D)$ by projection from $V_f$. Subtracting their sum from $R$ gives
$$
\dim V_{\ge q}\ge \sum_j \max\{0,b_j(D)-q\},
\qquad
\sum_{q\ge1}\dim V_{\ge q}\ge\sum_j\binom{b_j(D)}2.
$$
The filtration eventually vanishes by finite dimension and zero intersection. In a basis adapted to the filtration, the sum of the initial orders in $z$ is the sum on the left. Each differentiation lowers this order by at most one, even with logarithms. Thus the Wronskian in the local coordinate has pole order at most
$$
\binom R2-\sum_j\binom{b_j(D)}2=c(D).
$$

At infinity, triangular row change gives $W_z=(dt/dz)^{\binom R2}W_t(1/z)$ up to a nonzero basis scalar. Thus $W_t$ has order at infinity at least $R(R-1)-c(D_\infty)$. Sum the orders of this nonzero rational function and use $\operatorname{ord}_0 W_t\ge \operatorname{ord}_0 f(P)-(R-1)$ by expansion along the $f$ column. This proves the estimate.

Since $D_i^{r_i+1}=0$ for the capped class and the $b_j$ sum to $R$, Cauchy–Schwarz gives $c(D_i)\le r_i R^2/(2(r_i+1))$. Also $c(D_\infty)\le\binom R2\le(R-1)^2$. This proves the conjecture whenever
$$
R^2\le 2(r_i+1)(2m-r_i)\qquad\text{at each active index }i.
$$

For a quadratic, let $h\ge1$ be the rank of the degree-two part in the affine variables. Then $R=h+2$ by taking $f$, the linear parts of its first derivatives and the constants. The derivative in any direction has rank at most two on this space, as its image lies in the span of one affine form and one. Its square has rank zero or one. When the square is zero the cost is at most $2h$, since for rank $a\le2$ and square zero it equals $a(R-a)$. When it is nonzero the successive differences are $h,1,1$, giving $2h+1$. With $m=2$ and $b$ caps two we obtain
$$
\operatorname{ord}_0 f(P)\le 2hk+b-h^2,\qquad B=3k+b .
$$
This suffices for $k\le3$ by $2hk-h^2\le k^2$, and for rank one at every $k$. At full caps with $h=4$ it gives $9k-16$, leaving a growing gap to $4k$.

For a pencil all partial derivatives lie in the span of all minors, by column expansion. Thus $R\le\sum_j\binom mj^2=\binom{2m}m$ also on limits, since the matrix of derivative coefficients has entries linear in $f$. The derivative-space result [arXiv:2609.34436v2, §4, Theorem 4.1](https://arxiv.org/abs/2609.34436v2), with $t$ and the variables negated, yields order less than $nR^2+R$. On a diagonal rank-one-coefficient pencil computing $x_1\cdots x_m$ the squarefree derivatives already give $R=2^m$. Each $D_i$ is square zero of rank $2^{m-1}$, so even the local cost at each active pole is $4^{m-1}$. The actual order is $m$. The conjectured charges would bypass this exponential loss.

### Reproducible finite checks

These are author computations, pending independent checking. They are restricted to the stated profiles. In each test an affirmative rank certificate excludes complex counterexamples in that regime. A failed rank test alone would be inconclusive.

Use the prime $p=65537$ (trial division through 256 suffices). The kernel dimensions and coefficient ranks reported here are modular unless otherwise stated. For cutoff $C$ list the degree-$m$ monomials in $x_0,\ldots,x_n$ with exponent of $x_i$ at most $r_i$ for $i>0$. Form their jet columns through $C$ by multiplying $P_i=\sum_{j=1}^C i^jt^j/j\bmod t^{C+1}$ and setting $x_0=1$. All cutoffs used below are smaller than $p$. If there are additional linear constraints on monomial coefficients, append them to the rows. Reduce modulo $p$ and express the kernel by its free coordinates $u_1,\ldots,u_h$. For lifting, retain any maximal independent row subset and corresponding pivot columns modulo $p$. The pivot minor is a unit at $p$. Solving the retained rows rationally gives a kernel containing the true kernel and a basis reducing to the modular one.

Any necessary homogeneous equations restricted to this basis can be tested by coefficient rank. For degree $D$, multiply the equations to that degree by all monomials of the required complementary degrees. If the resulting forms span the $\binom{h+D-1}{D}$ monomials modulo $p$, a corresponding minor is nonzero over $\mathbb Q$, forcing every $u_i^D$ to vanish on any complex candidate. Rank can also be certified by evaluating the rows at points $(1,b_2,\ldots,b_h)$ with the $b_i$ nonnegative integers of sum at most $D$. Evaluation cannot increase row rank.

**Quadratics.** With $m=2$, all caps two and cutoff $4n-2$, take all fifth minors of the symmetric Hessian in $x_0,\ldots,x_n$. The following ranks are in degree five, with an empty test for zero kernel.

| $n$ | Kernel dimension | Rank of fifth minors | Exact maximum order |
| ---: | ---: | ---: | ---: |
| 3 | 0 | 0 | 10 |
| 4 | 1 | 1 | 14 |
| 5 | 2 | 6 | 18 |
| 6 | 5 | 126 | 22 |

The maxima combine this exclusion through the cutoff with the reflection lower bound. In particular a hypothetical replacement by the projective dimension would fail even at full caps.

**Cubics with four ones.** Fix $m=3,n=5$. Choose four positions of cap one and the remaining cap two or three. In all ten profiles the cutoff $B$ gives a two-dimensional kernel. For a cap-one variable, the derivative of the homogeneous cubic with respect to it is independent of that variable and has symmetric rank at most four. Indeed if the coefficient matrix has rank one, put it at $E_{11}$ by fixed row and column changes, so the derivative is a scaled complementary size-two determinant. If the coefficient is zero the derivative vanishes. The fifth minor condition is closed. For each of the four derivatives take the determinant of its five-by-five Hessian on the remaining variables including $x_0$. Multiplying these quintics by all degree-four monomials in the two free coordinates gives rank ten in degree nine in every profile, excluding violations.

**Cubics with two ones and a missing mixed term.** Keep $m=3,n=5$, choose two cap-one variables $x,y$, and give each other variable cap two or three. Let $z$ consist of the four other homogeneous coordinates including $x_0$. Write
$$
F=xyL(z)+xQ(z)+yR(z)+S(z).
$$
In all 80 profiles a violation would require **$L\ne0$**. Here is the argument, including the boundary issue.

If $L=0$ and $Q,R$ are irreducible quadrics, a member of the closure must have $Q,R$ zero on some common two-dimensional vector subspace. To prove this, first use generic pencils, where the two rank-one matrices have independent pairs of left and right vectors. By row and column changes, up to scale the form is
$$
\det\begin{pmatrix}x+a&b&c\\ d&y+e&f\\ g&h&l\end{pmatrix}
$$
with the other letters linear in $z$. Then $L=l$, $Q=el-fh$, $R=al-cg$ and
$$
QR-LS=(bl-ch)(dl-fg).
$$
Thus $QR-LS$ is proportional to a product of nonzero quadrics $UV$, and there are two-planes killing $U,Q$ and $U,R$, respectively. For $U=bl-ch$ use the equations $l=h=0$ and $l=c=0$. These generic conditions hold on a dense set of the outer-factor parameters. Indeed independent vector pairs can be completed to bases on open charts by adjoining fixed standard vectors. In these bases the nonvanishing of $U,V$ is open and attainable using just the arbitrary coefficients of $x_0$ in $b,d,l$, with $c=f=g=h=0$.

Existence of such projective quadrics and planes is closed, interpreting proportionality by two-row minors so the zero quartic is allowed. Encode each plane by the column span of a projective nonzero skew four-by-four matrix of rank at most two. These matrices have rank two, and any plane with basis $a,b$ occurs via $ab^\top-ba^\top$. Test each polar form on all column pairs. The equations are homogeneous separately in each auxiliary block. For fixed coefficients with no projective solution, every affine common zero has an entire block zero. The Nullstellensatz puts a power of each product of one coordinate per block in the ideal. By the pigeonhole principle in each block, every monomial of sufficiently high common multidegree belongs to the ideal. Full spanning at that multidegree by monomial multiples is an open rank condition, still excluding projective solutions. This proves closedness.

Now $L=0$ implies the nonzero product $QR$ is proportional to $UV$. By unique factorization $U$ is proportional to $Q$ or $R$, proving common vanishing on one of the two planes. In a basis starting with that plane the Hessian pencil $H_Q+sH_R$ has zero leading two-by-two block. Its determinant is a square since the matrix is symmetric with two equal block sizes.

At cutoff $B$ the jet kernel in these profiles has dimension six, reduced to two by the four coefficients of $L=0$. For each of $H_Q,H_R$ its third minors span all four cubics on this kernel. Thus both quadrics are irreducible at every nonzero candidate, since products of two linear forms have rank at most two. Write $\det(H_Q+sH_R)=\sum_{j=0}^4 h_j s^j$. A square requires
$$
8h_0^2h_3-4h_0h_1h_2+h_1^3=0
$$
by substituting $(a+bs+cs^2)^2$, and the reversed coefficient list satisfies the same identity. The two degree-twelve equations multiplied by all degree-eleven monomials in the two free coordinates have rank 24 in degree 23 for each profile. This proves the stated exclusion. It leaves the case $L\ne0$ open.

**Open test.** For $m=3,n=5$ with all caps three, $B=45$ and the 56 ambient monomials give a ten-dimensional kernel through order 45. Indeed the modular matrix has full row rank 46. Reflection preserves the full-cap closure. The quadratic example above shows why applying the even and odd projections to a member requires an additional argument. The dimension count gives no exclusion on that kernel.

## Barrier Analysis

* **Relativization.** The transfer uses a determinant of a matrix of affine forms and nilpotence of a graph adjacency matrix. General oracle gates have no such representation with a supplied size and coefficient ranks. The argument gives no separation relative to an arbitrary oracle.
* **Natural proofs.** The constructed hard polynomial is one selected rational dependence on a fixed prefix of monomials. Killing the prescribed jets imposes linear equations including a zero constant coefficient. No largeness or efficient recognition property for Boolean truth tables is established.
* **Algebrization.** The tests concern identities of formal polynomials with prescribed degrees and coefficient ranks. Boolean agreement alone loses that information. There is no simulation here of gates for arbitrary low-degree extensions of an oracle.
* **Arithmetic barriers.** An exact-image order estimate does not automatically pass to its closure. Nonvanishing of some jet is an open condition. For example, a family $\epsilon+g(x)$ can have order zero for $\epsilon\ne0$ and positive order at $\epsilon=0$ when $g$ has zero constant term. Furthermore, the matrix substitutions for noncommutative ABPs in [1] do not imply a scalar bound after imposing commutativity. The hard family argument uses linear algebra on jets and does not rely on multiplicativity of border complexity or on representation-theoretic occurrence obstructions.

The rank charges appear in a related linear differential equation, which exposes another gap. Write $M=A_0+\sum_i P_i A_i$. Then
$$
\frac{d}{dt}\binom{I}{M}=
\sum_i\frac{i}{1-it}
\begin{pmatrix}0&0\\ A_i&0\end{pmatrix}\binom{I}{M}.
$$
Each residue up to sign is square zero of rank $s_i=\operatorname{rank}A_i$ on a space of dimension $2m$. The formula for $c$ gives $s_i(2m-s_i)$, just the proposed charge at rank $s_i$. But $\det M$ is an $m$-row minor of this matrix of solutions. The induced system on all such minors acts on $\binom{2m}m$ coordinates, by differentiating one row at a time in each minor. The scalar estimate on the original dimension gives no bound on that minor.

A polynomial combining both reflection parities, or a degeneration gaining high order only on the boundary, remains a plausible obstruction.

The milestone toward $P\ne NP$ is deterministic polynomial-time black-box PIT for a whole algebraic model, including its coefficient limits. The next gate-count target is #25 for unrestricted arithmetic circuits of polynomial formal degree. The explicit conversion above still loses a logarithm in the exponent for unbounded degree. Even a general PIT result would require additional arguments for a Boolean separation. This proposal implies neither $P\ne NP$ nor a separation of VP from VNP by the reasoning given here.

## Closest Published Relatives

The following comparisons distinguish what is cited from what is conjectured. The preprints and reports are identified by version or date. Their theorem statements are used for context, with no outside lower-bound assumption in the implication proof.

1. **The same logarithms.** [1, §4, Theorem 4.1] gives nonvanishing modulo $t^{nR^2+R}$ for polynomials of derivative dimension at most $R$ using $\log(1+it)$. Replace $t$ by $-t$ and the input variables by their negatives. This preserves derivative dimension and gives the stated comparison. [1, Appendix A, Theorem A.6] uses matrices to hit noncommutative ABPs. Neither supplies this rank-dependent scalar estimate for commutative pencils.
2. **Rank-one inputs.** [2, §1, Theorem 1.1] considers size-$m$ approximating pencils over the real or complex rational function field with each variable coefficient of rank one. The reported exact representation has size $n+m$, or $m$ when the approximating constant matrix is zero. In the homogeneous case the output rank condition requires care. The theorem prints equality to one, while the outer products in §3.1 permit rank **at most one**. For example, $x_1+\varepsilon x_2$ tends to $x_1$, whose size-one representation necessarily has zero coefficient at $x_2$. We use only the comparison of models. [3, §1.1, Theorem 1.1] gives randomized polynomial-time learning and deterministic quasipolynomial-time derandomization for read-once determinants and black-box principal minor assignment for $|\mathbb F|>n^6$, assuming unit-cost field operations and polynomial-time square root computation. These results neither prescribe the logarithmic jets nor give the mixed-cap estimate at size $m$.
3. **Different hitting sets.** [4, §1.2, Definition 1.4 and Theorem 1.5] gives a finite-field substitution for a read-once determinant class with a partition-matroid restriction. [5, §1, Theorem 1.2 and §1.1] gives characteristic-zero hitting sets for depth-four circuits with fixed top fan-in and bottom degree via logarithmic differentials. They concern other inputs or other generators.
4. **Coefficient closure.** [6, §1, Theorems 1.1–1.2] uses the same full-space convention for unrestricted matrices and computes border sizes of disjoint products and matching cubics. Those sizes do not control orders on this curve.
5. **Internal comparisons.** #17 charges $ns^2d$ for $s$ products of $d$ affine forms, #20 charges $nw^2d$ for width-$w$ length-$d$ products, and #25 charges $n(s+1)^2d$ for $s$ multiplications and formal degree at most $d$. They are themselves conjectures on exact representations. The cofactor representation, rank charges and use of the entire closure change both the permitted inputs and the quantitative test.

## Direct Falsification Criterion

A single tuple $n,m,r$ and nonzero coefficient vector $f$ in $X_{m,r}$ with
$$
J_0(f)=J_1(f)=\cdots=J_B(f)=0
$$
refutes the conjecture. An exact pencil is sufficient to witness membership. A border witness may instead give a converging family of capped pencils, or satisfy the following finite system.

Use coefficient variables $c_a$ for every $|a|\le m$. Form the graph equations $c_a-\Phi_a=0$, where $\Phi_a$ is the corresponding coefficient of $\det(A_0+\sum_i x_i U_iV_i)$ and zero-cap terms are omitted. Eliminate all matrix parameters **before** imposing the jet equations. The resulting ideal in the $c_a$ is exactly the ideal of polynomials vanishing on the image, since substitution $c_a=\Phi_a$ is polynomial evaluation with kernel generated by the graph equations, and a polynomial vanishing on all parameters over an infinite field is identically zero. Its zero set is $X_{m,r}$ by definition. The ideal can be computed by a lexicographic Gröbner basis with the parameters before the $c_a$. Indeed the leading monomial of a polynomial in the $c_a$ can be divisible only by basis leading monomials involving no parameter, and in this order the corresponding basis polynomials involve no parameter either. Thus these basis elements perform the whole reduction on the coefficient ring. All computations can use rational coefficients.

Append the displayed jets and $u c_a-1=0$ for some chosen coefficient, trying the finitely many choices. This gives a finite feasibility test over $\mathbb C$. By the weak Nullstellensatz over $\overline{\mathbb Q}$ a complex solution implies one in algebraic numbers. A formal verification can use algebraic numbers with exact arithmetic. Merely finding a vector in the ambient linear kernel, or a solution in a finite field, is insufficient.

### Algebraic facts behind the test

Here are brief justifications of the algebra used for the feasibility and dimension arguments, independent of complexity estimates for elimination.

Over an algebraically closed field $K$, the quotient by a maximal ideal in a polynomial ring in finitely many variables is a field generated by finitely many elements as a $K$-algebra. Choose a maximal algebraically independent subcollection $z$ of those generators. Each remaining generator satisfies a monic equation over $K(z)$. Inverting one common nonzero denominator $h(z)$ makes them integral over $K[z,1/h]$, so the quotient field is integral over that ring. A subring over which a field is integral is itself a field, by applying a monic equation to the inverse of any nonzero element. For nonempty $z$ this is impossible, since some $z_1-a$ with $a\in K$ does not divide $h$ and is a nonunit. Thus the quotient is algebraic over $K$ and equals $K$. Extending any proper ideal to a maximal ideal proves the weak Nullstellensatz. For a polynomial $g$ vanishing on the common zeros of an ideal, adjoining $1-ug$ gives an ideal with no zeros, hence the unit ideal. Substituting $u=1/g$ into an expression for one and clearing denominators puts a power of $g$ in the original ideal, with $g=0$ immediate.

For a finite Gröbner basis computation, first divide each nonzero generator by its leading coefficient. For every pair of current generators, multiply them separately by monomials so their leading monomials become the least common multiple, subtract, and reduce by the current list. Append a monic version of each nonzero remainder and repeat until all pairs reduce to zero. Each appended leading monomial escapes the ideal of earlier leading monomials, so the process terminates. Indeed an infinite sequence of nonnegative exponent vectors has a coordinatewise nondecreasing infinite subsequence, by taking such subsequences one coordinate at a time. For any nonzero polynomial in the ideal, take an expression as a linear combination of monomial multiples of the final list minimizing the largest summand leading monomial. If the terms there cancel, that group of summands is a sum of multiples of the pair differences, each reducible to terms with strictly smaller leading monomials by the pair tests. This contradicts minimality. Thus the polynomial has a leading monomial divisible by one from the list. The argument applies over any coefficient extension, so computing with rationals suffices.

## References

1. [Bhardwaj, Lakhani, Mukhopadhyay, Saptharishi, Shastri and Sinhababu (stewards), *Hitting sets From Derivations: Waring Rank and Noncommutative ABPs*, arXiv:2609.34436v2](https://arxiv.org/abs/2609.34436v2), 8 November 2026.
2. [Chatterjee, Ghosh, Gurjar and Raj, *Border Complexity of Symbolic Determinant under Rank One Restriction*, arXiv:2305.09973v1](https://arxiv.org/abs/2305.09973v1), 17 May 2023.
3. [Aravind, Chatterjee, Ghosh, Gurjar, Raj and Saha, *Learning Read-Once Determinants and the Principal Minor Assignment Problem*, ECCC TR26-035](https://eccc.weizmann.ac.il/report/2026/035/), 4 March 2026.
4. [Chatterjee, Ghosh, Guo, Gurjar, Raj and Zhang, *Deterministic Constructions of Reed–Solomon Codes Beyond the Johnson Bound*, arXiv:2610.31922v2](https://arxiv.org/abs/2610.31922v2), 27 October 2026.
5. [Guo, *Deterministic Depth-4 Polynomial Identity Testing I: Logarithmic Differentials and Residues*, ECCC TR26-377](https://eccc.weizmann.ac.il/report/2026/377/), 16 December 2026.
6. [Lempers, *Border determinantal complexity of disjoint products and matching cubics*, arXiv:2612.39306v2](https://arxiv.org/abs/2612.39306v2), 25 December 2026.

## Research record

The [Gate 1 receipt in the pitch](PITCH.md) records the 2026-12-31 UTC screen, exact query groups, sources, internal entries, closest comparisons and coverage limits. The [author ledger](notes/author-log.md) records the drafting intervals. The [independent check](CHECK.md) records the exact verifier and the primary-source comparisons. The [Gate 2 search](../../watch/GATE2-logjets.md) ran from 02:43:27 to 02:52:56 UTC on 1 January 2027. Its receipt lists the indexed queries, all internal folders, primary sources, closest comparisons and limits of coverage. Neither process found a resolution. Both identified the rank convention in [2], clarified above. Additional exploratory notes are outside the manuscript’s proof. Formal red-team review, audit and Gate 3 remain outstanding.
