# Expectations addendum 11: FP.2's index, 4.5b's account list, and Note 7's correction names

HARNESS A, Wed Dec 9, 2026. Written before attempt 8 and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 10. It applies to the files at `3d79c28e`, none of which is changed.

Sources:
- HARNESS B's FP.2 fix (`e1c6b795`);
- INTERFACE.md Note 7 (9:46 PM ET; the Registry lane's source branch `feat/pq-run-registry-g-20261209` at `61048f8c`, not yet built).

No step or property is removed.

## 1. FP.2's refusal index: a value changed after attempts reached it

Attempts 6 and 7 (`rehearsal/20261210T023711Z`, `20261210T024854Z`) reached FP.2, the forged F1 guardians' clearance of the forger's request. In both, HARNESS B's `Financier.native_step` placed F1's owner proof in front of `approve_protected_action`, which takes none. So both stopped on `PasskeyEnvelope` 6049, not on the expected refusal.

At `e1c6b795` the owner's proof goes in front only when the target names the owner, so the forged clearance goes out with the guardians' signatures alone. The expected refusal is unchanged, `GuardianRank` 6831. **Its instruction index changes from 2 to 0**, because the clearance is now the transaction's first instruction.

The record marks this as a value an addendum changed after an attempt reached it (attempts 6 and 7), beside attempt 3's credit line (addendum 10).

## 2. 4.5b's account list (INTERFACE.md Note 7)

On Account 4, after the date and before 4.6, the two attempts of 4.5b are each a `configure_recovery_policy` cleared at once, built as Note 7 gives it:
- **Named accounts, in order:** payer (a defenders' payer), owner, principal, policy, receipt (`["recovery-policy-change", principal, request_id]`), system program, protector, the two absent ticket slots, event authority, program.
- **Remaining accounts:**
  - the voters, each once: G1 as a native signer, and Q as its alias, with Q's approval pair in front of the target;
  - then the instructions sysvar, once, read-only;
  - the Registry's event authority last.
- **The owner proves as well.** Before 4.6 the owner key is the forged passkey, and the forger, which wants Q gone, signs that proof. No lock stands on Account 4 at this moment (the forged pause was refused at 4.2), so the "refused under any lock" rule does not decide it.
- **`expected_revision`** is the current revision.

The two attempts and their refusals:
- **(i) New terms that remove Q:** refused `EndDateNoStrongGuardian` 6837. While a date is set, no change may leave the policy without a post-quantum guardian, even with a quorum's clearance (A1).
- **(ii) New terms that keep Q but set `strong_votes` to 0:** refused `EndDateNoStrongGuardian` 6837 (A1).

The rehearsal confirms the instruction index of each.

## 3. The correction's names (Note 7), for 11.5b, 11.5c and K4's refund leg

- **11.5b, a forged S1 correction of a run S1 is not party to** (Account 7's, S2's): refused `FundingCorrectionAuthority` (ClaimsCore 6052). The funder must be the run's buyer or its seller.
- **11.5b, a forged S1 correction naming any creditor destination but the run's current creditor custody's token account:** refused, because the creditor destination is authenticated exactly as at `a57dba2a`. The rehearsal on the final build confirms that name.
- **11.5c, a forger-owned principal naming S1's custody as its cash source:** refused, either `FundingCorrectionAuthority` 6052 (not party to the run) or `ReceivingCustody` 6071 (the custody is not the funder's own), whichever the order of checks reaches first. The rehearsal confirms which.
- **Sending one custody account without the other, or both sources:** `FundingTokenRouting` 6035. The driver never does this, and the record does not claim it.
- **K4's refund leg (11.4a, addenda 9 and 10).** The repayer is the forger's principal, paying from a key on the curve. So at each reversal (11.10):
  - `refund_destination` and `refund_custody` are absent, and no cash moves to the repayer;
  - the 1.000000 is added to that repayment record's `principal_refund_owed`;
  - the correction lands custody to custody.
  - No instruction pays an owed refund in this run (main build's list), and the record says so.

  So the forger's four units stay owed in the books. They do not come back to it in this run.
