# Independent red-team verdict — RECALIBRATE

The proposed numerical bound fails at $(m,k,n)=(5,81,30)$ and $(5,243,36)$. The first example has 30 dividing variables against a limit of 29. All exponents are one. This is an early refutation, so there is no survival claim or full-duration review. I used only the review packet as candidate input.

## Five products suffice for three ternary blocks

Use the packet's ternary family in **three** disjoint blocks. In each block let $s=5$, $K=\mathbb F_3(z)$ for an indeterminate $z$, and take $2s$ fresh variables $u_j,v_j$. Suppress the block index for now. Set
$$
Y_j=u_jv_j,\qquad Z=1+\sum_{j=1}^s(zu_j+v_j),\qquad
D_t=\{a\in\mathbb F_3^s:\sum_j a_j=t\}.
$$
Define $Q_a=Z+\sum_j a_j Y_j$ and $H_t=\prod_{a\in D_t}Q_a$.

Every $Q_a$ is read once. In pair $j$ the nonconstant part is $zu_j+v_j$ when $a_j=0$ and $((z+a_j v_j)(1+a_j u_j)-z)/a_j$ otherwise. The constant is 1, the linear coefficients are $z,1$, the within-pair quadratic coefficient is $a_j\ne z$, and every other mixed quadratic coefficient is zero. Thus the factors are valid. Distinct $a$ give distinct coefficient vectors, and the three blocks have disjoint variables. Each row uses exactly $k=3^{s-1}$ distinct factors per variable.

Write $A=H_0$ and $B=\prod_{a\in D_1}(a\cdot Y)$. Here $H_t=A+tB$ as a formal identity. To verify it independently, let $h_t(W)=\prod_{a\in D_t}(W+a\cdot Y)$. The polynomial
$$
h_t(W)-h_0(W)-h_t(0)
$$
has degree less than $k$ by monicity. In the rational function field in the block variables over $K$, each $-d\cdot Y$ for $d\in D_0$ is a root, since $D_t-d=D_t$. There are $k$ distinct such elements by linear independence of the monomials $Y_j$. Hence this polynomial is identically zero. Now $h_0(0)=0$, $h_1(0)=B$ and $h_{-1}(0)=-B$ because $D_{-1}=-D_1$ and $k$ is odd. Substitute $W=Z$.

Index the three blocks by $b=1,2,3$. The five rows are
$$
 F=\sum_{\epsilon,\delta\in\{1,-1\}}
 H^{(1)}_\epsilon H^{(2)}_\delta H^{(3)}_{\epsilon\delta}
 - H^{(1)}_0 H^{(2)}_0 H^{(3)}_0.
$$
In the four positive rows, the sum of the products of the slopes in any nonempty proper subset of blocks is zero. Each such product is one of $\epsilon,\delta,\epsilon\delta$. The empty product and the full product each sum to $4=1$ in $K$. The last row cancels precisely the empty product term. Consequently
$$
 F=B^{(1)}B^{(2)}B^{(3)}.
$$

## Formal divisibility and nonvanishing

Each $D_1$ contains all $s$ standard basis vectors. Thus $B$ contains every $Y_j$ as a factor, and setting any single variable of $F$ to zero gives the formal zero polynomial. Every linear combination $a\cdot Y$ in $B$ is nonzero, so their product is nonzero in the polynomial ring.

More explicitly, take lexicographic order by block and then $u_1,v_1,u_2,v_2,\ldots,u_s,v_s$. For $s=5$ the coefficient of
$$
 \prod_{b=1}^3 \left((Y^{(b)}_1)^{54}(Y^{(b)}_2)^{18}
 (Y^{(b)}_3)^6(Y^{(b)}_4)^2 Y^{(b)}_5\right)
$$
is **1**. In each $a\cdot Y$ the first nonzero entry of $a$ supplies the leading term. At position $j<s$ each sign occurs first $3^{s-j-1}$ times. At the final position only $+1$ occurs, once. This gives the displayed leading powers and $27+9+3+1=40$ negative signs per block. No evaluation on a finite grid is used.

## Exact threshold and scope

With $m=5$ the only feasible tuple of length at least two is $(2,2)$. At $k=81$ the values $T(2,k),\ldots,T(5,k)$ are $14,20,25,29$. In particular $5^{29}\le405^8<5^{30}$. Hence $R(5,81)=\max(28,29)=29<30$.

The construction gives $6s$ dividing variables at $(5,3^{s-1})$ for every $s\ge1$. At $s=6$ the four values are $17,24,29,35$, so $36>35$. This family alone does not force an asymptotic change of order. Indeed $2T(2,3^{s-1})$ eventually outgrows $6s$ since $4\log_2 3>6$. Any recalibration should account for weighted interpolation over several independent slope coordinates. The five-row parity sum above is more economical than composing two diagonal interpolations.

Reproduce the finite checks from the repository root with

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/redteam-parity.py
```

The checker verifies the fibers, factor budgets and quadratic tests, coset-root multiset identities, moments, every formal deletion after collecting the two remaining blocks, leading terms and integer thresholds. It certified both strict violations. The larger example has leading powers $(162,54,18,6,2,1)$ per block and coefficient $2$.
