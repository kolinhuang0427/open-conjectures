# Unequal degree two with matched derivatives

Preliminary owner argument, 2027-01-01 UTC. This note is outside the manuscript. It concerns an unresolved pattern after [15](15-binary-cubic.md) and works over any field.

After cancelling the common gcd, suppose that the three normalized full-support rows on $n\ge7$ variables have degrees two, two and one in each variable. Include the possibility of a square in either high row. Write the nonzero putative multiple of $P_{[n]}$ as
$$
 F=AB-\mu CD+\nu H,\qquad \mu,\nu\ne0 ,
$$
where each base is a valid full-support factor and $A=B$ or $C=D$ is allowed. As in [07](07-arbitrary-support.md), the leading coefficient at each variable vanishes globally. With subscripts denoting partial derivatives, this gives
$$
 A_i B_i=\mu C_i D_i. \tag{1}
$$
The sum $F$ is therefore multilinear and $F=\lambda P_{[n]}$ for some nonzero scalar $\lambda$.

**Proposed exclusion.** Suppose the names $C,D$ can be fixed once so that for every $i$ there are nonzero scalars $a_i,b_i$ with
$$
 C_i=a_i A_i,\qquad D_i=b_i B_i . \tag{2}
$$
Then no violation is possible. This includes every case with one high row a square. In fact, if $A=B$, all nonconstant irreducible multiplicities on the left of (1) are two, so both $C_i,D_i$ are scalar multiples of $A_i$ by multilinearity and unique factorization. This uses integer multiplicities in every characteristic. The case $C=D$ follows by swapping rows.

To prove the exclusion, (1) yields $\mu a_i b_i=1$ since all derivatives have nonzero constant. Partition the variables into groups by $a_i$, equivalently by $b_i$. Every nonconstant monomial of $A,B,C,D$ belongs to a single group. For instance if $i,j$ have different $a$ values, differentiating the two versions of (2) gives $a_i A_{ij}=a_j A_{ij}$ and hence $A_{ij}=C_{ij}=0$. Likewise $B_{ij}=D_{ij}=0$.

If there is just one group, $C=aA+1-a$ and $D=bB+1-b$. Since $\mu ab=1$, the quadratic product cancels and $F$ is a scalar combination of $A,B,H$ and a constant. The constant can be absorbed into the nonzero multiple of $H$ without affecting its nonzero linear coefficients. The unpowered single-read bound in the draft applies to these weakly 0-justified ROPs, contradicting $n\ge7$.

Otherwise choose $i,j$ from distinct groups. Then
$$
 \lambda P_{[n]\setminus\{i,j\}}
 =(1-\mu a_i b_j)A_i B_j+
   (1-\mu a_j b_i)A_j B_i+\nu H_{ij}.
$$
Each product uses two disjoint sets of variables because the derivatives belong to the respective groups. The derivatives are strong ROPs when nonzero by the sibling argument in [05](05-three-powered-products.md), applied twice for $H_{ij}$. Thus we have a sum of three unpowered single-read terms representing a nonzero scalar times a product of at least five variables, again impossible.

The matching hypothesis is additional. A product of two derivatives can admit several decompositions into multilinear factors. Equation (1) alone does not supply (2). Even when derivatives match at each variable, a single consistent ordering across all variables requires justification.

## Local matching can fail to give a global ordering

For an explicit example over $\mathbb Q$, use $n\ge4$ variables $a,b,c,d$ and any number of extra variables $u_j$. Let
$$
 x=a+b+\sum_j u_j,\qquad y=c+d,\qquad X=x+4ab,\qquad Y=y+5cd.
$$
Take
$$
 A=1+X+Y,\quad B=1+x+y,\quad C=1+2(X+y),\quad D=1+3(x+Y),\quad
 H=1+\frac{4(X+y)+3(x+Y)}5 .
$$
All five are distinct full-support valid ROPs. Within each polynomial the $a,b$ part, $c,d$ part and extra variables are disjoint, and each bivariate expression is read-once by shifting the two inputs of a product or using a sum. Slopes are constant within each base, respectively $1,1,2,3,7/5$. The only nonzero pair coefficients have values $4,5$ in $A$, $8$ in $C$, $15$ in $D$, and $16/5,3$ in $H$. None equals the corresponding squared slope.

For $i=a,b$ we have $C_i=2A_i,D_i=3B_i$, with the reverse ordering impossible because $A_i$ is nonconstant and $B_i$ is constant. For $i=c,d$ we instead have $C_i=2B_i,D_i=3A_i$, now forced in this other order. Both choices work for extra variables. A direct calculation gives
$$
 AB-\tfrac16 CD-\tfrac56 H=-(X-x)(Y-y)=-20abcd .
$$
Thus all quadratic coefficients in individual variables vanish as required, and even all coefficients through total degree three vanish. The number of dividing variables is only four. This demonstrates the limitation of inferring a common ordering from local matches and low-degree agreement. It leaves open whether all proper deletion identities in the required dimension could force a common ordering.

The [example check](16-matching-example.py) passed over the rationals for $n=4,7,12$ on 2027-01-01 UTC. Run it from the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/16-matching-example.py
```
