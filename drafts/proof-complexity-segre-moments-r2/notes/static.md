# A matching static degree in the absence of a positive quadratic test

Owner follow-up, 2027-01-01 UTC. This is separate from the [refuted equivalence](../PITCH.md). It requires mathematical and priority review.

Let $p\ge3$, $r\ge1$ and $A$ be the first flattening of a real tensor of dimensions $r,n_2,\ldots,n_p$, of row rank $r$. Use exactly the [unbounded real CP equations](../../proof-complexity-cp-sos-degree-r2/notes/proof.md) with $r$ summands. Write $T_i$ for the first flattening of the $i$th variable product. The equations are the entries of $\sum_i T_i-A=0$. For a row vector $u\in\mathbb R^r$, regard $uA$ as a tensor on the remaining modes. Let $\mathcal Q$ be the linear span of all quadratic forms in $u$ obtained as two-by-two minors of any flattening of $uA$. Use ordinary real symmetric coefficient matrices for these forms.

**Proposed consequence.** Suppose there is no positive definite real symmetric $C$ with $\operatorname{tr}(CQ)=0$ for every $Q\in\mathcal Q$. Then the least degree of a real static sum-of-squares refutation is exactly $p(r+1)$. The lower bound is the preceding study's [degree theorem](../../proof-complexity-cp-sos-degree-r2/notes/proof.md). Here is the upper bound.

## Enforcing membership in the row space

For the proof call an identity valid at cost $h$ if its difference is a sum of the original equations times polynomial multipliers of ordinary degree at most $p(h-1)$. Multiplying by an entry of any $T_i$ increases this cost by at most one. Choose a constant right inverse $B$ of $A$.

Fix $i$, set $M=T_i B$ and $S=\sum_{j\ne i}T_jB$. For any fixed column $v$ in the kernel of $A$,
$$
 \operatorname{adj}(S)\sum_{j\ne i}T_jv=0
$$
as a polynomial identity. Each component is a determinant with columns in the span of the $r-1$ first-mode factors other than $i$. Replace $S$ by $I-M$ and the vector sum by $-T_i v$. Each replacement changes a linear entry by a constant combination of equations, so telescoping the products gives cost at most $r$. For a rank-at-most-one matrix $M=x b^\top$ we have
$$\operatorname{adj}(I-M)=(1-b^\top x)I+M.$$
Indeed expand the determinant of $I-x b^\top$ to obtain $1-b^\top x$ and multiply out the inverse when this scalar is nonzero. Polynomial continuation gives the formula everywhere. Since $M$ and $T_i$ share the left vector $x$, this adjugate acts by the identity on $T_iv$. Hence $T_i v=0$ at cost $r$. This includes $r=1$ with the empty cofactor convention. Applying it to each column of $I-BA$ gives
$$T_i=(T_i B)A\quad\text{at cost }r. \tag{1}$$

## Producing squares

The open cone of positive definite matrices is disjoint from $\mathcal Q^\perp$ by hypothesis. Separating this cone from the subspace with the trace inner product gives a nonzero positive semidefinite $Q\in\mathcal Q$. Indeed the separator vanishes on the whole subspace by scaling, and nonnegativity on the open cone extends to all rank-one positive semidefinite matrices. Write $uQu^\top=\sum_{j=1}^d\ell_j(u)^2$, with $\ell_1$ nonzero.

Choose a row index $a$ with $\ell_1(e_a^\top)\ne0$ and rescale the form and all linear factors so that $\ell_1(e_a^\top)=1$. Put $u_i=e_a^\top T_i B$. Every relevant minor on the row $e_a^\top T_i$ vanishes identically because the remaining factors form a product tensor. Replacing each of its two entries in turn by the appropriate entry of $u_i A$ using (1) shows
$$\sum_j \ell_j(u_i)^2=0\quad\text{at cost }r+1.$$
Also $x_i=\ell_1(u_i)$ satisfies $\sum_i x_i=1$ at cost one. Now
$$
 \sum_{i<l}(x_i-x_l)^2 + r\sum_i\sum_{j>1}\ell_j(u_i)^2
 =r\sum_{i,j}\ell_j(u_i)^2-\left(\sum_i x_i\right)^2
 =-1
$$
at cost $r+1$, since squaring the sum identity costs at most two. This is the claimed static refutation.

## Boundary cases

For a three-mode tensor of dimensions $r,r,n$ with an invertible slice combination, the [cofactor argument](cofactors.md) shows that (2) there is equivalent to real CP rank $r$. Thus whenever CP rank exceeds $r$ both thresholds are known subject to the cited arguments. First failure of positive moments is $2r+3$ and the first static identity costs $3(r+1)$, even when all flattenings have rank at most $r$.

For instance take $r\ge2$ with slices $I_r,E_{12}$. The latter is nonzero nilpotent and cannot be similar to a real symmetric matrix. All flattening ranks are at most $r$. Moreover replacing $E_{12}$ by $E_{12}+t\,\mathrm{diag}(1,\ldots,r)$ for nonzero real $t$ gives distinct real eigenvalues and a decomposition of size $r$ by diagonalization. This example has border rank $r$, so no polynomial vanishing on the whole rank-$r$ locus can separate it. With slices $I_2$ and the real quarter-turn matrix the obstruction instead comes from a pair of nonreal eigenvalues. Neither example addresses the [Tiles instance](tiles.md), which has a positive definite quadratic test.

## Checking the pencil certificates

[The owner's script](static.py) constructs the scalar equation multipliers for slices $I_r,N$ with $N=E_{12}$ or $E_{12}-E_{21}$ and $r=2,3$. For $u=(u_1,\ldots,u_r)$ the first two columns of the two-row array $u,uN$ have determinant $u_1^2$ or $u_1^2+u_2^2$. In (1) the adjugate times the error vector can be expanded as a determinant with a replaced column. The script telescopes the remaining columns and expands the full identity in the factor variables. It checks 8 nonzero multipliers at size two and 15 at size three, of maximum degrees six and nine respectively. The equations themselves cost three more degrees. The run at 00:47:51 UTC printed `PASS`.

`.venv/bin/python drafts/proof-complexity-segre-moments-r2/notes/static.py`
