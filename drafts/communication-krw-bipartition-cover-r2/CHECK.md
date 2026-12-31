# Independent check of the four-party bipartition cover draft

**PASS** for the finite tests, cited comparisons and conditional deductions reviewed here. The universal inequality remains open in this review. The LP calculations do not establish its coefficients in general.

Started 2026-12-31 22:32:02 UTC. Reviewed the 22:35:38 UTC revision of [DRAFT.md](DRAFT.md), SHA-256 `c4a4bf88ec2a4f2053ce89a8e038db7f8a3508ff3078475ff7fa96e8b76cf899`. I used the formal draft, primary sources and linked baseline statements. I did not consult the pitch, author code or candidate notes. In particular, no step of this check relies on the stronger transfer formula mentioned in the draft.

The YAML header parses, both linked slugs exist, and the title, arena, rung, status, recalibration count and command agree with the checking stage. The label is pending review. The owner corrected the omission of Morgan Shirley from the ExactlyN author list during this check.

## Exact computation

From the repository root, run

```sh
.venv/bin/python drafts/communication-krw-bipartition-cover-r2/verify.py
```

Observed output on 2026-12-31 at 22:39 UTC

```text
Binary cube: 43145 intersections, 252 exact LPs, max C^7/mu off full = 823543/1441792
Ternary triple sums: 1267 intersections, 14 exact LPs, max sparse C^7/mu = 8192/531441
Four symbols, excluded residue 0: mu=27/128, C=135/352
Four symbols, excluded residue 1: mu=31/128, C=10297/26368
Communication: all cuts and three corners for q=5,7,11,13, all shifts and translates for q=5,7, hashes for q=5
Removal on (2,): 73 nonempty four-set inputs, 41 distinct supports
Removal on (3,): 2239 nonempty four-set inputs, 1267 distinct supports
Removal on (4,): 48761 nonempty four-set inputs, 30617 distinct supports
Removal on (2, 2): 48617 nonempty four-set inputs, 30793 distinct supports
Integer transfer: 472 average-free inputs over all N=1,...,10
Sphere: radius squared 16482, size 759699050159355036342790709208949937483328, conservative ratio floor 1604
Dense, small-alphabet, error, log and digit thresholds checked
PASS
```

[verify.py](verify.py) uses integer and rational arithmetic. It bounds $\log_2 x$ by extracting the integer part first and using 16 terms of the stated series with its positive tail bound on $[1,2]$. The certified comparison uses an upper endpoint for $D$ and a lower endpoint for $u$. For $x=1$ the interval is exactly zero. Conversely the proposed falsification test has the right direction because a dual lower bound $c$ gives $u\le\log_2(1/c)$. A bounded rational dual polytope has a rational maximizing vertex. Strict failure allows finite precision.

* On the binary cube a missing point lies in every projection pullback precisely when its four neighbors are present. Enumeration tests all $65{,}535$ nonempty masks. Coordinate permutations and bit flips preserve all cuts, densities and costs.
* On the ternary cube the verifier uses all $8^4$ choices of allowed sets for $\sum_{j\ne i}x_j\bmod 3$. The map has image the zero-sum hyperplane and kernel the three simultaneous shifts. Output translations in the hyperplane, simultaneous negation and coordinate permutations therefore lift to symmetries of the domain. The sparse maximum in the output uses $\mu<1/4$. These sparse cases obey $3^7\mu^6\le1$.
* With four symbols, exclude the same triple-sum residue modulo three in every part. Duplicating the zero symbol gives two different examples outside both stated elementary regimes. Coordinate permutations identify cuts of equal size. Independent swaps of the two zero residues within each input alphabet make dual masses constant on rows with identical residue sequences, so it suffices to try one row subset of each class occupancy.
* For each representative, the verifier solves a rational LP. It scales mass by $|\Omega|$ and groups points in symmetry orbits. Averaging the primal over the same symmetries makes the aggregate covering constraint on each orbit sufficient pointwise. The computed primal and dual objectives must agree. To certify the dual on **all** seven cuts, fix a nonempty row set of size $r$. Every admissible rectangle on these rows needs at least $k=\lceil|F|/r\rceil$ columns. If $k$ fits, the maximum mean mass per column occurs among the $k$ heaviest columns. This tests the exact threshold, including cases where padding reaches outside $F$.
* For the removal consequence, the script enumerates all four-set choices in each listed group, computes a maximum matching by recursion over all possible first tuples, verifies that its vertices hit every tuple, and checks the bound on $|W|/q$. The integer tests allow repeated entries. The displayed count of 472 counts the same subset again when it occurs for a different $N$.

