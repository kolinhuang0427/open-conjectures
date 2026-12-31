# Exact parity maximization for two blocks of arbitrary length

Coordinator, 2026-12-31. Started 22:22 UTC from the [opening attack](attack-01.py). Proof obtained around 22:27 UTC. Proposed side result for independent review. The conjecture for arbitrary numbers of blocks remains open in this work.

**Claim.** For $k\ge1$ and $n=2$ the maximum in the [parity draft](../DRAFT.md) is exactly $(2^k-1)^2$. In fact the upper bound needs only the four families of forbidden configurations below. The proof uses no solver.

Write $V=\{0,1\}^k$, $q=2^k$. Use subsets of $[k]$ interchangeably with their indicator masks. Write $0$ for the empty mask, $1^k$ for the full mask, $e_t$ for the unit mask in position $t$, $\bar x$ for the complement of $x$, and $\oplus$ for symmetric difference. Index a square by the two input blocks $x,y\in V$. A hole is a cell where the target pair of parities fails to be the unique score maximizer.

## 1. Forbidden configurations

For $k=1$ only the output offset can determine the winner and the targets are distinct, so assume $k\ge2$. Each of the following graphs, and its transpose, must contain a hole. In each graph $y$ ranges over all of $V$.

1. $x=a$ for a fixed mask $a$.
2. $x=a\oplus y_i b$ for any coordinate $i$ and mask $b$.
3. $x=a\oplus y_i b\oplus y_j c$ for distinct $i,j$, disjoint masks $b,c$ of which at least one has even weight, and arbitrary $a$.
4. $x=a\oplus y$.

Here scalar multiplication by a bit selects the mask or zero. To prove the assertion, expand the score in the signs of the two output bits. Apart from the input offset, the two linear sign coefficients have input degree at most $k-1$, and the product coefficient has degree at most $k-2$. Output offsets contribute constants. After substituting a graph each input bit is a constant or a literal in one bit of $y$, so the degree bounds persist. On graphs 1–3 the target sign for $x$ is constant or a signed single literal in sign notation. Compare against flipping just the target output for $y$. The sum of target advantages is zero because every term is the full parity sign of $y$ times a polynomial of degree at most $k-1$, whose sum vanishes by pairing on a missing bit in each monomial. On graph 4 flip both outputs. The product coefficient cancels and both target signs are full parity up to a constant sign. Again the sum vanishes. A graph of strict wins would give a positive sum.

## 2. The shape of a putative counterexample

Assume there are at most $2q-2$ holes. Each row and column has a hole by graph 1. Hence there are at least two rows with exactly one hole and at least two such columns. For any two rows their sets of hole columns must attain a common bit value at **each** position, since otherwise graph 2 can avoid holes by choosing between those rows according to that bit. Thus all single-hole rows have their hole in a common column. Likewise single-hole columns share a row. Translate both masks by XOR to put those two indices at zero. This preserves the graph families, with translated constants.

Let $s,t$ count single-hole rows and columns, respectively, and $d$ indicate a hole at $(0,0)$. Row zero has at least $t+d$ holes and column zero at least $s+d$, so neither is single-hole. Counting by rows and columns gives lower bounds
$$
2q-2+t-s+d,\qquad 2q-2+s-t+d.
$$
Consequently $d=0$, $s=t$ and all bounds are attained. Each nonzero row is either single-hole at column zero or has exactly two holes in distinct nonzero columns. In the second case the two column masks are disjoint, by the bit condition against any single-hole row. The transpose holds as well.

Call a nonzero row or column **active** if it has two holes. Every hole with both indices nonzero joins an active row and an active column. The full mask is inactive because it has no nonempty disjoint partner. Graph 4 with $a=0$ requires an active row and column. For $k=2$ there could be at most $q-1-s\le1$ active rows, yet an active column requires two of them, a contradiction. Take $k\ge3$ from now on.

## 3. Active rows missing just one bit must exist

For an active row $x$, let $Y,Z$ be its disjoint nonempty hole masks. Choose $i\in Y,j\in Z$. Of the four patterns of $(y_i,y_j)$, only $10,01$ occur at holes in row $x$. Consider graph 3 with the four selected rows in order $00,10,01,11$ given by
$$
x,\quad x\oplus b,\quad x\oplus c,\quad x\oplus b\oplus c.
$$
An inactive nonzero row is safe at any of the last three positions since its only hole is at zero.

Take an active row of maximum weight. If it misses at least three bits, partition its missing bits into $b,c$ with $|b|=2$, $|c|\ge1$. The three strict supersets are inactive. This gives a graph with no hole, impossible. Suppose now the maximum weight is $k-2$. If $x$ misses $p,r$ and contains $s$, take $b=\{p,s\}$ and $c=\{r\}$. The $01$ and $11$ rows both have weight $k-1$ and are inactive. Thus $x'=x\oplus b$ must have a hole of pattern $10$. Interchange $i,j$ while keeping $b,c$ fixed. It must also have a hole of pattern $01$. Therefore $x'$ is active and its two hole masks separate every pair $i\in Y,j\in Z$, with one index in each mask. This forces one mask to contain $Y$ and the other to contain $Z$, after exchange if necessary. Indeed fix one index on each side and use disjointness. The reverse swap applies from $x'$ to $x$, forcing equality of the unordered mask pairs.

