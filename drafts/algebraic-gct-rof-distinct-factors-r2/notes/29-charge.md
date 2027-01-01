# Reducing the sufficient row budget for common-deletion blocks

Supplementary owner work, 2027-01-01 UTC. This improves the sufficient budget of [28](28-large-blocks.md) from $2^{32}$ to **2667** using [27](27-tensor-rank.md). It concerns only the same restricted disjoint-block model. It has not been independently reviewed.

Use the parameters, local row counts, and reciprocal-logarithm sum $\lambda$ of 27–28. A budget $u$ may always be made the actual row count by splitting a nonzero coefficient into nonzero pieces attached to identical rows. One may first pass to a rational function extension to make this possible. The width sum for that budget is unchanged.

## A sharper dichotomy at $u\ge128$

We claim either $\lambda(u)\le f(u)=(u-1)/\ln u$ or some column has
$$
 b_j^{h_j}\ge 15u/4.
$$
Suppose the second possibility fails. As in 28, a capped-width column has $d=2,t=1$ and no repetitions. In fact $u^2>15u/4$. For the other columns 27 gives
$$
 b^\rho<\tfrac{15}4(\rho+1),\qquad
 u\le b^{h-\delta}+\delta b^\delta<\tfrac{15u}{4b^\delta}+\delta b^\delta.
$$
Thus $\rho\le4$ and $\rho\ge1$ implies $b\le7$. Also $b^\delta<4$. To see this, for each $1\le\delta\le\rho\le4$ and $2\le b\le7$ satisfying the first inequality and $b^\delta\ge4$, the rightmost expression is at most $u$ at $u=128$, hence at all larger $u$ by its slope. The finite comparisons are included in the script. It follows that any column with repetitions has $\delta=1$, $b\le3$, maximum multiplicity two and total excess $\Delta\le3$. For such a column
$$
 d-t=h-\rho\ge4.
$$
Indeed $u\le b^{d-1}+3$ forces $d-1\ge7$ in base 2 and at least 5 in base 3. Here $h=d$, and $\rho\le4$ in base 2 and $\rho\le2$ in base 3.

Assume $\lambda(u)>f(u)$ for a contradiction. The case without repetitions and with some $t_j=1$ is already ruled out by the rank argument of 28, which needs no numerical lower bound on $u$ beyond there being at least two columns. In the remaining cases choose $a,j$ as in 28 with one refinement. If there are no repetitions, choose $a$ of **minimum** width. Then $b_a\le7$. If there is a repetition, choose such a column for $a$, with $b_a\le3$. In this last case choose another repeated column for $j$ whenever available.

Apply the splitting argument of 27 with stopping threshold $u b_a/(b_a+1)$ in place of $u/2$. The selected region has size strictly greater than $u/(b_a+1)$ at the first step where it falls at or below that threshold. Thus both parts have sizes at most $u b_a/(b_a+1)$. There is a functional on column $a$ vanishing on precisely one part. The rank $R_{-j}$ in 28 is at least the sum of the restricted ranks on the two parts, **omitting** columns $a,j$ from both. Write $\lambda'$ for the sum of reciprocal logarithms of the remaining widths.

If the remaining columns all have distinct products internally, both restricted tables have full row rank. Indeed, for either part size $x$ we have $\lambda'>f(x)$. Write $L=\ln u$. By concavity,
$$
 f(u)-f(x)\ge(u-x) f'(u)>\frac{2(u-x)}{3L}.
$$
If $b_a\le3$ this exceeds $u/(6L)>4>2/\ln2$ with the first lower estimate read weakly at $x=3u/4$. If $b_a>3$, there are no repetitions and the minimality of $b_a$ makes the removed cost at most $2/\ln3<2$. The difference in $f$ then exceeds $u/(12L)>2$ by $b_a\le7$. These estimates follow at $u=128$ from $\ln2<3/4$ and extend by monotonicity of $u/\ln u$. Apply 27 to each part. Full rank would give $R_{-j}=u$, impossible.

Otherwise both $a$ and $j$ have repetitions and $d_j-t_j\ge4$. We bound the **combined** deficit of the two restricted ranks. Each part has size $x\le3u/4$. Split its row tensors on the remaining columns into $p$ connected components as in 27 and set $g=x-p$. We have $g\le3$. In fact, if $g\ge4$, the component proof in 27 gives a rank of at least
$$
 p+\lambda'\ln(g-2)
$$
since $\Delta\le3$ for every column. Yet $\lambda'\ln(g-2)>g$ for $4\le g\le3u/4-1$, impossible. For this last inequality it suffices to test the endpoints by concavity. At 4 use $\lambda'>f(u)-2/\ln2$ and $u\ge128$. At the upper endpoint use
$$
 \lambda'>f(3u/4-3)+3/\ln(3u/4-3).