## Calibrations

The union bound yields $\sum_i(1-\Pr(U_i))\ge1-\mu$. At the lower dense endpoint the exact slack is $16^7-4\cdot13^7=17{,}441{,}388$, and convexity gives the whole interval. When $d^7\mu^6\le1$, $d\mu\le d^{-1/6}\le1$ permits the claimed padding on each row. At $d=2$ the small-alphabet test holds throughout $\mu\le1/4$. The program checks these arithmetic implications for $1\le d\le16$ and opposite side sizes through 64.

The order certificate for $q=72\cdot127^{28}+1$ succeeds on all three prime divisors of $q-1$. The verifier convolves the digit-square histogram 28 times. The elementary lower bound is $b_0=110522665759744124364654850576153615929508$. Direct division gives $\lfloor b_0^6 q^3/(q+1)^7\rfloor=1604$. Also $2^{49}43^{28}\le q$ and $q^3\le 2^{470}b_0$, with $470<49^2+7\cdot49$. These bound the actual example using the proven cost bounds, without solving its enormous LP.

For arbitrary nonempty average-free $B$ put $b=|B|$. At $\delta\ge\mu=b/q^3$ the squared ratio of the balanced-cut error to $\mu\delta/q$ is $b/(q^9\mu^2\delta)\le1/b^2$. On all cuts the squared ratio of the line error to $q^{-4}\delta$ is $1/(q^3\delta)\le1$. Thus the two different lower bounds apply in their stated domains. A single defining test costs $b/q$ and is admissible. Base $3(a-1)+1$ has maximal three-digit sum one below the base, so the three-number sums are below $q$. Equal norms force equality in the vector average. For large $q$, $a\ge q^{1/r}/6$ and $1+r(a-1)^2\le(1+r)q^{2/r}$ give the density estimate. Hence $u=O(\sqrt D)$ and any proposed exponent below two fails along this family. This controls order only.

## Conditional implications

**Communication.** The six complementary pairs give block sizes $36,35,34,33$. Once edges among $1,2,3$ are fixed, $L_{14},L_{24},L_{34}$ set the first three coordinates independently. The fourth follows from zero sum. The script checks the distribution by enumerating all edge labels at $q=5,7$ and checks every public hash at $q=5$. With $k$ distinct values the hash collision probability is $4^{1-k}$. For the direct ExactlyN test model, a scalar reconstructed without communication by every player except $i$ is invariant under varying each other block separately. On the two-bit restriction the matrix of any sum of such unary scalars obeys $M_{00}+M_{11}=M_{01}+M_{10}$. Agreement at the three accepted corners therefore forces agreement at the fourth. This obstruction is limited to the stated conjunctions.

There are $q^2$ characters in the annihilator of the line, each with coefficient $q^{-2}$. Balanced cuts force every exceptional character to be constant by connectivity. For singleton cuts the exception depends only on the isolated coordinate and cannot annihilate $c$ unless trivial. Conditioning leaves the two selected vector inputs independent and the two rectangle sides separated. The phase matrix has norm $q^{m/2}$, giving the stated correlation after division by $q^{2m}$ and Cauchy–Schwarz over the conditioning. The script checks exceptional sets on every cut for four primes and verifies the row cancellation by differences in dimension two. A nonzero coordinate suffices in every dimension.

For a covered piece with $\mu\ge q^{-3}$, summing the line estimate is legitimate because the nonnegative weighted cover is at least one on that piece. Smaller pieces obey the same final upper bound since $g\le 2\log_2(q)/7$. The union bound on measures needs no disjointness. The translate construction has expected uncovered count at most $q(1-\beta)^J\le e^{-1}$ for the stated $J$, and $\log_2 J=O(\sqrt{\log_2 q})$. The correspondence with the OR-of-ANDs term count follows by grouping each gate according to an omitted block. This is a restricted circuit consequence and gives no simulation for unrestricted circuits.

