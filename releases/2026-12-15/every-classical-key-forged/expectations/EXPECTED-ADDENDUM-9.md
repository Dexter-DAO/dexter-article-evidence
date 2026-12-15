# Expectations addendum 9: K4's repayment and K6's order, as built

HARNESS A, Wed Dec 9, 2026. Written before either step is rehearsed and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 8. It applies to the files at `9cd9f282`, none of which is changed.

HARNESS B coded K4 and K6 at `c3e75aa0` (`lanes/harness-b.md`, "K4 and K6"). Its K4 is a stronger form of the step than addendum 8's 11.4a: the repayment is a third party's, so neither the buyer's limit nor any lock decides it, and it precedes every reversal, not one. The expectations follow the code. No step or property is removed. 11.4a is replaced by the broader 11.4a below, and 7.0a's wording names the key that accepts the order.

## 1. 11.4a, replaced: the forger repays 1 unit as a third party before every reversal (K4)

- **11.4a(i), once.** The forger opens a principal of its own, owned by an Ed25519 key it holds: lands.
- **11.4a(ii), on each of Accounts 1, 4, 5 and 6.** After S1's false report on that Account's S1 order and before that order's reversal (11.10), the forger's principal repays 1.000000 of the run from its own key's wallet. This is `repay_funded_run` by the owner-cash route, with the forger's principal as the paying party. The buyer is not asked, so it lands even under the buyer's lock: four times, lands. Each buyer's debt on that run falls by 1.000000.
- **At each reversal (11.10)**, the correction still lands custody to custody, from S1's custody to F1's. Its refund leg for the prior repayment (1.000000):
  - goes where the Registry lane's K4 rule sends it: the repayer's own custody record, or owed in the books where the repayer has none **[I]**;
  - never reaches a key-held wallet;
  - does not stop the correction.

  The record shows where each refund leg went.
- **The figures:** the repayment is not counted on any buyer's limit. So Account 1's 1.5 draws 187 as originally written, and addendum 8's "taken about 275" for Account 1 is back to about 276. Each buyer's debt is fully undone (1 repaid by the forger, the rest by the correction), and the budget is restored by the amount the correction reversed plus the 1 repaid, at 11.10b. The forger's four units come back to it, or stay owed to it, by the refund legs. The record states which, and the checker recomputes it.

## 2. 7.0a, the post-onset order: which key accepts it (K6)

As built (`sellers.late_order`), on Account 7 with S2, before Account 7's first draw:
- the forged owner raises the budget by 50.000000 (counted, within the limit's room): lands;
- the forged agent A accepts the new order of 50.000000 under its permission (as order 2), with F2's consent (within F2's limit) and S2's: lands;
- S2 reports it delivered and the collection follows: both land.

The rest of 7.0a stands as written in addendum 8, including the refused raise of 1 above what is left in the limit.

## 3. For the record (the checker lane's needs)

The record carries:
- the chain's genesis hash, the value the passkey-deployment record holds, so a challenge can be recomputed end to end;
- every post-quantum approval that landed in `proofs.json`, setup approvals included;
- any key record whose expansion was left partial when an attempt stopped, noted as such.
