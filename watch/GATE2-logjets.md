# Gate 2 · Border determinants on the logarithmic curve

**Bounded search passed for novelty and openness.** Between 02:43:27 and 02:52:56 UTC on 2027-01-01 I found no prior statement, equivalent conjecture, proof covering all the parameters or qualifying counterexample. This finding applies to the [submitted draft](../drafts/non-relativizing-border-determinant-logjets-r2/DRAFT.md) with SHA-256

~~~text
75d0211c163ce958c5d647bcfba0fa4a77752d7191ece4073ec432940be245f1
~~~

The rank-one wording in reference [2] needs the qualification below. It has no role in the mathematical target. This is a literature and internal-deduplication receipt only. Independent verification, red-teaming, audit and the final-hour Gate 3 are separate.

## What would count as a match

For positive $n,m$, the input class $X_{m,r}$ is the **whole coefficient closure** in degrees through $m$ of complex affine size-$m$ determinants with unrestricted constant matrix and ranks at most $r_i$ on the other coefficients. Keep the original labels of active variables. Write $P_i=-\log(1-it)$ and $B=\sum_i r_i(2m-r_i)$. The precise question is whether the following equivalent assertions hold.

* A nonzero member cannot vanish at this curve modulo $t^{B+1}$. Negating both the parameter and variables translates the version with $\log(1+it)$, since signs preserve the caps.
* The linear forms $J_0,\ldots,J_B$ have no common zero on the projectivization of $X_{m,r}$. Equivalently the coordinate ring of this cone is finite over the subalgebra they generate. In one direction the Nullstellensatz gives finite generation as a module by the draft's homogeneous-degree argument. Conversely, a finite module gives a finite fibre at zero, and a nonzero point there would give a whole line.
* For a fixed profile there is a finite constant $C_{m,r}$ bounding the norm of every **exact** coefficient vector by $C_{m,r}\max_{j\le B}|J_j|$. Indeed a zero-free test on the unit sphere of the closed cone gives a positive minimum by compactness. Conversely the inequality extends to the closure by continuity. Here the polynomial image of the factorized parameters is constructible by Chevalley's theorem, so its Euclidean and Zariski closures agree over $\mathbb C$. Pointwise nonvanishing on the nonzero exact vectors alone gives no uniform lower bound as the vectors approach the boundary.

Thus I searched for contact, multiplicity, vanishing ideals, hits on approximative classes and equivalent formulations via minor maps. A high-order example already at one profile would suffice. Hitting some point of an unrelated test set, or even obtaining a nonzero polynomial after truncating inputs while allowing the first nonzero output term past $B$, would leave the question open.

## Closest sources and possible proofs

