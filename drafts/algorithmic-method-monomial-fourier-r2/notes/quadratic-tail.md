# Removing every variable that occurs only linearly or quadratically

Owner derivation, 1 January 2027. This is a reduction for [the weighted conjecture](../DRAFT.md). It is independent of the marked functional in the [shared-bit calculation](shared-bit.md). Review and priority checks are pending.

Take a supplied budget $D=1+h\le2$. Assume $0\le z_i\le h$ on the domain, including dummies. All monomials of $P$ have product $\prod_{i\in S}(1+z_i)\le D$. For its sign $F$ write
$$
J_h(F)=h|\widehat F(\varnothing)|+\sum_{S\ne\varnothing}z_S|\widehat F(S)|,\qquad z_S=\prod_{i\in S}z_i.
$$
We want $J_h(F)\le h$, which also implies $J_1(F)\le1$ since $|\widehat F(\varnothing)|\le1$.

## A two-coordinate test

Suppose the polynomial has the form
$$
P=xy+xA(u)+yB(u)+C(u)
$$
over $\mathbb F_2$. At frequency $(a,b)$ on $(x,y)$ the partial transform of its sign is
$$
2^{-1}(-1)^{C+(A+a)(B+b)}.
$$
This follows by summing first in $x$, which fixes $y=A+a$. If the four resulting phases obey the bound with the same supplied budget, so does the initial phase. The pair of zero frequencies costs at most $h/2$. The other three pairs cost at most $(z_x+z_y+z_xz_y)/2\le h/2$. Thus a counterexample would yield a smaller one if the transformed polynomials still obey the monomial condition.

Two sufficient conditions for retaining the budget are useful.

* If the edge is tight, $(1+z_x)(1+z_y)=D$, every monomial from multiplying $A$ and $B$ has cost at most $D^2/((1+z_x)(1+z_y))=D$. Shared variables can only lower that product.
* If $x$ occurs only in terms of degrees one and two, choose its neighbour $y$ of greatest weight. Then $A$ is affine linear with cost at most $1+z_y$ and $B$ has cost at most $D/(1+z_y)$. This gives the same conclusion. An isolated bit occurring only linearly can just be removed, since its character costs at most $h$ in the nonempty case.

A smallest counterexample therefore needs **every used variable in a monomial of degree at least three**. It cannot contain a tight quadratic term $xy$ with no other term divisible by $xy$. For the minimality claim discard dummies first. If the transformed polynomial's exact budget is smaller, its exact bound implies the supplied one by $|\widehat F(\varnothing)|\le1$.

## Simultaneous reduction

Let $Y$ contain the union of supports of the terms of degree at least three, and let $X$ be its complement. Here $X,Y$ denote both sets and their bit tuples. Assume
$$
(1+z_i)(1+z_j)\le D \quad(i\ne j\in Y).
$$
This last condition is automatic at uniform weights with $D=(1+z)^d$ and $d\ge2$. There is no such assumption on arbitrary pairs meeting $X$. Only the actual monomials there must be affordable.

Write
$$
P(X,Y)=Q(X)+X^{\mathsf T}M Y+R(Y)
$$
with $Q$ quadratic or lower. Let $B$ be the alternating polar matrix of $Q$, of rank $2r$. Choose a nonsingular principal set $I\subseteq X$ of size $2r$ using the coordinate basis argument for quadratics in the draft. Put $U=X\setminus I$. The cross matrix after elimination is
$$
L=M_U+B_{UI}B_{II}^{-1}M_I .
$$
Take $k=\operatorname{rank}L$, $J\subseteq U$ a row basis and $K\subseteq Y$ a column basis maximizing $\prod_{i\in K}(1+z_i)$. Empty bases and empty inverses are permitted.

**Reduction.** To prove the bound at $D$ for this $P$, it suffices to prove it for a finite collection of polynomials on $Y\setminus K$ whose monomials are still affordable at $D$. Each is obtained from $R$ by an affine substitution for $K$ and addition of a polynomial of degree at most two. In particular there is no dependence in the residual dimension on $|X|$.

