# Tight three- and four-generator profiles

Owner exploration, 2027-01-01 UTC. This follows [17](17-envelope.md), [19](19-degrees.md) and the [packet argument](packet-elimination.md). The count on the four-generator affine model already appears in [04](04-tensor-and-interpolation.md). Here we allow arbitrary nonnegative powers and mixtures in each block. The result is confined to the disjoint-block model. No global conjecture or formal bound has been replaced.

## Claims

Take the hypotheses of the packet argument, with at least three designated variables per block, and assume the weighted sum $F$ is nonzero and divisible by all of them. In each of the following two profiles let $q$ be the number of generators available per block, with $m$ the row budget and $r$ the number of blocks.

* At $(m,q,r)=(11,4,6)$ this is impossible.
* At $(m,q,r)=(5,3,3)$ the local products used by the rows in each block lie in an affine pencil even if the generators themselves were not assumed to. Up to labelling the rows, choosing the base and direction independently in each pencil and scaling all weights, the only possible slopes and weights are
$$
 \begin{array}{rrr|r}
 1&1&1&1\\
 1&-1&-1&1\\
 -1&1&-1&1\\
 -1&-1&1&1\\
 0&0&0&-4
 \end{array}
$$
and the characteristic cannot be two. This is the [adversarial example's](../REDTEAM.md) cancellation pattern. Its construction in characteristic three realizes the pattern. The assertion does not promise generators realizing it over every field of other characteristics.

The proof treats formal coefficients in any unused variables as elements of the coefficient field. It uses the size of each block only through the common nonconstant restriction under one deletion and the equal positive degree of the generators in that variable, as in 19.

## A whole coefficient space in one block

For the two profiles put $d=3,2$, respectively, so $q=d+1$ and $m=qd-1$. The unrelaxed elimination step of 19 applies at every row count here. The critical sequences of surviving counts are
$$
 11\to8\to6\to4\to3\to2\to1,\qquad
 5\to3\to2\to1.
$$
Removing $d+1$ instead of $d$ rows at the first step forces zero before or at the end. Removing $d$ at both first and second steps would also force zero. Starting with one fewer row forces zero, so every available row is used.

In a fixed block let $L_i$ be the local row polynomials. Let $W$ be the span of all scalar coefficients of $F$ viewed as a polynomial in the variables outside this block. Thus $W\ne0$, every $f\in W$ vanishes on the designated deletions, and $W$ is contained in the span of the $L_i$. A set of rows is removable by a suitable linear functional on this block if and only if its local span does not contain $W$. Therefore **any $d+1$ rows span a space containing $W$**.

Fix a nonzero $f\in W$, and consider the high and low rows and the $q$ high sets of 19. Every removable set has at most $d$ rows. If a low row existed, all low rows together would number at most $d-1$, since one high row can be added. Each high set would have at most $d-1$ members since one low row can be added. These counts total at most $(q+1)(d-1)<m$. Thus there are no low rows. This holds for every nonzero $f\in W$.

Use the full high sets now, allowing overlaps. Set
$$
 C_t(f)=\{i:e_{i,t}>\min_{Q}\nu_Q(f)/w_Q\},
$$
where $Q$ runs over factors of generator $G_t$ containing the chosen designated variable, $w_Q$ is its multiplicity in $G_t$, and $e_{i,t}$ is the row exponent on $G_t$. Each $C_t(f)$ is removable and their union covers the rows. Work over an infinite field extension if needed. Linear ranks and the polynomial hypotheses persist. Choose $f$ simultaneously minimizing all the finitely many valuations on $W\setminus\{0\}$. This is possible because for each valuation its increase from the minimum specifies a proper linear subspace. Then
$$
 C_t(g)\subseteq C_t(f)\qquad(0\ne g\in W).
$$

All $q$ sets have size at most $d$ and cover $qd-1$ rows. Either one set has size $d-1$ and all the others have size $d$, without overlaps, or all have size $d$ and just one row is counted twice. Since $q\ge3$, some size-$d$ set $C_t(f)$ consists entirely of rows belonging to no other set. Every one of those rows must belong to $C_t(g)$ for every nonzero $g\in W$.

Let $U$ be the local span of these $d$ rows and $a=\min_{i\in C_t(f)}e_{i,t}$. Every element of $U$ is divisible by $G_t^a$. A nonzero $g\in W\cap U$ would therefore give $\min_Q\nu_Q(g)/w_Q\ge a$, losing a minimum-exponent row from $C_t(g)$. This is impossible, so $U\cap W=0$. But adding any one further row to $U$ gives a space containing $W$. It follows that $\dim W=1$.

## Crossings between blocks

Because $W$ in each block has dimension one, contracting on any other block while preserving a nonzero sum leaves the same coefficient space in the present block. Indeed the new space is a nonzero subspace of the previous one. Thus any removable set in this block is still removable after intersecting it with the surviving row set. In particular every removable $d$-set in one block must meet every removable $d$-set of any other block. Otherwise two successive removals would each cost at least $d$ rows.

In each block partition the rows into $d$ removable sets of size $d$ and one residual set of size $d-1$, assigning a doubly counted row to just one set if needed. A large set from one partition must meet every large set of another exactly once. It has no room to meet the residual set. Therefore the residual set is identical in all blocks. The remaining $d^2$ rows give partitions into $d$ disjoint $d$-sets with no repeated pair inside sets from different partitions. Hence
$$
 r d\binom d2\le\binom{d^2}2,\qquad r\le d+1 .
$$
For $d=3$ this excludes the six blocks. For $d=2$ this forces all three perfect matchings on the same four rows, with one common singleton.

## Recovering the ternary slopes

Fix a block at $d=2$ and label the common singleton 5. Any pair containing 5 is disjoint from at least one of the large pairs in a different block. Hence that pair cannot be removable. The local coefficient line $W$ lies in $\operatorname{span}\{L_5,L_i\}$ for all $i\le4$. It vanishes at zero, and the rows have constant 1. It follows that $L_i-L_5$ is nonzero and spans $W$ for each $i$. Write $L_i=L_5+t_iB$ with $B$ spanning $W$. The two row polynomials of each removable pair are identical, since otherwise their difference would span $W$. The two pairs in this block have distinct values, or all four would be removable. Relabel the matchings and rescale $B$ in each block. The slope rows are now
$$
 (1,1,1),\ (1,v,w),\ (u,1,w),\ (u,v,1),\ (0,0,0),
 \qquad u,v,w\notin\{0,1\}.
$$

As in 17, independence of the pencil basis gives zero moments on every proper subset. Normalize the fourth weight to 1. The first two columns and their product give the first three weights $uv,-u,-v$. Indeed subtract the first-column moment from the product moment to recover the second weight, and likewise use the second column for the third weight. The first and third columns and their product give the second weight $-u$ times the third, and the fourth weight $-w$ times the third. Comparing with the previous values forces $v=-1$ and $w=-1$. Using the second and third columns gives $u=-1$ as well. As $u\ne1$ the characteristic is not two. The empty moment gives the last weight $-4$. Conversely the displayed rows have top moment 4 and every proper moment zero, verifying the claim.

## Checks

Run the [finite test](18-tight-profiles.py) from the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/18-tight-profiles.py
```

At 2027-01-01 02:23:06 UTC the script had enumerated the 15 and 15,400 respective partitions on 5 and 11 rows. Of them 2 and 36 respectively meet a fixed partition in the required way. Every cross-intersection and residual-set conclusion held. The equation test found exactly the displayed normalized ternary solution over each prime field of sizes 3, 5, 7 and 11. It tests the slope moments only.

In particular, by the alternative numerical test for 11 in 17 the disjoint-block model admits the all-orders bound even if the 444444 option is replaced by 222 at that budget. This is a bound for this model only. The more conservative table of 17 does not need the present note.
