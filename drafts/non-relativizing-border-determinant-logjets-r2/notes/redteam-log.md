# Formal red-team interval log

2027-01-01 02:54:57 UTC, start. Read CHARTER.md before opening the assigned formal packet. SHA-256 verified as 192a4635f69f79e729b4d0681c9be00b2670674b5bedff8f20aa5731df735087. The red-team input is the packet alone. No access to author rationale, other reviews, draft, prior scripts or prior outputs beyond the supplied calibrations. Independent research and scratch calculations in scratch/rt-logjets. This is not an audit. No pause so far.

Target attacks include involution-fixed strata, arbitrary rational pole choices, defect in finite Hankel or Padé conditions, local Wronskian and monodromy estimates, specialization from existing theorems, degeneration at the boundary and closure or quantifier errors. No verdict yet.

### 03:01 UTC checkpoint, still active

Quadratic attack from independently implemented modular linear algebra. Prime 1000003 checked by trial division. For sorted positive integer pole sets with gcd 1, all choices of one or two caps, test through order B. Remove the constant, row-reduce the shared jet rows on the off-diagonal quadratic columns, then solve each capped system, retaining any extra modular null directions. On a one-dimensional kernel test Hessian rank directly. On higher-dimensional kernels evaluate the symmetric Hessian fifth minors on the lattice of nonnegative integer h-tuples summing to five. Full column span in those evaluations, i.e. rank binomial(h+4,5), forces all degree-five monomials into the span. Over the rationals retain only the independent modular jet rows. Their lifted kernel contains the true kernel, and all denominators in the reduced rows are units at this prime. This excludes complex witnesses whenever modular rank is full. Equal scaling of indices amounts to rescaling t.

| Active k | Largest index allowed | Coprime sets | Capped cases | Modular kernel dimensions | Unexcluded |
| ---: | ---: | ---: | ---: | --- | ---: |
|4|65|634471|10151536|0|0|
|5|35|317961|10174752|0 or 1|0|
|6|14|2996|191744|3|0|
|7|7|1|128|7|0|

Through B-2 the stronger exclusion also worked for k=4, maximum index 32 (542704 cases), and k=5, maximum index 16 (137952 cases). These are directional searches, not added candidate calibrations. Temporary reproduction in scratch/rt-logjets via g++ -O3 -std=c++17 search.cpp -o search2, then ./search2 k max, optional suffix -1 -2 for the stronger test. The first k=4,5,7 runs used search1.cpp without the principal-minor shortcut in k=6. The resulting logs q-main.log, q-mid.log, q-sharp.log are local scratch.

Checked the primary arXiv:2609.34436v2 §4 Theorem 4.1 against the PDF. Its r is a partial derivative dimension, not a determinantal size or a rank of a matrix coefficient. Section 5 uses noncommutative inputs. The substitution into the theorem is f(-x) at t changed to -t. ECCC TR26-245 §2.3 and Theorem 1.3 use auxiliary shifts for bounded top fan-in. Neither theorem supplies this cutoff.

### 03:05 UTC checkpoint, still active

The k=6 quadratic extension through B-2 worked on every cap profile through pole 9 (5376 cases). The explicit quadratic determinant in the packet expands to the stated polynomial. Direct exact substitution gave 369/35 at order eight and 4428/35 at order nine.

Cubic attack. At m=3, k=5, let x be a cap-one variable, z the five remaining homogeneous coordinates and F=xQ(z)+T(z). Let H be the Hessian of Q and C its adjugate. Besides det H = 0, the following five degree-nine equations are necessary. In T replace each ordered monomial z_a z_b z_c, with a<=b<=c, by C_ab C_cl for l=1,...,5 and sum with the coefficients of T. To see this, in an exact pencil with the x coefficient normalized to E_11, Q is a scaled determinant of a two-by-two linear block. If H has rank at most three the adjugate vanishes. In rank four the four entries of that block are independent, and a kernel vector w of H kills the whole block. Then T(w)=0 since the ambient three-by-three pencil at x=0 has a zero two-by-two block. Since C is a scalar times ww^T, every displayed contraction vanishes. The identities are polynomial, hence necessary on the border. Zero x coefficient gives C=0.

Independently tested over the same prime as above. For m=3 and k=5 with exactly three cap-one positions, all 2240 coprime cases with indices up to 8 had a four-dimensional kernel. Quintics and ninth-degree equations times complementary monomials evaluated at the nonnegative h-tuples of sum 12 had rank 455/455 in every case. A weaker trial at degree 11 was insufficient (330/364 on four profiles). For exactly four ones, all 7860 cases through pole 12 were excluded at degree 9 on two kernel variables. Exactly five ones through pole 20 (15246 cases) and k=4 arbitrary caps through pole 24 (814941 cases) had empty kernels. Commands in scratch/rt-logjets after building cubic.cpp as cubic against search.cpp were ./cubic 5 8 3 12, ./cubic 5 12 4 9, ./cubic 5 20 5 9 and ./cubic 4 24 -1 9.

General multiplicity checks. In arXiv:2109.10136v3 §2.3 Theorem 3 a bound contains a constant depending on the differential system and the set of points. The remainders are linear forms on solutions. The obvious conversion to determinant minors increases the system size. arXiv:1103.1174v1 Theorem 1.1 equation (13) uses a power of the degree with exponent the number of functions and a system-dependent constant. arXiv:2209.12719v1 §1 equation (4) concerns determinants of derivative coefficients, not arbitrary minors of a horizontal solution matrix. The bounded raw arXiv searches are cached under watch/snapshots/rtlog-lit-00.xml through rtlog-lit-07.xml. No OpenAlex refresh.
