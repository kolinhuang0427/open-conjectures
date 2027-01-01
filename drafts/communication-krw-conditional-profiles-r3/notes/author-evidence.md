# Author calculations and scope

Reproduce from the root of the repository with Python 3.

```sh
.venv/bin/python drafts/communication-krw-conditional-profiles-r3/notes/author_profiles.py
```

This uses only integer arithmetic and exact fractions. The finite output on 1 January 2027 at 03:08:27 UTC was

```text
retained prefixes through k = 12: 8204
raised-budget distance strictly exceeds 629/2400 at m = 65536
toy profile: 256 sign tests, max gap 1/4, weighted gap 3/8
raw mask formula m = 2 width = 1 inputs = 1024 mean absolute profile = 9/16
raw mask formula m = 2 width = 2 inputs = 16384 mean absolute profile = 25/64
raw mask formula m = 2 width = 4 inputs = 4194304 mean absolute profile = 289/1024
raw mask formula m = 3 width = 1 inputs = 262144 mean absolute profile = 343/512
coupling estimate 64..576 largest upper bound at m = 64 below 241167707 / 1000000000
coupling estimate 577..1599 largest upper bound at m = 624 below 92335583 / 1000000000
tail estimates at m = 1600 checked
```

The first test enumerates every retained prefix length for each exposed width through 12. The second checks the $m=2^{16}$ comparison of exponents, the decision-tree overhead, the sign-concentration scale and the rational separation bound. The hard outer table itself is existential. The third compares the exact best sign test against a specific weighted one, in a toy geometry without a raw cost limit. The fourth evaluates the formula and posterior distribution directly on all 4,473,856 inputs of four small instances of the mixed example. It checks the stated product formula for each profile coordinate and the normalized norm.

The last test uses all binomial masses, with no tail cutoff, for every $64\le m\le1599$. For the concave bound it forms one rational number per value of $K$, rounds it upward to a multiple of $2^{-30}$ and weights the result by the exact binomial mass. The endpoints of the analytic upper estimates for $m\ge1600$ are checked by squaring a positive inequality and by an exact rational sum. The script also tests the tree, variable, table and padding inequalities in this finite width range.

The tests support the displayed calibrations, with the extra coupling condition where specified. They never exhaust unrestricted formulas in the conjecture's first open range. The asymptotic shift in (2) has an existential additive constant from an approximate-degree estimate. It is not a finite numerical claim. No result here has independent verification credit.
