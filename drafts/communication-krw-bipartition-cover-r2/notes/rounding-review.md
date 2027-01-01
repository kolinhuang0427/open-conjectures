# Independent check of the four-party additive coefficient

Started 2027-01-01 00:12:03 UTC. I used the formal definitions from
`.venv/bin/python tools/review_packet.py communication-krw-bipartition-cover-r2`,
[coset-covers.md](coset-covers.md) and the refinement in
[coset-review.md](coset-review.md). I wrote [rounding-review.py](rounding-review.py)
independently without reading earlier implementations.

For four finite groups and a nonempty coset that is a cylinder intersection,
the proof gives the strict inequality
$$
 C/\mu-M^{3/8}<1/2,\qquad M=1/\mu.
$$
The supremum is $1/2$ when the leading term is fixed as $\mu^{5/8}$.
There is no finite equality example.

## Reducing the possible rounding errors

Translate the coset to $H$. To check the block structure independently,
in $X\times Y$ the neighbors of a row with incident edge $(x,y)\in H$
are precisely $yB$, where $B=\{v:(1,v)\in H\}$. Thus two nonempty
neighborhoods agree or are disjoint. Interchanging sides gives common block
sizes $a,b$ and a block count $q$. This uses no normality or symmetry
between the alphabets. If the projection indices are $e,f$, then
$q=M/(ef)$ by counting. For rectangles of area $st\ge |H|=qab$ and
positive overlap $h$, the minimum of $st/h$ over all cuts equals $C/\mu$.
Indeed averaging the cover inequalities on $H$ gives the lower bound,
and all $H$-translates of one rectangle, each of weight $1/h$ counting
multiplicity, cover every point exactly once in weight.

Write $K_i$ for the pullback of the projection omitting $i$. They intersect
in $H$ because the pullbacks lie inside the defining cylinders. Order
them with a largest index $d$ first. At every step intersecting the current
subgroup $J$ with $K_i$ costs index at most $d$, by the injection of
left coset sets $J/(J\cap K_i)\to G/K_i$. Thus $N=M/d$ is the product
of three positive integers at most $d$. In particular $N\le d^3$ and
$x=M^{3/8}\ge\sqrt N$. On the first singleton cut, $q=N/e$ for
integer row projection index $e$, so $q_*\le q\le N$.

Let $k=\lfloor\sqrt N\rfloor$. Taking $\lceil\sqrt{q_*}\rceil$ matched
blocks per side suffices if $q_*\le k^2$ or $x\ge k+1/2$. Equality
$x=k+1/2$ is impossible since $x^8$ is integral. This covers $M=1$
and any singleton alphabet, the latter giving $q_*=1$.

Otherwise $k^2<q_*\le N\le k(k+1)$. In fact **$q=N$ on the first cut**,
since $q>k^2\ge N/2$. If $N=k(k+1)$ then $N$ cannot be a cube, since
the two coprime factors would be consecutive positive cubes. Hence
$N\le d^2(d-1)$ and $d^3\ge N+2$. But
$$
x^8-(N+1/4)^4
\ \ge\ N^3-\tfrac38N^2-\tfrac1{16}N-\tfrac1{256}>0,
$$
contradicting $x<k+1/2$. The index factorization matters here. The weaker
condition $N\le d^3$ allows $d=7,N=342=18\cdot19$, with $x<18.5$.
No such chain exists since $19$ divides $342$.

We have $k\ge2$ and $N\le k^2+k-1$. Each of the other three alphabets
has at least $q_*$ elements by its own singleton cut. Thus the first
cut has
$$
b=\frac{|Y|}{M}\ge\frac{(k^2+1)^3}{M}>
\left(\frac{k^2+1}{k+1/2}\right)^3\ge4k.
$$
Here $M=x^{8/3}<(k+1/2)^3$. The last comparison follows from
$5(k^2+1)-4(k+1/2)^2=(k-2)^2$ and the increase of $(k+1/2)^3/k$
for $k\ge2$, starting at $125/16$.

