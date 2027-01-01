# Repeated products and the rank of a table of tensors

Working owner arguments, 2027-01-01 UTC. These continue [24](24-shared-deletions.md) and [25](25-row-removal.md). They are supplementary and have not been independently reviewed.

## Local parameters

Consider $u\ge2$ rows of a nonzero sum on disjoint blocks as in 25. Each local row $L_i$ has constant 1. Focus on one block with $r\ge3$ designated variables and with common products after each designated deletion. Take width $b$ as in 25, allowing it to be capped at the current $u$. We study a block with $b<u$, so the cap has not changed the width. Write $V=\operatorname{span}\{L_i\}$ and let $U\subset V$ be the span of all scalar components of the actual sum in this block, obtained by taking coefficients in the other blocks. Thus $U$ is nonzero and every element has zero constant. Define
$$
 d=\dim V,\qquad t=\dim U,\qquad
 h=\max\{|S|:U\not\subseteq\operatorname{span}\{L_i:i\in S\}\},
 \qquad \delta=h-d+1,\quad \rho=\delta+t-1.
$$
We have $1\le t\le d-1$ and $d-1\le h<u$. A linear functional killing the selected $h$ rows and nonzero on $U$ preserves the full sum as a nonzero polynomial in the other blocks.

### Two capacity estimates

For every nonempty subfamily of rank $d'$ there are at most $b^{d'-1}$ **distinct** products in it. Prove this by induction. For rank one, normalization forces equality. Otherwise take one row per distinct product in the subfamily and divide their normalized gcd out. Some active label must remain or all products would agree. By 24 a maximum-occurrence active label belongs to at least a $1/b$ fraction of the distinct products. Those products span a proper subspace by the missing label in another row. Apply induction there.

Secondly,
$$
 u\le b^{d-t}(\rho+1).
