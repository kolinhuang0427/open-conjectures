# Independent mathematical review of note 06

Review started 2027-01-01 00:12:23 UTC. Exact rerun 2027-01-01 00:14:45–00:14:49 UTC.
I read the mathematical note and the definitions and relevant proofs in the draft. I wrote the finite checks independently, without reading any other implementation.

## Scope and possible misreading

The full-support promise in line 5 must already hold, or be checked separately on the restricted expression. Minimal support of a monomial does not force every remaining factor to use that support. For example, over $\mathbb F_3$,
$$
(1+x)(1+y)+(1-x-y)+1=xy.
$$
These are three allowed rows for $k=2$. Both first-row factors stay unary on the unique minimal support. This illustrates the scope issue, without violating the conjectured bound. If full support is assumed from the outset, it persists on every nonempty restriction because the linear coefficients survive. Merging then preserves the sum of exponents in each row. Any minimal monomial support still contains all dividing indices.

Under that promise I found no further gap in either implication. For $m=3$ there is room for just one nontrivial entry in the tuple for $R$. The integer tests give $R(2,2)=4$ and $R(3,2)=6$. Thus the first argument concerns seven or more dividing variables and the second concerns five or more. Neither implication addresses general partial-support rows.

## Degree reduction over an arbitrary field

* Removing the common minimum multiplicities preserves divisibility by each variable since every canonical factor has constant 1. If only constants remained, a nonzero sum would have no dividing variable. Frobenius scales all monomial exponents by the same power of the characteristic, hence preserves supports. Taking roots of the row scalars over an extension leaves the bases unchanged and produces a multiplicity nonzero in the field. Absolute irreducibility follows from the valid-factor pair condition.
* If a factor remained in two rows, its restriction after every deletion would be nonconstant, irreducible and would divide the third restricted product. Normalization removes units. For each third-row base a differing unary or pair coefficient survives all but at most two deletions. Two bases can therefore account for at most four indices. An empty third row accounts for none. The coefficient determination used here also follows from the normalized read-once tree. At a split with both children essential, the nonconstant parts combine as $U+V+cUV$, with their linear terms inherited from the parent. Each normalized cross pair has label $c$. Recursing, the coefficient on any nonempty subset is the product of its linear coefficients and one cross label at every branch of the induced binary subtree. To recover the root label $c$ on at least two leaves, try removing all edges of each single label from the complete pair graph. Removing label $c$ disconnects it. Connected components cannot cross the root split. Any different candidate root label leaves all cross edges, hence a connected graph. Merging adjacent nodes of equal label makes the components exactly the top child blocks, since at a child of different label its cross edges remain. If a subset meets $h$ such blocks, the root label contributes $h-1$ times. Recursion inside each occupied block recovers the remaining labels, even for repeated labels and zero.
* For the deletion graph, crossing a cut means the triple has endpoints on both sides. A distinguishing coefficient gives a cut through at most two deletion labels. This separates even two different bases of one row. Isolates can be split off freely. In a putative five-edge submultiset, the two high-degree vertices of different colors each retain an incident triple after the separating cut. Thus their two components exhaust the six slots. A repeated triple must occur twice, since three copies are inseparable. Removing its two copies is the only possible separation for each of its internal pairs. The other three edges must therefore separate all three of its vertices simultaneously. Since they include the complement, they can collectively touch at most one of the repeated triple's vertices. Two complement vertices lie in all three edges, a contradiction. The reasoning allows repeated triples, one-base rows and empty rows.
* At most four excluded indices and at most two additional indices for a merge leave a usable deletion at $n=7$. In the resulting zero identity any two-row common divisor also divides the third. Each surviving nonconstant base is primitive in a retained variable by multivariate irreducibility and dependence on that variable. Passing to the rational function field keeps distinct bases nonproportional. Full support makes the univariate row degree equal the row's pre-deletion sum of multiplicities, including zero for empty rows.
* The selected root of $A$ has multiplicity nonzero in the field. Thus $A'\ne0$ and $A\nmid A'$. Coprimality gives $W\ne0$, even if $B$ is constant. All three pair determinants agree up to sign, so every root of $ABC$ contributes at least its multiplicity minus one. Using the two rows of smallest degree for the upper bound yields $\max\deg\le t-1\le5$. Two constant rows would contradict the nonzero determinant. This bounds a reduced counterexample, with no bound on the exponents before cancellation and Frobenius reduction.

## Equal row degrees over the three-element field

