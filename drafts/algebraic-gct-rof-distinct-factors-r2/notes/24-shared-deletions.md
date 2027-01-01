# A deletion estimate allowing shared factors

Owner extension for the first recalibration, 2027-01-01 UTC. This is a separate argument under additional hypotheses. The [manuscript](../DRAFT.md) does not rely on it.

## Statement

Take $u\ge2$ normalized row products, each having at most $k$ distinct valid factors at each variable. Let $I$ be a set of $r\ge3$ variables. Assume the products agree after deleting any one variable in $I$. Call a distinct factor active if it contains some variable in $I$. Suppose some factor is active, and every active factor occurs in at most $h<u$ rows, counting rows and ignoring positive multiplicities. Set $q=\lceil u/h\rceil$. Then
$$
 r\le 2\log_q(qk).
$$

The [earlier entropy estimate](01-entropy.md) covers pairwise coprime generators. Here even the supports of the factor lists can overlap. The inequality also holds with the weaker combinatorial condition that after every deletion the sets of nonconstant normalized surviving factors agree, without matching their multiplicities, provided each designated index lies in at least one factor. With equality of the deleted products the latter fact follows automatically. An absent designated index would leave all products unchanged upon deletion, contrary to the hypothesis on active factors.

## Anchor at a designated variable

Let $L=\log_2 q$ and use entropy in bits. A distinct valid factor is encoded by its linear and pair coefficients, as proved in the two-product section of the manuscript. A deletion at $j$ drops exactly those entries involving $j$. For an index $i\in I$ use the uniform distribution $X^i$ on the $N_i>0$ distinct factors containing $i$. Write $X^i_{-j}$ for the vector with $j$ deleted, $L^i_j$ for the linear entry at $j$ and $H_i=H(X^i)$. Set
$$
 S_i=\sum_{j\ne i} H(X^i\mid X^i_{-j}),\qquad
 A_i=H(X^i\mid X^i_{-i})+
          \sum_{j\ne i} H(L^i_j\mid X^i_{-j}),
$$
where all indices range over $I$.

For $j\ne i$ each projection retains $i$, so the projected factor is nonconstant. It must come from every row by unique factorization in the common deleted product, or directly by the weaker hypothesis. Since each label occurs in at most $h$ rows, each fibre thus has at least $q$ distinct labels. Uniformity gives $S_i\ge(r-1)L$. At the same time all these projected labels occur in each row and contain $i$, hence $H(X^i_{-j})\le\log_2 k$. This upper bound on **projections** avoids any loss depending on $h$ from counting all labels.

Ordering all linear entries before the quadratic entries in the entropy chain rule gives $S_i+A_i\le2H_i$. For each erasure, a dropped entry contributes at most its chain-rule term in the full vector. Each pair is dropped at most twice, each linear entry once. The extra term for $L^i_j$ is bounded by its chain-rule term since every preceding linear entry survives. Consequently
$$
\begin{aligned}
 (r-1)\log_2 k
 &\ge (r-1)H_i-S_i\\
 &\ge (r-3)H_i+A_i\\
 &\ge \tfrac{r-1}{2}\big((r-3)L+A_i\big).
\end{aligned}
$$
It suffices to find an anchor $i$ with $A_i\ge L$.

## Paying for the anchor erasure

Let $t_Q$ be the number of designated indices present in an active label $Q$. We prove $\sum_i N_i(A_i-L)\ge0$ by counting labels.

First consider the extra terms $H(L^i_j\mid X^i_{-j})$ for $j\ne i$. In any fibre of size $v$ at most one label can omit $j$, because the other dropped coefficients of a factor omitting $j$ must be zero. If one does, then multiplying the entropy of its absence indicator by $v$ gives
$$
 \log_2 v+(v-1)\log_2(1+1/(v-1))\ge L+1
$$
by $v\ge q$ and the binomial theorem. The indicator is determined by the linear entry. Summed over the anchors and erasures, these terms with weights $N_i$ therefore contribute at least
$$
 \sum_Q t_Q(r-t_Q)(L+1).
$$

Next consider the possible deficit of $H(X^i\mid X^i_{-i})$ from $L$, with weight $N_i$.

* If a fibre retains no designated variable, charge at most $L$ per label in it. Such a label has $t_Q=1$ and is charged once.
* Otherwise the full fibre, including labels omitting $i$, has at least $q$ labels by the same row-cover argument. At most one omits $i$. A deficit thus requires exactly $q-1$ labels in the anchored fibre and one omitted label. Charge the total deficit $\beta=(q-1)\log_2(q/(q-1))$ to this omitted label, which is active since some other designated variable survives. Each active label can receive this charge at most $r-t_Q$ times, once per missing index.