* **The same series and cutoff parameterized differently.** [Bhardwaj et al., arXiv:2609.34436v2](https://arxiv.org/abs/2609.34436v2), also [ECCC TR26-217 rev. 1](https://eccc.weizmann.ac.il/report/2026/217/revision/1/download), 8 November, §4 Theorem 4.1 gives nonvanishing modulo $t^{nR^2+R}$ for derivative dimension at most $R$. For $\prod_{i=1}^m x_i$ the diagonal pencil has rank-one coefficients while the $2^m$ distinct squarefree derivatives form a basis. The theorem permits exponentially more jets than the $m(2m-1)+1$ tested here. Appendix A Theorem A.6 and [Lu, arXiv:2610.37677v1](https://arxiv.org/abs/2610.37677v1), §1 Theorem 1.1, detect noncommutative ABPs by matrix evaluations. A matrix evaluation may detect a commutator even when scalar evaluation annihilates it. The [Lean generator](https://github.com/cslib-community/cslib-frontier/blob/bdd9fd2a846d0b4120cd07eb2663549cd52f2c83/CslibFrontier/Computability/Circuit/Arithmetic/HittingSet/LogHittingSetGenerator.lean#L107-L139) defines the rational truncation through $nR^2+R-1$. Its [hitting theorem](https://github.com/cslib-community/cslib-frontier/blob/bdd9fd2a846d0b4120cd07eb2663549cd52f2c83/CslibFrontier/Computability/Circuit/Arithmetic/HittingSet/LogHittingSetGenerator.lean#L209-L230) assumes a derivative-closed space. I read the statements and did not run this Lean code.
* **A citing result with both logarithms and borders.** [Shpilka, TR26-314 rev. 1](https://eccc.weizmann.ac.il/report/2026/314/revision/1/download), 21 November 2026, §2 Theorem 2.7 p. 6 writes precisely the draft's signed logarithm with the derivative cutoff $NR^2+R$. Theorem 1.1 and Remark 1.3 p. 3 give hitting sets of size $(ndw)^{O(d)}$ for individual degree $d$, width $w$ in **every** read-once oblivious order, also at the border. Their coefficient ranks concern every variable partition. The diagonal determinant $\prod_{j=1}^m(x_j+y_j)$ has only rank-one variable matrices but its coefficient matrix across $x\mid y$ is a $2^m$ by $2^m$ permutation matrix on squarefree monomials. Also §3 shifts variables, hashes supports and extracts components before applying a small-derivative-space test, with the logarithmic option in footnote 2. The prescribed unshifted order estimate does not follow. Section 5 asks for improved hitting sets without prescribing this curve.
* **Rank restrictions.** [Chatterjee et al., arXiv:2305.09973v1](https://arxiv.org/abs/2305.09973v1), §1 Theorem 1.1 pp. 3–4 and §3.1, address debordering rank-one pencils, allowing size $n+m$ for an affine input, with a size-$m$ homogeneous clause. The literal requirement of *exactly* rank one in that last conclusion fails for the one-by-one pencil $x_1+\epsilon x_2\to x_1$. An absent variable must have rank zero in a one-by-one representation. Use “at most one” when comparing rank caps and flag the source wording. I inspected the [25 November journal abstract](https://doi.org/10.1007/s00037-026-00298-7), which does not settle the wording of its final theorem. Even a cap-preserving debordering at the same size would still need the order bound for exact inputs. No mixed-cap result of that form emerged.
* [Aravind et al., TR26-035](https://eccc.weizmann.ac.il/report/2026/035/download), §1.1 Theorem 1.1 and §4 Remark 4.1, treat learning read-once determinants and black-box principal minor assignment, with randomized polynomial and deterministic quasipolynomial bounds. Again avoid reading exact output rank one literally for inactive variables. At $n=1$, $\det(I_2+x_1 E_{12})=1$ cannot have a one-by-one representation with a nonzero variable coefficient. [Chatterjee et al., arXiv:2610.31922v2](https://arxiv.org/abs/2610.31922v2), §1.2 Definition 1.4 and Theorem 1.5, impose a partition matroid and use a finite-field Vandermonde substitution. [Wu–Peng](https://doi.org/10.5281/zenodo.25063723), 11 December 2026, §2 Theorem 1, identify commutative and noncommutative ranks for symmetric pencils in characteristic different from two under rank-two caps. None gives this scalar jet estimate.
* **Other generators.** [Forbes–Shpilka, arXiv:1712.09967v1](https://arxiv.org/abs/1712.09967v1), Theorems 1.1, 1.2 and 7.1, give a PSPACE construction of robust hitting sets for a circuit closure and a normalization result for a determinant variety. The prescribed linear forms here require a particular normalization map. [Guo, TR26-377](https://eccc.weizmann.ac.il/report/2026/377/download), §1 Theorem 1.2 and §1.1, use faithful specializations and logarithmic differentials for depth four with fixed top fan-in and bottom degree. [Peng–Wu](https://doi.org/10.5281/zenodo.25061677), 11 December, Theorems 1–4, bound the slots of Shpilka–Volkovich and moment-curve generators for unknown-order ROABPs and affine orbits. Their lower examples constrain those generators. [Majchrzak](https://doi.org/10.5281/zenodo.25169497), §3 unnumbered theorem, tests repeated-variable products with cost depending on dimensions of reachable spaces. [Nájera Ramírez](https://doi.org/10.5281/zenodo.25697009), v1.2, abstract and Theorem 1 announcement, describes a conditional subexponential PIT bound for integer circuits. None requires these $B+1$ jets.

## Multiplicity bounds, borders and potential counterexamples

* [Moura, math/0312323v1](https://arxiv.org/abs/math/0312323v1), §2 Theorem 1 p. 3, bounds contact with a **linear hyperplane** for a solution of a meromorphic system. For an $s$-dimensional system and total pole order $P$ of its matrix one-form this gives $s-1+\binom{s}{2}(P-2)$. In the draft's $2m$-dimensional system a determinant is a minor. Passing to the exterior power allows dimension $\binom{2m}{m}$. Even the specialized diagonal example with $n=m$ requires at least $2^m$ dimensions for any rational linear system with this scalar output. Indeed, continuation around subsets of the $m$ poles produces all products with arbitrary subsets of logarithms translated by a common nonzero scalar. Finite differences isolate every squarefree subproduct. These are linearly independent by monodromy, whereas the scalar continuations of an output of a rational linear system lie in the image of its solution space. Thus a direct low-dimensional linear-system realization does not solve this case.
* Clearing denominators in the differential equation of $(t,P_1,\ldots,P_n)$ gives a polynomial vector field of degree at most $n$ nonsingular at zero. [Gabrielov, math/9702229v1](https://arxiv.org/abs/math/9702229v1), Theorem 3, (7), charges the ambient dimension in the exponent, even taking the polynomial degree parameter as $\max(m,n)$. [Binyamini, arXiv:1407.1183v2](https://arxiv.org/abs/1407.1183v2), Remark 1 and Corollary 3, and [Binyamini–Salant, arXiv:2609.24148v1](https://arxiv.org/abs/2609.24148v1), §1 Theorems 1.3 and 1 and Corollary 2, give degree, dimension and in the global result height-dependent estimates under D-properties. These estimates do not exploit coefficient-matrix ranks. More fundamentally, for all degree-at-most-$m$ polynomials with $n$ variables, linear algebra gives a nonzero vector annihilating the first $\binom{n+m}m-1$ jets. For $n=m=4$ this already gives order at least 69 against $B=64$. It supplies no size-four border representation. [Martínez-Finkelshtein et al., arXiv:1502.01202v3](https://arxiv.org/abs/1502.01202v3), (1.1) and Theorem 1.1, use type I Hermite–Padé relations with polynomial multipliers on a particular semiclassical family. Arbitrary polynomial multipliers in the curve parameter do not give capped affine entries in the prescribed logarithms.
* [Ercan, Hexagon 2612.00423v1](https://doi.org/10.5281/zenodo.25786321), 4 December, §1 Theorem A p. 4, proves a result on all jet fibres of immanants, including the determinant. The input matrix jets there are free. Here their coefficients in every positive degree $a$ are constrained to $\sum_i i^a A_i/a$ for the **same** capped tuple. Flatness of the ambient map does not imply that the intersection with this subspace contains a pencil whose original determinant is nonzero. The same-numbered arXiv record is unrelated. [Moya](https://doi.org/10.5281/zenodo.21765191), §5 Theorem 5.1, computes the multiplicity of $\det(A+X)$ in independent entries of $X$. That minimum over directions gives no upper bound on contact along a fixed curve.
* [Sheshadri, arXiv:2611.03554v1](https://arxiv.org/abs/2611.03554v1), §1 Theorems 1.1–1.3, exhibits genuine exact/border size gaps. In particular, border size $m$ can require exact size at least $2m-1$. The estimate at a larger exact size would use larger charges. [Ju, arXiv:2612.16495v1](https://arxiv.org/abs/2612.16495v1), §1.3.1 Theorem 1.2, studies linear spaces in the zero hypersurface. These are necessary geometric conditions, with no obstruction supplied for this particular contact. [Lempers, arXiv:2612.39306v2](https://arxiv.org/abs/2612.39306v2), §1 Theorems 1.1–1.2, computes exact and border sizes for disjoint products and matching cubics. The disjoint unit-coefficient products already have noncancelling leading terms on distinct positive indices. The matching classification supplies no order violation. [Joglekar, arXiv:2612.09083v1](https://arxiv.org/abs/2612.09083v1), §1 Theorems 1–2, lower-bounds the number of read-once summands needed for other explicit polynomials, with unrestricted size per summand. [Bläser et al., arXiv:2003.04834v1](https://arxiv.org/abs/2003.04834v1), abstract and §1, concern closure of noncommutative or monotone ABP width models, leaving the target scalar complex test open.

### Testing a published determinant obstruction

[Hu, van Melkebeek and Morgan, arXiv:2211.01062v4](https://arxiv.org/abs/2211.01062v4), §1 Theorem 1.3, equation (1.5), give determinant generators of the ideal annihilating rational-function evaluations. Here is a direct comparison for an individual generator with abscissas **equal to the active variable labels**. The following order calculation is part of this search, independent of their theorem.

Set $d=k+1$, $m=\ell+1$, $N=d+m$, and let $v_j$ be the column of $j$th powers on any $N$ chosen labels. Up to sign the determinant has columns
$$
v_0,\ldots,v_{d-1},\quad \operatorname{diag}(x)v_0,\ldots,\operatorname{diag}(x)v_{m-1}.
$$
Project the final $m$ columns to the quotient by the first $d$ columns. This gives a size-$m$ determinant up to a nonzero scalar with every variable coefficient of rank at most one. Each variable occurs since all the complementary Vandermonde minors are nonzero. After substitution the variable column numbered $j$ from zero is $\sum_{q\ge1}v_{j+q}t^q/q$. Distinct exponents outside $0,\ldots,d-1$ first become possible at total order $dm$, using $d,\ldots,d+m-1$. The coefficient there, up to sign, is the full Vandermonde determinant times
$$
\det [u_{d-1+a-j}]_{0\le a,j<m},\qquad
u_h=\begin{cases}1/(h+1)&h\ge0,\\0&h<0.\end{cases}
$$
For $d\ge m$ this is a nonsingular Cauchy matrix. For $m>d$ it is a minor of the lower unitriangular Toeplitz matrix of $-\log(1-z)/z$ of size $d+m-1$. By complementary minors of the inverse, it equals up to sign the determinant of $[w_{m+a-j}]_{0\le a,j<d-1}$, where $\sum_r w_r z^r=z/(-\log(1-z))=\int_0^1(1-z)^u\,du$. The empty determinant when $d=1$ is one. For $r\ge1$, expansion of the integrand and the beta integral give
$$
-w_r=\int_0^1\frac{\sin(\pi u)}{\pi}\int_0^1 x^{r-1-u}(1-x)^u\,dx\,du.
$$
Reversing the columns and negating the entries therefore gives a positive definite moment matrix, since its indices are $m-d+2+a+j$ and the weight is strictly positive on the open interval. Hence the order is exactly $dm<(2m-1)N=B$. This rules out these generators individually at the aligned abscissas. Linear combinations and other abscissas remain separate questions. An exact rational spot test of the leading matrices over $1\le d,m\le18$ found all 324 nonsingular (02:49:53–02:50:03 UTC, scratch script `scratch/gate2-logjets/evc.py`). This tested a literature example only.

## Internal deduplication and standing sources

I used the inventory and record parsers from [watch/sweep.py](sweep.py) in read-only mode at 02:44:48–55 and 02:51:37–43 UTC. Both runs covered [all 32 numbered conjectures](../README.md), the 11 draft folders below, and [LEADS.md](LEADS.md). The inventory included 283 and then 291 readable files in the two trees, including code, notes and closed work. The eight additions concern read-once formulas and Fourier growth. The target hash matched on both runs. Bytecode directories, symlinks and undecodable binaries are outside the parser's scope.

~~~text
drafts/algebraic-gct-mixed-profile-edeg-r2
drafts/algebraic-gct-rof-distinct-factors-r2
drafts/algorithmic-method-monomial-fourier-r2
drafts/communication-krw-bipartition-cover-r2
drafts/communication-krw-conditional-profiles-r3
drafts/magnification-meta-threshold-load-r2
drafts/non-relativizing-border-determinant-logjets-r2
drafts/proof-complexity-cp-sos-degree-r2
drafts/proof-complexity-parity-argmax-r2
drafts/proof-complexity-segre-moments-r2
drafts/rigidity-tensors-weighted-load-r2
~~~

* [#17](../conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md), [#20](../conjectures/non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md) and [#25](../conjectures/non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md) use these series for exact depth-three circuits, layered ABPs and multiplication-counted circuits. Their respective charges are $ns^2d$, $nw^2d$ and $n(s+1)^2d$. The vertex form of #20 gives $nv^2d$, against the proposed $n(v-1)^2$ even for border outputs. Conversely the cofactor construction can cost $n(1+(d-1)w)^2$, exceeding the layered bound. No equivalence follows from these simulations or from continuity of the test at limits.
* #28 and #32 use a multiplicative shift in positive characteristic, even where #32 takes coefficient closure. The series and circuit charges both change. #1, #6 and the mixed-profile draft concern the degree of errors in an approximation parameter. #23 and the distinct-factor draft count representation or divisibility for read-once **formulas**. Their Wronskians do not concern this contact. #11, #12 and the weighted-load work use other notions of rank, proof certificates or determinant volume. The conditional-profile pitch mentions this candidate in an inventory. No competing local statement or witness arose.

Both passes also covered 30,737 records from 169 cached files, including 59 GitHub files. The literal search matched 595 records, 362 of them on GitHub. I also scanned 516 other readable snapshot files with 158 matches, excluding the generated inventory, baseline, delta, hits and receipt files. These counts include overlaps, author collisions, repeated index entries and spurious uses of “logarithmic”. I used [the 02:42:29 baseline and prior refreshes](SWEEPS.md), [source manifest](sources.tsv) and [GitHub manifest](github.tsv) without refreshing any feed. This covers ECCC 2026 and the empty 2027 listing, arXiv recent listings except cs.CR, the 98-record reference feed, selected proceedings, journals, blogs, problem lists and AI-math indices. The cs.DS page showed only 197 of 198 entries.

The additional snapshot hits include [Bhat–Dutta–Shringi, TR26-245](https://eccc.weizmann.ac.il/report/2026/245/download), 10 October, Theorems 1.1 and 1.3. Their Wronskian gives an ABP simulation and a separate hitting set for border depth three with complexity $s^{O(k^2)}$ at top fan-in $k$. The simulation goes from restricted circuits to ABPs. The hitting set does not extend via that inclusion to all ABPs. [Dutta–Lysikov's survey, arXiv:2510.13049v1](https://arxiv.org/abs/2510.13049v1), §4.5 Theorem 61 and §4.8 Theorem 67, discusses rank-one debordering and the two components of the size-three determinant orbit boundary. Describing components does not decide membership in the kernel of the 46 specified jets at $m=3,n=5$.

At index level [OpenAI Math families 108, 116 and 379](https://github.com/openai/math/blob/main/CONTENTS.md) and [Ying Xie](https://github.com/yxie2/complexity-frontiers) concern permanent lower bounds, noncommutative testing or hierarchy separations. These do not impose the proposed jets. The [Open Math Results target](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/forbes-2013-nc-abp-pit-char-p/TARGET.md) treats small-characteristic noncommutative PIT. GitHub README samples included [Tangle's general hitting-set question](https://github.com/tangle-solve/problem-d8024d38-6dd2-4c28-8941-3487ceb48fa7), [its permanent question](https://github.com/tangle-solve/problem-9ffb9aed-6b3c-4896-94a4-1619401b8d9b), and [local jets at smooth permanent zeros](https://github.com/brienteth/p-vs-np-gct). None fixes this scalar curve and contact threshold. The [determinantal ideals issue](https://github.com/lefttosolve2/open-math-agents/issues/332298) concerns symbolic powers along rank loci.

### Internal and cache queries

Each alternative below was matched as a complete word or phrase after the parser's case, accent and punctuation normalization. Internal scans use full file text. The feed pass includes both record identifiers and text. The extra cache pass uses file text.

~~~text
Logarithmic vanishing order for border determinants with prescribed coefficient ranks|non-relativizing-border-determinant-logjets-r2|2609.34436|TR26-035|TR26-377|2612.39306
2305.09973|2610.31922|Cayley hyperdeterminant|border determinantal complexity|rank-one symbolic determinant|read-once determinant
logarithmic vanishing order|coefficient ranks|Shamsuddin|border ABP|Wronskian|principal minor assignment
TR26-217|Bhardwaj|Lakhani|Mukhopadhyay|Saptharishi|Shastri
Sinhababu|Chatterjee|Ghosh|Gurjar|Aravind|Guo
Lempers|logarithm|logarithms|logarithmic|logseries|logjets
log jets|logarithmic jet|contact order|order of contact|order of vanishing|vanishing order
multiplicity estimate|multiplicity estimates|zero estimates|Fuchsian systems|exterior power|Schlesinger
Hermite-Padé|Nikishin|Shidlovskii|Gabrielov|symbolic determinant|read-once determinants
rank-one restriction|determinantal complexity|determinant boundaries|determinantal representations|VBP|commutative ABP
commutative ABPs|branching programs|ROABP|ROABPs|ABP|ABPs
identity testing|PIT|hitting set|hitting sets|hitting generators|hitting curves
Shamsudin|derivative dimension|space of partial derivatives|vanishing ideals|Hitting sets from derivations|Lempers
Forbes|Melkebeek|Thierauf|Shpilka|Shioda|1309.5668
2211.01062|2603.04255|2610.37677|2612.09083|math/9702229|2611.03554
TR26-035|TR26-377|TR26-217
~~~

## External query log

Times are UTC on 2027-01-01. Columns give the request start to the second, returned row count and exact query. HTTP 429 denotes missing data. The file and repository searches returned paths or metadata. I read selected excerpts, READMEs and linked papers. The primary text for draft references [1]–[5] came from the existing scout cache and [6] from the shared watch cache. I obtained the additional ECCC revision PDFs and selected arXiv and Zenodo papers directly from the linked public sources. Temporary search responses and extracted text are in the ignored scratch/gate2-logjets directory.

arXiv Atom `/api/query` used `search_query`, `max_results=100`, `sortBy=submittedDate` and `sortOrder=descending`.

~~~text
02:44:14  19 (all:"determinantal complexity" OR all:"symbolic determinant" OR all:"read-once determinant" OR all:"principal minor assignment") AND (all:"identity testing" OR all:"hitting sets" OR all:"border" OR all:"vanishing")
02:44:19  47 (all:"logarithmic" OR all:"logarithms" OR all:"multiplicity" OR all:"Shamsuddin" OR all:"Wronskian") AND (all:"branching programs" OR all:"identity testing" OR all:"hitting sets") AND cat:cs.CC
02:44:28  26 (all:"algebraic branching programs" OR all:"VBP" OR all:"symbolic determinant") AND (all:"border" OR all:"closure" OR all:"derandomization" OR all:"hitting set") AND cat:cs.CC
02:44:32  21 (ti:"polynomial identity testing" OR ti:"hitting sets" OR ti:"branching programs" OR ti:"determinantal complexity") AND submittedDate:[202609010000 TO 202701010000]
02:44:36  15 (all:"multiplicity estimates" OR all:"zero estimates" OR all:"vanishing order") AND (all:"logarithms" OR all:"Padé" OR all:"linear differential systems" OR all:"Fuchsian" OR all:"Pfaffian")
02:44:41  12 (all:"logarithms" OR all:"logarithmic functions") AND (all:"Hermite-Padé" OR all:"simultaneous Padé" OR all:"algebraic approximation" OR all:"Chebyshev systems")
02:44:45  11 (all:"matrix pencil" OR all:"determinant" OR all:"affine pencil") AND (all:"order of vanishing" OR all:"contact order" OR all:"order of contact") AND (all:"logarithm" OR all:"logarithmic" OR all:"Wronskian")
02:44:49   0 (all:"Plücker" OR all:"Grassmannian" OR all:"exterior power") AND (all:"linear differential systems" OR all:"Fuchsian systems" OR all:"zero estimates" OR all:"Shidlovskii")
02:44:54  49 (ti:"derivations" OR ti:"partial derivatives" OR ti:"rank one" OR ti:"low rank" OR ti:"pit" OR ti:"determinants" OR ti:"hitting") AND (au:"Lakhani" OR au:"Mukhopadhyay" OR au:"Saptharishi" OR au:"Shastri" OR au:"Gurjar" OR au:"Bhardwaj" OR au:"Lempers" OR au:"Sinhababu")
02:45:00   0 (all:"border" AND all:"algebraic branching programs" AND all:"hitting sets") OR (all:"affine pencil" AND all:"vanishing order") OR (all:"matrix pencil" AND all:"logarithmic series")
02:45:04  12 (all:"vanishing ideals" OR all:"lower bounds") AND (all:"PIT generators" OR all:"rational function generators" OR all:"hitting set generators" OR all:"algebraic natural proofs") AND cat:cs.CC
02:46:48  14 (all:"order of vanishing" OR all:"multiplicity estimates" OR all:"multiplicity estimate" OR all:"zero estimates") AND (all:"linear differential system" OR all:"differential systems" OR all:"linear differential equations" OR all:"Padé approximation" OR all:"trajectories" OR all:"Wronskians")
02:46:53   6 (all:"rank two" OR all:"rank one" OR all:"rank-2" OR all:"rank-1") AND (all:"matrix pencils" OR all:"symbolic rank" OR all:"commutative rank" OR all:"symbolic determinant") AND (cat:cs.CC OR cat:math.CO)
02:46:57   2 (all:"Hasse derivatives" OR all:"partial derivative space" OR all:"partial derivative dimension" OR all:"truncated logarithm") AND (all:"hitting set" OR all:"identity testing" OR all:"ABP")
02:47:02  40 (ti:"multiplicity" OR ti:"zero" OR ti:"vanishing") AND (au:"Moura" OR au:"Gabrielov" OR au:"Binyamini" OR au:"Yakovenko" OR au:"Fischler")
02:47:06  26 (all:"contact" OR all:"jet" OR all:"osculating" OR all:"multiplicity") AND (all:"border determinantal" OR all:"determinant orbit" OR all:"determinantal complexity")
02:47:10   5 (all:"rank-one" OR all:"Wronskian" OR all:"determinant") AND (all:"Hermite-Padé" OR all:"vanishing orders") AND (all:"logarithm" OR all:"logarithms" OR all:"multiple orthogonality")
02:47:14  10 (all:"polynomial identity testing" OR all:"hitting set") AND (all:"counterexample" OR all:"lower bounds for generators" OR all:"annihilators" OR all:"limitations") AND cat:cs.CC
~~~

Crossref Works used `query.bibliographic`, `rows=20` and `select=DOI,title`. Crossref ranks broad matches even for quoted terms.

~~~text
02:44:14  20 "Hitting sets from derivations"
02:44:17  20 "Border complexity of symbolic determinant"
02:44:20  20 "logarithms" "multiplicity estimates" "linear differential systems"
02:44:24  20 "order of vanishing" "identity testing" "determinant"
02:44:27  20 "Wronskian" "Fuchsian systems" "zero estimates"
02:44:30  20 "logarithms" "Hermite-Padé" "perfect systems"
02:44:34  20 "hitting sets" "border" "algebraic branching programs"
02:44:37  20 "commutative" "symbolic determinant" "hitting set"
02:44:39  20 "read-once determinants" "principal minor assignment"
02:46:45  20 "Bounds on the vanishing order for the solutions of a linear differential system"
02:46:48  20 "On the multiplicity of hyperelliptic integrals"
02:46:51  20 "linear differential systems" "apparent singularities" "Moura"
02:46:54  20 "zero estimates" "Padé" "Shidlovskii"
~~~

Zenodo `/api/records` used `q`, `size=25` and `page=1` except where marked.

~~~text
02:44:14  25 "determinantal complexity"
02:44:17  10 "symbolic determinant"
02:44:21   0 "read-once determinant"
02:44:23   0 "hitting sets" AND "derivations"
02:44:26  23 "algebraic branching programs"
02:44:30   0 "Hermite-Padé" AND "logarithms"
02:44:33   3 "identity testing" AND "logarithmic"
02:44:36  19 "order of vanishing" AND "determinant"
02:44:39  25 "polynomial identity testing"
02:44:42   3 "polynomial identity testing" [page 2]
02:44:46   0 "multiplicity estimate" AND "logarithms"
02:44:49   0 "principal minor assignment"
02:44:52   3 "Shamsuddin" AND "PIT"
02:46:45   0 "derivative space" AND "hitting"
02:46:46   0 "multiplicity" AND "Fuchsian systems"
02:46:49   1 "Wronskian" AND "identity testing"
02:46:51   0 "logarithmic generator" AND "polynomial"
02:46:54   0 "hitting sets" AND "ROABP"
02:46:57   1 "determinantal complexity" [page 2]
02:46:59   8 "determinant" AND "vanishing order"
~~~

Semantic Scholar Graph v1 used `/paper/{key}/citations?fields=title,year,url,externalIds&limit=100`. These are the initial results.

~~~text
02:44:14   2 ARXIV:2609.34436
02:44:16 429 ARXIV:2305.09973
02:44:18   1 DOI:10.1007/s00037-026-00298-7
02:44:20 429 ARXIV:2610.31922
02:44:21 429 ARXIV:2612.39306
02:44:23   3 ARXIV:2211.01062
02:44:25  14 ARXIV:1309.5668
02:44:27  27 ARXIV:math/9702229
~~~

The session retried the citation requests for `ARXIV:2305.09973` at 02:45:36 and 02:45:59, for `ARXIV:2610.31922` at 02:45:41 and for `ARXIV:2612.39306` at 02:45:47. Only the middle key gave data, one citing title on explicit higher order MDS codes. Requests for `/paper/1caa4b2087c4364b233063efe2b11399dcc02609?fields=title,year,externalIds,openAccessPdf,abstract,authors` at 02:45:45 and 02:46:07 also returned HTTP 429. The cited title matches the title on the TR26-314 revision.

GitHub default-branch file searches with `topn=15`, 02:44:21–32 UTC.

~~~text
02:44:21   0  "logarithmic power series" "hitting sets"
02:44:21   6  "2609.34436" "ABP"
02:44:24  15  "border determinantal complexity" "logarithm"
02:44:26   0  "vanishing order" "commutative ABP"
02:44:26   4  "symbolic determinant" "multiplicity estimate"
02:44:27  15  "logarithmic jets" "determinant"
02:44:28   0  "rank-one" "Shamsuddin" "determinant"
02:44:29  15  "logarithmic" "principal minor assignment"
02:44:30   6  "Hitting sets from derivations"
02:44:30   0  "border ABP" "hitting set"
02:44:31   0  "vanishing order" "read-once determinant"
02:44:32   1  "rank-one restriction" "hitting sets"
~~~

GitHub repository searches with `per_page=20`, first page, 02:47:50–54 UTC.

~~~text
02:47:50  18  "hitting sets" "partial derivative" in:readme is:public
02:47:51   4  "derivations" "noncommutative ABPs" in:readme is:public
02:47:52   0  "read-once determinants" in:readme is:public
02:47:52   1  "symbolic determinant" "hitting set" in:readme is:public
02:47:53   9  "determinantal complexity" "jet" in:readme is:public
02:47:53   2  "hitting sets" "logarithmic curve" in:readme is:public
02:47:54   0  "border determinantal" "vanishing order" in:readme is:public
02:47:54   0  "arithmetic circuit" "Shamsuddin" in:readme is:public
02:47:54  14  "ROABP" "hitting" in:readme is:public
~~~

GitHub issue searches with `topn=20`, 02:49:11–14 UTC.

~~~text
02:49:11   0  "2609.34436" is:public
02:49:11   2  "logarithmic hitting set" is:public
02:49:12  20  "symbolic determinant" "vanishing order" is:public
02:49:13   1  "read-once determinant" "identity testing" is:public
02:49:13   0  "determinantal complexity" "hitting set" is:public
02:49:14  20  "rank-one restriction" "determinant" is:public
~~~


## Remaining gaps

The cached OpenAlex citation lookup for 2609.34436 returned zero citing rows. I made no live OpenAlex calls during the shared rate-limit window. Semantic Scholar returned the two relevant titles discussed above. Neither citation index is exhaustive. The GitHub README and contents lookups for the STOC 2027 repository named in Shpilka's bibliography returned 404. I used Shpilka's statement of the two-parameter Hasse derivative result only for context. I did not verify that underlying submission. Several sources are preprints, and I did not validate their proofs, run external formalizations, inspect all indexed full texts or exhaust non-English sources, unindexed work, private work, general web or X posts. No external evidence found here justifies a contested notice. The search cannot establish priority or guarantee continued openness.

## Revision scope confirmation · 2027-01-01, 02:54:20–02:54:32 UTC

**Gate 2 still passes** for manuscript SHA-256 `b94ecfc863b00eb63b9bd415e8676f9dd30ac1b304b9a6bea25819394960aa2f`. I compared it with `2474c3f`, whose draft matches the original hash above. Only lines 8, 330 and 366 changed. They update the timestamp, clarify the rank-one caveat in [2] with the disappearing-variable example and record the reviews. The statement, cutoff, closure, implications and calibrations are unchanged. The original search window and coverage limits still apply.
