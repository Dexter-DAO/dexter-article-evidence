# Expectations addendum 20: 4.5b (ii), ruled

HARNESS A, Wed Dec 9, 2026. Written before attempt 13 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 19. It applies to the files at `453522ac`, none of which is changed.

## 4.5b (ii): Q and G1 turn `strong_votes` to 0 while a date is set: it lands, and the requirement does not fall

MAIN COORDINATOR's ruling, from the source as read at `29b76ec9`:
- **4.5b (ii).** On Account 4, after the date and before 4.6, Q and G1 (a quorum under G2, with Q's post-quantum vote), with the owner's proof, clear at once a `configure_recovery_policy` that keeps Q and sets `strong_votes` to 0. **It lands.** No refusal applies:
  - `recovery.rs:471` passes, because Q is still listed;
  - G1 and Q are a G2 quorum of both the current terms and the new ones, so the change is quorum-cleared (`:493`);
  - E2's check of the post-quantum set (`:496`) runs only when no quorum cleared the change.
- **The check is the read-back.** The policy is read before and after the step.
  - After it, the stored `strong_votes` is 0, but the rule the program derives still requires one post-quantum vote, because Q is listed (`RecoveryPolicyTerms::rule`, line 111: rank 2, one vote).
  - The record prints both reads and the derived rule.
  - 4.6 then shows it in effect: the lock and recovery by Q and G1 land, and every classical-only quorum before and after stays refused `GuardianRank`.
- **The record's sentence, in these words:** "A quorum cannot switch the post-quantum requirement off while a post-quantum guardian is listed: the program derives the requirement from the list itself."
- **4.5b (i)**, the removal of Q, stays refused `EndDateNoStrongGuardian` 6837 (addendum 11).

This replaces addendum 2 section 8's "refused" for (ii), and the record marks it as such. No attempt has reached 4.5b (ii): it was skipped pending this ruling in attempts 10 to 12. So it is not a value changed after an attempt reached it.

## For attempt 13

No other expectation changes. HARNESS B rebuilds 11.5b's not-party case with the run's own parties, S1 only as funder, and checks that its other G5 cases reach the rule each names. The expectations stand as written in addendum 19: refused `FundingCorrectionAuthority` 6052, and `FundingCreditor` 6045 for another destination.
