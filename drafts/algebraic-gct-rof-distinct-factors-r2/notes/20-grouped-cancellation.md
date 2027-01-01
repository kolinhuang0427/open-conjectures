# A bound allowing arbitrary overlaps under grouped cancellations

Owner stress test, 2027-01-01 UTC. This argument concerns the [original factor definitions](../DRAFT.md#formal-definitions) and uses the manuscript's two-product theorem. It applies even if no partition of the variables separates the products into blocks.

**Hypothesis.** Suppose $F=\sum_{i=1}^m w_i G_i\ne0$ with nonzero field weights, where $G_i$ are normalized row products of valid factors with the same budget $k$ as the manuscript. Fix a set $I$. For each $j\in I$, group the rows by the polynomial $(G_i)_{-j}$ after setting the single variable $x_j$ to zero. Require that in **every** such group the scalar weights sum to zero. The groupings may be different for every $j$.

This implies $P_I\mid F$, and under this additional requirement
$$
 |I|\le \lfloor\log_2 m\rfloor(2+2\lfloor\log_2 k\rfloor).
$$
It covers, for example, arbitrary pairings of the cancelling products in characteristic two, with different matchings for different variables.

Combine identical original rows, removing groups whose net weight is zero. At least one row remains, the cancellation property persists, and the remaining products are pairwise distinct. While at least two rows remain, select any pair. Their difference is a nonzero two-product sum. Restricting to a monomial support minimal by inclusion and applying the two-product theorem gives a set $S$ of at most $2+2\lfloor\log_2 k\rfloor$ variables distinguishing that pair. The set need not be contained in $I$.

Partition the current rows by $G_i|_S$ and retain a smallest nonempty class with its current weights. This keeps at most half the rows. For every still-designated $j$ outside $S$, equality on deletion of $j$ implies equality on $S$, so a whole deletion class is either retained or removed. In particular cancellation separately in each class persists on the still-designated indices after discarding $S$. No claim is needed that the newly retained sum is nonzero.

At most $\lfloor\log_2 m\rfloor$ steps leave one row. No designated index can remain since the single weight is nonzero. This proves the bound. It is dominated by the binary run score for $\lfloor\log_2 m\rfloor$ copies of width two in [17](17-envelope.md). When $m$ and $k$ are powers of two it is attained by products of the two-row coset constructions on disjoint variables. On any designated deletion the two terms of that block coincide, giving the required pairing of the expanded rows.

The grouping assumption fails in the [adversarial example](../REDTEAM.md). On deleting one block coordinate, the five products on the remaining two blocks have distinct slope pairs, so their equality classes are singletons. The sum nevertheless vanishes there by the proper moment equations. This explains the limitation of trying to prove the general bound by matching factors or products across rows.
