# Supplementary output-factor rank arguments

Owner calculations on 2027-01-01. The [manuscript](../DRAFT.md) uses a **conditional** rank corollary. The unconditional estimates here help delimit its content. No independent or novelty verdict is claimed.

Translate the common point to zero. Let
$$
 F=\sum_{i=1}^{m'} c_i G_i,\qquad G_i=\prod_{a\in A_i}(1+a)^{e_{ia}},
 \qquad m'\le m,\qquad |A_i|\le k,
$$
where the $a$ are distinct nonzero linear functionals per row, exponents are positive integers and coefficients $c_i$ are nonzero. Take $F\ne0$. Let $W$ be the span of the homogeneous linear divisors of $F$ and set $r=\dim W$. These are precisely the affine linear divisors vanishing at the chosen origin. Divisibility is formal throughout, so all vector spaces may be tested on symbolic generic points.

## Direct estimate for arbitrary degrees

For $m'\ge3$,
$$
 r\le (m'-1)k .
$$

Let $S_i=\operatorname{span} A_i$ and $S=\sum_i S_i$. Then $W\subseteq S$. Indeed, $F$ is constant along every direction in the common annihilator of $S$, so a factor varying along such a direction would violate degree additivity in that direction. If one $S_i$ is contained in the sum of all the others, the dimension bound follows immediately.

Otherwise choose $i$ and a direction $v$ annihilating every $S_j$ for $j\ne i$, but varying on at least one form in $S_i$. Set $P(t)=c_iG_i(tv)$. This univariate polynomial is nonconstant by degree additivity, as every factor has constant 1. Since $F(tv)=P(t)+\sum_{j\ne i}c_j$ is nonconstant, every homogeneous linear divisor $L$ of $F$ has $L(v)\ne0$. Normalize each to $L(v)=1$.

Take $w$ a generic point of the annihilator of $S_i$. The zero at $w-L(w)v$ gives
$$
 P(-L(w))=-\sum_{j\ne i}c_j G_j(w).
$$
Thus the left side is identical for all $L$. Two independent linear restrictions to $w$ would give a nonconstant polynomial in one indeterminate identical to the same polynomial in a second independent indeterminate, impossible. Hence restriction has rank at most one on $W$. Its kernel there is $W\cap S_i$, of dimension at most $k$. This proves $r\le k+1\le (m'-1)k$ in this case. The argument in fact gives $r\le k+1$ whenever even one row has such a private direction.

For $m'=1$ the output does not vanish at the origin. For $m'=2$ we have the sharper unconditional estimate
$$
 r\le 1+\lfloor \log_2 k\rfloor
$$
even at unequal row degrees. Suppose $r\ge1$, so the weights are opposite. Extend a basis of $r$ output divisors to linear coordinates. Record each normalized affine factor by its coefficient vector in those coordinates. Give it a positive or negative integer multiplicity according to its side, adding signed multiplicities when vectors coincide. Include the zero vector, representing constant 1, as padding on the side with smaller total multiplicity, to make the total signed mass zero. Delete zero masses. The vector set is nonempty because the polynomial difference is nonzero.

Deleting any of the first $r$ coordinates makes the products equal. By unique factorization every nonzero projected vector has total mass zero in its fibre, and the zero fibre does too by the padding. Any nonempty cell distinguished by tests on fewer than $r$ of the first $r$ coordinates, with arbitrary tests on the others, therefore contains both signs. Start with the entire set and split every cell in two at each of $r-1$ levels on a coordinate on which its vectors differ. Each terminal cell still contains both signs. The unpadded side has at least $2^{r-1}$ distinct factors, proving the estimate.

In particular $r\le (m-1)k$ for all $m\ge1$ since $1+\lfloor\log_2 k\rfloor\le k$. For $k=1$ the bound $m-1$ agrees with the conditional corollary's equal-degree estimate and holds with no degree equality assumption. For fixed $m\ge3$ the conditional estimate grows logarithmically in $k$, improving on the displayed general baseline for large $k$.

## Common point and the literature comparison

In the homogeneous case let $U$ be the span of a chosen independent subset of output factors. If no input form lies in $U$, every input is nonzero as a function on the annihilator of $U$. The symbolic generic point there is a common regular point after extending the field. If some input lies in $U$, no such point exists for this chosen collection, even over an extension.

The common point requirement is substantive. The single homogeneous product of $r$ coordinate forms has output rank $r$, but no output divisor can vanish where all its inputs are nonzero. This illustrates why the corollary is not a degree-independent rank result without any hypotheses on the divisors. For the rank of all linear factors in the simple minimal nonzero depth-three model see Saxena–Seshadhri, [v1 §1.1 Theorem 5 p. 3](https://arxiv.org/abs/0811.3161v1), stated in terms of top fan-in and degree. Their §3.3 Remark 17 supplies the even and odd lists used for the alternative binary sharpness example. Only coordinate bit flips are used, as explained in the [source review](revision-sources.md).

## Owner tests

Run [23-output-rank.py](23-output-rank.py) from the repository root using the project interpreter.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/23-output-rank.py
```

At 02:39:14 UTC, the script checked 44 nonzero cases each over the integers (hence over the rationals) and over the prime fields of orders 2, 3 and 5, plus a Frobenius cancellation in each positive characteristic. It implemented the two constructions of the cleared polynomial separately, by multiplying the transformed factors and by transforming the already expanded output. It checked equality, the linear and pair coefficients of each transformed affine input, the doubling of lowest degree, and exact correspondence of the coordinate divisors in both directions. The cases include parity examples on one through three bits, unequal row degrees with a powered factor and 40 fixed-seed tests per characteristic. The aggregate counts of paired dividing variables over the nonzero samples were 28, 42, 32 and 28 respectively. The indeterminate $z$ remained formal in each test.

These tests concern the substitution and examples only. No finite experiment establishes the rank consequence for all inputs or certifies an independent gate.
