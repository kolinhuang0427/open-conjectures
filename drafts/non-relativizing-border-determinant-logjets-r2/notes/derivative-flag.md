# A Wronskian estimate with local derivative ranks

This is an author's extension of the [size-two calculation](wronskian.md), inspired by the derivative-space method of [Bhardwaj et al., arXiv:2609.34436v2, §4](https://arxiv.org/abs/2609.34436v2). No priority claim is intended. It gives an independent elementary bound but can be exponential on very small pencils.

Let $f\ne0$ be any polynomial over $\mathbb C$ in the active variables. Let $V_f$ be the span of all its partial derivatives including itself, and $R=\dim V_f$. Use the operators $D_i=\partial_i$ on this space, one per active pole, and $D_\infty=\sum_i D_i$. Each is nilpotent. For such an operator put
$$
b_j(D)=\dim D^jV_f-\dim D^{j+1}V_f,\qquad
c(D)=\frac12\left(R^2-\sum_{j\ge0} b_j(D)^2\right).
$$
The claim is
$$
\operatorname{ord}_0 f(P)\ \le\
\sum_i c(D_i)+c(D_\infty)-(R-1)^2.
$$

## Proof

Take a basis of $V_f$ containing $f$ and substitute the logarithms. Algebraic independence gives linearly independent series. Their ordinary Wronskian $W_t$ is nonzero because constant elimination gives distinct initial orders and the determinant of the leading falling-factorial coefficients is a Vandermonde. It is rational with poles only at the active poles and possibly infinity. Indeed in the formal ring with symbols $P_i$ and derivatives $P_i'=i/(1-it)$, arbitrary translations of the $P_i$ act on $V_f$ by exponentials of nilpotent derivatives, of determinant one. The Wronskian is invariant under these translations, forcing it to be independent of the symbols. All rational denominators before translation have poles only at the active poles.

At a finite active pole use a local coordinate $z$ vanishing simply there. One logarithm has the form $-\log z$ plus an analytic germ, and the others are analytic germs. At infinity use $z=1/t$, where all the logarithms equal $\log z$ plus analytic germs. Write the substituted functions as polynomials in a formal local logarithm $\ell$ with analytic coefficients. This representation is injective on $V_f$ by analytic continuation and independence. Differentiation with respect to $\ell$ acts by $-D_i$ at a finite pole and $D_\infty$ at infinity. Use $D$ for the corresponding operator, ignoring the harmless sign.

For $q\ge1$, let $V_{\ge q}$ be the subspace whose analytic coefficients all vanish through order $q-1$. It is $D$-stable. On $V_f/V_{\ge q}$ the kernel of $D$ has dimension at most $q$, since this quotient embeds in $q$ copies of the polynomial ring in $\ell$ with operator $\partial_\ell$. Hence every successive difference of dimensions for powers of $D$ on this quotient is at most $q$, by the surjections $D^j V/D^{j+1}V\to D^{j+1}V/D^{j+2}V$. It is also at most $b_j(D)$ by quotient surjectivity. Therefore
$$
\dim V_{\ge q}\ge \sum_j (b_j(D)-q)_+,\qquad
\sum_{q\ge1}\dim V_{\ge q}\ge \sum_j\binom{b_j(D)}2 .
$$
Take a basis adapted to this decreasing filtration. The sum of its initial coefficient orders is the middle sum on the left. The filtration eventually vanishes because it is finite dimensional with zero intersection. Each differentiation lowers local order by at most one, even with the logarithm. Thus the pole order of the Wronskian in the local coordinate is at most
$$
\binom R2-\sum_j\binom{b_j(D)}2=c(D).
$$

At infinity the change of variable gives $W_z=(dt/dz)^{\binom R2} W_t(1/z)$ by triangular row operations. So the order at infinity of $W_t$ is at least $R(R-1)-c(D_\infty)$. Summing orders of the nonzero rational function yields
$$
\operatorname{ord}_0 W_t\le\sum_i c(D_i)+c(D_\infty)-R(R-1).
$$
Expanding in the column of $f(P)$ gives $\operatorname{ord}_0 W_t\ge \operatorname{ord}_0 f(P)-(R-1)$, proving the claim.

