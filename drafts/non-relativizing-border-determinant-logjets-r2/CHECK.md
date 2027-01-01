# Independent check of border determinant log jets

Started 2027-01-01 02:38:21 UTC. The manuscript under review is `DRAFT.md`, SHA-256
`75d0211c163ce958c5d647bcfba0fa4a77752d7191ece4073ec432940be245f1`.
Only the manuscript and the primary sources informed this check. I did not consult
the pitch, notes, drafter code, or other reviews. This record is for the check lane
only. No novelty, red-team, audit, or promotion decision is made here.

## Source check

I read the cited sections of the papers and the three promoted statements directly.
The dates, author lists, identifiers and section or theorem numbers match. The PDF
hashes below identify the exact editions read. I downloaded the versioned arXiv
PDFs for [1], [2] and [4]. For [6] I used the watch snapshot. Direct ECCC PDF
requests returned HTTP 503. I extracted [3] and [5] afresh from cached original
ECCC report PDFs and verified their dates against the ECCC year list and report
metadata, respectively. These are report dates, not PDF file creation dates.

| Draft source | Primary result checked | PDF SHA-256 |
| --- | --- | --- |
| [1] arXiv 2609.34436v2, 8 Nov 2026 | §4 Thm 4.1, p. 15 gives nonvanishing modulo \(t^{nR^2+R}\) for \(\log(1+it)\). Negating both the input variables and \(t\) gives the strict order inequality in the draft. Appendix A, (A.5) and Thm A.6, p. 29 use matrices for noncommutative ABPs. | `fa6a3ed29d4bf6c5d6bedbed35629f0e521bf1f04a6dfc6450a7624a2669d858` |
| [2] arXiv 2305.09973v1, 17 May 2023 | §1 Thm 1.1, pp. 3–4 and Remark 1.2 state the rational-function approximation result for real or complex inputs with sizes \(n+m\) and \(m\). See the rank qualification below. | `ef5fd0686c3b3fb0d46aa3588527ad4c998cad3d09d0e04c042860742bdea1b1` |
| [3] ECCC TR26-035, 4 Mar 2026 | §1.1 Thm 1.1, printed p. 3, parts 1–2 give randomized polynomial time and quasipolynomial derandomization for the two promised black-box problems, under the three stated field and operation assumptions. | `501a785b5bef30a750d9894a7ef90f1bb5b51b25f9b461f246a1a0c1088baa2a` |
| [4] arXiv 2610.31922v2, 27 Oct 2026 | §1.2 Def 1.4 and Thm 1.5, PDF p. 5 require a partition matroid on one factor in a diagonal-variable determinant and construct a substitution over sufficiently large finite extensions. | `1b17a242797177053bd6b5a186673d2d5e1d01b7e65bd5cc8b717e87fe4fb708` |
| [5] ECCC TR26-377, 16 Dec 2026 | §1 Thm 1.2, p. 2 gives polynomial-size hitting sets over characteristic zero for fixed top fan-in and bottom degree. §1.1 introduces the logarithmic differential method. | `c8a044befa0f5f6f2e5887df17528a3a4680cb0c63c532d9adc0384862cfc689` |
| [6] arXiv 2612.39306v2, 25 Dec 2026 | §1 Thms 1.1–1.2, pp. 1–2 use the full affine coefficient space. They give \(r(d-1)+1\) for disjoint products when \(r\ge3,d\ge2\), and sizes 1, 3 or 7 for the matching cubics. | `e5026e5c3cdd2de4fbf918bc89aee84e5d281c93092e0253f7e8ab34883f0bff` |

The linked #17, #20 and #25 use these logarithms and the orders \(ns^2d\),
\(nw^2d\) and \(n(s+1)^2d\) for the respective exact classes. #20 explicitly
states the unlayered corollary \(nv^2d\). These are conjectural comparisons.
The manuscript's YAML parses, has the required keys, 29 string identifiers and
the correct three link targets. The label is null while checking is pending.

### Qualification needed at line 330

