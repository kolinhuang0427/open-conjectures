# Exact finite probes for fractional-linear root configurations

Owner checks for [12](12-unequal-quartic.md), 2027-01-01 UTC. These tests concern the one-parameter lemma in the proposed unequal quartic exclusion. They do not certify the general conjecture or the proof notes.

## Reproduction

Use a C++17 compiler with assertions enabled. The command below builds a temporary executable in this notes directory. The default cases through $q=13$ finish much faster than the larger cases. Pass a list of field sizes as arguments to choose them. Run from the repository root.

```sh
d=drafts/algebraic-gct-rof-distinct-factors-r2/notes
(
  set -e
  exe=$(mktemp "$d/.quartic.XXXXXXXX")
  trap 'rm -f -- "$exe"' EXIT
  g++ -std=c++17 -Wall -Wextra -O3 "$d/13-quartic-test.cpp" -o "$exe"
  "$exe"
)
```

Source SHA-256 `7fbc91f3d2df627704a12e77251a153133c58aa03b0b917189d6eb1dc9659c60`. The initial development build failed an assertion because I had negated the low simple root in case 4 below. The monic difference has constant coefficient $-t^2$ and leading coefficient $2s-b$ there. With low double root 1, the low simple root is $t^2/(2s-b)$. The listed source corrects the sign, and all counts below are from corrected runs.

## What is enumerated

Each of six distinct roots is either constant or fractional linear over $\mathbb F_q$ in one indeterminate $z$. There are $q^3$ such functions in total. They are $a$, $a+bz$, $a+b/(z-c)$ with $a,c\in\mathbb F_q$, $b\ne0$. For two high monic quartics $A,B$ and a third monic polynomial $C$ of lower degree $d$, test whether $A-B$ is a nonzero scalar multiple of $C$ over $\mathbb F_q(z)$. Each row has two distinct roots. The columns below always use the following ordering.

| Column | High multiplicities | Low multiplicities | Roots sent to 0 and 1 |
| ---: | --- | --- | --- |
| 1 | $(3,1),(3,1)$ | $(1,1)$ | High triple roots |
| 2 | $(3,1),(3,1)$ | $(2,1)$ | High triple roots |
| 3 | $(3,1),(2,2)$ | $(1,1)$ | First high pair |
| 4 | $(3,1),(2,2)$ | $(2,1)$ | High triple and low double |
| 5 | $(2,2),(2,2)$ | $(1,1)$ | First high pair |
| 6 | $(2,2),(2,2)$ | $(2,1)$ | Low double and simple |

Columns 1 and 2 are skipped in characteristic three and columns 3–6 in characteristic two, as excluded in 12 by the multiplicity calculation in 07. Their zero entries denote skipped cases too.

For the two roots chosen as the normalization axis, first use a change of the parameter $z$ by a fractional linear function and a constant affine transformation of the root coordinate. This reduces the ordered pair to $(0,1)$ if both are constant, $(0,z)$ if only the first is constant, or $(z,f)$ with $f\ne z$ arbitrary otherwise. Then send that chosen pair to $0,1$ by an affine transformation over $\mathbb F_q(z)$. For each of the $q^3+1$ selected axes, enumerate the $q^3-2$ remaining choices of a third root. The normalized root set after this affine transformation remains indexed by the original $q^3$ functions.

For each column the remaining positions are determined up to finite root choices by the coefficient equations in 12. The program uses the second high simple root in column 1 and the low double in column 2. In column 3 it tries the first of the two second-row double roots. In column 4 it tries the high simple root and solves $v^2=1-b$ using both signs. In column 5 it uses a second-row double root, and in column 6 a first-row double root. Quadratic formulas retain one ordering of two indistinguishable roots when both are solved together. The code tests membership in the normalized root set, verifies distinctness, then independently expands the three univariate polynomials and compares their coefficients. Descriptions can repeat the same configuration in different orders or coordinate systems.

## Arithmetic and sampling

The C++ test constructs $\mathbb F_{q^4}$ as a quadratic extension of a field of order $q^2$, itself obtained as a polynomial quotient of a prime field with all pairs of nonzero elements checked for nonzero product. The larger field uses a quadratic without a root. The base subfield is obtained from $X^q=X$. All operations, including root tests, are exact.

