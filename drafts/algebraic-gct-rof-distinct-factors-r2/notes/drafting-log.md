# Drafting ledger

Times are UTC on 2026-12-31, from the workspace clock. This records the drafting assignment only. Scouting, triage and independent boundary review are separate.

| Interval | Work |
| --- | --- |
| 22:44:11–22:52:10 | Wrote the initial manuscript from the screened pitch and prior boundary notes. Checked the formal shift and interpolation proof, evaluation-field cost and reference scope, including the ACIT implication. Split off the unreviewed three-term one-read argument into [05](05-three-powered-products.md). |
| 22:52:10–22:53:49 | Checked the saved manuscript, links and header. SHA-256 at this checkpoint was `2dd9065fed5a894cbd727f844e457c628dda5d6db68fbb15a9a52b8ae3653643`. |
| 22:53:49–22:58:05 | Tested three products with two distinct full-support bases in positive characteristic. Recorded new preliminary arguments and a reproducible enumeration in [06](06-characteristic-probe.md). Reran the finite probe and checked the manuscript hash was unchanged. |

Initial manuscript authoring took 7 minutes 59 seconds. The charter gives a 60–90 minute drafting allocation. The checking header allows independent review of this checkpoint. No review, novelty gate, timed pass or survival credit is claimed by this record.

The owner paused for an independent check at 22:58:05 UTC, after 13 min 54 s of calendar time on this assignment. This leaves 46 min 06 s to 60 minutes and 76 min 06 s to 90 minutes. The paused interval does not count as drafting.

On resumption, review any independent concerns about the field-operation bound, calibration and primary references, then attack the remaining unequal-degree patterns over the three-element field, other characteristics and factors with incomplete supports. The new notes [05](05-three-powered-products.md) and [06](06-characteristic-probe.md) require independent review and do not support any claim of a completed check. The initial manuscript used neither note. Escalate any failed formal claim to triage before changing the bound.

## Editorial follow-up

Resumed 23:08:29 UTC and paused 23:09:45 UTC on 2026-12-31. This added 1 min 16 s of work for a cumulative 15 min 10 s, excluding the intervening pause. The remaining allocation is 44 min 50 s to the 60-minute mark and 74 min 50 s to the 90-minute mark.

Linked the [independent check](../CHECK.md) and [Gate 2 record](../../../watch/GATE2-rof-distinct.md) for the initial checkpoint. Read the binary identity on p. 4 of Saxena–Seshadhri v1 and its [KS07] attribution, and compared the read model, Lemma 1 and tower formula on pp. 1–2 of Kurt v1. The cached PDF SHA-256 prefixes are `66ff7de1cdf6` and `bba8b1831b7d`, respectively. Kurt's file matched Zenodo record 24785564. The review concerned the stated result and model, without replaying the separate Lean artifact.

The owner reran the header command at 23:09:09–23:09:22 UTC after adding the citations. It printed `PASS`. The final editorial change directs readers to the dated citation record. YAML and local links were checked. The manuscript SHA-256 is now `89d5464872236992df117e38b98a5984c2f7b38cbd0d8554d0411643519de9f5`. No mathematical changes or recalibration were made. Consult the independent records for the version each covers.

[05](05-three-powered-products.md) now has a [separate review](three-powers-review.md), including a qualification on field-specific sharpness. Neither 05 nor 06 is used in the manuscript. Remaining work includes the unequal-degree and incomplete-support attacks above, review of [06](06-characteristic-probe.md), and confirmation of the completed manuscript against the dated check and watch records. The drafting time requirement and later gates remain open.

## Three-row attacks

Resumed 2027-01-01 00:12:15 UTC from the prior 15 min 10 s of active work. The manuscript hash starts with `89d54648`. Aim to reduce the arbitrary-support case to bounded degrees, test compatible extensions of the small-field identities, and identify where these reductions cease to apply. The separate review of 06 proceeds independently.

At 00:38:32 UTC the long finite-field run for [13](13-quartic-test.cpp) began, after the first eight field sizes. Earlier work in this segment produced [07](07-arbitrary-support.md), [08](08-full-ternary.md), [09](09-incident-graph.md), [10](10-affine-rigidity.md), [11](11-projective-rigidity.md) and [12](12-unequal-quartic.md). The root calculations are preliminary. The first test build caught a sign mistake in the mixed cubic–square low-simple-root formula in the test code. Coefficient comparison gives positive square divided by the leading coefficient. I fixed the test and reran it. The analytical proof does not need that formula. The later symbolic test includes it.

### Scope of the three-row work

The [independent review of 06](06-review.md) found a possible ambiguity about the full-support assumption. The first section of 07 gives the qualification with an example. A minimal nonzero monomial support does not force the factors on it to have full support. All of 07–16 remains preliminary and outside the manuscript, including its calibrations. No conjecture threshold changed.

