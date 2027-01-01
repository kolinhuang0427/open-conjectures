# Equal row degrees at the four-degree boundary

Preliminary extension of [07](07-arbitrary-support.md), [09](09-incident-graph.md) and [10](10-affine-rigidity.md). Owner analysis on 2027-01-01 UTC. The checked manuscript does not use this note.

Consider a violation at $(m,k)=(3,2)$ after restricting to a minimal support on $n\ge7$ variables and removing the common gcd. The graph in 09 joins two variables if they occur together in any one valid factor. For an anchor variable $x_i$, use $s_i$ for the scale of 07, and write $Q_a$ for the incident factors, with original powers $e_a$ and scaled powers $h_a=e_a/s_i$.

**Proposed exclusion.** There cannot be an anchor with scaled degrees $(4,4,4)$. By (1) of 07 such an anchor would have six distinct incident factors, all $h_a$ nonzero in the field. Each row therefore has two positions at the anchor, occupied by two distinct factors. In particular in positive characteristic $s_i$ is the largest characteristic power dividing each $e_a$.

## 1. Usable deletions

Call a deletion $j\ne i$ usable at this anchor when it keeps all six incident factors distinct. At least two deletions are usable. Indeed at most four are bad in the sense of 07, identifying factors across rows. Among the rest, a merger of two factors within one row would leave fewer than six roots. If any row still had a root of multiplicity nonzero in the field, the Wronskian estimate in 07 on this deletion would give degree at most $5-2=3$ since the degrees are equal. Otherwise both factors must have merged in every row. This can occur on at most two deletions by determination through degree two.

If there is such a simultaneous merger on a deletion $j$ that is not bad, then there are at most two bad deletions. Indeed on deleting $j$ the two positions within each row now coincide. Each bad deletion $k$ identifies a triple, so deleting both $j$ and $k$ makes all six projected factors coincide. Three choices of $k$ would force them to coincide already after deleting $j$, contrary to the choice of $j$. Thus there are at most four unusable deletions in every case.

## 2. Root configurations on a usable deletion

Fix a usable deletion. In this section write $X=x_i$ and denote the remaining outside variables by $z$. Work over an algebraic closure of the original ground field $K$. Regard the six projected $Q_a$ as affine forms in $X$ over $K(z)$, with six distinct finite roots $r_a$. The distinctness follows from Gauss's lemma, since all bases are irreducible and primitive. As in 10, the scaled polynomials in $X$ with these roots and exponents $h_a$ are linearly dependent over $K(z)$. The descent from the actual identity follows by vanishing of the three-column minors before and after Frobenius on the entries. Any two of the degree-four polynomials are coprime, so the relation is unique up to scaling and has all coefficients nonzero.

**Projective rigidity.** A fractional linear change of $X$ over $K(z)$ sends the six roots to distinct finite elements of $K$. To prove this, first send three of the roots to distinct finite constants by a fractional linear change. Use a further constant change if necessary to keep the other roots finite, possible over the infinite field $K$. The degree-four products remain dependent by the invertible change of variables on homogeneous binary forms of degree four. Multiplicities are unchanged.

Write the transformed relation as $A+B+C=0$, absorbing its scalar weights into the rows. For each derivation $\delta$ use $W_\delta=(\delta A)C-A(\delta C)$. As in 10, the Wronskians in $X$ and any outside parameter are divisible by the product of the six root factors with their multiplicities reduced by one. That product has degree $12-6=6$. The nonzero Wronskian in $X$ has degree at most six by equality of degrees. Thus $W_{\partial_{z_j}}/W_{\partial_X}$ is a polynomial of degree at most two. At each root its value is the negative derivative of the root in $z_j$. The three fixed roots make the polynomial zero. All six roots therefore have all ordinary parameter derivatives zero. As in 10, in positive characteristic take simultaneous characteristic roots of the root list, using the minor test to preserve the relation. Three roots are still finite distinct constants at each step. Iteration gives constancy of all six. In characteristic zero no descent is needed.

