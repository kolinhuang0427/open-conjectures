# A characteristic-two restriction in the six-factor cubic case

Preliminary owner argument, 2027-01-01 UTC. The manuscript does not use it. We consider only the remaining unequal-degree cubic pattern of [14](14-cubic-obstruction.md) under the same full-support hypothesis. This argument uses no rigidity conclusion about moving roots.

## The pattern

Suppose $K$ has characteristic two and $R,S,U,V,C,D$ are six distinct normalized valid ROPs each involving all $n\ge7$ variables. Let $\mu,\nu$ be nonzero scalars. We claim
$$
 F=R^2 U+\mu S^2 V+\nu CD
$$
cannot be both nonzero and divisible by $P_{[n]}$. Every deletion is then a zero identity. All derivatives in the proof are formal partial derivatives of multilinear bases unless otherwise specified. Write $R_i=\partial_i R$ and $r_i=R_i(0)$, and use corresponding notation for the other bases. These first derivatives are strong ROPs, in particular their constants are nonzero, as in [05](05-three-powered-products.md).

By the leading-coefficient argument of [07](07-arbitrary-support.md),
$$R_i^2 U_i+\mu S_i^2 V_i=0$$
for every $i$. Since each derivative is multilinear, each irreducible multiplicity in either product is of the form $2\epsilon+\delta$ for $\epsilon,\delta\in\{0,1\}$. The representation is unique as an integer, including in characteristic two. Thus
$$
 S_i=a_i R_i,\qquad V_i=b_i U_i,\qquad \mu a_i^2 b_i=1
 \tag{1}
$$
for nonzero constants $a_i,b_i$. Partition the variables into groups by $a_i$, equivalently by $b_i$ since squaring is injective. Every nonconstant monomial of any of $R,S,U,V$ belongs to a single group. Indeed a mixed derivative across different groups would contradict (1) computed in the two orders.

## Divisibility under deletion

We use an auxiliary fact. If two strong ROPs $P,Q$ on a ground set of at least six variables satisfy $P_{-j}\mid Q_{-j}$ for every individual deletion, then $P\mid Q$. Here the subscript $-j$ denotes restriction, rather than differentiation.

Normalize irreducible factors to constant 1. Each factor in either polynomial is a strong ROP, and the factors in each polynomial have disjoint supports. Let $H$ be one factor of $P$ with support $T$. If $|T|\ge3$, then on all but at most one deletion $H$ stays irreducible by the top-split argument of 07. On each of these at least five deletions it must divide the restriction of an irreducible factor of $Q$. Each candidate needs at least $|T|-1$ variables from $T$, so only one candidate $J$ is possible by disjointness. It must contain all of $T$, since a missing element would have to be deleted on every such deletion. If $J$ contains an additional variable there is some pair straddling $T$ and its complement in $J$ whose pair coefficient differs from the product of its two linear coefficients. This follows by connectedness of the graph of a strong irreducible ROP, as in 10. Every successful deletion would have to hit this pair because the surviving $H$ splits off separately. At most two deletions can do so. Hence $J$ has support $T$, and the same restrictions as $H$ on at least five deletions. Determination by coefficients through degree two forces equality. If $|T|\le2$, restrict the argument to deletions outside $T$. There are at least four of them and only one candidate containing $T$. The same cross-pair argument rules out a larger support. This proves the auxiliary fact.

## Quadratic coefficients vanish

Using (1), the coefficient of $x_i^2$ in $F$ equals
$$
 R_i^2 W_i+\nu C_iD_i,\qquad W_i=U+V/b_i.
$$
Indeed the cubic terms cancel and $W_i$ is independent of $x_i$. It is also independent of every variable in the group of $i$. All variables of other groups have nonzero linear coefficients in $W_i$. Its constant $1+1/b_i$ must be nonzero by the displayed coefficient identity at the origin of the remaining variables. It is a strong ROP. To justify the tree structure, write $U=1+\sum_g U^{(g)}$ where each $U^{(g)}$ is the nonconstant part of its restriction to group $g$. Formula (1) expresses $V$ in terms of the same polynomials, each scaled by the common $b$ of that group. Taking a linear combination and using disjointness gives the assertion.

