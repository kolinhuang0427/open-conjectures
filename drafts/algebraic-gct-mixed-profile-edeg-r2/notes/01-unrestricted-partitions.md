# Why the degree $d-2$ fails for two arbitrary partitions

Scout calculation, 2026-12-31 21:07 UTC. This rules out an early extension of the proposed inequality. It concerns a new test statement and makes no claim of priority or of contradicting either published entry #1 or #6.

Work in four variables $x,y,u,v$ over $\mathbb C$. Fix the two multiplicity patterns $(16,14),(17,13)$ at $d=30$. For $j=13,14$ put
\[
 a_j=\sqrt{j/(30-j)},\qquad b_j=-1/a_j,\qquad
 P_j(X,Y)=(X+a_jY)^{30-j}(X+b_jY)^j .
\]
Use positive square roots. The multiset of coefficients of $Y$ has first three power sums $0,30,30(a_j+b_j)$, so
\[
 P_j(X,Y)=X^{30}-15 X^{28}Y^2+10(a_j+b_j)X^{27}Y^3+O(Y^4).
\]
Consequently the following polynomial has the prescribed two summands for all $t\ne0$, with scalars absorbed into factors.
\[
 t^{-3}\big(P_{14}(x+t^3 v, t y+t^2 u)-P_{13}(x,t y)\big)
 = f+O(t),\qquad
 f=x^{27}\big(c y^3-30 xyu+30 x^2v\big),
\]
where $c=10(a_{14}+b_{14}-a_{13}-b_{13})\ne0$ by strict monotonicity of $s-1/s$ for $s>0$. Thus $f$ belongs to the required closure. The cubic factor is irreducible, being primitive and linear in $v$ over the UFD $\mathbb C[x,y,u]$. In particular no linear form to the 28th power divides $f$. The four first partial derivatives are linearly independent, by inspecting terms involving $v$, then $u$, then the two remaining monomials.

## Every admissible arc has degree at least 34

Suppose $F(t)$ has degree $e$, $F(0)=f$, and the prescribed expression for all but finitely many $t$. Work at the generic point over $\overline{\mathbb C(t)}$ (constructibility of the factorization conditions). Generically $F$ is concise in four variables by a nonzero minor of the derivative map at zero. Thus its four factors $L_1,\dots,L_4$ are linearly independent. At any concise point the displayed expression has no linear divisor. Indeed, write $A+B$ with $A$ and $B$ each a product of powers in disjoint pairs of independent variables. A linear divisor involving only the first pair or only the second cannot divide the opposing summand. For a mixed divisor, its hyperplane identifies a nonzero linear coordinate of the first pair with one of the second. The identity $A=-B$ there would force both to depend only on that common coordinate, impossible. In particular $f$ is not exact.

The projective factors are rational over $\mathbb C(t)$. The span of the order-28 derivatives is $\mathrm{Sym}^2 U\oplus\mathrm{Sym}^2 V$ for $U=\langle L_1,L_2\rangle$ and $V=\langle L_3,L_4\rangle$, since all exponents are at least two. The linear forms whose squares lie here form exactly $U\cup V$, by absence of cross terms. The unordered planes are therefore intrinsic. Projection to each direct summand of the degree-30 space formed by these planes recovers the two binary forms. Their different partitions label the planes and the unequal exponents label each factor. Uniqueness makes every projective factor invariant under the Galois group, so all projective coordinate ratios are rational in characteristic zero.

Represent each $L_i$ by primitive polynomial coordinates of degree $l_i$ and put $S=l_1+l_2$, $T=l_3+l_4$. Primitive means no common polynomial factor, so none vanishes at $0$. Write $F$ as the sum of the two products with rational scalar coefficients. At zero, nonexactness forces a pole on one coefficient and then on both, with identical order and proportional leading products. By unique factorization and the different partitions this requires all four $L_i(0)$ to coincide projectively at some $h$.

Apply a directional derivative to $F$ whose coefficient functional annihilates $L_3,L_4$. Take the $3\times 3$ cofactors of the matrix with rows $L_3,L_4$ and a suitable constant vector so the functional is nonzero at the generic point. Each cofactor vanishes at zero, so divide by $t$ to get degree at most $T-1$. The derivative is nonzero since the four factors generically span the whole space. It is divisible by $L_1^{15}L_2^{13}$ in $\mathbb C(t)[x,y,u,v]$, hence also in $\mathbb C[t,x,y,u,v]$ by primitivity and Gauss's lemma. Degrees in $t$ add on products. Similarly reversing the two pairs yields
\[
 e+T-1\ge15l_1+13l_2,\qquad e+S-1\ge16l_3+12l_4.
\]
Hence $e\ge 11\max(S,T)+1$.

It remains to exclude $S,T\le2$. Take a complement to $h$ and normalize each factor at zero to $h+t w_i+O(t^2)$ with the corrections in that complement. This divides by a scalar unit. The two products now have coefficient one on $h^{30}$. Let the common pole order be $q$. Cancellation requires their difference to vanish to order at least $q$, since the sum of the two scalar coefficients is regular by looking at $h^{30}$. A coefficient of order at most two in either product is divisible by $h^{28}$, so $q\ge3$. Equality of the coefficients at order one gives the same weighted mean $\mu$ of the two pairs of $w_i$, with weights given by the exponents divided by 30. Equality at order two on the component $h^{28}\mathrm{Sym}^2(\mathrm{complement})$ gives equality of weighted second moments by Newton's identities. Subtracting $\mu^2$ shows that nonzero constant multiples of $(w_1-w_2)^2$ and $(w_3-w_4)^2$ agree. Thus all first jets lie in the span of $\mu$ and one difference vector.

If all four degrees are one, every $L_i$ stays in the fixed span of $h$ and these first jets, of dimension at most three. If two factors are constant they coincide, also impossible. In the only remaining case exactly one is constant, so one $w_i$ is zero. All first jets then lie on a common line by the mean and variance equalities. At most one polynomial factor has degree two and can contribute one additional direction. This again bounds the span by three, contradicting independence. It follows that $e\ge34>28$.

The probe in [scout.py](scout.py) checks the contact coefficients, the derivative ranks, and the integer degree estimates. The generic-point and uniqueness arguments above are analytic deductions requiring independent review.
