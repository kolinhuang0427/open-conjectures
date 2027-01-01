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

At 00:38:32 UTC the long finite-field run for [13](13-quartic-test.cpp) began, after the first eight field sizes. Earlier work in this segment produced [07](07-arbitrary-support.md), [08](08-full-ternary.md), [09](09-incident-graph.md), [10](10-affine-rigidity.md), [11](11-projective-rigidity.md) and [12](12-unequal-quartic.md). The root calculations are preliminary. The first test build caught a sign mistake in the mixed cubic–square low-simple-root formula in the test code. Coefficient comparison gives positive square divided by the leading coefficient. I fixed the test and reran it. The analytical note does not use that formula.
