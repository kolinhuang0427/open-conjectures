# A quadratic comparison via ordinary Wronskians

This is a scout calculation, pending independent review. It adapts the Wronskian method of [Bhardwaj et al., §4](https://arxiv.org/abs/2609.34436v2). No priority claim is made.

Write $k=\#\{i:r_i>0\}$ and $b=\#\{i:r_i=2\}$ when $m=2$. The target is $3k+b$. For a polynomial in this class of degree exactly two let $h$ be the rank of its quadratic part, so $1\le h\le 4$. I obtain the weaker unconditional bound
$$
\operatorname{ord}_0 f(P)\le 2hk+b-h^2.
$$

Indeed choose a basis $\ell_1,\ldots,\ell_h$ of the linear parts of the first derivatives of $f$. The $h+2$ functions $1,\ell_1(P),\ldots,\ell_h(P),F=f(P)$ are independent by algebraic independence of the logarithms. Their Wronskian $W_t$ is nonzero. To see this directly, choose a new constant basis by eliminating leading terms so that the Taylor orders are distinct. The leading determinant is a nonzero Vandermonde times the leading coefficients.

Derivatives of $P_i$ are rational, and arbitrary additive shifts of the $P_i$ act on these columns by unitriangular transformations. Indeed translation changes a quadratic by a linear combination of its first derivatives and the constant. Consequently $W_t$ is a rational function with finite poles possible only at the $k$ active logarithmic poles. To justify rationality formally, compute the Wronskian symbolically in $\mathbb C(t)[P_1,\ldots,P_n]$ with $P_i'=i/(1-it)$, where $i$ is the integer index. Invariance under arbitrary constant shifts removes all dependence on the symbols $P_i$ themselves.

At a pole, the functions $\ell_j(P)$ are analytic germs plus constant multiples of a single logarithm. If some logarithm occurs, use constant column operations to keep it in just one of these columns. The other $h-1$ analytic columns may be made to vanish to orders at least $1,\ldots,h-1$ using the constant column and elimination. Count orders for polynomials in the local logarithm by taking the minimum order of their analytic coefficients. The column $F$ has order at least zero. If the cap is one, no logarithm squared is present. Subtract the column containing the logarithm with a suitable multiplier to remove the constant term of the logarithm's coefficient, then use the constant column to achieve order at least one. Since each differentiation reduces order by at most one, the pole order is at most
$$
\binom{h+2}{2}-\binom{h}{2}=2h+1
$$
and at most $2h$ at a cap-one pole. If instead all the $\ell_j(P)$ are analytic there, they can be made to vanish to orders at least $1,\ldots,h$ and the pole order is at most $h+1\le 2h$.

At infinity set $z=1/t$. Each logarithm is again a constant times $\log z$ plus an analytic function. The same argument bounds the local Wronskian's pole order by $2h+1$. Since $W_z=(dt/dz)^{\binom{h+2}{2}} W_t(1/z)$ by triangular change of derivative rows, $W_t$ has order at infinity at least $(h+1)(h+2)-(2h+1)=h^2+h+1$.

Adding the orders of this rational function bounds $\operatorname{ord}_0 W_t$ by $2hk+b-(h^2+h+1)$. At the ordinary point zero the order of $W_t$ is at least $\operatorname{ord}_0 F-(h+1)$ by expansion in the last column. This proves the displayed comparison. It settles the proposed bound for $h=1$ but leaves a linear gap for $h=4$ as $k$ grows. Ordinary Wronskians alone give no uniform solution here.