[2] §1 Thm 1.1 actually prints “rank(\(B_i\)) = 1” and gives the smaller size
when \(A_0=0\). At size \(m=1\), take \(A_0=0,A_1=[1],A_2=[\epsilon]\).
Both variable coefficients have rank one over \(\mathbb C(\epsilon)\).
The limit polynomial \(x_1\) is nonzero, and every size-one representation
of it has \(B_2=[0]\). Thus exact rank one for *each* coefficient in the
smaller representation fails literally. The proof in [2] §3.1, p. 14 forms
outer products of columns. This ensures rank **at most one**, allowing a zero
column. Specify that convention for output ranks in this comparison, while
retaining the given premise on the approximants. The manuscript's actual
conjecture already uses upper bounds. The comparison is not needed for any
transfer.

## Exact executable check

I ran the command below at 02:47:03–02:47:15 UTC on 2027-01-01, with
Python 3.12.14 and SymPy 1.14.0, exit code 0. The verifier SHA-256 is
`9aa3e6fa60b5413df7d99ebc215cb84c6f8397eb3108c0997ac13cf40957301e`.
A separate timing experiment on the unreduced integer jet matrix was slow.
Dividing each row by its integer content before elimination leaves the rational
kernel unchanged. The complete run used that normalization.

```sh
.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/verify.py
```

```text
Quadratic cutoff/kernel/fifth-minor rank: 10/0/0, 14/1/1, 18/2/6, 22/5/126
Cubics: 10 four-one profiles (h=2, rank 10), 80 two-one profiles with L=0 (h=6->2, ranks 4,4,24)
Full cubic: 46 independent rows, 56 columns, kernel 10 (inconclusive)
Ambient injectivity: 464 profiles, 54 bivariate tests; 63 exact affine equality witnesses
All 531441 small 2x2 pencils for n=2 over (-1, 0, 1): 8090 nonzero coefficient vectors
All 65536 small 2x2 pencils for n=3 over (0, 1): 9446 nonzero coefficient vectors
Exact mixed quadratic order 8 (369/35); cubic identities, incidence, coefficient elimination and degeneration checks OK
Reflection: 108 paired cap profiles, rank 3 -> 6 for both projections
Bivariate differential operator and derivative-dimension thresholds OK
Coefficient Jacobian ranks for spanning tuples: [0, 6, 7, 9, 32, 43, 64]
Derivative-space dimensions and local bounds: [(1, 0), (2, 2), (5, 10), (3, 2), (8, 21), (6, 20)]
Rational generators: 161 cap/degree profiles, including zero cutoffs
ABP path/cofactor identity for 2..5 vertices; binary matchings and rational scaling OK
Balancing inequalities through label 40, recursion through d=64, repeated squares OK
Squarefree relations (n,m,L,a,ord): [(2, 1, 2, 3, 3), (3, 1, 3, 4, 4), (4, 1, 4, 5, 5), (5, 2, 20, 21, 21), (6, 3, 54, 55, 55)]
PASS
```

### What the certificates cover

