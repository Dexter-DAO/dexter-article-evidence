# Expectations addendum 19: 11.5a's and 11.5b's forms after attempt 12

HARNESS A, Wed Dec 9, 2026. Written before attempt 13 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 18. It applies to the files at `e740558f`, none of which is changed. No outcome changes.

1. **11.5b, a correction naming another destination: the name is fixed.** Attempt 12 (`rehearsal/20261210T032857Z`, on the frozen build) refused the forged S1 correction naming a creditor destination other than the run's creditor custody with **`FundingCreditor` (ClaimsCore 6045)**. Addendum 11 left that name to the rehearsal, with "refused" already written, so the rule on marks (B5) allows the rehearsal to fix it.

2. **11.5b, a run S1 is not party to: the expectation stands; attempt 12 stopped on a construction fault.** Attempt 12 stopped here with `FundingCorrectionLineage` 6053 at instruction 4, in simulation, so nothing was sent.
   - Cause: HARNESS B's `sellers.custody_correction_ix` named S1 as the supplier of S2's run, and the program's lineage check refused the mislabelled run before reaching the party rule.
   - The step tests the party rule. So the correction is built with the run's own parties (S2 as supplier, Account 7 as buyer, F2 as creditor), and S1 is named only as the funder, paying from its own custody. It is still expected refused **`FundingCorrectionAuthority` 6052**: a funder may correct only a run it is party to.
   - The record marks attempt 12's stop as a construction fault in the driver's call, not a program result.

3. **11.5a, "above S1's limit": the form as built.** HARNESS B sends it before S1's first draw, for S1's remaining limit plus 1.000000, not after the first draw for 2.000000 as addendum 8 wrote.
   - The expectation is the same: refused `ProtectorOverLimit` 6806 by S1's rule, with S1's Protector named as the refuser. Attempt 12 showed exactly that.
   - A correction counts nothing on the buyer (addendum 12; addendum 18 section 1), so the timing cannot let the buyer's limit be the cause.
   - The record gives the amount and the limit read before the step.
