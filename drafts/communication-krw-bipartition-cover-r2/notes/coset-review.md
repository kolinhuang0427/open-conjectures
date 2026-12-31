# Independent check of the coset calculation

Started 2026-12-31 23:07:50 UTC. Checked [coset-covers.md](coset-covers.md)
against the definitions and statement from
`.venv/bin/python tools/review_packet.py communication-krw-bipartition-cover-r2`.
This review concerns only the coset family. It does not assess novelty.

## The reduction and the size floor

* Coordinatewise left translation preserves each admissible rectangle, in
  the sense of mapping it to another rectangle on the same cut with the same
  mass. Thus one can translate the entire problem from $gH$ to $H$. Direct
  averaging on $gH$ would use $gHg^{-1}$, since $H$ need not act there.
* In $X\times Y$, the three-corner product in the note gives $(x',y')$
  even in noncommutative groups. Thus intersecting nonempty row
  neighborhoods agree. Each block is sent onto a block by any translation
  in $H$ and transitivity on edges forces common dimensions $a,b$.
  The two projection sizes are $qa,qb$, so $q=\alpha\beta/\mu$.
* A uniform dual value $c/|H|$ per point is feasible exactly when
  $c\le\delta_R/\rho_R$ for each eligible rectangle of positive overlap.
  For a minimizing rectangle and $x\in H$, the map $h\mapsto h^{-1}x$
  is bijective on $H$. Exactly $|R\cap H|$ translates counted with
  multiplicity contain $x$. Weighting by its reciprocal gives cost $c$.
  This also checks that arbitrary mixtures of cuts buy nothing here.
* Write $s,t$ for the original side sizes. When $s>qa$, replacing the
  rows by the full projection retains every hit and lowers cost if
  $t\ge b$. If $t<b$, taking $qa$ rows and $b$ projected columns has
  area $qab=|H|$ and $ab$ hits, compared with at most $at<ab$ before.
  The transposed argument handles excess columns. If both sides exceed
  their projections, both can be trimmed since $q^2ab\ge qab$.
  Within these caps each unprojected entry can be moved into an unused
  projected slot. Sorting the column occupancies and transferring rows
  toward larger occupancies until saturated cannot decrease the overlap.
  The resulting row occupancies decrease weakly, so the analogous column
  operation yields exactly $\sum p_j z_j$. This verifies the integer
  minimum, including the floor. Without the floor a single block already
  has ratio $\mu$.
* For each cut, $|R\cap H|\le\min(bs,at)\le\sqrt{abst}$
  and $st\ge qab$ give the lower bound $\mu\sqrt q$ on the ratio.
  Taking $\lceil\sqrt q\rceil$ complete matched blocks on both sides
  is feasible and attains $\mu\lceil\sqrt q\rceil$. The two bounds
  coincide at square $q$. For a nonsquare the upper bound need not
  be exact. Four-bit even parity has $q=2$ on each cut and cost $9/10$
  from $3\times3$ on a balanced cut. It has full three-coordinate
  projections, so is outside the cylinder hypothesis.

## Exponents and a sharp bound uniform in density

Let $K_i$ be the pullback of the projection omitting $i$. For a subgroup
cylinder, $H=\bigcap K_i$ by projection containment in both directions.
Put $M=[G:H]=1/\mu$ and $d_i=[G:K_i]$. Mapping $gH$ to $(gK_i)_i$
is injective on left coset sets, so $M\le\prod_i d_i$. On singleton
cut $i$ the block count is at most $M/d_i$. Hence
$q_*\le M^{1-1/r}$, giving the stated bound
$C\le\mu^{(r+1)/(2r)}+\mu$. The full independent-test family has
exactly one internal test on a singleton cut and zero on any other cut,
since each test omits only one party. The projections have precisely the
stated densities by independence and solving for one free coordinate in
each crossing test. Thus for square $Q$ the example attains the leading
term for arbitrarily small densities. This checks both the exponent and
the leading constant for fixed $r$.

In fact **$C\le\sqrt\mu$ at every density**, hence $D\le 2u$ and in
particular the proposed four-party inequality. Full density is immediate.
Otherwise some $d_i\ge2$, so $q_*\le M/2$. For $k=\lceil\sqrt q\rceil$
we have $2q\ge 2((k-1)^2+1)=k^2+(k-2)^2$. Apply this to $q_*$.

Equality is possible at density $1/4$ for every $r\ge3$. Use only tests
1 and 2 of the note's construction over the two-element group, retaining
only their coordinates. Both tests cross every cut except those isolating
party 1 or 2, so the former cuts have $q=4$ and ratio at least $2\mu$.
On either exceptional cut $q=2$ and the singleton alphabet has two
elements, whence $a=1$. A one-row rectangle has at most $b$ hits and
area at least $2b$. A two-row rectangle has at most $t$ hits and area
$2t$. Both give ratio at least $2\mu$, matching the upper bound.
This establishes sharpness for a pure power with unit coefficient. The
even parity example shows why cylinder structure matters.

