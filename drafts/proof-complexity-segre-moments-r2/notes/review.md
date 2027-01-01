# Independent review of the moment obstruction and the static certificate

I began on 2027-01-01 at 00:56:55 UTC. I used only [cofactors](cofactors.md), [Tiles](tiles.md) and [static](static.md) as mathematical inputs and wrote [the checks](review.py) without reading the owner's programs. I found no gap in the three local arguments. Tiles refutes sufficiency of the positive quadratic test for degree-eleven moments. The static upper bound under failure of that test is valid, but its hypothesis excludes Tiles. A separate cubic argument below gives an upper bound of 18 for Tiles.

This is a side calculation. I assume the companion [lower bound for static degree](../../proof-complexity-cp-sos-degree-r2/notes/proof.md) and [existence up to the lower moment cutoff](../../proof-complexity-cp-sos-degree-r2/notes/moment-cutoff.md) where explicitly used. I did not review those proofs, check external priority or verify the historical attribution of the product vectors. This review makes no novelty or promotion claim.

## Degree accounting in the cofactor argument

Write $F=XY-A$, $d=\det X$. Then $L_i F=dY_i-W_i$. The equations are cubic, so at $D=2r+3$ all multipliers through $2r$ are allowed. The Gram form $E(fg)$ is positive semidefinite for $\deg f,\deg g\le r+1$. In particular a zero norm in this space permits testing against every element of the space.

* If $v^\top C v=0$ for some $v\ne0$, all the nonnegative terms $E((L_i v)^2)$ vanish. After a constant change $H v=e_r$, the last column of $\operatorname{adj}(HX)$ equals $(\det H)(\operatorname{adj}X)v$. Thus the full list of signed maximal minors on the first $r-1$ rows has zero norm. Substitution preserves the degree limits and normalization.
* For a $t$-minor $J$, $0\le t\le r-2$, expand the augmented determinant in its last column. Using $XB$ in place of the unit column gives larger minors times degree-two entries of $B$, with error terms equal to $t$-minors times entries of $XB-I$. Those entries are constant linear combinations of the transformed equations. After multiplying by $J$, the equation multipliers have degree $2t$, and the two factors in the Gram pairing have degrees $t+1$ and $t+2$, both at most $r$. Repeated columns contribute zero. Hence $E(J^2)=0$ all the way to $J=1$, impossible. For $r=1$ the cofactor is already 1.
* In $R=W_i[j,k]y_i[l]-W_i[l,k]y_i[j]$ the $dY_i$ terms cancel. The equation multipliers for $R$ have degree $r$, so those for $R^2$ have degree $2r$ **even though** $\deg R^2\le 2r$. The largest individual product with an equation costs $2r+3$. Only after this step is $R$ orthogonal to $d z_i[t]$ of degree $r+1$. Multiplying the equation representation of $R$ directly by $d z_i[t]$ would exceed the cutoff.
* Both replacements in the exchange of two $W_i$ factors use degree $2r-2$ multipliers. Testing $R$ against $Z_i$ gives the range condition. If all Gram matrices vanish, every coordinate of $Z_i$ is orthogonal to $d z_i[k]$. The same replacement gives $E(W_i[j,k]^2)=0$. This would make $\operatorname{tr}(A^\top C A)=0$, contradicting positive definiteness and full row rank. No division by a variable or boundedness hypothesis is needed.

In the square-slice case, replacing each $M_t$ by $M_t H$ with $H$ the inverse of the selected combination acts on $M_k^\top C M_t$ by congruence. Using the identity combination gives $C M_t=M_t^\top C$ in the new coordinates. The other equations then give $C[M_k,M_t]=0$. Since $C$ is invertible, the conjugates by $C^{1/2}$ are commuting real symmetric matrices. Their common eigenbasis gives the claimed real decomposition. The reverse direction follows by evaluation and the cofactor result.

## Exact Tiles obstruction

The two lists of ten triple determinants in lexicographic order are
$(-1,1,-1,-1,-1,2,-1,-2,3,-1)$ and $(-1,-1,-2,1,3,1,-1,-1,1,-2)$.
Thus each nonzero factor can be orthogonal to at most two vectors in its list. Two factors cannot cover five products. Also $AU=0$, $U^\top U=\operatorname{diag}(2,2,2,2,9)$ and $\det(AA^\top)=36$. Hence the row space is exactly the orthogonal complement and contains no nonzero product. Four summands spanning it would violate this fact.

The nine independent exchange constraints on the ten coordinates of a symmetric $C$ have one-dimensional solution space. The projector obtained from $C=(AA^\top)^{-1}$ satisfies all nine, giving a positive definite solution. For the stronger test, I built the linear map on $Z$ by antisymmetrizing the matrices $M_k^\top Z$. I then checked **directly** on the 78 entries of symmetric $G$ that $RG=0$ and the exchange equations together have rank 78. This rules out even indefinite nonzero $G$.

For comparison, the parametrization $G=KDK^\top$ is exhaustive because $K$ has a left inverse $J$, and $KJ$ fixes the columns of $G$ and of $G^\top$. The computed ranks are 9 for $R$ and 6 for the reduced exchange system. With free coordinates and upper-triangular entries in increasing lexicographic order, the following zero-based rows work.

