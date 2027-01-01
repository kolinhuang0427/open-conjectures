# Triage · 2026-12-31 22:37 UTC

**Advance subject to independent boundary review.** Rung 2 in algebraic-gct, linked to [#23](../../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md). The claim trades read count for distinct factors per variable and permits powers. Its numerical bound is incomparable with #23 at some parameters. The main gain is the formal-shift hitting set for fixed top fan-in and a fixed distinct-factor budget regardless of powers.

Keep the tensor example at $(m,k)=(4,8)$ as the reason the first smooth envelope fails. Verify the exact integer maximum, the treatment of empty products and zero restrictions, and the distinction between the degree of the final black box and the individual summand degrees. The principal attack is a three-term cancellation in small characteristic. In particular, identical deletions of two coprime products do not account for an arbitrary additive dependence among three.

Before relying on the claimed improvements at two terms and at one read, have a separate reviewer check the arguments and the cited versions. A calibration issue in #23 is tracked in [the small-field note](03-calibration.md). It does not resolve that conjecture. Stop on an exact counterexample that also rules out logarithmic dependence, a preempting theorem, or failure of the shift argument for arbitrary powers. A numerical revision after drafting must follow the charter's recalibration rules.

## 2027-01-01 01:01 UTC · Ready for a full adversarial pass

The [owner's ledger](drafting-log.md) accounts for 60 active minutes through 00:59:30 UTC. The [independent check and addendum](../CHECK.md) and the bounded [Gate 2 revision search](../../../watch/GATE2-rof-revision.md) cover the version with SHA-256 beginning `89d54648`. The handoff to `ccc46766` changes only the status, update time, label and research record. I compared both review packets byte for byte before and after handoff and reran the independent [verifier](../verify.py). It printed `PASS` with identical output, including the 5,120 envelope checks and the separate $(1024,128)$ comparison. These tests do not establish the general conjecture.

Give the next independent red-team worker only the charter and the output of

`.venv/bin/python tools/review_packet.py algebraic-gct-rof-distinct-factors-r2`

The packet has SHA-256 `40560331229730e0fedd0c4ac5005c753d4017a80568b2a9b97cf3892279ecf7`. Use a fresh context and record actual time. No previous work counts toward the 60–90 minute adversarial pass. The author’s three-row explorations are preliminary and excluded. No survival, audit, Gate 3 or final clearance yet.

For any later public account, follow the [secondary citation review](revision-sources.md). Credit Kayal–Saxena directly for the prime-field identities and Majchrzak for the characteristic-zero case $w(m-1)\le R(m,k)$ with $w$ variables per factor. Peng–Wu's final grid can use an output-degree bound. The substantive distinctions are the bound on individual factor degree and the need for a coordinate slice through the origin. Recheck any additions to the manuscript against their sources.

## 2027-01-01 02:13 UTC · Numerical bound refuted

**Return to triage.** The [independent red-team witness](../REDTEAM.md) breaks the exact statement. The [early stop](redteam-log.md) earns no survival credit. I reproduced both examples with the [exact checker](redteam-parity.py), separately computed the eight moments modulo three and recomputed the integer maxima. For $k=81$ the single-entry contributions at $b=2,3,4,5$ are $14,20,25,29$ and the sole two-entry option gives 28. The first support has 30 variables. For $k=243$ the corresponding numbers are $17,24,29,35$ and 34, against 36 variables. In both examples all exponents are one. The witnesses are far below the bound in #23.

The old finite verifier checked selected profiles only. Its output on the original submission cannot override these counterexamples. Preserve commit `f40d77b` for the pre-attack statement and the earlier receipts. No numerical revision has been approved yet. Test whether a uniform bound can account for elimination of rows sharing a slope across several blocks, including mixed alphabets and arbitrarily powered factors. A replacement must retain logarithmic growth at fixed fan-in, explain why the old interpolation test missed these examples and go back through the required checks from scratch.

## 2027-01-01 02:25 UTC · Round 1 authorized

Authorize the owner to use one recalibration, to $J$ in [17](17-envelope.md). For a fixed alphabet size $b$ and a budget of $a$ rows, take the largest number $h_b(a)$ of iterations of $u\mapsto\lfloor (b-1)u/b\rfloor$ starting at $a$ and leaving a positive count. Charge the integer maximum $v$ with $b^v\le (bk)^{2h_b(a)}$. Take the maximum sum over independent choices with the product of their row budgets at most $m$. This is the recurrence in the note. It combines the original diagonal and tensor tests with the row cancellation forced by repeated slopes. It differs from adding a fixed slack to five-term instances. The thresholds 30 and 36 are both attained. For fixed $m$ at most $m-1$ iterations contribute, so the conditional hitting-set consequence keeps its logarithmic dependence.

The [powered block argument](packet-elimination.md), [unequal totals](19-degrees.md) and [tight profiles](18-tight-profiles.md) supply motivation and tests. Their broader claims await independent review. I reproduced the owner's scripts 17–19, including the exact integer comparisons and the partition counts. No proof of the unrestricted inequality follows.

Finish the new preliminary screen before using this round. Update the counter on starting the revised manuscript. Preserve the first [failed statement](https://github.com/kolinhuang0427/open-conjectures/blob/f40d77b/drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md) and [early attack](../REDTEAM.md) as history. Require fresh drafting time, independent verification including the witness regression, a new Gate 2, a full independent red team and an independent audit. No old receipt or time credit transfers to the revision.