**A common matrix.** It follows that there is an invertible-over-$K(z)$ matrix $M$ with polynomial entries in $K[z]$ and no nonconstant common divisor of the entries, and six pairwise nonproportional constant vectors $v_a\in K^2$, such that
$$M v_a=H_a(z)\begin{pmatrix}[1]_X Q_a\\ [X]_X Q_a\end{pmatrix}.$$
Here $Q_a$ denotes its restriction on the chosen deletion, and the two entries on the right are coefficients as a polynomial in $X$. Indeed a common projective coordinate change on roots induces one on the coefficient lines of the linear forms, by the inverse linear substitution. Clear denominators and remove the gcd of the four matrix entries. Each coefficient column of a $Q_a$ is primitive, so $H_a$ is a polynomial by Gauss's lemma. The $H_a$ are pairwise coprime since a common divisor of two would divide all matrix entries.

Each entry of $M$ has degree at most one in each $z_j$. To check this, let $\ell$ be the largest degree in one $z_j$ among the entries. Over the rational function field of the other variables, homogenize the matrix in that variable to degree $\ell$. No point of the projective line, even after algebraic extension, makes all four entries zero. At finite points this follows from primitivity by Gauss's lemma, and at infinity from the definition of $\ell$. For each of the six $v_a$ the resulting pair of homogeneous forms has a common divisor of degree at least $\ell-1$ because its reduced ratio is a ratio of polynomials of degree at most one in $z_j$. More explicitly the dehomogenized pair reduces to the primitive coefficient pair of $Q_a$ over that univariate polynomial ring. Its maximum degree is at most one, and simultaneous degree loss upon dehomogenization accounts for a common factor at infinity. These six common divisors are pairwise coprime and each divides the homogeneous determinant, by completing the corresponding $v_a$ to a basis. Hence $6(\ell-1)\le2\ell$, which forces $\ell\le1$.

It follows that each $H_aQ_a$ is multilinear and that the variables of $H_a$ are disjoint from those of $Q_a$. All six products lie in a common two-dimensional space over $K$ by the displayed matrix expression.

## 3. Factoring the rows on this deletion

On the chosen deletion write each normalized row as
$$G_r=V_r\prod_{a\text{ in }r} Q_a^{e_a},$$
where $V_r$ contains exactly the contributions from factors outside the anchor. Recall that these identities use the original exponents. Define
$$
 P_r=\prod_{a\text{ in }r}(H_aQ_a)^{e_a}.
$$
The polynomials $P_r$ have a unique linear dependence up to scale over $K(z)$, since the $G_r$ do. It can be chosen over $K$. In fact $P_r$ is obtained from a product of constant-coefficient linear forms in two variables by substituting the two forms given by the columns of $M$. All products are homogeneous of the same degree $4s_i$ before substitution. This substitution on binary forms followed by dehomogenization is invertible over $K(z)$. The coefficient matrix before substitution is over $K$, so dependence already holds there.

Consequently the three rational functions
$$ V_r/\prod_{a\text{ in }r} H_a^{e_a} $$
differ only by constant factors, by uniqueness of the relation and the nonzero constant row weights. Their denominators are pairwise coprime across rows. Thus they are polynomials. Every $H_a$ divides a $V_r$ and has nonzero constant term. Normalize all factors to constant 1 and denote the resulting common quotient by $L$. We have
$$
 F_a=H_aQ_a,\qquad
 G_r=L\prod_{a\text{ in }r}F_a^{e_a}.                                      \tag{1}
$$
Every $F_a$ is a normalized strong ROP. The factors of $H_a$ are valid restricted factors from $V_r$ and are disjoint by multilinearity. They are also disjoint from $Q_a$ within this position. Distinct positions share no irreducible factors, since the $H_a$ are pairwise coprime and independent of $X$, and all $Q_a$ are distinct irreducibles involving $X$. As normalized members of a common two-dimensional space, the six distinct $F_a$ lie on an affine line. Thus every coefficient is an affine function of a single scalar parameter taking six distinct values at the six positions.

## 4. Coverage of every variable

We first work on a single usable deletion. A retained neighbor $u$ of $i$ occurs in some $Q_a$. Two facts follow from the affine line.

