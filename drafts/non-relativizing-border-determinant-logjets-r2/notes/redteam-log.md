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
