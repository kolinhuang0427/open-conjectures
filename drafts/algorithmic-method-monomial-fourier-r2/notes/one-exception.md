# One pair below the weight threshold

Owner's asymmetric probe, 2027-01-01 UTC. This extends [even projections](even-projections.md) across one change in the parity conditions. Pending separate review.

Use that note's hypotheses and notation, except that **at most one pair** of distinct coordinates can satisfy $t_i+t_j<\Delta$. The proposed conclusion is unchanged, including all Fourier shifts. Thus for $0\le z_i\le1$, $t_i=\log_2(1+z_i)$, $0\le L\le\min(1,\sum t_i)$ and $\Delta=\sum t_i-L$, any binary polynomial with all monomials of weight at most $L$ has indicator $f$ satisfying
$$
\sum_A |\widehat f(A\triangle B)|\prod_{i\in A}z_i\le 2^L\mathbb E f
\qquad(B\subseteq[n]).
$$

Assume there is one exceptional pair $i,j$, with $t_i\le t_j$. Both coordinates are light, meaning weight $<\Delta$. Set
$$
u=2^{-t_i},\qquad v=2^{-t_j},\qquad b=2^{-(\Delta-t_i)},\qquad a=2^{-\Delta}=ub.
$$
Thus $b<v\le u\le1$, and each coordinate outside the pair has weight at least $\Delta-t_i$.

As before, on the support of $f$ the constant and light columns sum to zero modulo two. The column $x_i x_j$ now does too, because a monomial covering all other indices has weight greater than $L$. Partition the support into minimal nonempty parts $C$ satisfying all these conditions. It suffices to show that on each part the expected minority count $d$ of the signs of character $A\triangle B$ is at least $|C|(1-a)/2$, where $A$ selects each coordinate independently with probability $1-2^{-t_i}$ at index $i$. Indeed the absolute sum is $|C|-2d$ and the law of $A$ gives the stated weights divided by $2^{\sum t_i}$.

## When the original argument suffices

Within $C$, the dependencies among rows of the constant and light columns form a binary space of dimension one or two. Adding the pair column leaves precisely the total dependency, by minimality. In dimension one call the whole part a block. In dimension two any proper nonempty dependency and its complement partition the part into two blocks. These are the only two proper nonempty dependencies, each odd on the pair column. In either case each block is minimal for the constant and light columns.

A block of size two has a differing heavy coordinate, as in the original argument. On a block of size $2h+2\ge4$ the light columns have rank $2h$ modulo constants. If some such basis has weight at least $h\Delta$, the previous proof applies on the block. Indeed $(h-1)\Delta\le L$. For even sign parity the probability of a constant pattern is at most $a^h$ and otherwise the minority is at least two. Thus its expectation is at least $2(1-a^h)\ge(h+1)(1-a)$. For odd parity there is a heavy coordinate, so $h\Delta\le L$ and a minority of one suffices. Minority counts on blocks add as lower bounds on the combined count.

For $h\ge2$ pair the $2h$ basis coordinates so that $i,j$ never pair together. For $h=1$ every basis except $\{i,j\}$ works. The only remaining possibility is a four-row block $U$ whose only light basis is $\{i,j\}$. Every other light coordinate is constant on $U$ by basis extension. The two-coordinate projection lists the four possibilities once each, by rank three of the constant and two light columns and the unique total dependency. In particular the pair column is odd there. So there must be a second block $V$, also odd on the pair column and of size $2h+2$ for some $h\ge1$. A block of size two would be even there.

## The relative sign of the two blocks

Modulo the global constant, the light columns have rank $|C|-3=2h+3$. Restricting to $U$ modulo constants has rank two, supplied by $i,j$. Thus we can select $2h+1$ other light columns, constant on $U$, independent modulo the global constant. Complement each as needed to vanish on $U$. These changes multiply all signs by a common sign and preserve the minority. The columns now have rank $2h+1$ on $V$, so rank at least $2h$ there modulo constants. Counting weights yields
$$
L\ge t_i+t_j+(2h+1)(\Delta-t_i)-\Delta=2h(\Delta-t_i)+t_j,
\qquad b^{2h}\ge1/2.
$$