## Exact checks

Independently implemented [coset-review.py](coset-review.py) from the
definitions without consulting existing code. Run from the repository root
with `.venv/bin/python -B drafts/communication-krw-bipartition-cover-r2/notes/coset-review.py`.
At 2026-12-31 23:10 UTC it printed `PASS`. The script checks all
nonempty eligible rectangles per cut against the uniform dual and
constructs a matching primal cover by counting translates for each coset.

| Product | Subgroups | Left cosets | Cylinder cosets |
| --- | ---: | ---: | ---: |
| C2^4 | 67 | 307 | 305 |
| C3^3 | 28 | 184 | 172 |
| C2^2 × C4 | 27 | 131 | 125 |
| S3 × C2^2 | 54 | 378 | 358 |
| C1 × C2 × C3 × C1 | 4 | 12 | 12 |

The nonabelian run includes 174 choices where $gH\ne Hg$. A separate
dynamic program allowed every pair of occupancies in each block, testing
346,500 side-size pairs with outside padding for $1\le q\le10$,
$1\le a,b\le5$. Structured checks enumerated the solutions and
projection blocks for the two-test examples at $r=3,4,5$ and for all
tests at $(r,Q)=(3,2),(4,2),(4,4),(5,2)$. Those larger examples use
the verified formula or the matching square bounds. The four-party
costs are $3/16$ at $Q=2$ and $1/32$ at $Q=4$. In particular the former
exceeds $\mu^{5/8}$, so the leading term alone fails at finite density.

## Separate four-party refinement, pending independent verification

Added 2026-12-31 23:12 UTC. This calculation is separate from the checks
above. The proposed best additive coefficient for four-party subgroup
cylinders is
$$
 C\le\mu^{5/8}+\tfrac12\mu.
$$
Let $d=\max_i d_i$, $N=M/d$ (an integer), $x=M^{3/8}$ and
$k=\lfloor\sqrt N\rfloor$. We have $q_*\le N\le d^3$ and
$\sqrt N\le x$. If $q_*\le k^2$ or $x\ge k+1/2$, the ceiling bound
suffices. Otherwise $k^2<q_*\le N\le k^2+k$.

We can rule out $N=k(k+1)$. The four successive indices in the chain
$G\supseteq K_1\supseteq K_1\cap K_2\supseteq\cdots\supseteq H$
are integers at most $d$ by injecting the coset sets at step $i$ into
$G/K_i$. Their product is $M$. Thus $N=d^3$ or $N\le d^2(d-1)$.
Consecutive positive integers cannot have a cubical product, since
coprimality would force both to be cubes. In the other case $d\ge2$
and $d^3\ge N+2$. Hence
$x^8=M^3\ge N^3(N+2)>(N+1/4)^4$ by expansion. For $N=k(k+1)$
this forces $x>k+1/2$, a contradiction.

Consequently $N\le k^2+k-1$ and $k\ge2$. Use a singleton cut $i$ with
$d_i=d$, oriented with that party on the row side. Its block count $q$
satisfies $k^2<q\le N$. Every party alphabet has size at least $q_*$
by its singleton cut. Hence the column block size satisfies
$$
 b=|Y|/(dq)\ge q_*^3/M>
 \left(\frac{k^2+1}{k+1/2}\right)^3\ge 4k.
$$
Here $M=x^{8/3}<(k+1/2)^3$. For the last inequality,
$k^2+1\ge(4/5)(k+1/2)^2$ and $(4/5)^3(k+1/2)^3\ge4k$
with equality at $k=2$ and increasing ratio thereafter.

Take $k$ whole row blocks and $t=\lceil qb/k\rceil$ columns including
their matched blocks. This fits since $kb\le t\le qb$, meets the floor,
and gives $C/\mu\le t/b\le q/k+1/(4k)$. For $k^2\le q\le k^2+k-1$,
$q/k-\sqrt q$ increases. At the right endpoint,
$(k+1/2-3/(4k))^2\le k^2+k-1$. Thus
$C/\mu\le\sqrt q+1/2\le x+1/2$ as claimed.

For sharpness use all four independent tests with cyclic group order
$Q=n^2+1$ for odd positive $n$. Put $q=Q^3$ and
$L=n^3+(3n+1)/2$. Then $L(L-1)<q<L^2$ by expansion.
On singleton cuts $a=1$, since the row alphabet has exactly $q$
elements and the projection is full. The ratio divided by $\mu$ is at
least $\max(s,q/s)$ by the overlap bound and floor. This is at least
$L$ for every integer $s\ge1$. Balanced cuts give at least $Q^2\ge L$,
and the ceiling bound matches. Finally
$q-(L-1/2)^2=3n^2/4+1$ implies
$C/\mu-M^{3/8}=L-\sqrt q\to1/2$ by rationalizing the difference.
The additive coefficient therefore cannot be decreased.