* The modular jets use the derivative of the product and the geometric series
  for \(P_i'\). I cross-checked them against integer convolution with factorial
  scaling and rational jets. Trial division verifies the prime 65537. Every
  modular cutoff is smaller. Retaining independent rows with a unit pivot
  minor produces a rational kernel *containing* the true kernel whose reduction
  is the computed one, even if characteristic zero has higher jet rank.
* For quadratic and cubic constraints I evaluated complementary monomial
  multiples over the prime field on the stated simplex grid. A full evaluation
  rank forces a minor in the coefficient matrix to survive in characteristic
  zero. In particular it forces every pure power of the free coordinates to
  vanish at a prospective solution. The quadratic tests use only one minor
  from each transpose pair. In the 80 cubic profiles I imposed all four
  mixed-term equations before testing irreducibility and the quartic square
  condition. Neither the case of a nonzero mixed term nor the ten-dimensional
  full-cap kernel is resolved by these tests.
* The 464 ambient profiles comprise all cap vectors at \((m,n)=(1,5)\)
  and \(2\le m\le5,n=3\). The bivariate tests retain nonconsecutive labels
  chosen from 1, 2 and 5. The exhaustive small pencils use differences of
  products of affine forms, compressing duplicates without sampling. An absent
  variable can have its entire coefficient set to zero. A present variable
  has rank two precisely when its square coefficient is nonzero.
* Symbolic checks include the mixed quadratic determinant, both cubic factors
  and incidence planes, the square obstruction, a small coefficient projection,
  rank loss and order gain in limits, reflection with paired inactive indices,
  tangent ranks and the block differential system. The Wronskian checks build
  derivative matrices over the rationals and clear the denominator of each
  derivative row separately. They compare the resulting rational determinant
  at each finite logarithmic pole, zero and infinity to the claimed bounds.
  Numeric thresholds were compared by integer arithmetic, including both
  sides of the derivative cutoff for all \(1\le r\le m\le100\).
* Exact query generation includes zero budgets and degree zero. Generic DAG
  cofactors use independent formal edge variables and every distinct pair of
  endpoints for 2 through 5 vertices. I also checked every binary support at
  the canonical endpoints and a rational example with a shared row and
  parallel labels. The cut tests enumerate possible crossing degrees, including
  odd gaps. For \(2\le n\le6\) I built the squarefree family by rational row
  reduction, checked the full original matrix, primitivity, first nonzero jet,
  height and bit budget. For \(n\le5\) I also rebuilt it by signed minors.
  I tested the floor inequality through \(n=128\).

## Mathematical review of this manuscript

| Lines | Finding |
| --- | --- |
| 25–54 | The cap constraints apply to approximants, and monomial support persists by closed linear equations. The full homogenization map is invertible, including degree drops. Independent loops give the entire translation grid at the base point, sufficient to exclude a nonzero relation. The order and inclusive cutoff are well defined even at zero caps. |
| 62–92 | Truncation preserves jets through \(B\), and the resulting nonzero polynomial has degree at most \(dB\), so \(dB+1\) integers suffice. The stated denominator and numerator bounds follow by summing \(B\) terms. Pivoted elimination uses ratios of minors with polynomial bit length. Topological nilpotence gives the inverse entry, with row \(t\) and column \(s\) deleted. The matching and edge-count bounds survive padding and taking closures in the common coefficient space. Endpoint contraction gives the stated layered comparison, including \(d=1\). |
| 96–115 | Positive-degree convolution costs at most \(2e+1\) nodes per part after constants are absorbed. At a gate crossing, both child degrees and the prefix gap are at most half the original degree rounded down. At a path crossing, the two gaps obey the same bound relative to the gap, and the other child costs the gate estimate at the current level. Thus \(3H\) and \(H(2+3H)\) are valid multipliers, the latter at most \(5H^2\). A formula gives at most one more vertex than leaves. Linear truncation commutes with passage into the closure of the projected image. This is the correct direction for circuit approximants of possibly higher degree. |
| 119–137 | \(nm^2\le 2^n-2\) leaves a free column. The first dependence is unique up to scale, so the signed minor and primitive echelon choices agree. Clearing denominators costs \((L!)^n\), not a polynomial bound in \(n\). Using \(a\le L+1\), \(a!\le (L+1)^{L+1}\), \(L!\le L^L\) gives the displayed bit count. Polynomial work in \(2^n\) covers all coefficients. The implication \(M>m\) forces \(\log s=\Omega(n/\log n)\), with no VNP membership conclusion. |
| 143–154 | The Vandermonde determinant handles sparse active labels and gives attainable equality. For two labels, after factoring \(x^p\), the nonzero numerator is an exponential polynomial with both degrees at most \(2d-2\). The monic differential equation has order \(4d-2\). Returning from the derivative adds at most one, giving \(p+4d-2\le4m-2\le B\). |
| 158–182 | Normalization by the constant matrix removes output scale on a dense chart. When \(L\) is onto, nondegeneracy of the trace pairing forces the tangent variation to factor through \(L\). Polarization at powers 1 and 2 yields the square identity. The matrix-unit argument removes all but the commutator directions, which have dimension \(m^2-1\). The characteristic-zero Jacobian argument and the finite-module proof of simultaneous vanishing justify the projective lower bound, also for \(m=1\). |
| 186–212 | Pairing diagonal squares over the complex numbers gives the exact quadratic class. Reflection gives dimensions \(a,b\) as stated. The two rank-two cones supply \(2k\) affine dimensions. Imposing \(p\) square equations leaves room for \(2k-1-p\) even jets, hence order at least \(B-2\). Combined with the finite exclusions this proves all four tabulated maxima. The concrete order-eight witness has budget 10 and projective dimension 7. Both failures of preserving rank caps under symmetry check out. |
| 216–255 | Translation on the derivative span has determinant one, so the Wronskian is rational. In the quotient at level \(q\), the kernel of log differentiation has dimension at most \(q\), and each image difference is at most \(\min(q,b_j)\). Summing gives the local pole allowance. At infinity the coordinate change adds \(2\binom R2\) to the lower bound for the order of \(W_t\). Subtracting the column loss \(R-1\) gives the stated \(-(R-1)^2\) correction. The Cauchy bound and the quadratic cases follow, including square zero of rank at most two. Subminors span all pencil derivatives, giving a closed derivative-rank constraint. The diagonal product attains \(R=2^m\). |
| 261–304 | Unit pivot lifting and the finite ranks check as above. Rank-one differentiation of a cubic gives a complementary quadratic minor. For the second cubic test, the two-plane condition survives closure because every auxiliary block is projective and the separately homogeneous certificate gives an open infeasibility condition. For \(L=0\) and irreducible \(Q,R\), unique factorization then gives a common plane. The symmetric block determinant is a square, and its two coefficient identities give the verified degree-23 exclusion. |
| 306–333 | The separation claims are appropriately limited. The original block-system residue costs \(s_i(2m-s_i)\), but the determinant lies in an exterior power of dimension \(\binom{2m}{m}\). There is no scalar estimate on that minor from the original system alone. The contextual wording of [2] needs the qualification above. |
| 335–353 | Elimination precedes the jet conditions, which is essential for the border test. The graph substitution kernel, lexicographic elimination argument, algebraic-number witnesses and finite Gröbner procedure are sound. The auxiliary dimension and Nullstellensatz arguments only need finitely many variables in each fixed instance. |

**Disposition for this hash.** Exact computations PASS. The check is held for
the contextual correction to [2] at line 330. I found no defect in the candidate
statement, calibrations, or conditional implications. No recalibration of a
parameter is indicated. These tests cannot certify the conjecture for all inputs.

## Revised manuscript check

On 2027-01-01 at 02:53:35 UTC I compared the original manuscript above with
`DRAFT.md` SHA-256
`b94ecfc863b00eb63b9bd415e8676f9dd30ac1b304b9a6bea25819394960aa2f`.
Only lines 8, 330 and 366 changed. The timestamp and research record are
administrative. The new comparison on line 330 accurately distinguishes the
rank-one premise and printed conclusion of [2] §1 Theorem 1.1 from the rank
upper bound justified by the outer products in §3.1. The size-one example
correctly shows why a coefficient can vanish. This resolves the original hold.
The conjecture, calibrations and implication proof are unchanged.

At 02:53:37–02:53:48 UTC on the same date I reran
`.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/verify.py`.
The verifier hash was unchanged. It exited 0 with the same output recorded
above, ending in `PASS`. The revised manuscript hash matched before and after
the run.

**Independent check verdict for the revised hash — PASS.** No remaining
check-lane concerns. The unrestricted cubic kernel is still inconclusive.
This verdict covers the computations, source comparisons and mathematical
checks described here. It gives no credit for novelty review, red-team work
or audit.