If there is a heavy coordinate, add $\Delta$ to the lower bound on $L$. This gives $1\ge(h+3/2)\Delta$ using $t_i\le t_j$ and $2t_i<\Delta$. Thus $(h+3)(1-a)\le1$. For $h=1$, use $2^{-2/5}>3/4$ and for $h\ge2$ use $(h+3)\ln2/(h+3/2)<1$. Whenever either block has odd sign parity the desired bound therefore follows from the single minority sign. Condition on all heavy choices first. The parities of both blocks are then fixed.

Assume both parities are even. Condition further on all choices except $i,j$ and the selected $2h+1$ columns. The probability $r$ that $U$ is constant is at most $uv$, since at most one setting of $i,j$ achieves it. Fix those two bits. When $U$ is nonconstant, its minority is two and $V$ is constant with probability at most $b^{2h}$ by its rank modulo constants. When $U$ is constant, the whole part is constant with probability at most $b^{2h+1}$ by the full rank on $V$ relative to $U$. In all other outcomes of this last case the total minority is at least two. Consequently
$$
\frac{\mathbb E d}{2}
\ge (1-r)(2-b^{2h})+r(1-b^{2h+1})
\ge 2-b^{2h}-u^2(1-b^{2h}(1-b)).
$$
Subtract $(h+3)(1-ub)/2$ from the right. The difference is concave for $b\le u\le1$.

* At $u=b$, drop the nonnegative bonus $b^{2h+2}(1-b)$. The remaining inequality is $1-b^{2h}\ge(h+1)(1-b^2)/2$, true since $\sum_{\ell=0}^{h-1} b^{2\ell}\ge1+(h-1)/2$.
* At $u=1$ we need $1-b^{2h+1}\ge(h+3)(1-b)/2$, which follows from $\sum_{\ell=0}^{2h} b^\ell\ge1+h$.

This proves the target for the remaining part, since $|C|=2(h+3)$. Multiple exceptional pairs may create more independent block dependencies. The relative-sign argument above controls only one extra pair.

## Finite probe

Run `.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/one-exception.py`. The owner's [test](one-exception.py) uses the factors $1+z_\ell=33/32,17/16$ on the pair and $35/32$ on the next $2h+1$ columns. The optional heavy coordinate has factor $(33/32)(35/32)=2^\Delta$. In each case $2^L$ is the total product divided by this threshold, at most two. On $U$ all ordinary outside bits vanish. On $V$ the ordinary outside rows are the unit vectors and the all-ones vector. Both exceptional columns are even on $V$ and have odd intersection. These properties ensure the required constant, singleton and pair parities. By expansion of the upper monomial coefficients as sums on complementary zero slices, these are exactly the restrictions with complementary weight below $\Delta$ here.

| $h$ | Heavy bits | Assignments tested | Shifts |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 24 | 768 |
| 1 | 1 | 6,144 | 393,216 |
| 2 | 0 | 480 | 61,440 |
| 2 | 1 | 1,920 | 491,520 |
| 3 | 0 | 224 | 114,688 |

For $h=1$ this includes every heavy column, for $h=2$ only four heavy masks. For $h=3$ the pair masks are sampled by a congruence. Every shift on each instance was checked by integer transforms. The run at 00:32 UTC printed `PASS` with no equality cases.

## A related reduction with many exceptional pairs

Suppose there is a coordinate $i$ of weight $t_i<\Delta$ such that among the other coordinates every pair has weight at least $\Delta$, and every other light coordinate $j$ satisfies $t_i+t_j<\Delta$. The same shifted estimate follows by slicing on $i$. Any monomial avoiding $i$ omits weight at least $\Delta$ **among the other coordinates alone**. Otherwise its remaining omissions consist of at most one light coordinate and the full omissions have weight below $\Delta$. Monomials containing $i$ lose $t_i$ on deletion. Both slices therefore have budget $L-t_i$ with the same $\Delta$. If $L<t_i$ these observations force the polynomial to be zero. Apply the previous pair-weight lemma to both slices, using the one-coordinate case directly if necessary. In each shifted character sum on the original support, take the triangle inequality over the two slices before averaging. This gives the factor $2^{-\Delta}$ on both. The case with several exceptional pairs through $i$ and another light coordinate $j$ with $t_i+t_j\ge\Delta$ need not admit this slicing reduction.
