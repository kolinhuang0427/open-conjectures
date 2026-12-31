# Tensor products and the remaining interpolation attack

## A second failed guess

For integers $b\ge2$, $k\ge1$, let
$$T(b,k)=\max\{r\in\mathbb Z_{\ge0}:b^r\le(bk)^{2(b-1)}\}.$$
Using only $T(m,k)$ as an upper bound fails despite the exact grid from [the finite-field construction](03-calibration.md). Tensor two disjoint copies of the $(2,8)$ example, with 8 variables dividing each. This yields four products and 16 dividing variables, while $T(4,8)=15$. All factors remain valid since the variable sets are disjoint.

A necessary operation on upper bounds suggested by this failure is to allow separate choices of fan-in on disjoint variable sets. Put
$$R(m,k)=\max_{d\ge0,\ b_i\ge2,\ \prod_{i=1}^d b_i\le m}\sum_{i=1}^d T(b_i,k).$$
All inputs and the $b_i$ are integers. The empty choice gives 0. This is the least nondecreasing bound in $m$ that dominates $T$ and obeys $R(m_1m_2,k)\ge R(m_1,k)+R(m_2,k)$. This minimality is conditional on imposing those properties. I have no proof that $T(b,k)$ is attainable at every parameter. Evaluate $R$ with integers by $R(1,k)=0$ and
$$R(m,k)=\max_{2\le b\le m}\{T(b,k)+R(\lfloor m/b\rfloor,k)\}.$$
For $k=1$, $R(m,1)=2(m-1)$ by $\sum_i(b_i-1)\le\prod_i b_i-1$.

For $m\ge32$ the maximum equals $T(m,k)$. To check this, set $L=\log_2 k$, $x=\log_2 m$, and $f(u)=(2^u-1)(1+L/u)$ for $u\ge1$. Then $T(b,k)=\lfloor 2 f(\log_2 b)\rfloor$. The function $f$ is convex since $(2^u-1)/u=\int_0^{\log 2} e^{tu}\,dt$ with natural logarithm in the endpoint. For $1\le u\le x$, convexity gives
$$f(u)\le u\max\{f(1), f(x)/x\}$$
by comparing at the two endpoints. Sum over the choices of $u=\log_2 b_i$ to get $R(m,k)\le2\max\{x f(1), f(x)\}$. At $x\ge5$, $2^x-1\ge x^2$ by checking the value and derivatives at 5 and monotonicity thereafter. Thus $f(x)\ge x f(1)$, proving the formula after rounding. It follows that every prime power $q\ge32$ and $k=q^{s-1}$ gives equality in the proposed $R$ bound. The same conclusion holds for $q=2,3$ since there is no nontrivial splitting.

Conversely when $m=2^a$ and $k=2^h$ with $a(1+h)\ge(2^a-1)(1+h/a)$ the binary tensor power gives equality, by the same convexity upper bound and $T(2,2^h)=2(1+h)$. This applies for $a=2,3,4$ starting at $h=2,6,44$ respectively. These checks are in [scout.py](scout.py).

## Attack using many different affine pencils

Consider disjoint blocks $j=1,\ldots,d$ and a sum of $m$ products where the multiplier on block $j$ in row $a$ is $A_j+t_{aj} B_j$. Assume $A_j(0)=1$ and $B_j\ne0$ is divisible by $r_j\ge1$ designated block variables. All multipliers are products of valid factors respecting the distinct factor bound $k$. Take nonzero weights $c_a$ and suppose the sum extracts a nonzero scalar multiple of $\prod_j B_j$. This last condition follows already from divisibility of the nonzero sum by all the designated variables. Indeed the two polynomials in each block are linearly independent, so the pure products form a basis of their tensor product. Setting a designated variable to zero kills the $B_j$ component and leaves $A_j$ nonzero.

Write $b_j$ for the number of different values in column $j$. Necessarily $b_j\ge2$ by linear independence. The deletion lemma gives $r_j\le W(b_j,k)=\lfloor2\log_{b_j}(b_j k)\rfloor$ after canceling the common divisor of the $b_j$ distinct products. The following bound tests whether repeated parameter values in different columns let the total $\sum_j r_j$ exceed $R(m,k)$.

If $u$ rows remain, choose a most frequent parameter $t_0$ in column $j$ and apply the linear functional taking $A_j$ to $-t_0$ and $B_j$ to 1. The output remains nonzero, while at most $u-\lceil u/b_j\rceil$ rows remain. This expression is nondecreasing in $u$. We may process columns in any order. Thus the profile sorted by nondecreasing $b_j$ must leave at least one row when we start at $u=m$ and make the corresponding updates. In particular $d\le m-1$.

The exact search in [scout.py](scout.py), functions `overflow` and `affine_block_attack`, checked $2\le m\le32$ and $k\in\{1,\ldots,64\}\cup\{2^h:7\le h\le60\}$. It computes the maximum remaining possible sum of $W$ recursively from the number $u$ of surviving rows and the smallest permitted $b$. For this pruning bound there is no need to try $b'>\max(b,u)$ since the next number of rows is then $u-1$ and $W$ is nonincreasing in $b'$. The actual enumeration permits every $b'\le m$. It stops at the first prefix whose sum exceeds $R(m,k)$. Only two types of prefixes exceeded the bound in these 3,658 parameter tests. Neither prefix can occur.

* $m=7$, columns $(4,5,5,5,5)$. In the first column the largest class has size at most two. Otherwise at most four rows would remain for four more columns. So the classes have sizes $2,2,2,1$. Deleting any size-two class leaves five rows in which each remaining column has distinct values, or a second deletion would leave at most three rows for the last three columns. Any equal pair in a five-valued column would therefore have to intersect all three disjoint two-element classes, impossible.
* $m=11$, six columns of size 4. Each column has classes of sizes $3,3,3,2$. If any class had size at least four then at most seven rows would remain, and five further updates $7\to5\to3\to2\to1\to0$ would be impossible. After deleting any triple class, each remaining column on the eight rows must have exactly two rows per class, since a triple there would leave five rows for four columns. Thus each deleted triple meets each of the three triples from another column exactly once and avoids its size-two class. Consequently all six columns have the same size-two class. Among the nine remaining positions each column contributes nine pairs within classes, disjoint from all pairs contributed by other columns. This demands $54>\binom92$ pairs.

The attack concerns only the stated block model and finite ranges. It leaves cancellations that lack an affine parameterization, and factors coupling different blocks, open.