Since $\beta\le1/\ln 2<3/2$, the combined possible deficit per active label is at most
$$
 {\boldsymbol 1}_{t_Q=1}L+(r-t_Q)\beta
 \le t_Q(r-t_Q)(L+1).
$$
For $t_Q=1$ use $(r-1)(L+1-\beta)\ge 2(L-1/2)\ge L$. For $t_Q\ge2$ it is immediate. Thus some anchor has the required $A_i$, proving the bound.

## Connection to row elimination

As in the [disjoint-block argument](packet-elimination.md), suppose $u$ surviving rows yield a nonzero sum divisible by $r$ designated variables of a block. In this block suppose the local products agree on each designated deletion. Divide their common normalized gcd out of all local products and the sum. The gcd has nonzero constant, so divisibility by every designated variable persists, and the reduced local products still agree on deletion. Some active label must remain, or deletion would leave the nonzero reduced sum unchanged. No remaining label belongs to all rows. Set $h$ equal to the **largest** row count of an active label.

Suppose for at least one active label $Q$ occurring in $h$ rows the reduced sum is not divisible by $Q$. A scalar component in this block, obtained by taking a coefficient in the other variables, is then not divisible by $Q$. A linear functional vanishing on the multiples of $Q$ but preserving that component kills all $h$ rows at once. Let $b$ be the largest integer at most the initial row count satisfying $b^{r-2}\le k^2$. The proved estimate guarantees $b\ge q$, so $h\ge\lceil u/b\rceil$. Thus one obtains the required contraction $D_b$ for this step. In particular the conclusion holds when the reduced sum is coprime to all active labels. Divisibility conditions on disjoint unprocessed blocks persist by linearity.

This does not prove row elimination if every highest-frequency active factor divides the reduced sum. Nor does it show the hypotheses persist after earlier contractions in general. A repeated use requires them at the relevant stages.

## Owner checks

Run [24-shared-deletions.py](24-shared-deletions.py) from the project root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/24-shared-deletions.py
```

The checks at 02:46:56 UTC used integer powers and exact rational ratios for entropy inequalities. For an anchored fibre of size $v$, its contribution to $2^{N_i H(X^i\mid X^i_{-j})}$ is $v^v$. For a linear entry, divide this by the product of $v_c^{v_c}$ over its nonempty value classes of sizes $v_c$. This tests the weighted inequality on the $A_i$ without rounding.

For $r=3$ take nonempty supports, linear coefficients 1 on the support and active pair coefficients 0 or 2 over the rationals. These 17 labels admit valid ROPs. For a triangle choose the vertex on which both incident edge labels agree, say they equal $d$, and let the opposite label be $e$. Use a two-variable child $U=x+y+exy$ and the root $1+U+z+dUz$, implemented by a shifted product if $d\ne0$. Every proper restriction is valid or constant. There are 305 and 1871 nonempty subsets of labels respecting budgets 2 and 3 respectively. It suffices to test row subsets of size at most six, since at most three labels are singletons and each other label consumes at least two units of the total incidence budget of nine.

Group rows by their three projection multisets, and separately by their projection sets. Test distinct-row subfamilies with no common label and with all three indices present. At budget 2 both tests cover all such subfamilies. At budget 3 the multiset test is exhaustive, and the weaker set test includes at most three rows per subfamily.

| Budget | Projection condition | Tested subfamilies | With some sharing |
| ---: | --- | ---: | ---: |
| 2 | Multisets | 37 | 0 |
| 2 | Sets | 37 | 0 |
| 3 | Multisets | 4661 | 4524 |
| 3 | Sets | 7860 | 7360 |

The script also checks 32 structured families. For $q=2,3,4,5$ and $s=2,3$ take labels on $s$ disjoint pairs with all linear coefficients 10 and pair labels $a_j\in\{0,\ldots,q-1\}$ within pairs, zero elsewhere. Group by $\sum a_j\bmod q$. This uses integer labels over the rationals, so no finite-field assumption on $q$ is needed. Test these groups, three repeats of each, all products of one such group with one of the corresponding groups with linear coefficient 11, and another variant adding a singleton whose own linear coefficient $a_{s+1}$ contributes to the sum modulo $q$. In that last case the candidate anchor at the singleton has $A_{s+1}<L$, illustrating why the proof chooses the anchor by averaging.

These are checks of the combinatorial estimate, not of the conjecture for unrestricted cancellation.