On deletion of any $j\ne i$, the square of the restricted $R_i$ divides the restricted product $C_iD_i$. Multilinearity makes each nonconstant irreducible multiplicity at most one in each of these three derivatives. Hence the restricted $R_i$ divides each restricted derivative. The auxiliary fact on the $n-1$ remaining variables now gives
$$
 C_i=R_i H_i,\qquad D_i=R_i J_i
$$
for strong ROPs $H_i,J_i$, since each quotient consists of a scalar and some disjoint irreducible factors of a strong ROP.

The product $\nu H_i J_i$ agrees with $W_i$ on every individual deletion outside $i$ by cancellation. This product is multilinear. If a variable occurred in both factors, after deleting any other variable both occurrences would persist by their nonzero linear coefficients and the resulting product would have degree two there. Thus $H_i,J_i$ use disjoint variables, making their product a single strong ROP. Determination through degree two, with constants accounted for, shows
$$ \nu H_i J_i=W_i . \tag{2}$$
In particular all quadratic coefficients of $F$ vanish. The cubic ones already vanished. It follows that $F=\lambda P_{[n]}$ for a nonzero scalar $\lambda$.

## More than one group

Suppose at least two groups occur and write $G$ for the group of $i$. By (2), $H_i,J_i$ have no variables in $G$ and together involve every variable outside $G$. The derivative of the multilinear $F$ satisfies
$$
 \lambda P_{[n]\setminus\{i\}}
   =(R+S/a_i)^2 U_i +\nu R_i(H_iD+CJ_i).
 \tag{3}
$$
The first term on the right contains no squarefree monomial involving any variable outside $G$. Indeed $U_i$ uses only variables of $G$, and the square has only even exponents. Taking the coefficient of $P_{[n]\setminus G}$ in the outside variables proves $R_i\mid \lambda P_{G\setminus\{i\}}$, since $R_i$ uses only $G$. As $R_i$ has nonzero constant, it must be constant. This works for every $i$, so $R,S$ are affine.

For different groups, a pair $i,j$ has a nonzero pair coefficient in exactly one of $C,D$ by (2), the constancy of $R_i$ and the strong justification of $H_i,J_i$. Its squarefree coefficient in $F$ is zero. The high rows contribute nothing because their squarefree coefficients come from $U,V$, which have no mixed terms across groups. Hence, with $t_i=d_i/c_i$,
$$
 [x_ix_j]C+[x_ix_j]D=c_i d_j+c_j d_i\ne0.
$$
In particular $t_i\ne t_j$. If $C$ has the nonzero coefficient, its label normalized by $c_i c_j$ is $t_i+t_j$. If $D$ has it, the corresponding label is $1/t_i+1/t_j$.

Choosing representatives of three distinct groups would give a triangle colored by which factor has the nonzero coefficient on each edge. Some color occurs on at least two edges. In that factor those two normalized labels are distinct. The third is either zero or another distinct nonzero label since the three $t_i$ are distinct. A strong ROP cannot have three distinct normalized labels on a triangle, since two pairs cross the same top split of the restricted three-variable tree. Thus there are at most two groups.

In two groups, choose $i,j$ in a group $G$ of size at least three. All first derivatives $C_i,D_i,C_j,D_j$ use only the other group by (2) and constancy of $R_i,R_j$. Differentiate (3) in $j$, equivalently differentiating the original $F$ in $i,j$. This gives
$$
 \lambda P_{[n]\setminus\{i,j\}}
 =(R+S/a_i)^2 \partial_i\partial_j U +\nu(C_i D_j+C_j D_i).
