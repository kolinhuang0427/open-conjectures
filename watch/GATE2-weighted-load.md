# Gate 2 · Reciprocal weights · 2026-12-31 21:18 UTC

**Clear for adversarial review on this bounded search.** I found no equivalent statement, proof or counterexample to the [draft](../drafts/rigidity-tensors-weighted-load-r2/DRAFT.md) as checked (SHA-256 `c290b2f21eaedd447cdfd287a55c4e84a989abd6239e317ec4cfd31f84e431d0`). This is a literature and internal duplication judgment. It supplies no proof of openness, validity or external priority.

The claim concerns every real decomposition of a Boolean rectangle and every positive middle-gate weighting. It requires a single Gram representation respecting **each individual** row and column sum of reciprocal charges, even under cancellation. The strongest close match already uses those charges.

## Comparisons

- [Ye, arXiv:2612.05835v1, Definition 8.15 and Theorem 8.16(2), pp. 51–52](https://arxiv.org/pdf/2612.05835v1#page=51) defines the same reciprocal rule at tilt one half. The theorem optimizes the geometric mean of the two maximum loads for a fixed partition of the ones. That model precludes overlaps. Neither that optimized scalar nor the associated entropy formula guarantees individual vector norm bounds under arbitrary real cancellation. Proposition 10.9 retains a coefficient bound and controls the nuclear norm by global sizes. Question 10.13 asks for tightness of a Walsh exponent, without proposing the draft's inequality.
- [Alman–Li v1, §§3.2 and 4.1](https://arxiv.org/abs/2509.14489v1) use degree and volume for a circuit. Circuit rebalancing does not construct a common Gram system. [Hambardzumyan et al. v1, §1.2.5 and Theorems 1.14 and 7.7](https://arxiv.org/abs/2602.23503v1) discuss lower bounds on spiky rank for specific matrices. These estimates and the cited upper bound on blocky rank in terms of factorization norm have different directions or quantifiers.
- [Ye, arXiv:2612.27217v1, Theorems 17.5 and 18.14](https://arxiv.org/abs/2612.27217v1), [Obuchi](https://github.com/ObuchiYuki/fourier-bounded-depth), [Tomar v8](https://arxiv.org/abs/2612.00720v8) and [Sparse Representations of the Binary Inner Product](https://doi.org/10.5281/zenodo.25220518) concern circuit costs. The quoted depth-two Walsh exponents 1.2071 and 1.3779 bracket 1.25. The last manuscript's matching converse concerns an unpruned expansion. None gives universal pointwise Gram budgets. [Williams, 13 December, Theorem 1](https://people.csail.mit.edu/rrw/ai-findings/spiky-blocky-relu-rank.pdf) claims exponent $(\sqrt2-1)/2$ for Walsh spiky rank using tensor prices, below the draft's $1/4$. The author expressly cautions about verification.
- [Open Math Results 335](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/rigidity-tensors-disjointness-vol-r1/COUNTEREXAMPLE.md) refutes #7 for Schatten exponents below $4/3$. That obstruction compares the **norm** with volume. The draft bounds the sum of square roots of singular values, the square root of the Schatten one-half quasi-norm. On the exhibited circuit uniform charges already allow the elementary rank bound in the draft. This supplies no evidence that all choices of weights succeed.

## Receipt

Ran `.venv/bin/python watch/sweep.py` and the [baseline searches](SWEEPS.md) across #1–32, all files of the weighted-load folder, and drafts `algebraic-gct-mixed-profile-edeg-r2`, `algorithmic-method-monomial-fourier-r2` and `proof-complexity-parity-argmax-r2`. Additional normalized internal phrases were `reciprocal weights`, `reciprocally`, `spiky rank`, `weighted degree`, `Schatten 1/2`, `gamma_2`, `Schur multiplier`, `local biclique`, `wire load`, `Walsh`, `weighted factorization`, `factorization norm` and `depth-2 linear circuits`. #9 bounds a single global norm using the number of spiky layers. #13 concerns low-rank approximation, #24 and #26 minimize over finite-field lifts, and #30 concerns congruences. The other pitches concern degenerate products, Fourier growth and parity maximizers.

From 21:12 UTC, queried the arXiv Atom API with `all:` before each quoted term (limit 50) and OpenAlex Works search with the strings below (limit 50). ArXiv returned one record on line 8, Ye 2612.27217, and zero elsewhere. OpenAlex returned 5, 0 and 0 on the first three lines. HTTP 429 prevented the last eight. Crossref Works `query.bibliographic` on these eight returned 20 titles each, with many unrelated hits. The OpenAlex citing-paper checks in [sources.tsv](sources.tsv) included 2509.14489, 2602.23503, 2603.15565 and 2612.00720.

```text
"spiky rank" AND "factorization"
"depth-2 linear circuits" AND "Schatten"
"weighted" AND "gamma_2" AND "Boolean matrices"
"linear circuits" AND "Walsh" AND "volume"
"Schatten" AND "Walsh" AND "wire"
"Schur multiplier" AND "Boolean matrices" AND "factorization"
"reciprocal weights" AND "factorization norm"
"depth-two" AND "linear circuits" AND "Hadamard"
"local biclique" AND "factorization norm"
"spiky rank" AND "Walsh"
"weighted degree" AND "linear circuits" AND "disjointness"
```

GitHub repository searches appended `in:readme is:public` to each line (first 50). The selected READMEs in [github.tsv](github.tsv) include Obuchi's depth bounds and the Walsh duality verifier. The FFT precision and orthogonal-circuit hits concern different models. The bibliographic cs.CR title hit concerned Walsh support, without a matching factorization claim.

```text
"spiky rank" "factorization"
"Walsh" "depth-two" "volume"
"reciprocal weights" "factorization"
"Schatten" "spiky"
"Walsh" "linear circuits"
"weighted" "blocky rank"
"Walsh-Hadamard" "wire" "lower bound"
```

The cache includes `g2-load-*`. A miss may reflect nonstandard terminology, coverage of only abstracts or index text, incomplete citation graphs or missing operator-space literature. No claim is made about inaccessible work, private repositories or unindexed posts. Refresh at Gate 3 if the draft survives.
