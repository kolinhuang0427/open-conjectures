# From a jet bound to identity testing and lower bounds

Author's proof notes, conditional throughout on the proposed order bound. The notation $P_i(t)$, $X_{m,r}$, and $B$ is as in the pitch.

## Deterministic queries

Write $G_i=\sum_{a=1}^B i^a t^a/a$, using zero if $B=0$. If $0\ne f\in X_{m,r}$ has degree at most $d\le m$, then $f(G)\equiv f(P)\pmod{t^{B+1}}$. The conjecture gives a nonzero coefficient in this range. The polynomial $f(G)$ has degree at most $d B$, so at least one of the $d B+1$ distinct rational arguments $j=0,\ldots,dB$ has $f(G(j))\ne0$. Take $d=m$ in the absence of a better degree promise. If $d=0$ or $B=0$, the origin suffices. A nonzero constant in any number of variables is covered.

For $d B>0$ all coordinates admit common denominator $B!$ with nonnegative numerators at most $B\cdot B!\,(nd B)^B$. Their bit lengths are $O(1+B\log(2+ndB^2))$, and integer powering, multiplication and addition produce the entire list in time polynomial in $n,m$ because $B\le nm^2$. This is a bound in the numerical parameters, with $m$ supplied as a size bound. The complexity model counts exact black-box evaluations and the cost of constructing their inputs. It makes no size assumption about an arbitrary complex oracle response.

For a rational input pencil, multiplying all entries by the product of the input denominators times $B!$ gives integer matrices with polynomial entry bit lengths after substitution. Minors of an $m\times m$ integer matrix with entries bounded by $H\ge 1$ have magnitude at most $m!H^m$. Gaussian elimination with rational reduction therefore uses polynomial bit time. Indeed a trailing Schur complement entry equals the corresponding bordered pivot minor divided by the pivot minor by block elimination. This bounds reduced sizes at each step, and one rational update increases unreduced sizes by only a constant factor before reduction. The same bit bound applies when a rational ABP is first converted to the pencil below.

## Border ABPs

