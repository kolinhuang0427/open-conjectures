# Unequal totals can be covered by the same numerical envelope

Preliminary owner stress test, 2027-01-01 UTC, from the case split in [the packet elimination argument](packet-elimination.md). The extra group in its case 3 affects an intermediate count. We can localize the possible loss enough to show that it leaves the maximum of [17](17-envelope.md) unchanged. There is no assumption that the generators within one block are algebraically independent.

## Grouping by degree

Use the hypotheses of that argument. We need only consider a block with at least three designated variables. Its $q$ normalized, pairwise coprime generators are products of valid factors and have the same nonconstant restriction $P$ upon deleting a fixed designated variable $x$. In particular their individual degrees in $x$ agree, say $\delta>0$, as shown there by deleting a different designated variable. Consider $u$ current rows with local products $L_a$ and local totals $E_a$, so $\deg_x L_a=\delta E_a$ and $L_a|_{x=0}=P^{E_a}$. Fix a nonzero scalar component $f$ of the current output in this block. Then $x\mid f$.

Call a set of rows removable if $f$ is outside the field-linear span of the corresponding $L_a$. A linear functional vanishing on that span but nonzero on $f$ preserves a nonzero sum on the other blocks and does not disturb any divisibility there. The [valuation calculation](packet-elimination.md#the-valuation-argument-with-a-degree-deficit) partitions the high rows with $\deg_x L_a\ge\deg_x f$ into at most $q$ removable sets. It suffices to assign each such row to any generator having an irreducible $Q$ at which the row has greater multiplicity than $f$. Within one generator the same minimizing $Q$ works for all assigned rows. The low rows with $\deg_x L_a<\deg_x f$ together form one removable set by degree. At least one high row exists because $f$ is a linear combination of the rows.

Let $\ell$ be the number of low rows and $s$ the number of distinct low totals. Each high set may be enlarged by **one row from each low total** and remains removable. In a putative expression for $f$ using the enlarged set, delete $x$. Distinct powers of the nonconstant polynomial $P$ are linearly independent. No high row has any low total. Thus the coefficient of each added row must vanish, contrary to removability of the original high set. Conversely one may add a single high row to the set of all low rows for the same reason.

Put $D=\lfloor(u-1)/q\rfloor$. If no removable set has at least $\lceil u/q\rceil=D+1$ rows, each original high set has size at most $D-s$, and $\ell+1\le D$. Therefore
$$
 \ell\ge u-q(D-s)\ge 1+qs,\qquad D\ge 2+qs .
$$
This implies $s\ge1$ and $u>q(q+2)$. We use the slightly weaker threshold $u>q(q+1)$ in the numerical certificate. At larger $u$ the original $q+1$ sets always suffice for $\lceil u/(q+1)\rceil$ removals.

## A relaxed test with identical maximum

Continue to charge every block of size at least three by width $b=\min(q,m)$. The two-generator case is a pencil and admits $D_2$ even for unequal totals by the packet argument. For a block of size at most two use $b=m$. Put
$$
 \widetilde D_b(u)=
 \begin{cases}
  D_{b+1}(u),& b\ge3,\quad u>b(b+1),\\
  D_b(u),&\text{otherwise}.
 \end{cases}
$$
This is nondecreasing in $u$. At the switch, $D_{b+1}\ge D_b$ pointwise, and both functions are nondecreasing. For $q\ge m$ the cap merely asks to kill one row. The preceding proof and the cases in the packet argument show that **every ordering** succeeds numerically with these updates from $m$, leaving a positive row count. The score $W(v,k)$ is unchanged since it charges $b$ rather than $b+1$ in the exceptional range.

The relaxed maximum is at least $O(m,k)$ of 17 by monotonicity, and at most that same function by the following argument. For $m\ge36$ the induction of 17 still works. We need only check that an exceptional first width has $d\ln b\ge2\ln(m/2)$ for $d=\lceil m/(b+1)\rceil$. We have $3\le b<\sqrt m$ and
$$
 d\ln b\ge m\frac{\ln b}{b+1}.
$$
The right side has its minimum on $[3,\sqrt m]$ at an endpoint as its derivative has the sign of the decreasing function $1+1/b-\ln b$. At 3 it is at least $m/4\ge2\ln m$ for $m\ge36$, by checking 36 and the derivatives. At $\sqrt m$ it is at least $2\ln m$ since $m\ge4(\sqrt m+1)$. As before, when a tail width exceeds the new row budget it may be capped at that budget without changing any subsequent update, since at most that many rows are present. Thus the normalized slope of every list surviving the sorted test is at most the diagonal slope in the induction range.

Run [19-degrees.py](19-degrees.py) from the repository root for the base and small cases. It reuses the script of 17 in memory with the row update and inverse row cost replaced. For a required suffix budget $y$ the inverse is the least $x\ge y+1$ with $\widetilde D_b(x)\ge y$, found by increasing search. The 18 upper-bound gaps at $m=18,\ldots,35$ are identical to those in 17. For $m=2,\ldots,17$ the residual counts change only in the following rows.

| $m$ | Relaxed sorted candidates | Relaxed all-order candidates |
| ---: | ---: | ---: |
| 13 | 9 | 2 |
| 14 | 5 | 1 |
| 15 | 2 | 1 |
| 16 | 4 | 3 |

All candidates that survive every order are dominated by the table of 17 using the same run and two-line comparisons. The unmodified table already gives the lower bound, so no tensorization or invertibility assumption about $\widetilde D$ beyond the monotonicity used above is needed.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/19-degrees.py
```

Together the two notes therefore give the proposed all-order bound in the stated disjoint-block model, including arbitrary generator mixtures and unequal totals. This neither proves that every block admits the unrelaxed single-step removal nor handles factors crossing the block boundaries.