## Calibrations and limitations

For a quadratic with quadratic-part rank $h$, $R=h+2$. Each $D_i$ has rank at most two. It has square zero when the pure square term is absent, and rank two with a one-dimensional second image when it is present. The corresponding costs are at most $2h$ and exactly $2h+1$. The same calculation at infinity uses the quadratic part evaluated at the all-ones vector. This recovers the bounds in [quadratic.md](quadratic.md) including the stated improvement at infinity.

In the rank-capped determinant closure, $D_i^{r_i+1}=0$ by the individual degree bound. The inequality
$$
c(D_i)\le\frac{r_i R^2}{2(r_i+1)}
$$
follows by Cauchy–Schwarz since the nonnegative $b_j$ sum to $R$. Always $c(D_\infty)\le\binom R2\le(R-1)^2$. Consequently the conjecture holds for any member satisfying
$$
R^2\le 2(r_i+1)(2m-r_i)
\quad\text{at every active index }i.
$$
In the unrestricted case this becomes $R^2\le2m(m+1)$. The inequality is only sufficient. All quantities are those of the final polynomial.

For a diagonal pencil computing $x_1\cdots x_m$, all caps one, $R=2^m$ and each $D_i$ has square zero and rank $2^{m-1}$. Thus each finite pole costs $4^{m-1}$ in the estimate. Even dropping $c(D_\infty)$ from the numerical right side leaves at least $(m-4)4^{m-1}$, far above $B=m(2m-1)$ as $m$ grows. The actual order is $m$. The general derivative-space route still has a large gap here.

One reason the conjectured costs look natural is that $M(t)=A_0+\sum_iP_i(t)A_i$ gives the horizontal graph
$$
\frac{d}{dt}\binom{I}{M(t)}
=\left(\sum_i\frac{i}{1-it}
\begin{pmatrix}0&0\\A_i&0\end{pmatrix}\right)\binom{I}{M(t)}.
$$
On the $2m$-dimensional space each residue up to sign is square-zero of rank $s_i=\operatorname{rank} A_i$, giving the same cost formula $s_i(2m-s_i)$. However, the target determinant is an $m$-row minor of this frame. Applying the scalar Wronskian argument to its exterior power replaces the ambient space by one of dimension $\binom{2m}m$. The square-zero computation on the original frame alone proves no bound on that minor. Also, an argument just for exact frames would need additional work for the border statement.

## Additional author tests, 2027-01-01 UTC

[local_rank.py](local_rank.py) tests the bound by exact rational polynomial determinants. For a derivative basis $g_1,\ldots,g_R$ and $D(t)=\prod_{i=1}^n(1-it)$, use the matrix
$$
Y_{j,k}(t)=[u^j]g_k\!\left(\sum_{a\ge1}\frac{(w_1(t)u)^a}{a},\ldots,
\sum_{a\ge1}\frac{(w_n(t)u)^a}{a}\right),
\qquad
w_i(t)=\frac{iD(t)}{1-it},\quad 0\le j<R.
$$
In each argument this replaces the logarithm by $P_i(t+D(t)u)-P_i(t)$. At a fixed ordinary point $t$ the shift by $-P_i(t)$ is a constant change of basis with determinant one. Consequently
$$
\det Y(t)=D(t)^{\binom R2} W_t(t)\Big/\prod_{j=0}^{R-1}j!.
$$
The derivative ranks and actual substitution order are computed separately. This tests the predicted divisor at each finite pole by polynomial divisibility, the infinity inequality by degree, and the origin inequalities by the lowest power of $t$. The run on constants, maximal-order affine forms, quadratics including [the mixed witness](certificates.md), products of variables, a cubic and a quartic succeeded. None of these author tests substitutes for a fresh implementation.
