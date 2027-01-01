# Three full-support products over the three-element field

Preliminary owner analysis, 2027-01-01 UTC. The verified manuscript does not use this note. The calculation extends [06](06-characteristic-probe.md) using [07](07-arbitrary-support.md).

**Proposed restricted result.** Over $\mathbb F_3$, for three rows of the draft with $k=2$, if every nonconstant factor contains every variable, a nonzero sum has at most six dividing variables. Factors in a row may have different exponents. Equal row degrees were separately handled in 06. Here we address unequal row degrees by a finite calculation followed by a reduction from arbitrarily many variables.

## Reducing the parameters

Suppose a violation exists. Restrict to an inclusion-minimal support of size $n\ge7$. A nonempty restriction preserves the given full-support condition. Normalize, cancel the global gcd, and remove the common power of three from the exponents as in 06. All remaining terms have scalar 1 after a common rescaling, since three nonzero elements of $\mathbb F_3$ can sum to zero only if identical. Since the field has order three, the inverse Frobenius on its elements is just the identity. Nonvanishing and divisibility by $P_{[n]}$ are preserved. Every deletion gives a three-term identity.

Each row has at most two distinct bases of full support. An exponent list per row therefore describes the degrees in *every* variable. With no common factor, (1) in 07 gives row degrees $(D,D,d)$, after reordering, with $1\le D\le5$. Here the individual scale in 07 is 1 by full support and the common Frobenius reduction. For unequal row degrees take $d<D$.

In a one-variable identity, the only factors are $1+x$ and $1-x$. Removing their common gcd leaves three pairwise coprime products. The degrees of the high rows are still equal and positive. They must therefore be powers of the two distinct factors and the low row has become constant. It follows that
$$
 (1+x)^{D-d}+(1-x)^{D-d}+1=0 .
$$
Writing $D-d=3^s w$ with $3\nmid w$ and removing Frobenius, an even $w$ has nonzero coefficient of $x^w$ in the sum. An odd $w>1$ has nonzero coefficient of $x^{w-1}$. Thus the gap is 1 or 3. Gap 3 is impossible by (1). At $D=3$ or 4 the low row has degree zero or one, so there are at most four or five incident factors, respectively. At $D=5$ there are at most six. In all three cases (1) subtracts two since $D=d$ in the field. Consequently $d=D-1$.

Scale each variable by a sign so the first row has the extra positive slope and the second the extra negative slope. This preserves full support and every vanishing property. The two high rows can be ordered by their exponent lists before performing these sign changes.

## A small subset detecting coprimality

Choose a smallest nonempty set $S$ on which the three restricted products have no common nonconstant factor, calling this a primitive restriction. Such a set exists because the full rows have no common factor. Then $|S|\le4$. Otherwise every deletion within $S$ produces a triple of matching factors, one from each row. If $S$ is proper then the sum there is an identity, so pairwise sharing would force three-way sharing already on $S$. If $S$ is full, 07 gives pairwise coprimality. Distinct factors remain incident to every variable, so the five-edge impossibility in the exceptions argument of 07 applies to the deletion triples on $S$. Here no single variable needs to be protected, because every deletion leaves nonconstant restrictions. This is a contradiction.

In particular the sum on $S$ is an identity. Every smaller nonempty restriction of $S$ has a common factor. To test minimality it suffices to require one on each single deletion when $|S|>1$, since any such factor remains nonconstant on every further nonempty restriction.

## Exact finite test