| Orientation | Selected rows | Determinant |
| --- | --- | ---: |
| Original | 0, 1, 2, 3, 5, 9 | 36 |
| Transposed | 0, 1, 2, 3, 4, 10 | -36 |

The original row choice gives zero in the transposed case. The two calculations use different minors. Only the first orientation is needed. Thus degree 11 is impossible, and the companion existence result would make 10 the last feasible degree.

## Static upper bound

For $F=\sum_i T_i-A$, $S-(I-M)=FB$ and $\sum_{j\ne i}T_jv-(-T_i v)=Fv$ when $Av=0$. In the replaced-column determinant, each difference costs one equation and each of the remaining $r-1$ columns has entries of degree at most $p$. Its source determinant is identically zero since all columns lie in the span of at most $r-1$ left factors. The target determinant is a coordinate of $-T_i v$ since $\operatorname{adj}(I-x b^\top)x=x$ as a polynomial identity. This also holds in dimension one, including singular $I-M$. Choosing the columns of $I-BA$ proves membership at cost $r$.

Separation applies to a nonempty open convex cone disjoint from a linear subspace. The separating functional vanishes on the subspace by scaling, and continuity at the origin fixes the separation level at zero. Testing on $vv^\top+\epsilon I$ and letting $\epsilon\downarrow0$ gives a nonzero positive **semidefinite** separator in $\mathcal Q$. Singularity causes no problem. One nonzero square factor suffices, and rescaling it by $c$ requires scaling the whole form by $c^2$.

Replacing either factor of a quadratic minor adds at most $p$ to the multiplier degree, including when the other factor has already been replaced. Thus the projected sum of squares vanishes at multiplier degree $pr$. Writing $s=\sum_i x_i$, the error $s^2-1=(s+1)(s-1)$ uses multipliers of degree at most $p$. The variance identity gives the claimed sign, and the displayed squares have degree at most $2p\le p(r+1)$. This proves the upper bound, with equality conditional here on the companion lower bound. For $r=1$ the pairwise sum is empty, which is allowed.

For the two pencils the restricted minors are $u_1^2$ and $u_1^2+u_2^2$. The nilpotent pencil perturbed as in the note is upper triangular with distinct real diagonal entries for every real $t\ne0$. The identity slice keeps the first flattening of rank $r$ at the limit, forcing border rank at least $r$. The perturbations give the reverse bound.

## Additional bound for Tiles by cubic forms

As in [static](static.md), cost $h$ bounds the equation multipliers by degree $p(h-1)$. The following argument gives an equation-only refutation at degree at most 18 and leaves open whether a lower degree suffices.

The products of restricted minors by linear forms span all homogeneous cubics in the four row variables. Indeed a linear functional killing these products gives a symmetric tensor $H_{abc}$ of its values on $u_a u_b u_c$. Each slice $H_{ab c}$ with $c$ fixed annihilates every restricted minor and so is $h_c C_{ab}$ by the dimension calculation above. If some $h_c\ne0$, symmetry gives $C_{ab}=h_b C_{ac}/h_c$ for every $a,b$, contradicting invertibility. The script independently checks rank 20 for these 36 cubics.

Fix one summand and write $M=T_iB$. For every constant $\lambda$, membership applies to $u=\lambda^\top M$ because $\lambda^\top T_i$ is still a scalar times a product. Each restricted minor evaluated at $u$ vanishes at cost $r+1$. Multiplication by one coordinate and the cubic span give $u_a u_b u_c=0$ at cost $r+2$. Coefficients in $\lambda$ can be extracted by finite real interpolation without increasing cost. Since $M=x b^\top$, the coefficient of $\lambda_a\lambda_b\lambda_c$ is a positive integer multiple of $M_{aa}M_{bb}M_{cc}$, including repeated indices. Consequently $(\operatorname{tr} M)^3=0$ at cost $r+2$.

On the other hand $\det S=0$ identically. Telescoping from $S$ to $I-M$ gives $1-\operatorname{tr}M=\det(I-M)=0$ at cost $r$. Multiplying by $1+\operatorname{tr}M+(\operatorname{tr}M)^2$ and adding the cubic identity gives $1=0$ at cost $r+2$, or degree $3(4+2)=18$. Combining this with the assumed lower bound gives $15\le D_{\rm static}\le18$. The computation checks the cubic span. The conversion to an equation certificate is analytical.

## Reproduction

Run from the repository root with SymPy 1.14.0.

```sh
.venv/bin/python -B drafts/proof-complexity-segre-moments-r2/notes/review.py
```

The script uses exact rational matrices and polynomial rings. It checks the cofactor descent and the $R^2$ identity with an identity slice for $r=2,3,4$. It expands the individual static multipliers and their full polynomial sum in the following cases, using a fixed extra unit factor for the four-mode examples.

| Target | Nonzero multipliers | Largest multiplier degree for $p=3,4$ | Largest equation product degree for $p=3,4$ |
| --- | ---: | ---: | ---: |
| Single row from $I_2$, $r=1$ | 3 | 3, 4 | 6, 8 |
| Both pencils, $r=2$ | 8 | 6, 8 | 9, 12 |
| Both pencils, $r=3$ | 15 | 9, 12 | 12, 16 |

The repository-root run at 01:01:55–01:01:57 UTC on 2027-01-01 exited 0 and printed `PASS (local algebraic checks only)`. These finite checks cover the examples and degree arithmetic. The two companion lower bounds remain external inputs to this review.
