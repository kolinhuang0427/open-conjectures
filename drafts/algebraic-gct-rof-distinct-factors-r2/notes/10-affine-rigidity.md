# Rigidity when the three-row degree bound is attained

Owner's proposed refinement of [07](07-arbitrary-support.md) at $(m,k)=(3,2)$, 2027-01-01 UTC. This preliminary argument is separate from the verified manuscript.

**Claim.** In the reduction of 07, fix one variable $x_i$. Let $t$ count all incident factors across the three rows, whether or not the scaled exponent is zero in the field. Write $(D,D,d)$ for the scaled row degrees. Then a violation with at least seven dividing variables requires
$$
 D\le t-2\le4 .
$$
In particular the previously allowed degree five is impossible even for incomplete supports. This claim is conditional only on the auxiliary arguments in the earlier notes, and does not use the conjecture.

## An affine rigidity lemma

Let $L=K(z_1,\ldots,z_b)$ be a rational function field. We may enlarge $K$ to its algebraic closure. Consider three monic split polynomials in $L[X]$, with all their distinct roots $r_1,\ldots,r_t$ pairwise different across the rows and within each list of distinct roots. Powers at these roots are positive integers $h_a$ that are nonzero in the field. Suppose their degrees are $(D,D,d)$ with $D>d$ and $D=t-1$. If the three polynomials admit a linear relation over $L$ with all coefficients nonzero, then
$$
 (r_a-r_1)/(r_2-r_1)\in K
$$
for every $a$. This includes the case of a constant third polynomial.

To prove this, change the univariate coordinate affinely and renormalize the polynomials to be monic so that the first two roots are 0 and 1. This preserves existence of a relation and makes its roots exactly the displayed ratios. Denote the normalized polynomials, now multiplied by their nonzero relation coefficients, by $A,B,C$ with $A+B+C=0$. Choose the pair $A,C$ of degrees $D,d$. For a derivation $\delta$ write
$$W_\delta=(\delta A)C-A(\delta C).$$
Interchanging rows changes this expression at most by a sign. For $\delta=\partial_X$ or $\partial_{z_j}$ it is divisible by
$$M=\prod_a(X-r_a)^{h_a-1},$$
using the normalized roots from here on. The total degree of $M$ is $2D+d-t=D+d-1$. The univariate Wronskian $W_{\partial_X}$ has degree at most $D+d-1$ and is nonzero by coprimality and the nonzero multiplicity assumption. Thus it is a scalar multiple of $M$. Since $W_{\partial_{z_j}}$ has degree at most $D+d$, their ratio is an affine polynomial in $X$.

At $X=r_a$ the ratio evaluates to $-\partial_{z_j} r_a$. Indeed use the row containing the root and another row. After canceling the order $h_a-1$ at that root, differentiation of the root factor supplies a nonzero multiplier $h_a$ in the denominator, and the same multiplier times $-\partial_{z_j}r_a$ in the numerator. Contributions from differentiating the scalar weights or other factors have higher order. The ratio vanishes at both normalized roots 0 and 1, so is identically zero. All ordinary parameter derivatives of all normalized roots vanish.

In characteristic zero this proves constancy. In characteristic $p>0$ each normalized root belongs to $L^p$ because $K$ is perfect. For example, expand in the basis of monomials of individual exponents less than $p$ over $K(z_1^p,\ldots,z_b^p)$ and use the derivatives to eliminate every nonconstant basis term. Taking the $p$-th root of each normalized root gives another list of rational functions with the same multiplicities and still with two fixed roots 0 and 1. A linear dependence of the three monic polynomials descends to this list. Indeed all three-column minors of their coefficient matrix vanish, and for the new list each such minor has $p$-th power the old one. Two columns are independent by coprimality and the degree pattern, so the new relation has three nonzero weights. We may therefore iterate the argument. A rational function that is a $p^s$-th power in $L$ for every $s$ is constant, as seen from the degrees of a reduced numerator and denominator. This proves the lemma in every characteristic. It is important here that the root list was complete, including all roots of all three polynomials.

## Applying the lemma after a deletion

Use the pairwise coprime rows from 07. If $D=t-1$, (1) of 07 implies $D>d$, and all scaled exponents $h_{i,Q}$ are nonzero in the field. There is a good deletion $j\ne i$ preserving some nonzero scaled multiplicity. The restricted univariate degree calculation still gives $D=t-1$, so in fact this deletion preserves all $t$ distinct incident factors without any merger. Index them by $a=1,\ldots,t$. Write
$$
 Q_a=A_a+\alpha_a x_i B_a,\quad
 \alpha_a=[x_i]Q_a\ne0,\quad
 A_a(0)=B_a(0)=1,\quad
 R_a=-A_a/(\alpha_a B_a).
$$
Here $A_a,B_a$ are polynomials in the $n-1$ outside variables. Each is a normalized strong ROP, for $B_a$ by the derivative observation in 05. They are relatively prime by irreducibility of $Q_a$. In particular each denominator is a unit at the origin.

After the deletion, the monic polynomials in $y_i=x_i^{s_i}$ with roots $(R_a|_{x_j=0})^{s_i}$ and multiplicities $h_{i,Q_a}$ admit a linear relation. The same is true with the roots $R_a|_{x_j=0}$ themselves. Indeed $s_i$ is 1 or a characteristic power, so vanishing of the three-column minors descends as in the lemma. The roots before the power are pairwise distinct by injectivity. Thus the affine lemma applies.