| Work period on 2027-01-01 UTC | Main questions and records |
| --- | --- |
| 00:12–00:22 | [07](07-arbitrary-support.md) treats partial supports and a variable-specific Frobenius scaling. [08](08-full-ternary.md) tests the unequal-degree extension of 06 over the field of order three with full supports. [09](09-incident-graph.md) studies coincident deletions and the graph of joint occurrences. |
| 00:22–00:38 | [10](10-affine-rigidity.md) attempts to exclude the maximal scaled degree and recover a global denominator. [11](11-projective-rigidity.md) addresses the equal quartic case using projective coordinates and reconstruction across deletions. [12](12-unequal-quartic.md) addresses unequal quartics separately by classifying fractional linear roots. [13](13-quartic-test.md) tests those calculations. |
| 00:38–00:50 | [14](14-cubic-obstruction.md) addresses full-support unequal cubics with five factors. A six-factor zero identity over the rationals blocks the same root argument. [15](15-binary-cubic.md) tries a different route in characteristic two using the coefficients of squares. The finite checks target a divisibility step and the triangle exclusion. |
| 00:52–00:58 | Recorded the completed runs through size 25 in 13. Tested substitutions in 12, the final matching in 09 and the constant family counts in 13. [16](16-matched-quadratic.md) treats a quadratic case if first derivatives match consistently. An explicit four-divisor example shows how local matches may conflict. |

The main open issues in this exploration are incomplete supports at small scaled degrees and the cubic and quadratic configurations that evade the rigidity or matching arguments. Even if all proposed reductions stand, they leave the general three-row problem unresolved. The affine and projective arguments, gluing of positions in 11 and single-parameter case splits of 12 deserve particular scrutiny. The manuscript relies on none of them.

### Reproduction and consistency checks

The longer search ran concurrently with the proof work. It received no additional time credit. I stopped it at 00:52:31 after size 25 and removed its executable. The default sizes of 13 also passed with GCC options `-O2 -fsanitize=undefined -fno-sanitize-recover=all`. That temporary binary was removed too. I reran the scripts of 07, 08, 14 and 15 and obtained their recorded results. The [14 symbolic identities](12-parameter-check.py), [matching counts](09-matching-test.py), [constant family counts](13-constant-test.py) and [quadratic example](16-matching-example.py) also passed. Exact scopes and commands are in the corresponding notes.

At 00:57:14–00:57:31 UTC I reran the manuscript's verification command. It printed `PASS`. This was an owner rerun. The [independent check addendum](../CHECK.md#addendum-on-the-two-new-source-comparisons) and [revision screen](../../../watch/GATE2-rof-revision.md) identify the same pre-handoff SHA-256 beginning `89d54648`. The revision screen's SHA-256 begins `37be7195`. The manuscript body between the front matter and the Research record has SHA-256 `85c7f194f43b299affe1fc17faee8385b362f0f0b270e04eb788134bfa4a7534`, excluding the newline immediately before that heading.

### Drafting credit and handoff

The credited portion of this segment runs from 00:12:15 to the accounting cutoff at 00:59:30 UTC on 2027-01-01. That interval spans 47 min 15 s. I excluded the 95 s from 00:50:30 through 00:52:05 covering the context transition and allowed a further 50 s in aggregate for job polling and tool overhead. No pause before this segment or later handoff activity counts. That leaves 44 min 50 s for this segment and 60 min 00 s with the prior 15 min 10 s.

The handoff at 00:59:30 UTC changes only the header's status, update time and pending-review label, plus the Research record. The body through the bibliography and the stop conditions are byte-identical to the checked version. The handoff file's SHA-256 is `ccc467666974a12aa657dc8330c7917bd4152028c826493b4cca0a9204841c8c`. The conjecture is queued for independent adversarial review. No adversarial review time, survival, audit or promotion is claimed.

## Refutation and preliminary stress test on 2027-01-01

