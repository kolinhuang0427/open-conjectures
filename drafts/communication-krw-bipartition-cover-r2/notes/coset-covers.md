# An exact cover formula and a sharp exponent for cosets

Internal calculation, 2026-12-31 23:06 UTC. Use the [four-party definitions](../DRAFT.md#formal-definitions) with $r\ge3$ parties, all nontrivial bipartitions, and the same minimum rectangle mass $\mu$. Let each alphabet $G_i$ be a finite group, $G=\prod_i G_i$ and $F$ a left coset of $H\le G$. No commutativity is required. The cover formula does not require the cylinder hypothesis. The sharp exponent below does.

## A matching at every cut

Translate the coordinates to take $F=H$. For one cut write $G=X\times Y$. On its two projections the relation $H$ is a disjoint union of $q$ complete rectangles $U_j\times V_j$ whose row sets and column sets are separately disjoint. Indeed three corners $(x',y),(x,y),(x,y')$ force the fourth by multiplying the first, the inverse of the second, then the third. Thus intersecting row neighborhoods coincide. Left translations by $H$ preserve the relation and act transitively on it. Hence every block has the same sizes $a,b$ and
$$
 |H|=qab,\qquad \alpha=qa/|X|,\qquad\beta=qb/|Y|,\qquad q=\alpha\beta/\mu
$$
for projection densities $\alpha,\beta$.

For a rectangle $R$ put $\rho_R=|R\cap H|/|H|$. Then
$$
 C(H)=\min_{R:\ \delta_R\ge\mu,\ \rho_R>0}\frac{\delta_R}{\rho_R}.
$$
Averaging the covering constraints gives the lower bound. For the reverse, use all translates $hR$ for $h\in H$, with weight $1/(|H|\rho_R)$ per translate counting repeats. Every point is covered at weight exactly one. In particular mixing cuts cannot beat the best single cut on this family.

There is a small integer optimization for each cut. Take $s,t$ as row and column cardinalities, $1\le s\le qa$, $1\le t\le qb$, $st\ge qab$. Set
$$
 p_j=\min(a,\max(0,s-(j-1)a)),\qquad
 z_j=\min(b,\max(0,t-(j-1)b)).
$$
The contribution of this cut to the minimum is exactly
$$
 \min_{s,t} \frac{\mu st}{\sum_{j=1}^q p_j z_j}.
$$
If a side is larger than its projection, replace it by the full projection. When this violates the area requirement one must also adjust the other side. For example if $s>qa$ and $st\ge qab$ but $qa\cdot t<qab$, take the entire row projection and $b$ projected columns, giving area $qab$ and overlap $ab$. The old overlap was at most $at<ab$. The opposite case is symmetric. Once both sides fit, move any points outside the projections into unused slots inside, never decreasing overlap. For fixed column occupancies, sort them in decreasing order and fill row blocks in that order up to capacity. With these row occupancies now decreasing, filling the column blocks greedily is optimal too. This proves the formula.

## Bounds and sharpness

Write $q_*$ for the smallest block count over cuts. Then
$$
 \mu\sqrt{q_*}\ \le\ C(H)\ \le\ \mu\lceil\sqrt{q_*}\rceil .
$$
Indeed $|R\cap H|\le\min(bs,at)\le\sqrt{abst}$, so $\delta_R/\rho_R\ge\mu\sqrt{st/(ab)}\ge\mu\sqrt q$. For the upper bound include $\lceil\sqrt q\rceil$ entire blocks on each side with the same labels. The ratio is $\mu\lceil\sqrt q\rceil$. In particular the bound is exact for square $q_*$.

Suppose now that $H$ is a cylinder intersection. It is the intersection of the preimages of its projections omitting one party each, since these preimages are contained in the original defining cylinders and still contain $H$. These preimages are subgroups. The coset map from $G/H$ into the product of the individual coset sets is injective, so the product of their densities is at most $\mu$. Some omitted-party projection therefore has density at most $\mu^{1/r}$. On the corresponding cut the other projection has density at most one. We conclude
$$
 q_*\le\mu^{-(r-1)/r},\qquad
 C(H)\le\mu^{(r+1)/(2r)}+\mu,\qquad C(H)\le\mu^{1/r}.
$$
The last inequality uses $\lceil\sqrt{q_*}\rceil\le q_*$. For four parties this proves $D\le4u$ at every density and gives exponent $5/8$ with leading constant one as $\mu\to0$.

To see sharpness, fix a finite abelian group of square order $Q>1$. Give each party $j$ one independent coordinate $x_{ij}$ in this group for each $i\ne j$. For each $i$ impose the test $\sum_{j\ne i}x_{ij}=0$. These $r$ tests on disjoint coordinates give a subgroup cylinder of density $Q^{-r}$. On any cut a test crossing it has full projections, since an omitted coordinate can absorb the prescribed sum. A test lying on one side costs that projection a factor $1/Q$. On a singleton cut exactly one test is internal, while on all other cuts every test crosses. Thus $q_*=Q^{r-1}$, a square, and
$$
 C(H)=Q^{-(r+1)/2}=\mu^{(r+1)/(2r)}.
$$
The case $r=4$ includes vector spaces over prime fields. Any counterexample to the proposed square-root loss needs a different structure. This tractable family leaves arbitrary four-party cylinder intersections open.