$$
Indeed the drop in $f$ to $3u/4-3$ exceeds 4 by the preceding estimate, the removed cost is less than 3, and $3/\ln(3u/4-3)<1$.

Let $G$ be the sum of these two $g$ values, so $G\le6$ and there are $u-G$ components altogether. If $G>3$, each remaining column has at least $u-3$ distinct products and therefore varies in at least one of the components. It contributes at least one beyond the baseline rank per component in the connected tensor inequality of 27. There are more than six remaining columns since $\lambda'>f(u)-2/\ln2$ and a width costs at most $1/\ln2$. This would raise the combined rank above $u$. Hence $G\le3$, giving $R_{-j}\ge u-3$. This contradicts $u\ge R_{-j}+d_j-t_j$ and proves the dichotomy.

## Finite transition to exact diagonal growth

The following is a reproducible integer certificate. Set $B=10^{10}$,
$$
 q_b=\lfloor B\ln2/\ln b\rfloor,\qquad c_b=q_b+1.
$$
Upper and lower estimates are in units of $1/(B\ln2)$. Write $a(m,b)=\lceil\log_b m\rceil$, computed by integer powers.

For budgets below 128 process widths in sorted order, keeping their original values. Always at least $a(m,b)$ rows can be removed at remaining budget $m>1$ by 25, also when $b\ge m$ by removing one. The update $m-a(m,b)$ is nondecreasing since $a$ grows by at most one per unit increase. With $P[1,b]=0$, $P[m,128]=0$, use
$$
 P[m,b]=\max\{P[m,b+1],\ c_b+P[m-a(m,b),b]\}
$$
for $2\le m<128$ and $127\ge b\ge2$. This bounds the upper charges of all admissible sorted tails starting at width at least $b$. Set $T[1]=0$ and $T[m]=\max(T[m-1],P[m,2])$ for these budgets. The letter $T$ with square brackets denotes a table local to this certificate.

For $128\le m\le2766$ use
$$
 D[m]=\max_{2\le b\le m}\{c_b+T[m-a(\lceil15m/4\rceil,b)]\},\quad
 T[m]=\max\{T[m-1],D[m],(m-1)c_m\}.
$$
Indeed by the dichotomy either the direct bound applies or one column supports at least the indicated drop. Subsequent widths are capped by the smaller budget, which can only raise their charges. Thus $T[m]$ is always an upper estimate. If $D[m]\le(m-1)q_m$, both alternatives give the exact real inequality $\lambda(m)\le f(m)$ by padding to the stated budget.

The certificate gives this inequality for every $2667\le m\le2766$. For larger $m$ argue by induction. The second alternative permits a drop $a=a(\lceil15m/4\rceil,b)$ with
$$
 m-a\ge2667,\qquad
 f(m)-f(m-a)\ge a f'(m)\ge 1/\ln b .
$$
The first bound holds already at $m=2767,b=2$, and the base-two ceiling grows at most one per step. For the second use $a\ln b\ge\ln m+\ln(15/4)>\ln m+13/10$ and $(L-1)(L+13/10)>L^2$ for $L=\ln m>13/3$. One checks $\ln(15/4)>13/10$ by $e<11/4$ and integer powers. This proves $\lambda(m)\le f(m)$ beyond the transition interval. As in 28, summing the length estimates now proves the claimed diagonal bound.

## Reproduction and limit

Run [29-charge.py](29-charge.py) from the project root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/29-charge.py
```

The script uses the positive series for $\ln x=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ with $z=(x-1)/(x+1)$ on $1\le x\le2$. This follows by integrating the geometric series. After the degree-33 term the omitted tail is below $3^{-35}$ by $0\le z\le1/3$. For $b=2^t x$ use the monotonicity of $L/(tL+\ln x)$ in $L$ and $\ln x$ for exact rational enclosures with $L=\ln2$. Powers of two are evaluated directly.

The first exploratory search advanced the lower endpoint when changing the integer drop, incorrectly excluding a width still optimal at the next drop. That produced a preliminary budget 2664. The corrected implementation recomputes the smallest width separately for each drop, and also checks the maximum against **every** width at every budget. The 03:07:31 UTC run gave $T[127]=221546487699$, margin $-9533497$ at 2666 and minimum positive margin $2952899$ at 2667 over the verified interval. The last negative margin indicates a limitation of this certificate only. This note does not assert optimality or resolve the intermediate budgets from eight to 2666.