* Vanishing at the origin forces equal nonzero scalars. The zero-degree case gives only constants. Distinct unary exponents yield linearly independent formal polynomials by the invertible rational change of parameter, including when $3\mid D$. At the translated point $(-a,0)$ the initial linear form is $aX+b(1-c)Y$ and every opposite-slope factor has value $-1$. The common scalar on the lowest homogeneous part is $a^E(-1)^{D-E}$. This also covers $E=0$. Applying the unary argument to the homogeneous forms fixes the two claimed marginals.
* With both signs of $t$ present there is one base per sign and $a,b,t$ determine $c$. With one sign, fixed slope marginals on at most two atoms allow at most the two pairings, including degeneracy if a marginal is constant. A zero sum of three normalized products drawn from at most two possibilities in characteristic three forces all three equal. The resultant multiset information is integral by unique factorization.
* A distinguishing projection separates both factors in every row, so unequal multiplicities fix a global ordering. With equal multiplicities a distinguishing slope orders both factors on each triple containing that variable. The opposite pair then allows at most two assignments, forcing agreement by the same zero-sum argument. Restriction to triples or quadruples is legitimate because $n\ge5$ on the minimal support.
* For common slopes scaled to 1, the cubic coefficient of a base is the product of two branch labels. It is one precisely on a triangle of nonzero labels. In $fg$ the sum of the two triangle indicators can be two only in the fixed all-nonzero case. Otherwise it has at most two possible values. After removing the common power of three in $e$, the first differing homogeneous coefficient in $(fg)^e$ varies by a nonzero scalar times the difference in $fg$, since $fg$ has constant 1. The zero sum therefore fixes the cubic coefficient. At degree four the singleton-times-cubic terms of $[x_i^2x_jx_k]fg$ are now fixed, leaving the two cross terms in the note. Their sum on incident mixed pairs is 0 or 1. This fixes relative orientations within each component. Distinct components have no mixed connecting pair on the four chosen endpoints. There are at most two choices up to exchange and unique factorization recovers the common relative orientation. No exponent bound enters this proof.
* The bound four is attained with the permitted repeated rows. Put $L=1+x_1+x_2+x_3+x_4$, $a=x_1x_2$, $b=x_3x_4$. Then
$$
 L(L-a-b)+2(L-a)(L-b)=-ab\quad\text{over }\mathbb F_3.
$$
Each factor is a sum of disjoint two-variable terms and a constant, with unit slopes and pair labels in $\{0,-1\}$. The term $x_i+x_j-x_ix_j=1-(1-x_i)(1-x_j)$ is read-once. Taking the last product twice gives three rows of degree two in every variable. Cubing gives a second equality at degree six.

## Exact finite checks

From the repository root run

```sh
.venv/bin/python -B drafts/algebraic-gct-rof-distinct-factors-r2/notes/06-review.py
```

The run printed `PASS`. All polynomial operations are formal, with integer multiplicities and exact prime-field coefficients.

| Check | Observed |
| --- | --- |
| All cuts on the six vertices, all multisets of four or five triples | 102 of 330 and 0 of 792 separable |
| All normalized full-support bivariate products over $\mathbb F_3$, at most two bases and degree at most five | 321 products, 142 distinct unordered zero-sum triples and the displayed unequal-degree identity |
| Sorted residual degrees after common gcd | 78 of $(1,1,0)$, 28 of $(2,2,1)$, 36 of $(3,3,0)$ |
| Gcd degree from 0 to 4 | 8, 40, 44, 28, 22 triples |
| Three variables, 64 bases and 2,080 unordered pairs with repetition | Classes sharing all pair projections have sizes 1, 2, 4 with counts 1,568, 240, 8. The size-four classes have no distinct triple summing to zero for common exponents 1, 2, 3 |
| Four variables, 832 bases and 346,528 unordered pairs with repetition | Classes sharing all triple projections have sizes 1 and 2 with counts 345,952 and 288 |
| Partial-support example and four-variable equalities | Exact coefficients verified |

The determinant test enumerated all nonconstant coprime identities among normalized products of up to two distinct $1+ax$ factors per row, $a\ne0$, with row degrees at most eight over the indicated prime fields. Nonzero scalar triples were taken up to common scale. The table counts unordered triples by maximum degree. The last column has all exponents divisible by the characteristic and a zero determinant.

| Field | Active multiplicity present, counts at heights 1 through 5 | Inactive |
| --- | --- | --- |
| $\mathbb F_2$ | 0, 0, 0, 0, 0 | 0 |
| $\mathbb F_3$ | 1, 0, 0, 0, 0 | 1 at height 3 |
| $\mathbb F_5$ | 10, 15, 10, 0, 0 | 10 at height 5 |
| $\mathbb F_7$ | 35, 133, 109, 32, 9 | 35 at height 7 |

The active tests checked both determinant degree inequalities. Height five occurs for the univariate argument alone. These counts do not assert that a given univariate identity lifts to compatible multivariate deletions. Finite checks cover the listed sizes only. The remaining unequal-degree cases over $\mathbb F_3$, arbitrary fields beyond the reduction, and partial support remain outside the exclusion.
