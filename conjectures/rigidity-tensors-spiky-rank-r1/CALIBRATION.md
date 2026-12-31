# Reader's note on #9 · 31 December 2026

The [original statement](CONJECTURE.md) concerns the factorization norm of a Boolean matrix computed **exactly** by real spiky layers. It remains open. For two layers this note improves the entry's upper bound $3+\sqrt{5/3}$ to $3$. The optimal norm constant on exact Boolean examples is left open here.

## Support alone suffices for two layers

For any field $K$ let $A$ be an $m$ by $n$ matrix over $K$. A spiky layer is a sum of outer products with pairwise disjoint row supports and pairwise disjoint column supports. Put $F_{ij}={\bf1}[A_{ij}\ne0]$, viewed over the reals. This is the [support-only model, Williams, §1](https://people.csail.mit.edu/rrw/ai-findings/spiky-blocky-relu-rank.pdf). All bounds here have direct proofs.

**Lemma.** If $A$ is a sum of two spiky layers, $\gamma_2(F)\le4$. In fact $F$ is the sum of two blocky matrices minus two more. The conclusion includes zero layers.

Let $B_1,B_2$ be the two support indicators and $B_{12}=B_1\circ B_2$. Each is blocky, a union of rectangles disjoint on both sides. On a rectangle of $B_{12}$ the two products are $u_i v_j$ and $s_i t_j$, both nonzero. They cancel precisely when
$$
 u_i/s_i=-t_j/v_j.
$$
Equality of these labels gives disjoint subrectangles. Over all the rectangles together the indicator $C$ of double coverage with cancellation is blocky. Thus over the reals
$$
 F=B_1+B_2-B_{12}-C .
$$
Every blocky matrix has factorization norm at most one by assigning a different unit vector to each block and zero to unused indices. Concatenate the four representations, assigning signs on the row side. Each vector has norm at most two, as required. For exact real Boolean output $A=F$ this proves #9 at spiky rank two. Ranks zero and one follow directly by support.

This proof extracts a simpler support statement from the [weighted double-collision argument](../../drafts/rigidity-tensors-weighted-load-r2/notes/attack-01.md).

## A third blocky term suffices for exact Boolean output

**Proposition.** If $M=A_1+A_2$ is Boolean and each $A_i$ is real spiky, then
$$
 M=P_1+P_2-D
$$
for three blocky matrices. In particular $\operatorname{br}^{\mathbb R}(M)\le3$ and $\gamma_2(M)\le3$.

Write each layer as a union of rank-one rectangles, deleting zero coordinates. Initially $P_i$ is the indicator of strictly positive entries of $A_i$. It is blocky because a product is positive exactly when the signs of the factors agree. At cells covered once, $P_1+P_2=1=M$. On an intersection $E$ of a rectangle of each layer, write their nonzero values as $a,b$. Thus $a+b\in\{0,1\}$. The excess $P_1+P_2-M$ is 1 on cancellations and on pairs of positive values, and 0 otherwise.

If one product is constant on $E$, say $a$, the excess on $E$ is blocky. When $0<a<1$ the excess is 1 throughout, since $b$ is either $-a$ or $1-a$. In every other case two positive values are impossible and the excess is just the cancellation mask. Both descriptions are blocky by the ratio test above.

Now consider an intersection $E=I\times J$ on which **both** products vary. For either contributing rectangle $R=I'\times J'$, if there is a row in $I'\setminus I$ and a column in $J'\setminus J$, the whole strip $I\times\{j'\}$ for such a column $j'$ is singly covered. Indeed rows in $I$ already use the other layer's rectangle meeting $R$, whose columns exclude $j'$. Likewise $\{i'\}\times J$ is singly covered for such a row $i'$. The entries of the layer on both strips must all equal one. Rank one and nonzero factors then force constant row factors on $I$ and constant column factors on $J$, contrary to variation. Hence for **each** participating rectangle $I'=I$ or $J'=J$.

Such a rectangle can meet no second rectangle of the opposite layer, by disjointness on the full side. On the first rectangle replace its part of $P_1$ by the whole rectangle. On the second replace its part of $P_2$ by the complement of $E$ within that rectangle. The latter is a rectangle or empty because one side is full. These replacements keep the masks blocky, keep every singly covered cell, and are independent across these intersections. On $E$ the sum of the revised indicators is one. Its excess is exactly the cancellation mask.

Finally, distinct nonempty intersections of the two layers are disjoint on both row and column sides. All local excess masks therefore assemble to a single blocky matrix $D$. This proves the proposition.

### Three blocky terms are necessary

On $([5]\times\{0\})\cup\{(1,1)\}$ on both sides take
$$
 M[(i,a),(j,b)]={\bf1}[a=b]-(-1)^{a+b}{\bf1}[i=j].
$$
These are two real spiky layers. The answer is one exactly when one of the two equalities holds. It has blocky rank three.

Indeed, a non-blocky Boolean combination $\alpha B+\beta C$ of two blocky matrices with real scalar coefficients has just two possibilities. If each support has an exclusive cell then both coefficients are one and the supports are disjoint. If one support is properly contained in the other, the outer coefficient is one and the inner coefficient must be minus one. Empty or equal supports give only blocky answers.

The first five indices on each side give $J_5-I_5$, a connected support graph. Each extra vertex attaches by an edge to index $(1,0)$ on the opposite side. Thus the outer blocky matrix in a difference must be all ones. But the complement is not blocky. On rows $(2,0),(3,0)$ and columns $(2,0),(1,1)$ its two-by-two restriction has exactly three ones.

To rule out a disjoint sum restrict to $J_5-I_5$. Assign each row and column a label per layer for the block it occupies. Give unused positions private labels. A row and column are adjacent exactly when they agree in at least one label.

No three rows may share a label in one layer. The column opposite the first row misses that label and must meet the other two rows in the second layer. This gives those two rows identical label pairs, contradicting distinct neighborhoods. The same holds for columns. Each vertex has four neighbors, so each of its two labels occurs exactly twice in the corresponding layer on the opposite side. In particular each label used by a row is used by a column, hence occurs on exactly two rows. Five rows cannot be partitioned into pairs. This proves the blocky count. It makes no assertion of sharpness for the factorization norm.

## Sharpness for support over the reals

On $[q]^3$ on each side write $E_S(x,y)={\bf1}[x_S=y_S]$ for equality on coordinates in $S$. Take
$$
 A(x,y)=E_{\{1\}}(x,y)-(x_3/y_3)E_{\{2\}}(x,y).
$$
These are two spiky layers. Their support after summing is
$$
 F=E_{\{1\}}+E_{\{2\}}-E_{\{1,2\}}-E_{\{1,2,3\}}.
$$
Then $\gamma_2(F)\to4$ as $q\to\infty$. Indeed $\gamma_2(B)\ge\|B\|_*/\sqrt{mn}$ by expanding any factorization in columns and applying Cauchy–Schwarz to the Frobenius norms. Each $E_S/q^3$ is a tensor product with $I/q$ on $S$ and $J/q$ elsewhere, where $J$ is all ones. These positive semidefinite operators have trace one. Split each coordinate orthogonally into constants and their complement. The fraction of the trace on the summand using the complement exactly on $S$ is $(1-1/q)^{|S|}$. The four designated summands are mutually orthogonal. Retaining them and subtracting the total trace of the discarded pieces bounds the normalized nuclear norm below by
$$
 2(2a+a^2+a^3)-4,\qquad a=1-1/q.
$$
This tends to four. The example uses non-Boolean values of $A$.

## Three layers can give arbitrarily large support norm

Use lines $y=ax+b$ with $a\in[q]$, $b\in[q^2]$ and points $(x,y)\in[q]\times[2q^2]$ over the reals. Write $P$ for the incidence matrix. The support indicator of the three outer products summing to $A_{(a,b),(x,y)}=y-ax-b$ is $J-P$. Zero columns may be appended to the transpose to give a square example. We claim
$$
 \gamma_2(J-P)\ \ge\ \sqrt{q}/2-1 .
$$

Each of the $q^3$ lines hits exactly $q$ points, each point has degree at most $q$, and different lines share at most one point. Thus for singular values $\sigma_i$ of $P$,
$$
 \sum_i\sigma_i^2=q^4,\quad
 \sum_i\sigma_i^4=\|PP^\top\|_F^2
 \le q^3q^2+q^4(q-1)<2q^5 .
$$
For the second term count, per incidence, the other lines through the point. Hölder gives $(\sum\sigma_i^2)^3\le(\sum\sigma_i)^2\sum\sigma_i^4$. Divide the resulting nuclear lower bound by $\sqrt{q^3\cdot 2q^3}$, then use $\gamma_2(J)=1$ and the triangle inequality. This proves the claim. So no function of support-only real spiky rank can bound the support's factorization norm from rank three onward. Exactness matters for any extension of this route.

## Consequences for exact Boolean output

The [equivalence proof](../../drafts/rigidity-tensors-weighted-load-r2/notes/spiky-equivalence.md) and its [independent review](../../drafts/rigidity-tensors-weighted-load-r2/notes/spiky-review.md) explain why #9 would imply a $2N^{5/4}$ wire lower bound on real depth-two Walsh circuits. The conditional proof of that implication and the support examples above do not resolve #9. No external priority or peer-review claim is made.

## Reproduction

Run `.venv/bin/python conjectures/rigidity-tensors-spiky-rank-r1/support.py`. The [script](support.py) independently formulates the two possible two-mask patterns for the witness as Boolean satisfiability problems. Z3 returned `unsat` for a difference on the full six-by-six matrix and for a disjoint sum on its five-by-five restriction. The other checks cover 17,764 field tuples, the spectrum of the three-label examples and finite incidence counts. The proofs for unbounded dimensions are analytic.

The [independent review](SUPPORT-REVIEW.md) supplies an exact norm calculation on the three-label support example, all-rank extensions and a small example showing why the initial positive masks can fail. Run `.venv/bin/python conjectures/rigidity-tensors-spiky-rank-r1/support-review.py` for its separate finite checks.