1. The linear coefficient of $u$ is nonzero at at least five positions, being affine and nonzero somewhere. Thus at least two rows have both positions containing $u$. These two rows each use two distinct irreducible factors involving $u$, one in each position, and the sets across those two rows are disjoint. The restricted budget at $u$ is two, so $L$ cannot involve $u$. Otherwise a common irreducible factor at $u$ in $L$ would have to coincide with one of the two factors already present in *each* of these rows.
2. The difference $[Xu]F_a-([X]F_a)([u]F_a)$ is a polynomial of degree at most two in the parameter. It is nonzero at some position, by validity when $u$ occurs in $Q_a$. It vanishes whenever $u$ is absent from $Q_a$, even if $u$ occurs in $H_a$. Hence $u$ occurs in at least four of the six $Q_a$.

Every retained variable other than $X$ must be such a neighbor. Suppose $w$ is a nonneighbor. No irreducible factor in the original rows can contain both $w$ and a retained neighbor $u$. Indeed it would still be a valid factor involving both variables after the chosen deletion. Since $L$ omits $u$, by (1) it would have to occur in some $H_a$, as $w$ occurs in no $Q_a$. Thus $[uw]F_a-([u]F_a)([w]F_a)$ would be nonzero somewhere, and then nonzero at at least four positions. Yet it can only be nonzero when $u$ occurs in $H_a$, possible in at most two positions by fact 2. This is a contradiction. There are at least $n-4\ge3$ retained neighbors of $i$ by 09, and $w$ cannot have that many nonneighbors by the same result.

Thus $L=1$ for each usable deletion. Because there are at least two usable deletions, every other variable is a neighbor of $i$ in the original rows.

**Propagation.** Every variable $u$ has scaled degrees $(4,4,4)$ with the same scale $s_i$. To see this, choose a usable deletion retaining $u\ne i$. Two rows have degree $4s_i$ in $u$ by fact 1 and (1), and no row has larger degree there. These are the degrees before deletion too. In fact each original factor containing $u$ keeps that variable by the linear coefficient condition. Some $Q_a$ contains $u$, so $s_u$ divides $s_i$ by the exact characteristic valuation of $e_a$. By 10, $4s_i/s_u\le4$. Thus $s_u=s_i$ and there are six distinct incident factors at $u$ in the original rows, by 10 again.

It remains to verify that the third row also has degree $4s_i$ in $u$. If the $X$ slopes of the $Q_a$ vary, then they are pairwise distinct by affineness. Every deletion outside $i$ is usable at $i$. Choose one retaining $u$ which does not merge the two $u$ factors within any row whose two positions would be needed for this check. More precisely, a merger at $u$ is impossible within a row with a position $Q_a$ containing $u$, since the other factor either also involves $i$ and remains distinct, or misses $i$. By fact 2 at most one row has neither $Q_a$ containing $u$. For that row at most two outside deletions merge its two $u$ factors, and there are $n-2\ge5$ choices avoiding $i,u$. This gives a choice keeping two distinct $u$ factors in every row. If instead the $X$ slopes are constant, the difference in fact 2 has degree at most one as a function of the parameter. Then at most one position can be missing $u$ from $Q_a$, so every row has a $Q_a$ containing $u$ and the same nonmerger argument applies.

For the chosen deletion there are two $u$ factors in every row and $L=1$. Since each $F_a$ is multilinear, both positions in each row must involve $u$. This gives the desired degree in the third row. Consequently on *every* usable deletion retaining $u$ both positions in each row contain $u$, by (1) and the actual degrees. Each such position contains exactly one normalized irreducible factor involving $u$.

## 5. Choosing one or two coordinates that fix the positions

Fix an initial usable deletion $j_0$ and its six polynomials $F_a$ from (1). Choose a linear coefficient distinguishing two of these polynomials if possible. Otherwise use a distinguishing pair coefficient. One exists by determination through degree two. Let $E$ consist of the one or two variable indices of that coefficient and designate one $u\in E$ as the new anchor.

On the initial deletion the six positions contain six distinct irreducible factors at $u$, one at each position. These are restrictions of the original six factors at $u$, with no merger because all six occur. Keep their position labels across all subsequent deletions. The row of each position stays fixed, and the exponent attached to that position is the original exponent of its $u$ factor, by (1) and unique factorization.

