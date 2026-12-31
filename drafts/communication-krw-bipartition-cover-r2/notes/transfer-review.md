# Independent review of the fractional cover transfer

Reviewer `audit_projections`. Began 2026-12-31 22:41:23 UTC. Closed 2026-12-31 22:43:33 UTC.

**Ruling — PASS for the side result.** Both finite inequalities and the limit in [transfer.md](transfer.md) hold for every stated group and nonempty $T$. The formula for the two stars is exact. The communication conjecture enters only in the applications that require a cylinder intersection. I checked against the formal definitions and conjecture supplied by `tools/review_packet.py`. This review makes no novelty or promotion finding. Reviewed SHA-256 `f24c1de6e680a9beae97c4059ab7ebb34a47b5361d27f8e01e3a3bb25445d5b4`.

## Finite transfer

1. **Existence and density (lines 7–34).** A feasible objective at most one suffices for compactness since $g_i(a)\le q\bar g_i\le q$. The finite rectangle LP also attains its optimum by truncation, regardless of whether the set being covered is a cylinder intersection. Under the uniform product convention the binary vectors are uniform. Given all vectors, the independent shifts make the six labels independent uniform. Holding labels internal to $\{1,2,3\}$ fixed, the three other labels translate the first three outputs independently. The fourth is determined. This proves uniform fibers of size $|\Omega|/q^3$ even when subtraction coincides with addition. The placement of the blocks ensures that $f_i$ ignores $i$, as required.

2. **Lifting (lines 38–40).** The maximum $M_i$ of a nonzero component is positive. Dividing by it leaves an average of at least $\mu$ by the constraint at a maximizing argument. The product space outside $i$ contains three independent shifts on distinct input blocks, hence $\mu N_i$ is integral even if several shifts are held by one party. Opposite perturbations preserve the sum until a fractional entry hits a boundary. With one fractional entry left, rounding down preserves the integer lower bound. Thus the decomposition terminates, including at $\mu=1$. Each set in the mixture yields a legal rectangle by taking the whole $i$ side. Weighting by $M_i$ recovers the function pointwise with average cost $\bar g_i$.

3. **Characters and a crossing block (lines 44–50).** Restriction to $(u,v,w,-u-v-w)$ gives the three character ratios against the fourth, proving both surjectivity and the diagonal kernel. The joint translation eigenbasis argument only needs a finite abelian group. For a nontrivial ratio $\psi$, distinct binary rows have inner product zero because some difference is $\pm1$ and $\sum_v\psi(\pm v)=0$. This remains true with a nontrivial kernel of $\psi$. The field version uses the bijection given by a nonzero scalar. Conditional on the other variables, including the shift, the remaining factors are a phase of modulus one and two indicators on independent sides. For $r$ rows and $c$ columns their unnormalized correlation is bounded by $\sqrt{rp}\sqrt c\sqrt{cp'}$. Division by $rc$ gives $\sqrt{pp'/r}$. Jensen's inequality gives $\sqrt{\delta/r}$ after averaging.

4. **Projection (lines 52–56).** For a balanced cut the pairs with crossing complements form a connected $K_{2,2}$. For a singleton cut they form a triangle and the isolated index. Characters constant on connected components therefore represent precisely the trivial mode or the single-coordinate modes, respectively. Averaging on the appropriate fiber kills the remaining characters. Uniformity of $f$ identifies this average with the conditional probability in the note. With normalized Fourier coefficients no group-size factor enters until summing at most $q^3$ errors. Since $\sqrt{\delta}\le\delta/\sqrt{\mu}$, their total is at most $\epsilon\delta$ pointwise. A rectangle valid on several cuts can be assigned any one of them.

5. **LP feasibility (line 58).** For the projected sum $g_i$ at index $i$, $\mu g_i(a)\le\sum_{R\to i}w_R\delta_R=\bar g_i$, using $b_R(a)\le1$ term by term. Projecting loses at most $\epsilon\sum_R w_R\delta_R=\epsilon C_m$ on any constrained fiber, independently of the number of rectangles. Adding this constant to one component preserves the size inequalities since $\mu\le1$. The objective increases by exactly $\epsilon C_m$. This proves the lower bound even for large error. At $\mu=1$ the size constraints enforce constant components and both optima equal one.

## Scope and sharpness

- **Rate, deletion and matching (lines 60–74).** For fixed product-restricted $T$ the target is independent of $m$. The upper bound gives sufficiency for every lift and convergence gives necessity. Threshold deletion can be restricted to the $A_i$. For a matching, $\mu=t/q^3\le1/q^2$ makes the size constraints redundant. The disjoint constraints give $qL(T)\ge t$ with equality by selecting one endpoint of each edge. Monotonicity of $\Phi$ gives the claimed exponent since $\log_2(1/\mu)\ge2\log_2 q$. This application requires the product restriction as in line 62. Arbitrary matchings in $H$ can have size $q$, for example $(x,-x,x,-x)$ for every $x\in G$. In the integer example both sides lie in $[3,3N]$, and $\gcd(3,3N+1)=1$. An empty $B$ satisfies the claimed cardinality bound directly. With field vectors and $m=11$, each party holds at most $3(m+1)$ field elements and the error is at most $q^{-1}$ since $\mu\ge q^{-3}$.
- **Union of stars (lines 78–86).** Both conditional arms exist for $q\ge2$. Fixing the first two coordinates leaves the third uniform and the fourth its translated negative. The sum of the two arm constraints gives exactly the displayed inequality. The coefficient of $B$ after substitution is $q$ without the size constraints and $q(q+1)/(2q-1)$ with them. Both are at least two, including equality at $q=2$. The proposed constrained function has mean $(2q-1)/(q(q+1))$ per active component and saturates the size constraint at zero. It covers both arms with equality and the intersection with slack. The gap in optima is $2(q-2)/(q(q+1))$.

## Independent finite checks

Run `python3 drafts/communication-krw-bipartition-cover-r2/notes/transfer-review.py` from the repository root. The [checker](transfer-review.py) counts exact joint label and rectangle masses by convolution for $m=36$. For each of the seven cuts and each target coordinate, it restricts the three incident labels using a parity test within one side or separate quadratic parity tests across the two sides. It uses a singleton $T$, checks the density threshold and projected means, and verifies the squared pointwise error bound. The singleton-cut projection is nonconstant precisely when the target is the isolated index. Other cases have nonzero residuals. The script separately compares exact lower certificates with feasible costs for the two star LPs. These tests sample structured rectangles and do not solve the full lifted LP. I did not inspect the author's implementation.

```text
Z/4 x Z/1  cut/coordinate tests=28
Z/2 x Z/2  cut/coordinate tests=28
Z/6 x Z/1  cut/coordinate tests=28
Z/2 x Z/4  cut/coordinate tests=28
Z/8 x Z/1  cut/coordinate tests=28
star optima checked for q=2..256
PASS
```