$$
As in 25, divide the normalized common gcd out, also dividing $U$ by it. A maximum-occurrence active label gives a proper subspace of rank $d'<d$ spanned by at least $u/b$ rows. If it does not contain $U$, then $u\le bh$. If it contains $U$, then $d'\ge t+1$ because the rows have constant 1. The maximum number $h'$ removable within the selected rows is at most $h-(d-d')$ by extending a subset with $d-d'$ rows independent modulo the subspace. Induct on $d$ to obtain
$$
 u\le b\cdot b^{d'-t}(h'-d'+t+1)\le b^{d-t}(h-d+t+1).
$$
This is the claimed bound since $h-d+t=\rho$. At $d=t+1$ only the first case can occur. The first case suffices at every dimension because $b^a(h-a+1)$ is nondecreasing on the integers $1\le a\le h$, and $d-t$ lies in this range.

### Bounding the number of repetitions

Let $\Delta$ be the number of rows in excess of the number of distinct local products. Then
$$
 \Delta\le\delta b^\delta,\qquad
 u\le b^{d-1}+\delta b^\delta.
$$

Take any nonzero $f\in U$. Every collection independent modulo the line $Kf$ extends to a basis of $V/Kf$ using rows. Its lift to the original rows gives a set of $d-1$ rows whose span does not contain $f$. One can add all repetitions of the selected products without spanning $f$, so there are at most $\delta$ such extra rows. In particular every product has multiplicity at most $\delta+1$. Further, the images of the products occurring at least twice have rank at most $\delta$ modulo $Kf$, since each independent such image consumes at least one extra row. The repeated products therefore have rank at most $\delta+1$ in $V$ and number at most $b^\delta$ by the distinct-product estimate. The claims follow.

## A rank estimate for a set of pure tensors

We give a direct linear-algebra argument, without making a priority claim for the underlying rank inequality. Take a finite nonempty list of nonzero pure tensors $P_i=\bigotimes_{j\in S}v_{ij}$ over a field. Call a list connected if no partition into two nonempty parts gives a direct sum of their spans. Write $d_j$ for the rank of the list of $j$-th factors. Then a connected list has rank at least
$$
 1+\sum_{j\in S}(d_j-1).
$$

First prove this for two factors $P_i=x_i\otimes y_i$. Choose a basis of the tensor span among the list. For every nonbasis tensor, take the support of its expansion on that basis. Regard these supports as subsets of the basis, and include singletons. Their incidence connects the basis, since otherwise the list itself splits as a direct sum. Begin with one basis element, and add a support meeting the accumulated basis until all basis elements are present. It is enough to show the sum of the two factor ranks increases by at most the number of new basis elements each time. Nonbasis factors already lie in the corresponding factor spans by applying functionals to the other factor.

Write $X,Y$ for the current factor spans and $E$ for the newly added basis indices. For the new support we have
$$
 x\otimes y=D+\sum_{i\in E} a_i x_i\otimes y_i,\qquad
 0\ne D\in X\otimes Y,\qquad a_i\ne0 .
$$
Indeed the old part $D$ is a nonempty combination of basis elements. Write $e_X,e_Y$ for the ranks of the new factors modulo $X,Y$, respectively. Project the first factor modulo $X$. The remaining sum of $|E|$ weighted tensors has matrix rank at most one. By the elementary inequality $\operatorname{rank}(AB)\ge\operatorname{rank}A+\operatorname{rank}B-|E|$ for inner dimension $|E|$, this gives
$$
 e_X+\dim\operatorname{span}\{y_i:i\in E\}\le |E|+1.
$$
The inequality itself follows by bounding the dimension of the intersection of the image of $B$ with the kernel of $A$ by the full kernel dimension. If $x\in X$ then the projected rank is zero, giving $e_X+e_Y\le |E|$ directly. Otherwise that projection shows $y$ lies in the new $y$-span. The identity for $D$ now puts a nonzero tensor both in the space with second factor in this new span and in the space with second factor in $Y$. Contracting the first factor to a nonzero vector gives a nonzero intersection of the two second-factor spaces. Hence $e_Y$ is bounded above by the dimension in the display minus one, again giving $e_X+e_Y\le |E|$. This proves the two-factor assertion.

For more factors, group the first against the rest. The remaining tensor list is connected because a direct-sum partition there would give one for the full list. Induction proves the bound. The one-factor statement is equality.

## Lower bound on any restricted product table

For a nonempty set of columns $S$ of widths $b_j<u$ in the block setting, restrict to $x$ of the rows. The rank $R$ of the $x$ tensors of these local products equals the rank of their table of coefficients. Suppose each column has at most $\Delta_0$ repetitions in excess of distinct products, where $\Delta_0$ is a nonnegative integer and $x>\Delta_0$. Set $\lambda=\sum_{j\in S}1/\ln b_j$. Then
$$
 R\ge \min\{x-\Delta_0,\ 1+\lambda\ln(x-\Delta_0)\}.
$$

Partition the restricted tensor list into connected components by successively splitting direct sums. Suppose there are $p$ components. In column $j$ let $n_{jc}$ be the number of distinct products in component $c$. By the local rank bound and the connected tensor inequality,
$$
 R\ge p+\sum_{j\in S}\frac{\sum_c\ln n_{jc}}{\ln b_j}.
$$
For each $j$ the sum of the $n_{jc}$ is at least $x-\Delta_0$, so their product is at least $x-\Delta_0-p+1$ by multiplying out $\prod_c(1+(n_{jc}-1))$. If $p\ge x-\Delta_0$ the desired result holds. Otherwise the right side is at least $p+\lambda\ln(x-\Delta_0-p+1)$. This concave function of $p$ takes its minimum on $[1,x-\Delta_0]$ at an endpoint, proving the claim.

## Splitting a column at a controlled size

For any $b<u$ above such that each product occurs at most $u/2$ times, there is a subset of $x$ rows with
$$
 u/(2b)<x\le u/2
$$
and a linear functional on that column vanishing on precisely this subset. Start with all rows. While there are more than $u/2$, at least two different products remain. Divide the gcd out temporarily and retain all rows carrying a maximum-occurrence active label. By 24 the size drops strictly but by a factor at most $b$. The final subset has the claimed size. At every step any discarded product lacks a required factor to the multiplicity common to all retained products. It therefore lies outside the eventual retained span. A generic functional on the quotient by that span is nonzero on each discarded row. This use of an infinite extension for the functional does not change the rank of the original coefficient matrices.

In a product table containing this column, restrict first to the retained rows. The full rank is at least that restricted rank plus the rank on the complementary rows **with this column omitted**. Indeed, viewing the table as a space of functions on row indices, its kernel under restriction contains the latter space multiplied pointwise by the functional just found. That multiplication is injective on the complementary coordinates.

## Owner tests

Run [27-tensor-rank.py](27-tensor-rank.py) from the project root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/27-tensor-rank.py
```

At 03:01:24 UTC the script used exact binary elimination on nonzero factor vectors in $\mathbb F_2^2$. It tested all 511 nonempty subsets of the nine two-factor tensors and the 101,583 subsets of size one through five among the 27 three-factor tensors. It decided connectivity by checking all possible direct-sum partitions, finding 130 and 459 connected sets respectively. The connected lower bound held on all of them.

These small checks concern the linear-algebra estimate alone. They do not test unrestricted factor decompositions or supply independent verification.