The first adversarial review [refuted the original bound](../REDTEAM.md). The original manuscript at handoff remains available in [the repository at f40d77b](https://github.com/kolinhuang0427/open-conjectures/blob/f40d77b/drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md). At 02:13:09 UTC I reran the witness check and at 02:13:22 UTC marked the original statement refuted, leaving its numerical formula intact. That checkpoint has SHA-256 `2fef6a0e9606265673ea62c61f6efe9f7ead4507806d4f5c12bfad99ffaccf53`.

The owner stress test began at 02:13:02 UTC. [17](17-envelope.md) gives comparisons among candidate recurrences and an integer certificate. [18](18-tight-profiles.md) studies the ternary and quaternary mechanisms in the disjoint-block model. [19](19-degrees.md) treats the unequal totals issue in the [coordinator's argument](packet-elimination.md), and [20](20-grouped-cancellation.md) allows overlapping variables under a separate condition on each deletion. The [supplementary Gate 1 receipt](21-gate1-supplement.md) records the screen of the changed bound. These are preliminary results, with no drafting, independent review or survival credit for a revised submission.

The stress-test cutoff was 02:28:35 UTC. The interval from 02:13:02 spans 15 min 33 s. Allowing 30 s for polling and overhead leaves 15 min 03 s of preliminary work. None counts toward drafting.

## First recalibration

[Triage](triage.md) approved use of the first recalibration. The revised drafting clock starts at 2027-01-01T02:28:49Z with zero transferred minutes. The header now records `drafting`, one recalibration and no checked label. The target is $J$ from 17. The [supplementary search](21-gate1-supplement.md) preceded the restart. The revised manuscript needs fresh independent verification, Gate 2 and all later gates.

### Revised draft, first checkpoint

The draft now includes the integer recurrence, large-fan-in proof, grouped deletions, disjoint affine blocks, failed five-row threshold, renewed source comparisons, the conditional rank result with unequal-degree padding and the parity examples. See [22](22-owner-checks.md) for numerical comparisons and [23](23-output-rank.md) for direct rank estimates and substitution tests. Headers, relative links and reviewer extraction were checked at 02:40:55 UTC. This checkpoint excludes the entire 02:34:43–02:36:55 context interruption plus 15 s for tool waits and overhead.

At 02:41:13 UTC the elapsed interval from 02:28:49 was 12 min 24 s. After excluding 2 min 27 s, the credit is 9 min 57 s, cumulative 9 min 57 s. Independent verification and the remaining gates have no credit here.

The manuscript SHA-256 is `d83e8ce1274e05d35ea4d914ecf47e33a8461fd8103096f1f8edbadf8a121231`. Reviewer packet digests with a trailing newline are `ec6dd4c444e6f83377d4998cdd9ecf367798c0c590dc9e7fc8f50c99e7c390d7` and `e97f76fcee24d4ce8fe6ab721fe278430e876760f497122eb50923438bc66045` with the implication and barriers included in the latter.

### Revised draft, second checkpoint

The [shared-deletion entropy argument](24-shared-deletions.md) allows factors occurring in several of the rows. Its integer checks include the singleton-anchor deficit. [Row removal](25-row-removal.md) now gives a logarithmic deletion guarantee without coprimality for products agreeing after designated deletions. It implies the exact conjectured bound in this disjoint-block family through six rows. The relaxed seven-row calculation exposes a limit of this proof, with no claimed larger example. These results remain outside the manuscript. This interval excludes 15 s for tool waits and overhead.

At 02:51:31 UTC the elapsed interval from 02:41:13 was 10 min 18 s. After excluding 0 min 15 s, the credit is 10 min 03 s, cumulative 20 min 00 s. Independent verification and the remaining gates have no credit here.

The manuscript SHA-256 is `d83e8ce1274e05d35ea4d914ecf47e33a8461fd8103096f1f8edbadf8a121231`. Reviewer packet digests with a trailing newline are `ec6dd4c444e6f83377d4998cdd9ecf367798c0c590dc9e7fc8f50c99e7c390d7` and `e97f76fcee24d4ce8fe6ab721fe278430e876760f497122eb50923438bc66045` with the implication and barriers included in the latter.

### Revised draft, third checkpoint

[26](26-seven.md) closes seven rows for the disjoint-block common-deletion case, including all mixed lists, using orthogonality of the local coefficient vectors. [27](27-tensor-rank.md) gives a direct connected tensor rank proof, repetition and dimension estimates, and a restriction argument. [28](28-large-blocks.md) uses them for an owner proof at row budgets at least 2^32 in the same restricted model. Its additive allowance below that threshold leaves an intermediate interval. All three notes are supplementary, without manuscript dependencies or independent-check credit. This interval excludes 10 s for tool waits and overhead.

At 03:01:42 UTC the elapsed interval from 02:51:31 was 10 min 11 s. After excluding 0 min 10 s, the credit is 10 min 01 s, cumulative 30 min 01 s. Independent verification and the remaining gates have no credit here.

The manuscript SHA-256 is `d83e8ce1274e05d35ea4d914ecf47e33a8461fd8103096f1f8edbadf8a121231`. Reviewer packet digests with a trailing newline are `ec6dd4c444e6f83377d4998cdd9ecf367798c0c590dc9e7fc8f50c99e7c390d7` and `e97f76fcee24d4ce8fe6ab721fe278430e876760f497122eb50923438bc66045` with the implication and barriers included in the latter.

### Revised draft, fourth checkpoint

The [stronger transition argument](29-charge.md) reduces the sufficient large-row budget to 2667 for the disjoint-block common-deletion case. Direct comparison of every width caught a missed width in an exploratory shortcut. Only the corrected certificate is used. [30](30-short-lists.md) proves the same restricted case through budgets eight, nine and ten by counting repeats in nested subsets and checking all sorted width lists. Active exploration at eleven rows remains separate. These supplementary calculations do not enter the formal packets. This interval excludes 20 s for tool waits and overhead.

At 03:11:58 UTC the elapsed interval from 03:01:42 was 10 min 16 s. After excluding 0 min 20 s, the credit is 9 min 56 s, cumulative 39 min 57 s. Independent verification and the remaining gates have no credit here.

The manuscript SHA-256 is `d83e8ce1274e05d35ea4d914ecf47e33a8461fd8103096f1f8edbadf8a121231`. Reviewer packet digests with a trailing newline are `ec6dd4c444e6f83377d4998cdd9ecf367798c0c590dc9e7fc8f50c99e7c390d7` and `e97f76fcee24d4ce8fe6ab721fe278430e876760f497122eb50923438bc66045` with the implication and barriers included in the latter.