Every deletion $j\notin E$ is usable at $u$. For $E=\{u\}$ the six slopes at $u$ are distinct, so this is immediate. For $E=\{u,v\}$ the six projected polynomials on $u,v$ have fixed slopes and six distinct pair coefficients. In any one position, either the irreducible factor at $u$ also contains $v$ and contributes this pair coefficient, or it misses $v$ and the coefficient equals the product of the common slopes. At most one position is of the latter kind. Thus the six original incident factors at $u$ remain distinct under every deletion outside $E$. By propagation the preceding construction of (1) applies to this new anchor on each of those deletions. Its position polynomials will be denoted by $F_{a,j}$.

Every such construction uses the same distinguishing coefficient at each position. In the pair case, note that the slopes at $v$ of all six original factors incident to $v$ are identical, because they were already identical on $j_0$, with distinct factors preserved there. Thus in the unique possible position lacking $v$ in the anchor factor, the product of the common slopes still gives its pair coefficient. The other positions have their coefficients prescribed by the anchor factors themselves. Let $\tau_a$ be the six distinct values of the distinguishing coefficient. Every coefficient on a given deletion now varies affinely in these same values $\tau_a$.

## 6. Gluing the positions

For each original variable $w\ne u$, assign its two incident factors within each row to that row's two positions, using any deletion outside $E$ that retains $w$. This assignment is independent of the deletion. Indeed whenever an anchor factor itself contains $w$, its assignment is prescribed. If there is at least one such position in each row then there is no ambiguity. Otherwise one row misses $w$ in both anchor factors. At the other four positions $w$ is in the anchor factor by fact 2. The $w$ slopes at those four positions are fixed, so the affine dependence on $\tau_a$ determines them at the other two as well. This dependence cannot be constant. Otherwise the normalized commutator difference for $u,w$ would have degree at most one in $\tau_a$, despite being nonzero at four positions and zero at two. Thus all six slopes at $w$ are distinct, which fixes the remaining assignments. In these arguments, the position containing a factor at $w$ is always unique because the row keeps its two distinct factors at $w$, by the saturation conclusion in section 4.

In particular a single original factor involving several variables gets one common assignment. For any two of its variables use a deletion outside $E$ preserving both. Such a deletion exists because $n-|E|\ge5$. The restricted factor is irreducible and involves both, so it occupies one position on that deletion. The same holds for the original exponent, which is the exponent of that position, seen on any deletion keeping a variable of the factor.

For each position let $F_a^*$ be the product of all its assigned original factors. These factors have disjoint variable sets within the position, because each variable has exactly one factor assigned there. Thus $F_a^*$ is a normalized strong ROP. Its restriction to deletion $j\notin E$ is $F_{a,j}$. To check this, every surviving original factor keeps at least one variable, and its assignment there is the one just recovered. There are no additional factors because $L=1$, and the polynomials are normalized. Also the original normalized rows are the products of their $F_a^*$ raised to their position exponents.

On at least five deletions all six $F_a^*$ depend affinely on $\tau_a$. For each $a$, subtract from $F_a^*$ the affine interpolation of $F_1^*,F_2^*$ at $\tau_a$. This sum of at most three strong ROPs vanishes on at least five deletions, so must be zero by the unpowered bound in the draft. Hence all six original position polynomials lie on an affine line.

The original three rows are therefore obtained by substituting two polynomials into three homogeneous binary forms of the common degree $4s_i$. Their same scalar combination vanished on the initial deletion. The two substituted polynomials there are linearly independent over the ground field by their different $\tau$ values and normalization. A homogeneous binary form vanishing on such a pair is identically zero, since over the algebraic closure it factors into linear forms and the polynomial ring is a domain. Thus the full sum was zero too. This proves the proposed exclusion.

## What this leaves

In the proposed degree-four case all six positions are now necessary, and their row degrees must be $(4,4,2)$ or $(4,4,3)$ after scaling. The low row cannot have degree one since it has two incident factors. The argument does not settle these cases or the possibilities with lower degrees. It does not resolve the full $(m,k)=(3,2)$ problem.
