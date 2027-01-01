# Distinct-factor red-team ledger

All times UTC, 2027-01-01. Began at 02:10:07. Candidate input was solely the output of `.venv/bin/python tools/review_packet.py algebraic-gct-rof-distinct-factors-r2` from the repository root. Independent derivations, code and primary sources only. No verdict at opening.

- 02:10:07. Read CHARTER.md, then generated the packet under scratch/rt-distinct. Attack priority is to improve on the finite-field interpolation construction, exploit repeated powers, then test the ordinary one-read and two-row arguments. Also search for unconditional general support bounds or duplicates.
- 02:10:11–02:10:45. Examined repeated powers, possible low-cost slope alphabets, then weighted tensor interpolation on three ternary blocks. Removing a pair of equal slopes from five rows leaves three rows. The three perfect matchings on four rows plus a common singleton give the parity array.
- 02:10:55. First strict violation established by integer recursion at s=5, k=81 and a second one at s=6, k=243. Reported the first to the coordinator. Re-derived the coset identity by the roots of a polynomial of degree less than k and computed an explicit lexicographic coefficient.
- 02:11:46–02:12:00. Implemented the certificate. A first deletion check erroneously grouped remaining blocks by slope rather than expanding them in A,B. Fixed it to collect coefficients. A second check assumed the leading coefficient was 1 for both s values. The second is -1 by parity of (k-1)/2. Corrected and rechecked.
- 02:12:32. Wrote REDTEAM.md and reran notes/redteam-parity.py successfully. Exact violations 30>29 and 36>35. All 30 and 36 deletions verified symbolically via projection and the A,B identity. No grid evaluation or numerical approximations.
- 02:12:44. Closed early at RECALIBRATE by concrete counterexample, as authorized by the coordinator. No pauses or context transitions. No full-duration survival claim.