Use a directed acyclic graph on at most $v\ge2$ vertices, distinct designated source $s$ and sink $t$, affine-linear edge labels over $\mathbb C$ and commutative multiplication. Sum the products along the directed $s$-to-$t$ paths. The sum over an empty path set is zero. A constant, including one, can also be represented on two vertices. Parallel labels may be added. In a topological order, let $A_{ij}$ be the label from vertex $i$ to $j$, or zero. With $v'$ actual vertices, $A^{v'}=0$ and
$$
(I-A)^{-1}_{s,t}=\left(\sum_{j=0}^{v'-1}A^j\right)_{s,t}
=(-1)^{s+t}\det (I-A)_{\widehat t,\widehat s}.
$$
The first equality counts paths by length and the last uses $\det(I-A)=1$. Delete **row $t$ and column $s$**. Absorb the sign in one row and pad with an identity block to size $v-1$. These operations preserve the ranks of variable coefficients in the deleted minor. In particular a variable appearing on at most $e_i$ edges has coefficient rank at most $\min(v-1,e_i)$. A sharper bound is the maximum matching size in the bipartite support of this coefficient after deletion, since every nonzero minor requires a matching.

The path bound puts all outputs in $\mathbb C[x]_{\le v-1}$. Fix common profile bounds for the approximants or use the unrestricted profile $r_i=v-1$. Inclusion of the exact images implies inclusion of their Zariski closures in this same space. Any prescribed smaller total-degree subspace is closed in it. Thus the claim also applies to limits in a degree subspace, and to limits taken in the larger space whose final degree happens to be smaller. In particular it applies to Euclidean coefficient limits by polynomial continuity. This argument does not require approximate representations to have bounded coefficients or one fixed graph. A projection that discards higher-degree coefficients **before** taking limits is a different operation.

We obtain order at most $n(v-1)^2$ and at most $n(v-1)^3+1$ rational queries, with the latter reduced to $dn(v-1)^2+1$ when the final degree is bounded by $d\le v-1$. Hence this is a uniform polynomial-time construction for border VBP at any polynomial vertex bound. The exact unlayered order from [#20](../../../conjectures/non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md) is $nv^2d$ assuming that conjecture. A length-$d$, width-$w$ matrix product, after incorporating its endpoint vectors into the first and last layers, uses at most $2+(d-1)w$ vertices. For a long narrow program, the $nw^2d$ layered estimate in #20 can be better. This comparison only uses the statement of #20. No implication between the full conjectures is claimed.

## Coefficients of the explicit hard family

Set $q=2^n$ for $n\ge2$, $m=\lfloor\sqrt{(q-2)/n}\rfloor\ge1$ and $L=nm^2\le q-2$. Use the $(L+1)\times q$ jet matrix $J$ with rows $0,\ldots,L$ on the squarefree monomials ordered by increasing binary subset number, as in the pitch. Define
$$
D=(L!)^n,\quad H=D(L+1)^n n^L.
$$
The matrix $M=DJ$ has integer entries of magnitude at most $H$. Each coefficient of a product of at most $n$ logarithms is a sum of at most $(L+1)^n$ products of fractions, with numerators bounded by $n^L$ and denominators dividing $D$. This includes the empty product. For construction, multiply truncated series scaled individually by $L!$, reducing modulo $t^{L+1}$ after each multiplication, then use the remaining factors of $L!$ to reach scale $D$. Naive convolution takes $O(qn(L+1)^2)$ integer operations on numbers of $O(1+\log H)$ bits since all summands are nonnegative.

Let $a+1$ be the first dependent column, numbering from one. Then $1\le a\le L+1$. Restrict the first $a+1$ columns to $a$ rows independent on the first $a$ columns. Signed maximal minors give a relation $c$ with $c_{a+1}\ne0$, and it kills **all** the rows since the rank on that prefix is $a$. Extend by zeros, divide out the gcd and choose the sign making $c_{a+1}>0$. This gives the same integer vector as setting the first free variable to one and all other free variables to zero in reduced row echelon form, then multiplying by the least common denominator. Indeed the first dependency is unique up to scaling and the common denominator gives a primitive vector.

Every primitive entry has magnitude at most $a!H^a$. A signed binary representation needs at most
$$
2+\left\lceil (L+1)\bigl(\log_2(L+1)+nL\log_2 L+n\log_2(L+1)+L\log_2 n\bigr)\right\rceil
$$
bits, since $a!\le (L+1)^a$ and $L!\le L^L$. This is $O(n^2 4^n)$ bits **per coefficient**. Rank selection and all those minors use polynomially many integer or reduced rational operations in $q$, of bit size polynomial in $q$ by the Schur complement bound above. The full coefficient table therefore takes $2^{O(n)}$ bit time to construct. No polynomial bit bound in $n$ or efficient VNP verifier is inferred from that table.

Let $F_n$ have this nonzero coefficient vector. If it had border determinantal complexity $\le m$, padding by identity would put it in $X_{m,(m,\ldots,m)}$ and its order would be $\le L$, a contradiction. If $\deg F_n>m$, membership already fails by degree, and the same conclusion holds. Thus its border determinantal complexity exceeds $m$ and its border ABP vertex complexity exceeds $m+1$. When comparing different fixed degrees, embed the coefficient spaces into one of degree $\max(n,m)$ by zero extension. The smaller spaces are closed. The minimum determinant size is finite since summing monomials on parallel paths gives a finite ABP. These conclusions say nothing about separating VP from VNP or Boolean complexity classes.

## Author computations

Run `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/transfer.py` from the repository root. It evaluates Jacobian ranks on eleven finite samples up to $m=4$, checks the cofactor identity symbolically for all vertex pairs of generic upper triangular DAGs on two through six vertices, and constructs the kernel vector for $n=2,3,4,5,6$. The respective largest coefficient magnitudes require $3,4,6,234,2499$ bits. The first free subset numbers are $3,4,5,21,55$. These are author's checks. In particular a sample Jacobian rank is a lower bound on the generic rank, with equality requiring the argument in [dimension](dimension.md).
