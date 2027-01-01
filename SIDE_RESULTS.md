# Side results

## 2026-12-31 · The volume bound in #7 fails

**Reproduction of [Open Math Results #335](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/rigidity-tensors-disjointness-vol-r1/COUNTEREXAMPLE.md).** Use the Boolean matrix indexed by binary $11\times11$ matrices, with entry one when the difference is invertible. The subspace construction from [#9](conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md) gives a real circuit of balanced volume at most $2^{121}\cdot 8{,}933{,}488{,}744$. The contribution of the invertible characters alone makes the Schatten-$6/5$ norm strictly larger. Increasing the dimension defeats every fixed Schatten exponent below $4/3$ in the range $p\ge1$, even with constant slack.

The counterexample concerns the universal bound, not the disjointness matrix itself. [Tomar v8, Theorem C](https://arxiv.org/abs/2612.00720v8) reports a separate lower bound on disjointness. That result is not needed here. The argument leaves #9 open.

[Proof](conjectures/rigidity-tensors-disjointness-vol-r1/CONTESTED.md) · [Independent audit](conjectures/rigidity-tensors-disjointness-vol-r1/AUDIT.md) · [Exact check](tools/check_volume_obstruction.py)

```sh
python3 tools/check_volume_obstruction.py
```

The check compares integer sixth powers without allocating the full matrix. This check reproduces an earlier public result. It is not external peer review.

## 2026-12-31 · No power law even for arbitrary bipartitions

**New extension for review.** For every fixed $k\ge4$ there are $k$-party cylinder intersections of vanishing density $\mu$ whose fractional cover by rectangles across **any** nontrivial cut, each of density at least $\mu$, costs at least $2^{-O_k(\sqrt{\log_2(1/\mu)})}$. Restricting both sides to at least two players makes the cost tend to one. This sharpens the negative result underlying [#21](conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md). [Open Math Results #737](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md) already supplied the Behrend construction and the obstruction for four parties and singleton cuts.

The extension assigns separate dot products to each pair of participating indices for each pair of omitted indices. This makes every nonexceptional Fourier character small on the chosen cut. For four parties the same prime and digit sphere as in #737 give $C^7/\mu\ge1604$ for this construction. The [proof](drafts/communication-krw-bipartition-cover-r2/notes/obstruction.md) and [independent calculation](drafts/communication-krw-bipartition-cover-r2/notes/independent.md) are internal. No priority claim. The [matching upper bound](drafts/communication-krw-bipartition-cover-r2/PITCH.md) is a separate, unproved conjecture.

```sh
.venv/bin/python drafts/communication-krw-bipartition-cover-r2/notes/probe.py
.venv/bin/python drafts/communication-krw-bipartition-cover-r2/notes/independent.py
```

## 2026-12-31 · Matrix and parity special cases

These are internal findings from the opening attacks. The full conjectures remain unproved. External priority has not been established.

* **Double collisions.** In the [weighted-load problem](drafts/rigidity-tensors-weighted-load-r2/DRAFT.md) the proposed Gram budgets suffice if each entry belongs to at most two gate rectangles. The [proof](drafts/rigidity-tensors-weighted-load-r2/notes/attack-01.md) uses a pair of orthogonal blocks for each pair of gates to encode sign and exact cancellation. There can be arbitrarily many colliding entries in each row. The same note reduces the full conjecture to the nuclear norm inequality $\sqrt{mn}\|M\|_*\le V^2$ for circuits symmetric under a group acting transitively on rows and transitively on columns. It uses tensor powers and restriction to types. The transitive inequality itself remains open here.
* **Two blocks of four bits.** The [mixed-score parity problem](drafts/proof-complexity-parity-argmax-r2/DRAFT.md) has exact maximum **225** in this case. The [argument and code](drafts/proof-complexity-parity-argmax-r2/notes/attack-01.py) reduce a 226-win counterexample to at most 30 holes meeting every forbidden cube. Z3 and a second enumeration of 184,892 search nodes ruled that out. Two exploratory five-bit searches timed out and give no bound.

The first command below searches a family of potential counterexamples to weighted load. The analytic reductions are in the note. The second reruns both finite parity arguments.

```sh
.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/attack-01.py
.venv/bin/python drafts/proof-complexity-parity-argmax-r2/notes/attack-01.py
```

## 2026-12-31 · Overlapping pairs of affine systems

For the [weighted Fourier problem](drafts/algorithmic-method-monomial-fourier-r2/DRAFT.md), the [opening argument](drafts/algorithmic-method-monomial-fourier-r2/notes/attack-01.md) establishes the proposed inequality for the XOR of two affine-subspace indicators. This includes systems using the same variables whose largest monomials cancel. The bound on the indicator holds after an arbitrary frequency shift. The argument peels shared equations and handles the remaining cancellation by expressing both systems as graphs on a common coordinate basis. A separate mathematical spot check found no gap, including the constant and inconsistent cases. This is a provisional internal result. The argument does not cover a general XOR of three systems.

The following command tested 47,586 unordered pairs on four bits across six rational profiles, with 406,528 admissible shifted comparisons.

```sh
.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/attack-01.py
```

## 2026-12-31 · Two split cubics in six variables

In the [mixed-profile problem](drafts/algebraic-gct-mixed-profile-edeg-r2/DRAFT.md), take over $\mathbb C$ the closure of sums of two products of three linear forms each. For six variables and nonzero Hessian determinant, the [opening argument and symbolic replay](drafts/algebraic-gct-mixed-profile-edeg-r2/notes/attack-01.md) give output error degree at most two. This includes collisions at a cube with offsets vanishing at different orders. For those collisions, a quadratic relation forces the residual cubic to depend on at most two independent forms. The four resulting arcs have degree two, with limiting Hessian determinants $-36x^6,-4x^6,-16x^6,-64x^6$ in the respective normal forms. Contacts at products other than a cube are handled separately by arcs of degree at most one.

Run the note's Python block using `.venv/bin/python` with SymPy. The four outputs and determinants were replayed, and a separate spot check found no gap in the classification. This is an internal finding for review. The argument leaves the singular quadratic case and more general profiles unresolved.

## 2026-12-31 · Recovering a vertex cover LP from four-party rectangles

The [transfer argument](drafts/communication-krw-bipartition-cover-r2/notes/transfer.md) gives a limit formula for an explicit family over **any finite abelian group** of order $q$. Let $T$ consist of zero-sum tuples in four specified sets and write $\mu=|T|/q^3>0$. For $\mu\le 1/q$, the cost of the rectangle cover converges to the fractional vertex cover number of $T$ divided by $q$. At higher densities the formula includes a bound on the largest weight in each part. The argument gives a finite error bound and an exact example showing why the size constraint matters for general targets.

The limit formula is independent of the [four-party conjecture](drafts/communication-krw-bipartition-cover-r2/PITCH.md). The proposed rate would also bound the number of deletions needed to eliminate every zero sum. This implication remains conditional. The transfer extends the earlier bipartition construction. The [independent internal review](drafts/communication-krw-bipartition-cover-r2/notes/transfer-review.md) and its [component tests](drafts/communication-krw-bipartition-cover-r2/notes/transfer-review.py) confirm both inequalities and the sharp star example.

`.venv/bin/python drafts/communication-krw-bipartition-cover-r2/notes/transfer.py`

## 2026-12-31 · Two parity blocks of any length

[Proposed proof](drafts/proof-complexity-parity-argmax-r2/notes/two-blocks.md) of the [argmax draft](drafts/proof-complexity-parity-argmax-r2/DRAFT.md) when $n=2$, for **every $k$**. If more than $(2^k-1)^2$ rows win, the pattern of losses forces a chain of strictly nested proper subsets. Counting from each of the two blocks gives opposite strict inequalities. This extends the earlier finite two-block checks. An [independent internal review](drafts/proof-complexity-parity-argmax-r2/notes/two-blocks-review.md) found no gap and strengthened the chain count to $2|A|\le|B|$. The general problem with arbitrarily many outputs remains open here.

`.venv/bin/python drafts/proof-complexity-parity-argmax-r2/notes/two-blocks.py` checks the mask operations and compatibility of triples through length seven. The all-length conclusion uses the written proof. The [independent checks](drafts/proof-complexity-parity-argmax-r2/notes/two-blocks-review.py) verify score cancellations for every graph and allowed monomial through length four and check the counting argument through length ten.

## 2026-12-31 · Binary Fourier growth two degrees below the number of inputs

The [even-projection argument](drafts/algorithmic-method-monomial-fourier-r2/notes/even-projections.md) gives the sharp uniform radius $2^{1/(n-2)}-1$ for degree at most $n-2$ on $n\ge3$ variables. It proves a weighted version, including frequency shifts, when the deficit in logarithmic weight is at most the sum of the two smallest weights. The proof partitions the support into minimal dependencies of the constant and selected coordinate columns. The [general question](drafts/algorithmic-method-monomial-fourier-r2/DRAFT.md) remains open for larger deficits. The [independent internal review](drafts/algorithmic-method-monomial-fourier-r2/notes/even-projections-review.md) found no gap. Its [separate checker](drafts/algorithmic-method-monomial-fourier-r2/notes/even-projections-review.py) includes 13,959,168 four-variable tests with shifted frequencies.

`.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/even-projections.py` checks six rational profiles and sixteen families of minimal dependencies with integer arithmetic.

## 2026-12-31 · Two sharp read-once formula bounds

For [#23](conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md), the largest number of distinct variables dividing a nonzero sum is $2+2\lfloor\log_2 k\rfloor$ with two summands and $2m-2$ with read count one. The first uses deletion of variables and an entropy argument on normalized factors. The second uses an induction on odd numbers of leaves. See the [reader's note](conjectures/algebraic-gct-sum-prod-rof-hor-r2/CALIBRATION.md) for proofs, a small-field correction, source checks and the distinction between a maximum and the first forbidden size. The remaining coupled case of #23 stays open here.

[Independent internal review](drafts/algebraic-gct-rof-distinct-factors-r2/notes/boundary-review.md) · `.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/boundary-review.py`. No external peer review or claim of priority.

## 2026-12-31 · The circuit implications of #9

The [weighted-load draft](drafts/rigidity-tensors-weighted-load-r2/DRAFT.md) and [#9](conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md) are equivalent as universal statements. **If #9 holds**, every real depth-two circuit for a Walsh matrix of order $N=2^s$, $s\ge1$, uses at least $2N^{5/4}$ wires. This covers arbitrary real coefficients. Both statements remain open here. The [novelty rejection](drafts/rigidity-tensors-weighted-load-r2/REDTEAM.md) preserves #9 as the sole entry.

Two proofs convert circuits of maximum incident degree $D$ to at most $O(D\log((m+n)D))$ spiky layers. One uses [interpolation](drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-kill.md), the other [local positions](drafts/rigidity-tensors-weighted-load-r2/notes/spiky-equivalence.md). Both use the same auxiliary matrix to simulate weights and tensor powers to recover the exact exponent and constant. An [independent reviewer](drafts/rigidity-tensors-weighted-load-r2/notes/spiky-review.md) checked both routes and the Walsh deduction. The reviewer did not check the separate determinant formulation or establish external priority.

`.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/spiky-review.py` checks both orientations and all frequency blocks for four small auxiliary matrices. See [triage](drafts/rigidity-tensors-weighted-load-r2/notes/triage.md) for the other finite checks.

## 2026-12-31 · Three products of powered read-once factors

In a nonzero sum of at most three products, suppose each product uses disjoint variable sets for its distinct powered factors. Each base must be read-once with nonzero constant and nonzero linear coefficients for all essential variables. The [argument](drafts/algebraic-gct-rof-distinct-factors-r2/notes/05-three-powered-products.md) gives at most **four distinct dividing variables** over any field, with arbitrary positive integer powers. This is sharp for fields of size at least three. The optimum over $\mathbb F_2$ is two. The [general draft](drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md) also permits overlaps.

The [independent review](drafts/algebraic-gct-rof-distinct-factors-r2/notes/three-powers-review.md) checks the Frobenius and common-factor reductions, the field-size distinction and TR23-109, Theorem 5.6. The result concerns formal polynomials. The separate finite checks cover selected low-degree cases and include a mixed-power example over $\mathbb F_2(t)$. No claim of external priority.

`.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/three-powers-review.py`

## 2026-12-31 · Two spiky layers need at most three blocky terms

For [#9](conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md), a Boolean sum of two real spiky layers always has the form $B_1+B_2-B_3$ with all three masks blocky. Thus $\gamma_2\le3$, improving the entry's bound $3+\sqrt{5/3}$ for this case. A six-by-six example requires three masks. **Sharpness concerns the number of masks.** The exact optimal norm bound remains open here.

If the layers need only give the right support, the sharp norm supremum is four over the reals. Three layers can already give arbitrarily large support norm. The [proof](conjectures/rigidity-tensors-spiky-rank-r1/CALIBRATION.md) uses point-line incidences for the latter separation. The [independent review](conjectures/rigidity-tensors-spiky-rank-r1/SUPPORT-REVIEW.md) gives an exact norm formula for the two-layer support family and checks the extension to every higher minimum rank. Neither this result nor the [limited search](watch/SWEEPS.md) establishes priority.

The second script checks 1,797,403 ordered three-by-three pairs of exact layers on two rational grids. In 4,320 pairs the initial sign construction fails and the proof's correction is necessary for that method. All corrected masks passed.

```sh
.venv/bin/python conjectures/rigidity-tensors-spiky-rank-r1/support.py
.venv/bin/python conjectures/rigidity-tensors-spiky-rank-r1/support-review.py
```

## 2026-12-31 · Why the fifth root appears in the threshold pitch

For every admissible $\delta>0$, the [threshold pitch](drafts/magnification-meta-threshold-load-r2/PITCH.md) fails if the exponent on outgoing pin loads is raised above $1/5$ with the same target bound. The [construction](drafts/magnification-meta-threshold-load-r2/notes/02-attacks.md) uses Xie's [central threshold lists](https://doi.org/10.5281/zenodo.25245220) and a family of complemented copies covering every low-complexity basepoint and every site. Its aligned blocks also admit valid affine faces, so the obstruction concerns load even where the gates simplify. The $1/5$ estimate remains conjectural.

The [independent sharpness review](drafts/magnification-meta-threshold-load-r2/notes/sharpness-review.md) covers that obstruction only. The shared complement mask it requires is now explicit. For the smallest block setting, 63,232 of 65,536 masks changed exactly one output in the tested comparison.

`.venv/bin/python drafts/magnification-meta-threshold-load-r2/notes/sharpness-review.py`

## 2026-12-31 · Sharp cover exponent for coset cylinders

For four parties over arbitrary finite groups, let the target be a coset of a subgroup and a cylinder intersection. The [cover formula](drafts/communication-krw-bipartition-cover-r2/notes/coset-covers.md) with the [rounding argument](drafts/communication-krw-bipartition-cover-r2/notes/coset-review.md) gives
$$
 C(F)<\mu^{5/8}+\mu/2 .
$$
Here $\mu$ is the target density and rectangles across all seven cuts must have density at least $\mu$. The exponent $5/8$ and asymptotic leading constant one are sharp. Four independent zero-sum tests, each omitting one party, attain $C(F)=\mu^{5/8}$ at arbitrarily small densities. This gives a proved regime of the [four-party draft](drafts/communication-krw-bipartition-cover-r2/DRAFT.md). Arbitrary cylinders are still open.

The [independent review](drafts/communication-krw-bipartition-cover-r2/notes/coset-review.md) also gives $C(F)\le\sqrt\mu$ for all densities with equality at $\mu=1/4$. The [independent tests](drafts/communication-krw-bipartition-cover-r2/notes/coset-review.py) check 1,012 cosets including noncommutative examples and 346,500 rectangle size pairs.

`.venv/bin/python drafts/communication-krw-bipartition-cover-r2/notes/coset-review.py`

**2027-01-01 refinement.** With the leading term fixed, the best additive coefficient is $1/2$. The ratio $(C(F)-\mu^{5/8})/\mu$ approaches $1/2$ from below for the cyclic zero-sum tests of order $n^2+1$ with odd $n\to\infty$. The [separate proof review](drafts/communication-krw-bipartition-cover-r2/notes/rounding-review.md) verifies strictness, the extremal sequence and the role of subgroup indices in the rounding step. The [independent checker](drafts/communication-krw-bipartition-cover-r2/notes/rounding-review.py) covers 2,871 cylinder cosets, 4,237,024 integer index pairs and 100,000 odd parameters. Literature priority remains unverified.

`.venv/bin/python -B drafts/communication-krw-bipartition-cover-r2/notes/rounding-review.py`

## 2027-01-01 · Exact degree and failure of positive moments for tensor factor equations

Ask for an order-$p$ real tensor as a sum of $r$ products of $p$ independent vectors. Use only the coefficient equations, with unbounded entries. The [degree proof](drafts/proof-complexity-cp-sos-degree-r2/notes/proof.md) gives a lower bound $p(r+1)$ on every static sum-of-squares refutation. An $(r+1)$-minor attains it whenever a matrix flattening has rank above $r$.

For the [one-mode flattening case](drafts/proof-complexity-cp-sos-degree-r2/notes/moment-cutoff.md), normalized positive truncated moment functionals first fail at degree $2r+p$. Thus for $p>2$ the positive moment test can already fail $(p-2)r$ degrees before an exact identity appears. For example, with three modes and two terms, a one-mode flattening of rank three gives thresholds seven and nine. The distinction depends on the precise equations and degree convention.

The [independent review](drafts/proof-complexity-cp-sos-degree-r2/notes/review.md) records three wording clarifications and a second existence argument. The [exact checker](drafts/proof-complexity-cp-sos-degree-r2/notes/review.py) includes a rational degree-six functional with a $680\times680$ moment matrix of rank 671 in this example. The coordinator reran it with

`.venv/bin/python -B drafts/proof-complexity-cp-sos-degree-r2/notes/review.py --large`

The [search](drafts/proof-complexity-cp-sos-degree-r2/notes/search.md) credits Kunisky and Yu for the matrix theorem and the starting method. The higher-order extension has internal mathematical review. Priority and external peer review remain unconfirmed. The scout [closed the pitch](drafts/proof-complexity-cp-sos-degree-r2/PITCH.md) without promotion.

## 2027-01-01 · Sharp uniform Fourier radius for degrees close to the dimension

Write $F=(-1)^P$ for a binary polynomial on $n$ bits with degree at most $n-k$, $k\ge1$. For $n\ge16k^2 2^k$ and $0\le z\le2^{1/(n-k)}-1$, the [degree-window argument](drafts/algorithmic-method-monomial-fourier-r2/notes/near-full-degree.md) gives
$$
 \sum_{A\ne\varnothing}|\widehat F(A)|z^{|A|}
 \le (1-|\widehat F(\varnothing)|)\big((1+z)^{n-k}-1\big).
$$
A single monomial on $n-k$ bits rules out any larger uniform radius for total mass at most one. The proof uses the first-level rank argument credited to Correia, counts its slack after slicing on each bit, and bounds the loss from taking absolute values. The estimate covers a logarithmically growing difference between dimension and degree.

The [single exceptional pair argument](drafts/algorithmic-method-monomial-fourier-r2/notes/one-exception.md) also establishes the shifted indicator estimate when at most one pair falls below the logarithmic weight threshold. Both auxiliary arguments received [independent internal review](drafts/algorithmic-method-monomial-fourier-r2/notes/window-review.md). The separate extension to arbitrary signs proposed by the reviewer still awaits review. The [general weighted conjecture](drafts/algorithmic-method-monomial-fourier-r2/DRAFT.md) remains open in our search. Literature priority for these special cases is unconfirmed.

The [independent checker](drafts/algorithmic-method-monomial-fourier-r2/notes/window-review.py) covered 4,295,028 supports, 599,812 interval checks with signs and the separate pair families. The coordinator reproduced the counts with

`.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/window-review.py`

## 2027-01-01 · A tensor degree gap even when every flattening is too small to certify rank

Take $h\ge1$ disjoint copies of the [$4\times3\times3$ tensor](drafts/proof-complexity-segre-moments-r2/notes/tiles.md) built from the complementary projector for [Bennett et al.'s Tiles, equation (3)](https://arxiv.org/abs/quant-ph/9808030v2). Ask for a sum of $r=4h$ products of three unbounded real vectors. All flattening ranks are at most $r$. The first flattening $A$ even admits a positive definite $C$ for which $A^\top C A$ is invariant under exchange of the second indices.

Nevertheless the [first failure of positive moments](drafts/proof-complexity-segre-moments-r2/notes/tiles-static.md#disjoint-blocks-give-an-unbounded-family) occurs at degree $2r+3$. The [minimum static sum-of-squares degree](drafts/proof-complexity-segre-moments-r2/notes/tiles-exact.md) is $3r+3$. For a single copy these degrees are **11 and 15**. Pairing two different summands saves one degree over the first certificate. This family refutes the proposed sufficiency of the quadratic test. The [cofactor proof](drafts/proof-complexity-segre-moments-r2/notes/cofactors.md) establishes necessity. When the test fails, a [separate static argument](drafts/proof-complexity-segre-moments-r2/notes/static.md) also attains the general lower bound, including certain matrix pencils of border rank $r$.

The [first review](drafts/proof-complexity-segre-moments-r2/notes/review.md) checks the cofactor, exchange and static calculations. A [second independent review](drafts/proof-complexity-segre-moments-r2/notes/tiles-static-review.md) checks the block argument and gives another degree-15 certificate for one copy. Both use the [separately reviewed companion bounds](drafts/proof-complexity-cp-sos-degree-r2/notes/review.md). The product basis and projector are prior work. Priority of the degree results remains unconfirmed.

~~~sh
.venv/bin/python -B drafts/proof-complexity-segre-moments-r2/notes/review.py
.venv/bin/python -B drafts/proof-complexity-segre-moments-r2/notes/tiles-exact.py
~~~