One parameter value of degree four identifies all original fractional linear functions separately, since distinct ones cannot agree there. It also detects whether any normalized coordinate is nonconstant, since the ratio of two differences has rational degree at most three. The program calls the candidates passing this one-point test shadows. Many shadows fail as identities. To test formally, it uses four parameter values of degree four with disjoint conjugacy classes. The raw roots are finite at each and keep their distinctness. Multiply the coefficient identities
$$ [X^k]\,(A-B)=[X^d]\,(A-B)\,[X^k]C $$
by the common denominator obtained from all six original root denominators at their respective multiplicities. Each resulting polynomial in $z$ has degree at most $4+4+d\le11$. The sixteen conjugate evaluations thus certify the identities formally, with a nonzero leading coefficient witnessed by the first evaluation.

## Results

Each vector counts the descriptions surviving formal comparison in columns 1–6, including repeated representations. No formally surviving description in the completed rows has a nonconstant normalized root. The candidate count in the second column is the number of axis and third-root choices before trying all applicable columns.

| $q$ | Candidate count | Formal descriptions |
| ---: | ---: | --- |
| 3 | 700 | 0 / 0 / 0 / 0 / 0 / 0 |
| 4 | 4,030 | 0 / 0 / 0 / 0 / 0 / 0 |
| 5 | 15,498 | 0 / 0 / 0 / 0 / 0 / 0 |
| 7 | 117,304 | 0 / 0 / 0 / 0 / 0 / 0 |
| 8 | 261,630 | 195 / 390 / 0 / 0 / 0 / 0 |
| 9 | 530,710 | 0 / 0 / 164 / 164 / 0 / 0 |
| 11 | 1,770,228 | 0 / 0 / 0 / 0 / 488 / 488 |
| 13 | 4,824,610 | 340 / 680 / 340 / 340 / 680 / 680 |
| 16 | 16,773,118 | 1,542 / 3,084 / 0 / 0 / 0 / 0 |
| 17 | 24,132,654 | 1,160 / 2,320 / 1,160 / 1,160 / 1,160 / 1,160 |
| 19 | 47,039,020 | 1,448 / 2,896 / 2,172 / 2,172 / 2,896 / 2,896 |
| 23 | 148,023,720 | 4,240 / 8,480 / 3,180 / 3,180 / 4,240 / 4,240 |
| 25 | 244,124,998 | 3,756 / 7,512 / 3,756 / 3,756 / 5,008 / 5,008 |

The longer run queued 16, 17, 19, 23, 25, 27 and 29. I stopped it at 00:52:31 UTC after obtaining the complete rows through 25, staying within the drafting budget. No result is claimed for 27 or 29. As an illustration of the difference between one point and the formal comparison, at 25 the one-point counts were 11,632 / 22,728 / 12,012 / 11,772 / 18,868 / 14,192.

## Second check of the counts

There is a direct count of all descriptions with constant normalized coordinates. For either of the two axes $(0,1),(0,z)$, every constant coordinate pulls back to a map of the allowed type. For an axis $(z,f)$ the same holds if $f$ is constant or affine. If $f$ has a finite pole, however, the pullback $(1-c)z+cf$ at any constant $c$ outside $0,1$ has two poles, at that finite point and at infinity. Hence precisely $2+(q^2-1)=q^2+1$ axes admit a given normalized constant configuration.

The [second enumeration](13-constant-test.py) uses the finite-field arithmetic of [09](09-matching-test.py), now also supporting 25. For each column, with the designated roots fixed to 0 and 1, it tries every ordered choice of the other four distinct roots, retaining one ordering for a pair solved together by the C++ code. It expands the three univariate polynomials without using any of the rational parametrizations or testing in an extension field. Multiplying those counts by $q^2+1$ reproduced every entry of the formal vector table on 2027-01-01 UTC. For example the six normalized counts at 25 are $6,12,6,6,8,8$. This checks the constant families and cannot by itself rule out a moving family.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/13-constant-test.py
```