All masks of size $k-2$ are connected by such single exchanges, since a mask can be changed to any other of that size by swapping out elements outside the destination. Thus at least $\binom{k}{2}\ge3$ rows have identical holes, contradicting the two holes per active column.

Define
$$
A=\{t:\bar e_t\text{ is an active row}\},\qquad
B=\{i:\bar e_i\text{ is an active column}\}.
$$
We have proved $A\ne\varnothing$ and by transposition $B\ne\varnothing$. For $t\in A$ both holes of $\bar e_t$ must have their other row at $e_t$, the only nonempty disjoint mask. Thus $e_t,\bar e_t$ share exactly the same two hole columns $Y_t,Z_t$. For distinct $t$ the row pairs are disjoint since $k\ge3$. No column mask in one pair can occur in another.

## 4. All bits in these hole masks belong to the other active index set

Fix $t\in A$ and $i\in Y_t,j\in Z_t$. We show that **every column containing exactly one of $i,j$ is active**. For odd $k$ use the row set $U=V$ and mask $w=1^k$. For even $k$ use $U=\{r:r_t=1\}$ and $w=\bar e_t$. In either case $|w|$ is odd. For every $r\in U$ take
$$
a=e_t,\qquad b=e_t\oplus r,\qquad c=w\oplus b.
$$
Since $b\subseteq w$, the two moves are disjoint and one has even size. The four rows are
$$e_t,\quad r,\quad r\oplus w,\quad e_t\oplus w.$$
Row $e_t$ has no $00$ hole. The last row is $\bar e_t$ for odd $k$ and $1^k$ for even $k$. Neither has an $11$ hole. Thus there must be a $10$ hole in row $r$ or an $01$ hole in row $r\oplus w$. The map $r\mapsto r\oplus w$ permutes $U$. Summing these requirements gives **at least $|U|$ holes** in rows of $U$ with column pattern $10$ or $01$. Each hole can account for at most one requirement, also when a move is empty.

There are $q/2$ columns of those patterns. For odd $k$ each has at most two holes, with strict inequality for an inactive column. For even $k$ each has at most one hole in $U$ because its two nonzero hole rows must be disjoint, and an inactive column has its hole outside $U$ at row zero. The total upper bounds are respectively $q$ and $q/2$, exactly $|U|$. Every one of these columns must therefore be active. In particular $\bar e_i,\bar e_j$ are active, proving
$$Y_t\cup Z_t\subseteq B.$$

## 5. Two incompatible strict inequalities

For $t,s\in A$ distinct, take $a=e_t$, $b=\{t,s\}$ and $c=[k]\setminus\{t,s\}$. Now the four rows are $e_t,e_s,\bar e_s,\bar e_t$. Again for $i\in Y_t,j\in Z_t$ the first and last rows are safe at patterns $00$ and $11$. Consequently **some member of $\{Y_s,Z_s\}$ contains exactly one of $i,j$**. Equivalently, no cell of the partition
$$Y_s,\quad Z_s,\quad [k]\setminus(Y_s\cup Z_s)$$
meets both $Y_t$ and $Z_t$. This holds also with $s,t$ reversed.

Compare the two pairs of masks by joining two masks from different pairs when they intersect. Every degree is at most one. At least one mask of the $t$ pair is contained in the union of the $s$ pair, by the complement cell condition. It is then contained in its unique neighbor. Likewise some mask of the $s$ pair is contained in its neighbor. No masks across the two pairs are equal, since each column already has both its holes accounted for. Thus the two containments are strict and must use different edges. The intersection graph is a perfect matching with one strict inclusion in each direction.

Fix one reference pair and orient each other pair so its first mask meets the first mask of the reference pair. Then **all first masks are pairwise strictly comparable**. If both are contained in the reference first mask, their second masks both contain the reference second mask, so these second masks meet and hence their first masks are also matched. In all other cases the two first masks meet directly. This proves the assertion by the matching property.

Thus we have a strict chain of $|A|$ nonempty subsets of $B$. The largest is a proper subset, since its paired second mask is disjoint, nonempty and also in $B$. This also holds for a single pair. Therefore $|A|<|B|$. Transposition gives $|B|<|A|$, a contradiction.

Finally, equality is attained. On each block $z$ the polynomial $\prod_i(1-2z_i)-2^k\prod_i(1-z_i)$ has degree at most $k-1$ by cancellation. Multiply it by the sign of the corresponding output and sum the two scores. The preferred answer in each block is parity except at zero, independently. There are exactly $(q-1)^2$ strict wins.