Write $\beta_a=R_a(0)=-1/\alpha_a$. Affine dependence of the restricted roots over the constants means that either all $\beta_a$ agree or all are distinct. This follows by evaluating $R_a=R_1+\lambda_a(R_2-R_1)$ on the deletion at the origin, with distinct constants $\lambda_a$. If they all agreed, the deletion keeping only $x_i$ would yield a zero sum of two scalar multiples of $(1+\alpha_1 x_i)^{s_iD}$ and a nonzero scalar multiple of $(1+\alpha_1 x_i)^{s_id}$, impossible. Hence all $\beta_a$ are distinct. No deletion $j\ne i$ can then identify any incident factors. Applying the affine lemma to each such deletion gives
$$
 R_a=(1-\lambda_a)R_1+\lambda_a R_2,\qquad
 \lambda_a=(\beta_a-\beta_1)/(\beta_2-\beta_1)                       \tag{2}
$$
on every deletion. The coefficients are the same for every deletion because the values at the origin are fixed.

## From compatible poles to one common denominator

We next justify the step from deletion identities to full identities (2). Clearing all denominators by their product would introduce overlaps. We instead construct a multilinear common denominator $B$ such that each $BR_a$ is a strong ROP.

Fix an outside variable $u$. In $u$ each $R_a$ is either constant or a nonconstant fractional linear function over the rational function field of the other outside variables. The second case occurs exactly when $Q_a$ contains $u$, since the commutator of $x_i,u$ at zero is nonzero for that base. These distinctions persist under all deletions other than $i,u$. Also $B_a$ depends on $u$ exactly when $[x_i u]Q_a\ne0$, by strong justification of $B_a$. In that case the pole is finite, otherwise a nonconstant $R_a$ has pole at infinity.

In this section assume $t\ge3$. The final step handles $t=2$ separately. On any such deletion all nonconstant $R_a$ in $u$ have the same pole. Indeed two distinct poles would give a third function with both poles by (2), since any third is an affine combination of any two with both coefficients nonzero. This contradicts its fractional linear form, including the possibility of a constant. The pole type, finite or infinite, persists by the coefficient test above.

Suppose some $B_a$ depends on $u$. Thus whenever another $Q_b$ contains $u$, also $B_b$ depends on it. On each deletion of an index other than $i,u$, the restricted $B_a$ and $B_b$ have the same normalized irreducible component involving $u$. Indeed, their roots in $u$ are the common finite pole just found. Remove factors independent of $u$ and apply Gauss's lemma, using normalization at zero.

To see that this equality holds before deletion, use the following elementary fact about strong ROPs. Make a graph of the essential variables with an edge for a pair whose normalized pair coefficient differs from 1. Its connected components are exactly the supports of the normalized irreducible factors. Edges cannot cross factors. Conversely the top split of each irreducible factor on at least two variables joins two nonempty sets with all possible cross edges, by the argument in 07. This also shows every component has diameter at most two. Setting outside variables to zero induces the corresponding subgraph because the surviving linear and pair coefficients are unchanged.

Let $C_a$ be the component containing $u$ in $B_a$. For any one or two vertices of $C_a$, choose paths of length at most two from $u$ to them. Their union uses at most five vertices, including $u$. Since $n-1\ge6$, one can delete an outside index off these paths. They still belong to the component at $u$ after deletion. Hence the corresponding vertices and all the designated linear or pair coefficients occur also in the original $u$-component of $B_b$. Here the coefficients on a component are those of the full polynomial restricted to that component, because all other normalized factors have constant 1. Reverse the argument to get identical supports and all linear and pair data. Determination by those data identifies the two full factors at $u$.

Take $B$ to be the product of the distinct normalized irreducible factors in the union of all $B_a$. The preceding argument shows they have pairwise disjoint supports. A variable $u$ occurring in $B/B_a$ cannot occur in $Q_a$, since otherwise it would occur in $B_a$ with exactly the same irreducible factor at $u$. Thus
$$
 BR_a=-\alpha_a^{-1}(B/B_a)A_a
$$
is a product of strong ROPs on disjoint variables and so is itself a strong ROP.

## Recovering the sum

For $t\ge3$ multiply (2) by $B$. Both sides give a relation among at most three strong ROPs on the $n-1$ variables. It holds upon every deletion and all denominators are nonzero under these substitutions. The unpowered one-read bound in the draft permits at most four dividing variables for a nonzero such sum. Therefore it holds identically. For $t=2$ the two identities in (2) are tautological and neither poles nor a common denominator are needed.

Define rational functions $v=(R_2-R_1)/(\beta_2-\beta_1)$ and $w=R_1-v\beta_1$ in the outside variables. We have $v(0)=1$, $w(0)=0$ and $R_a=w+v\beta_a$ for all roots. Use the original variable $X=x_i$ and the original multiplicities. Write $L_r$ for the leading coefficient of $G_r$ in $X$, and $d_r$ for its degree. Then
$$
 G_r(X)=\frac{L_r}{L_r(0)}v^{d_r}
       G_r\big((X-w)/v,\;x_{-i}=0\big),
$$
where $x_{-i}=0$ denotes setting every variable except the argument of $G_r$ to zero *before* substituting the displayed rational function. This follows by comparing the roots with multiplicities and leading coefficient.

The leading-coefficient conclusion of 07 gives $c_1L_1+c_2L_2=0$ for the two high rows. Thus their displayed scalar multipliers coincide since $d_1=d_2$. The original relation restricted to the $X$ axis implies that the whole sum is the third axis polynomial, evaluated at $(X-w)/v$, times $c_3$ and the difference of the third and first multipliers. Setting $X=0$ makes the sum zero and leaves the third axis factor nonzero, since that factor equals 1 when the outside variables are zero. The multiplier difference must vanish, making the whole sum zero. This contradiction proves the claim.