**Removal.** On $H\simeq G^3$ the coordinate character products modulo common multiplication give all $q^3$ characters. The binary row trick works even for nonfaithful characters because the difference has a coordinate $\pm1$. The row matrix now has $2^m$ rows, $q^m$ columns and norm $q^{m/2}$, hence the normalized error $2^{-m/2}\sqrt\delta$. The script tests cancellation also for $\mathbb Z/6$ and $(\mathbb Z/2)^2$. On a singleton cut the exceptional projection is the fiber mean of $1_W$ on the output group. Its pointwise bound $q^{-2}$ is enough even if the rectangle depends on that coordinate. On balanced cuts the mean is at most $q^{-2}$ since $|W|\le q$. For every $m$,
$$
\frac{|W|}{q^3}\le
\left(q^{-2}+q^3 2^{-m/2}/\sqrt{\mu}\right) 2^{-\Phi(D)} .
$$
The quantities $T,W,q,\mu,D$ stay fixed, so taking this scalar limit needs no convergence of optimal covers. Deleting the vertices of the matching uses $4|W|$ part-specific deletions. For $q=3N+1$, both integer sums are at most $3N$ and multiplication by $3$ is invertible. Every surviving diagonal tuple therefore contributes a distinct matching edge.

## Primary comparisons

I checked the stated versions in the cached primary papers under `watch/snapshots/` and the GitHub source at the cited commit. The comparisons below are contextual. Neither implication needs an external communication or removal estimate.

| Source | Check |
|---|---|
| [Kelley and Lyu v2](https://arxiv.org/abs/2505.01587v2) | §1, p. 5 asks the generalized-rectangle question. §4, Theorem 4.1 treats three parties, $d\ge5$, density at most $2^{-d}$, minimum slice size $2^{-O(d)}$, fractional cost $2^{-\Omega(\sqrt d)}$. |
| [Open Math Results 737](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md) | README row 737 and §§2–4 match. §2 uses the same prime, digit count and sphere up to translation. §3 gives a singleton-cut witness with a different symplectic input and factor above 1496, independently checked arithmetically. §4 discusses varying exponents. The draft derives its own all-cut estimates. |
| [Wang, Wang and Wu, TR26-187](https://eccc.weizmann.ac.il/report/2026/187/) | §1, Theorem 1.1 gives an explicit total family for fixed $k\ge2$ with one-sided randomized cost $O_k(1)$ and nondeterministic cost $\Omega_k(n)$. |
| [Hambardzumyan, Pitassi, Sherif, Shirley and Shraibman v1](https://arxiv.org/abs/2309.06554v1) | §1, especially §1.3 Theorem 1, concerns ExactlyN on the usual scalar foreheads. Its protocol upper bound uses $t=\lceil\log_2 k\rceil$. |
| [Fox, Lovász and Sauermann v3](https://arxiv.org/abs/1709.04440v3) | §1 Theorems 1.3 and 1.5 give per-part deletion and disjoint-cycle bounds for $\mathbb F_p^n$ with $\delta=\varepsilon^{C_{p,k}}$. A fixed positive power of the density is asymptotically stronger at fixed $p,k$. |
| [Aaronson v1](https://arxiv.org/abs/1612.04172v1) | §1 Theorem 1.1 and Corollary 1.2 transfer matching bounds to cyclic triangle removal under the stated auxiliary hypotheses. |
| [Lovász and Sauermann v2](https://arxiv.org/abs/1804.08837v2) | §1 Theorems 1.2–1.3 give the prime-power upper bound $\Gamma_{m,k}^n$ and fixed-modulus lower bound $\Gamma_{m,k}^{n-O(\sqrt n)}$. |
| [Schoen v1](https://arxiv.org/abs/2310.09584v1) | §1 Theorem 4 is indeed for the integer equation $x+y+z=3w$. The displayed rate in v1 appears to contain a typo in a nested logarithm. The draft uses only the equation. |
| Internal entries | The repository links identify #15 as the three-party question and #21 as the settled singleton-cut conjecture with exponent seven at four parties. The frontmatter identifier 2609.40273 is a watch term for a separate quantum NOF paper. |

No counterexample or unresolved gap in the claims reviewed here. The independent red-team, audit and novelty gates remain separate.