**Partial transform.** Fix a frequency on $I$. The transform in those variables contributes a factor $2^{-r}$ times a phase in $U,Y$. Indeed, for an invertible polar matrix $B_{II}$ and quadratic $q$ on $I$, translating by $B_{II}^{-1}\ell$ absorbs a linear term $\ell^{\mathsf T}X_I$, with overall sign $(-1)^{q(B_{II}^{-1}\ell)+q(0)}$. The constant Walsh coefficient of $(-1)^q$ is $\pm 2^{-r}$ by squaring and averaging over differences. Here $\ell$ includes the chosen frequency and is affine in the remaining bits. The new quadratic terms have polar matrix given by eliminating the $I$ block. In particular the block on $U$ is zero by the rank of $B$, the cross block is $L$, and only a quadratic or lower term has been added on $Y$.

Now fix a frequency on $J$. Summing over those bits imposes the affine equations $L_J Y=c$ for a constant $c$ depending on the two frequencies. They have a unique solution for $Y_K$ at each $Y_{Y\setminus K}$ because $L_{JK}$ is invertible. After substitution the untransformed bits $U\setminus J$ occur only as a single character independent of the remaining data, since all rows of $L$ lie in the span of $L_J$. Finally fix a frequency on $K$. Summing on these bits contributes $2^{-k}$ times the sign of an affine function of the remaining $Y$ bits. Thus for each frequency on $I\cup J\cup K$ there is only one possible frequency on $U\setminus J$, and the remaining transform is $2^{-r-k}$ times the transform of the indicated residual phase.

**Affordability.** In substituting for $Y_i$, $i\in K$, a bit $Y_j$ outside $K$ can occur only if column $j$ can replace column $i$ in the basis. This follows by expanding column $j$ in the basis. Maximality gives $z_j\le z_i$. Substituting and multilinearizing therefore cannot increase any monomial cost. The added quadratic on $Y$ obeys the budget by the pair assumption.

**Counting the charges.** Set $E=I\cup J\cup K$. Its size is $2(r+k)$. In the alternating matrix of the original quadratic terms the principal submatrix on $E$ is invertible. Eliminating the $I$ block gives a block matrix with zero $J,J$ block and invertible $J,K$ block $L_{JK}$. Hence there is a perfect matching of original quadratic terms on $E$, by cancellation of inverse permutations in characteristic two. It follows that
$$
\prod_{i\in E}(1+z_i)\le D^{r+k}.
$$
Each nonzero frequency on $E$ costs at most $2^{-r-k}$ times its weight, using $J_1\le1$ and dropping the remaining character's weight. The zero frequency costs at most $h2^{-r-k}$. Indeed, when the character on $U\setminus J$ is trivial, use the residual $J_h$ estimate. Otherwise its weight is at most $h$ and $J_1$ suffices. Thus
$$
J_h(F)\le 2^{-r-k}(h+D^{r+k}-1)\le h,
$$
using $1+D+\cdots+D^{r+k-1}\le2^{r+k}-1$. This completes the reduction.

## Consequences and limits

At uniform weights $z\le2^{1/d}-1$ for $d\ge3$, **an arbitrary quadratic on any number of additional or existing bits** can be added if the union of all higher supports has at most $d+2$ bits. In fact, take $D=(1+z)^d$. The residual has degree at most $d$ and at most $d+2$ variables. Pad to exactly $d+2$ and use the [two-degree window](even-projections.md). This gives the bound at the stated supplied budget. Taking $d$ equal to the degree gives the exact monomial budget. The same reasoning works with $d+j$ in place of $d+2$ when $d+j\ge16j^2 2^j$ by the [larger uniform window](near-full-degree.md).

The number of high-degree variables, not the total dimension, is the relevant limitation of these corollaries. A simultaneous elimination need not preserve a bound on the number of occurrences of each variable, a tree structure on the supports, or the original set of monomials. For nonuniform weights the pair condition on $Y$ can fail, in which case the elimination can create unaffordable quadratic terms. The two-coordinate test still applies in its own range.

## Owner test

At 02:46:52–54 UTC the [integer test](quadratic-tail.py) sampled 1,800 profiles. It constructs $I,J,K$ using rank tests directly on the original matrix. For each frequency on this set, it takes a full Walsh transform, checks that just one frequency remains on the dependent coordinates, and transforms the residual vector back. The magnitudes must all be $2^{n-r-k}$ in this convention. It then extracts the residual monomials by Boolean inversion, checks the budget on each, and tests the weighted inequality on the residual and the original signs. Of 46,953 fibres checked, none failed. There were 501 profiles with both $r$ and $k$ positive, and 1,003 with at least one dependent coordinate on $X$. This is a test of the reduction, with no independent verification credit.

~~~sh
.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/quadratic-tail.py
~~~