$$
Taking the coefficient of the full squarefree monomial on the other group leaves a constant on the right and $\lambda P_{G\setminus\{i,j\}}$ on the left, impossible.

## One group

Now $a_i=a$ and $b_i=b$ everywhere. Then $S=aR+1-a$ and $V=bU+1-b$. Neither $a$ nor $b$ equals 1 by distinctness. Substitution and (1) give
$$
 F=\eta U+\theta R^2+\kappa+\nu CD,\qquad
 \eta=\mu(1-a)^2 b\ne0
$$
for constants $\theta,\kappa$. By (2) the $H_i,J_i$ are constants, so each of $C_i,D_i$ is proportional to $R_i$.

Partition the variables again, this time by the connected components of the graph whose edges are the **nonzero** pair coefficients of $R$. This differs from the graph of commutator differences used for irreducibility. By the normalized gate rule in 08, every pair from a monomial of a strong ROP has nonzero pair coefficient. Thus $R=1+\sum_l Z_l$ where $Z_l$ is the nonconstant part on component $l$. Each $Z_l$ is read-once and its variables have nonzero linear coefficients. Proportionality of derivatives implies
$$ C=1+\sum_l \rho_l Z_l,\qquad D=1+\sum_l \sigma_l Z_l.$$
Indeed on any edge the proportionality constants agree by comparing mixed derivatives, and the first derivatives determine the nonconstant part of a multilinear polynomial.

In the expression for $F$, all $Z_l^2$ coefficients cancel by the vanishing of $[x_i^2]F$ for variables $i$ of component $l$. Thus
$$ F=\eta(U-J),\qquad J=1+\sum_l p_l Z_l+\sum_{l<k} q_{lk} Z_l Z_k .$$
Here $J(0)=1$ follows from $F(0)=0$, and $p_l\ne0$ by comparison of the linear terms with $U$. For one or two components $J$ is a normalized strong ROP. With two inputs $A=p_1Z_1,B=p_2Z_2$ the expression is $1+A+B+cAB$ with $c=q_{12}/(p_1p_2)$, which is read-once. Since the linear and pair coefficients of $U,J$ agree, determination gives $F=0$.

For at least three components, $J$ has no monomial of full support. Thus $U$ must have nonzero full monomial coefficient. In a normalized strong ROP this forces every nonempty subset to have a nonzero coefficient. All pair labels are nonzero and the normalized gate rule multiplies nonzero factors on any chosen subset. But the coefficient on any three representative variables from different components vanishes in $J$ and must agree with that of $U$, since $n\ge7$. This is a contradiction and completes the argument.

Together with the earlier preliminary reductions this leaves scaled degrees at most two for the full-support characteristic-two problem. An equal cubic triple there would have at most three odd incident multiplicities, contradicting (1) of 07. The argument does not exclude all smaller degrees or incomplete supports.

## Finite checks

Run from the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/15-deletion-test.py
```

For normalized strong ROPs over the binary field, all linear slopes are 1. The recursive gate rule permits normalized pair labels 0 and 1. Thus one can enumerate supports and graphs of the label-0 edges by disjoint unions and complete joins. Graph components are the normalized irreducible factors by the cross-pair argument. A projected divisor is a union of projected components. The script considers every normalized irreducible $P$ and normalized strong $Q$ satisfying the divisibility premise on all deletions, by first listing those compatible with the first deletion and then filtering on all others. This suffices for testing the auxiliary fact since a general $P$ is a product of disjoint irreducible factors. For $n=3,4,5,6,7$ the respective numbers of such pairs are 25, 160, 1,381, 15,517 and 215,825, with zero exceptions. The finite checks below six do not extend the proof's range.

The second test enumerates all triples of distinct nonzero slope ratios up to ordering and all eight edge colors in each triangle over fields of sizes 4, 8, 16 and 32. In all 8, 280, 3,640 and 35,960 cases, respectively, one factor would have three distinct pair labels. This tests the three-group exclusion only.
