# Two active poles and a small cap

This author calculation does not use determinant representability. It applies already to the individual degree constraints in the full coefficient space. The two largest permitted individual degrees below are denoted $r,s$ with $1\le s\le r\le m$. The order is unchanged by swapping the names of the two active variables and their respective poles.

Let $x=P_a(t)$ for one positive index $a$ and let $g(x)=P_b(t)$ for the other index $b\ne a$. This is an invertible change of local parameter since $P_a'(0)=a\ne0$. Set $\beta=b/a$ and $\alpha=1-\beta$. Both are nonzero and
$$
g(x)=-\log(\alpha+\beta e^{-x}),\quad
g'(x)=\frac{\beta}{\alpha e^x+\beta},\quad
g''=(g')^2-g'.
$$

## When one cap is one

Let $f(x,y)=A(x)y+C(x)$ have total degree at most $m$. If $A=0$ the order bound is $m$. If $p=\operatorname{ord}_0 A$ and $C$ is not divisible by $x^p$, the order is below $p$. Otherwise divide both coefficients by $x^p$, writing $A,C$ for their quotients and $d=m-p\ge1$. We have $A(0)\ne0$, $\deg A\le d-1$ and $\deg C\le d$. Write $R=-C/A$ and $N=C A'-A C'$, so $R'=N/A^2$.

The order of $g'-R'$ equals that of
$$
\beta A^2-(\alpha e^x+\beta)N .
$$
This is a nonzero sum of a polynomial and $e^x$ times a polynomial, each of degree at most $2d-2$. If it vanished identically then $N=0$ by the transcendence of $e^x$ over $\mathbb C(x)$, and the remaining polynomial $\beta A^2$ is nonzero. For transcendence, a polynomial relation would continue to the entire complex plane and, on the positive real axis, the highest exponential term would dominate. The sum satisfies the constant coefficient differential equation given by $\partial^{2d-1}(\partial-1)^{2d-1}$. This monic equation determines each derivative of order at least $4d-2$ by earlier derivatives. Thus the order is at most $4d-3$.

Reintegrating and restoring the common factor gives
$$
\operatorname{ord}_0 f(x,g(x))\le p+4d-2\le4m-2.
$$
Since $r(2m-r)\ge2m-1$ whenever $1\le r\le m$, this proves the proposal for **every size with two active poles and at least one cap one**.

## A bidegree estimate

For arbitrary positive caps I obtain
$$
\operatorname{ord}_0 f(x,g(x))\le 6rs-r-s+2
$$
for every nonzero polynomial of individual degrees at most $r,s$. Thus the proposed bound holds whenever the displayed right side is at most $r(2m-r)+s(2m-s)$. In particular $m\ge5s$ suffices. Indeed the difference is concave in $r$ on $[s,m]$, so test $r=s$ and $r=m$. The endpoint differences are $4s(m-2s)+2s-2$ and $m^2-4ms-s^2+m+s-2$, respectively, both nonnegative in this regime.

First take an irreducible factor $F$ of positive degrees $u,v$ in $x,y$. Form
$$
H=F_{xx} F_y^2-2F_{xy}F_x F_y+F_{yy}F_x^2+F_x(F_x+F_y)F_y.
$$
If $F(x,g(x))$ has order $N\ge2$, then $F_x+g'F_y$ vanishes to order at least $N-1$. In $H(x,g(x))$ replace each $F_x$ by $-g' F_y$ at that precision. The result is $F_y^2$ times the second derivative of $F(x,g(x))$ by the Riccati equation. Therefore $H(x,g(x))$ has order at least $N-2$. This needs no division by $F_y$ along the tested germ.

Suppose $F\mid H$. At a smooth point of the curve with $F_y\ne0$, write the curve locally as $y=h(x)$. Such a point exists because $F_y$ is nonzero and has smaller $y$-degree than the irreducible factor. Implicit differentiation gives $h''=(h')^2-h'$. The derivative $h'=-F_x/F_y$ on this branch is algebraic over $\mathbb C(x)$. If $h'$ differs from both zero and one on some disk, then $(1-1/h')'=1-1/h'$, contradicting the transcendence of $e^x$. Thus $h'=0$ or $1$ identically. Irreducibility and the polynomial identity on an open portion of a line force a linear factor $y-c$ or $y-x-c$. The latter has order at most one on the tested germ since $g'(0)=\beta\ne1$. The former has order at most one as well.

Otherwise form $\mathrm{Res}_y(F,H)$, a nonzero polynomial in $x$. The degree bounds $\deg_x H\le3u-1$, $\deg_y H\le3v-1$ follow termwise. The Sylvester determinant has degree in $x$ at most $u(3v-1)+v(3u-1)=6uv-u-v$. The determinant is a polynomial combination of $F,H$ by the adjugate of the Sylvester map. For clarity, the map over $\mathbb C(x)$ is $(A,B)\mapsto AF+BH$ with $y$-degree bounds $\deg A<\deg_y H$ and $\deg B<v$. It is square and injective by coprimality. Applying the adjugate to the target vector one gives the claimed combination over $\mathbb C[x]$, also when $\deg_y H=0$. Substituting $g(x)$ shows that the resultant has order at least $N-2$. This proves $N\le6uv-u-v+2$.

Finally orders add under multiplication. The expression $T(u,v)=6uv-u-v+2$ is superadditive on positive pairs, since the difference for two summands is $6(u_1v_2+u_2v_1)-2$. Pure factors contribute at most their degree, and increasing either argument of $T$ by one increases its value by at least five. If all factors are pure, $r+s\le T(r,s)$ already. These observations prove the bound including repeated factors and unused portions of the caps.

The argument with $H$ alone is too weak when both caps approach $m$. For example the dense size-$m$ target is $2m^2$, while this second estimate gives $6m^2-2m+2$.

## Every pair of rational poles through total degree 24

This author test gives the exact maximal order in the **full** space of total degree at most $d$, when the two distinct positive integer indices can also vary. For $1\le d\le24$ it is
$$
T_d=\left\lfloor d^2/2\right\rfloor+2d.
$$
The upper bound holds even at any two nonzero distinct rational indices. This is a finite-degree test uniform in the actual indices.

Change the local parameter by scaling one index to one, after dividing out common powers of $p=347$ and choosing an index that is a unit at $p$. The other index becomes a rational number $z$ regular at $p$ with $z\ne0,1$ in characteristic zero. Use the invertible linear change of logarithms
$$
X=P_1,\qquad Y=\frac{P_z-zP_1}{z(z-1)}.
$$
Although $z$ may reduce to zero or one, the derivatives satisfy
$$
X'=\frac1{1-t},\qquad
Y'=\frac{t}{(1-t)(1-zt)}.
$$
Thus the coefficients through $T_{24}=336$ have unit denominators in the prime localization. In particular this change is made in characteristic zero **before** reducing the new jets. All monomials up to each degree are used, so invertibility modulo the prime of the original change is unnecessary.

Write $c_k^{a,b}=[t^k]X^aY^b$. Set out-of-range subscripts to zero and $c_0^{a,b}=\mathbf 1_{a+b=0}$. Multiplying the derivative identity by $(1-t)(1-zt)$ gives
$$
(k+1)c_{k+1}^{a,b}
=k(1+z)c_k^{a,b}-(k-1)zc_{k-1}^{a,b}
+a(c_k^{a-1,b}-zc_{k-1}^{a-1,b})+b c_{k-1}^{a,b-1}.
$$
The [C++ calculation](two-poles.cpp) loops over all 347 residues. It introduces the monomials in increasing total degree and eliminates each jet column against earlier pivot columns. For every $d\le24$ and every residue, every monomial through degree $d$ has a distinct pivot order at most $T_d$. A unit minor gives full column rank through that cutoff over $\mathbb Q$, hence over $\mathbb C$. Extra rows computed for larger degrees do not affect the earlier pivot orders.

For the matching lower bound use the indices one and two. In the reflection coordinate of [quadratic.md](quadratic.md), $P_1-P_2/2$ is even and $P_2$ is odd. The space of polynomials in $x_1-x_2/2,x_2$ of total degree at most $d$ containing only even powers of the second coordinate has dimension
$$
\sum_{j=0}^{\lfloor d/2\rfloor}(d-2j+1)
=1+T_d/2.
$$
Killing the first $T_d/2$ even coefficients gives a nonzero member with order at least $T_d$. This lower bound concerns the full polynomial space. It does not assume every polynomial has the desired pencil.

To apply the upper bound set $d=\min(m,r+s)$. For $d=1$ the proposed $B$ is two. For $d\ge2$ and $r,s\ge1$ with $r+s\ge d$, first lower the caps to positive integers summing to $d$, then lower $m$ to $d$. Neither change increases the charge. Its minimum then occurs at $1,d-1$ and equals $d^2+2d-2\ge T_d$. This proves the proposal for **all** two-active profiles with $\min(m,r+s)\le24$, including limits.

From the repository root run `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/pole-checks.py` with a C++20 compiler named `g++`. The [script](pole-checks.py) also exercises the [three-pole calculations](three-poles.md). All 24 reported two-pole excess counts were zero. This is an author computation.
