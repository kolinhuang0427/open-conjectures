# Conditional selection by an entire block

Owner derivation, 2027-01-01 UTC. Use the conventions of the [shared-input rule](shared-bit.md) and its [AND extension](and-gluing.md). Define $U=\prod_{i\in Y}(1+z_i)$ for a set $Y$ of address bits. Let $F(y,x)=G_y(x)$ be an arbitrary selection among phases admissible at budget $1+p$ on the **same** data domain, including its dummies. Assume $z_i\le p$ on that domain. Then $F$ is admissible at budget $1+h=U(1+p)\le2$.

The address may select how the data are split into blocks and how the blocks interact, with no common decomposition across addresses. For example all restrictions may be different quadratic phases, provided they respect the reduced budget. Expanding an address test shows the resulting polynomial has monomial budget at most $1+h$. The conclusion uses this supplied budget, which may be loose.

## Positivity at the zero frequency

Let $Z$ be a block with product $V=\prod_{i\in Z}(1+z_i)\le 1+h$. For real $f$ on $Z$, write $N$ for $J_h$ on this block, or $J_h^v$ with any $v\in Z$. Then
$$
 N(f)\le N(|f|).
$$
Indeed $J_h(f)$ is the maximum of inner products with $\pm h+\sum_{\varnothing\ne S\subseteq Z}\pm z_S\chi_S$, with signs independent. Choose the global sign of $f$ to make its mean nonnegative. We can take the constant $+h$, so the maximizing test function is nonnegative since $\sum_{S\ne\varnothing}z_S\le h$. In the marked case write $t=z_v$. For each frequency $S$ on $Z\setminus\{v\}$ the pair functional is a maximum over permutations of the factors $w_S+t,w_S-t$ on the two absolute coefficients, averaged. Flip the signs of the two slices separately to make each mean nonnegative. On each slice every maximizing test can be taken nonnegative since the weight on its mean is at least $h-t$, and all other weights sum to at most $(1+t)(V/(1+t)-1)\le h-t$. This proves the assertion in both cases.

## Proof of the rule

The case $Y=\varnothing$ is immediate. For a missing mark or a mark in $Y$, write $c_y=|\mathbb E_x G_y|$. At every nonempty data frequency $R$, triangle inequality bounds the address mass by $U\mathbb E_y|\widehat G_y(R)|$. For a mark in $Y$ this follows by applying the bound $B_{1,t}(a,b)\le (1+t)(|a|+|b|)/2$ and summing the weights on the other address bits. At data frequency zero replace the vector of means by $c$ using positivity. The unmarked zero address frequency then contributes $h\mathbb E c$, and the others contribute at most $(U-1)\mathbb E(1-c)$ by subtracting the constant one. If the mark is in $Y$, the empty frequency off the mark contributes at most $h\mathbb E c+t\mathbb E(1-c)$ by bounding the difference of the two slice means with their deficits from one. The remaining terms cost at most $(U-1-t)\mathbb E(1-c)$ by the same subtraction. The full bound is
$$
 h-(1+h-U)\mathbb E(1-c)+U p\mathbb E(1-c)=h.
$$

Now place a mark $v$ in the data block. Set $t=z_v$ and $c_i(y)=|\mathbb E[G_y\mid v=i]|$, $\bar c=(c_0+c_1)/2$, $e=|c_0-c_1|/2$. At nonempty frequencies $R$ on the data **other than** $v$, triangle inequality on the paired functional bounds the total by
$$
 U\mathbb E_y\big[p(1-\bar c)-t e\big].
$$
At the remaining frequencies use positivity on $Y\cup\{v\}$, since $U(1+t)\le1+h$. The empty address term costs at most $h\mathbb E\bar c+t\mathbb E e$. For each nonempty address frequency subtract one on each slice, then use subadditivity of $B_{1,t}$. This costs, in total,
$$
 (U-1)\mathbb E\big[1-\bar c+t e\big].
$$
Adding cancels the terms in $e$ and gives $h$.

Character shifts preserve the hypotheses by acting within each data slice up to sign. Pinning an address bit decreases $U$, and pinning a data bit just restricts each admissible phase. Smaller budgets imply the larger bound by the slope estimate $c(F)\le1$ in [the AND note](and-gluing.md). Thus all the required shifts and pinnings are covered.

The reduced budget for each $G_y$ matters. A monomial independent of $Y$ may already use the full allowed weight, in which case this calculation does not justify paying for the entire address block as well.