Run from the repository root with

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/08-full-ternary.py
```

The six or fewer distinct bases are listed in contiguous positions by row. These positions stay fixed even if some bases become equal on restriction.

* A vertex, meaning one variable, has a type given by the signs of its linear coefficients in these positions. Bit 1 means $+1$ and bit 0 means $-1$, starting at the least significant bit. The weighted number of $+1$ slopes in the first row must exceed that in the third row by 1, and in the second it must agree with the third. These are exactly the unary conditions above.
* An unordered pair of vertices has a label vector of normalized pair coefficients. For a base with respective slopes $a,b$, its pair coefficient is $cab$. Validity permits $c=0,-1$, represented by bit 0 or 1.
* Each base with these data is determined. A nonempty set $U$ gives a nonzero monomial exactly when all its pair bits are 1 in that base. The coefficient is then $(-1)^{|U|-1}$ times the product of its linear slopes. Indeed at a normalized strong gate $1+P+Q+cPQ$, with disjoint children contributing $P,Q$ of zero constant, a mixed coefficient is the product of the two corresponding child coefficients times $c$. The normalized cross coefficients are all $c$. This proves the rule by induction. The graph of pair bits is formed by taking disjoint unions or by joining two graphs with all possible cross edges. In particular it contains no induced four-vertex path, as that path and its complement are connected. The script rejects such a path when testing four variables. Completeness needs only this necessary condition.
* The script enumerates row exponent lists satisfying (1), orders the two high lists and takes all vertex multisets up to size four in sorted order. For each pair of types it enumerates the label vectors yielding a bivariate identity. Products are expanded over $\mathbb F_3$ in base-six exponent encoding. The degree in any variable is at most five, so multiplication by adding the codes is exact throughout. For every vertex multiset it takes every combination of permitted labels on the different edges. Equality of factor signatures on a nonempty subset detects common factors exactly by validity and the coefficient rule.
* For each minimal primitive identity on $S$ it considers a new vertex with every possible type and every allowed labeling to $S$. Keep those that give zero sums on all triangles through that vertex and two seed vertices. For every pair of such possibilities, allowing repetition, test each possible label on their joining edge against every triangle completed by one vertex of $S$. These are necessary conditions for extending the seed because all pairs and triples are proper restrictions.

Counts include redundant descriptions due to equal powers and factor permutations. The last column sums compatible unordered pairs of possible outside vertices with their joining edge over the surviving seeds.

| Size of $S$ | Pair-compatible descriptions | Primitive | Minimal primitive | Identities among those | Outside pairs |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 19 | 1 | 1 | 1 | 1 |
| 2 | 56 | 4 | 3 | 3 | 23 |
| 3 | 359 | 119 | 88 | 2 | 12 |
| 4 | 6,804 | 4,542 | 24 | 0 | 0 |

For reproducibility the six seed descriptions have the following bit codes, with edge order lexicographic on the listed vertices.

| Exponent lists | Types | Edge labels |
| --- | --- | --- |
| $(1),(1),()$ | 1 | none |
| $(2),(1,1),(1)$ | 11, 13 | 8 |
| $(1,1),(1,1),(1)$ | 1, 2 | 16 |
| $(1,1),(1,1),(1)$ | 23, 27 | 16 |
| $(1,2),(1,2),(1,1)$ | 1, 22, 59 | 32, 58, 16 |
| $(1,2),(1,2),(1,1)$ | 1, 38, 59 | 16, 58, 32 |

## Returning to arbitrary dimension

The checks in `check_extension` record all labels seen within a seed, from a seed to a possible further vertex, and between two compatible further vertices. For each fixed seed, the label is unique given the two endpoint types and is zero when the types coincide. Each surviving exponent pattern permits at most four vertex types.

Therefore two of the at least seven variables have identical type. Name them $u,v$. Every factor has the same slopes there, the same normalized labels from them to every other variable, and a zero $uv$ coefficient. In each factor, deleting $v$ and then substituting $u+v$ for $u$ exactly restores the original polynomial. Indeed this substitution produces a read-once polynomial with the original linear and pair data. Determination by those data applies. The same simultaneous substitution therefore restores the entire sum from the deletion of $v$. That deletion was zero, contradicting the assumed nonzero sum.

The test does not treat missing factors at individual variables, other fields, or arbitrary values of $k$. In particular the unequal-degree identities found on three variables show why a pair enumeration alone would not justify the conclusion.