Take $ka$ rows in $k$ full blocks and $t=\lceil Nb/k\rceil$ columns.
There is room for all $kb$ matching columns since $kb\le t\le Nb$.
The area is at least $Nab$ and the overlap is $kab$, giving
$C/\mu\le t/b<N/k+1/(4k)$. The difference $N/k-\sqrt N$
increases for $N\ge k^2$. At $N=k^2+k-1$ the required comparison
reduces to
$$
 N-(k+1/2-3/(4k))^2=1/4+3/(4k)-9/(16k^2)>0.
$$
This proves $C/\mu<\sqrt N+1/2\le x+1/2$ even with integral side sizes.

## Testing the supremum

The four disjoint sum tests over a cyclic group of order $Q$ give
$M=Q^4$. Each singleton row alphabet has size $q=Q^3$ and block size
$a=1$. For any $s$ rows and $t$ columns we have $h\le\min(sb,t)$
and $st\ge qb$, so $st/h\ge\max(s,q/s)$. If $L(L-1)<q<L^2$,
rows $s<L$ give $q/s>L$ and rows $s\ge L$ give the bound directly.
On balanced cuts both projections are full, so the count is $Q^4$.
The bound $h\le\sqrt{abst}$ gives $st/h\ge Q^2\ge L$.
Taking $L$ whole blocks per side on a singleton cut realizes the optimum.

For odd $n\ge1$, $Q=n^2+1$ and $L=n^3+(3n+1)/2$ give
$q-L(L-1)=(3n^2+5)/4>0$ and
$L^2-q=n^2(n-3/4)+3n/2-3/4>0$. In particular $n=1$ works.
Since $x=\sqrt q$,
$$
\frac12-(C/\mu-x)=\frac{3n^2+4}{4(\sqrt q+L-1/2)}\longrightarrow0^+.
$$

## Exact checks and limits

Run from the repository root with
`.venv/bin/python -B drafts/communication-krw-bipartition-cover-r2/notes/rounding-review.py`.
It printed `PASS` at 2027-01-01 00:15:15 UTC.

* For each cylinder coset below the script checks all seven cuts by
  enumerating every nonempty row subset on the smaller side. For each
  subset the highest column degrees maximize hits, and their average
  decreases weakly with the count. This makes the least legal count
  optimal, even with padding. This search uses no block formula.

| Product | Subgroups | Cylinder subgroups | Cylinder left cosets | Representatives with $gH\ne Hg$ |
| --- | ---: | ---: | ---: | ---: |
| $C_1^4$ | 1 | 1 | 1 | 0 |
| $C_1\times C_2\times C_3\times C_4$ | 16 | 16 | 108 | 0 |
| $C_2^4$ | 67 | 66 | 305 | 0 |
| $C_2^3\times C_4$ | 118 | 116 | 813 | 0 |
| $C_2^2\times C_3\times S_3$ | 118 | 118 | 1,644 | 762 |

* For $d\le64$ the script checks 4,237,024 integer pairs obeying
  $N=d^3$ or $1\le N\le d^2(d-1)$. When the ceiling estimate alone
  misses, it tests the smallest possible $b$ under the derived lower
  bound in each residue class modulo $k$ (6,455 checks). For fixed
  residue, $\lceil Nb/k\rceil/b-N/k$ is nonincreasing with $b$.
  The only noncube cases needing this step and admitting three factors
  at most $d$ in this range are $(3,18),(7,294),(13,2028)$.
* Six disjoint-test products were enumerated by their solutions.
  For test orders $(2,3,3,3)$ the first singleton optimum divided by
  $\mu$ is $146/27$, and the other three are $9/2$. Here $M=54$,
  $q_*=18$, and rounding to five whole blocks misses the target.
  Taking $b=162$, $k=4$ and $t=729$ gives $9/2$. Equal orders
  $(3,3,3,3)$ give $1313/243$, including the column rounding loss.
  The sharpness identities were checked for odd $n$ through $199999$
  by integer comparisons, without enumerating those large groups.

I found no gap in the additive bound or its optimality for this family.
The argument relies on the subgroup action and the cylinder projection
indices. The general four-party conjecture and literature priority are
outside this check.
