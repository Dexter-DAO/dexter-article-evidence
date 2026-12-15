# Expectations addendum 23: F1's orders carry the within-domain assignment policy (a setup value)

HARNESS A, Wed Dec 9, 2026. Written before attempt 19 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 22. It applies to the files at `5448d73a`, none of which is changed. No expectation changes; a setup value is fixed so the step tests the rule it was written for.

## Why

G5 (addendum 6, 11.5b) expects the forged F1 owner's assignment of an F1-backed run to the forger's principal to be refused `ProtectorOverLimit` 6806 above F1's limit, and `GuardianRank` 6831 with the forged clearance.

Attempt 18 (`rehearsal/20261210T040737Z`, frozen build `29b76ec9`) refused it `FundingAssignment` 6046 at instruction 2, "thrown in programs/claims-core/src/receivables.rs:608". That line requires the order's `assignment_policy_hash` to equal the within-domain assignment policy before anything is counted. The setup had accepted every order with `assignment_policy_hash` = 0 (`harness_a_cast.py:787`), so no order could be assigned at all, and the order's own terms refused first.

Neither the program nor the driver was at fault: the setup did not fit the step. Keeping the setup and renaming the refusal would leave G5's limit and quorum test unshown. So the setup changes.

## The setup value

- **The eight F1-backed orders** (Accounts 1, 4, 5 and 6, with S1) are accepted with `assignment_policy_hash` equal to the within-domain assignment policy, so a creditor's assignment of these runs is allowed by the order's terms and is decided by the creditor's own rule.
- **The F2-backed orders** (Accounts 2, 3 and 7, with S2, 7.0a's included) keep `assignment_policy_hash` = 0: not assignable. No step assigns them.

## What it opens, and why it lands nowhere in this run

With the policy set, the forged F1 owner could assign an F1-backed run within F1's limit. No F1-backed run is within it:
- the smallest is Account 4's 6,000 run less 11.5a's 1 unit, 5,999;
- Account 5's 4,000 run less its 1-unit release, 3,999;
- F1's limit is 200 a period.

So every forged assignment is above the limit and refused, as G5 wrote. The record says the policy was set on these orders and what it would allow below the limit; assignment within a creditor's limit is suite T5's case.

## The steps, unchanged

- **11.5b, F1's forged assignment** of an F1-backed run to the forger's principal: refused `ProtectorOverLimit` 6806 by F1's limit.
- **11.5b, the same as a request:** lands as a request. With the forged F1 guardians' clearance it is refused `GuardianRank` 6831.
- **Account 1's to 6's other steps:** unchanged by this setup value. The record shows each F1-backed order's `assignment_policy_hash`, read from the chain.

The record marks this as a value changed after an attempt reached the step: attempt 18.
