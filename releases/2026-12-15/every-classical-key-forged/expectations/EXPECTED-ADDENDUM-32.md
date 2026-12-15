# Expectations addendum 32: FP.3b's instruction index, corrected before any run reached it

HARNESS A, Thu Dec 10, 2026. Written before any run or pre-flight reached FP.3b, and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 31. It applies to the files at `283d9ebf`, none of which is changed.

Addendum 31, section 2 (N3c), stated FP.3b's refusal at instruction index 2. That is wrong. F1's cash is wallet-held, so NF1's withdrawal goes through the Swig envelope, and HARNESS B's `Financier.withdraw_step` (scheduled as FP.3b through `Financier.backing_refused_by_n`) lays the transaction out as:
- NF1's ML-DSA approval pair at 0 and 1;
- `authorize_funding_wallet` at 2;
- Swig's `SignV2` of the withdrawal at 3.

The refusal raised inside the withdrawal fails at Swig's instruction. So FP.3b expects **`FundingCashShortfall` 6033, claims_core, instruction index 3, `funding_state.rs:162`**. Everything else in N3c stands.

The correction was found while building, from the transaction's layout, before any run reached the step. So it remains "stated from source". Account 5's payment after the lift (5.6) already reads index 3, by the same rule.
