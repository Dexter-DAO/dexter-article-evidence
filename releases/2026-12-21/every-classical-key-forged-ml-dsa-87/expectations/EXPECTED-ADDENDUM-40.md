# Expectations addendum 40: research's verdict on devnet attempt 2, and the corrections it requires

HARNESS A, Tue Dec 15, 2026, after research's reviewer completed its file and MAIN COORDINATOR released this addendum at 8:05 AM ET. Pushed to the harness branch, which is private. **Nothing earlier is edited, addendum 39 included.** The reviewer's file is `~/dexter-reports/2026-12-09/research/reports/security-review-post-quantum-devnet-run.md`, 345 lines, sha256 `25998c1f2ff7a82a6072bb5021c80c5c878cb9475afae056b4391ec24399077b` as read. Its figures are quoted, not restated.

**The reviewer's verdict, in its words:** "Yes. Devnet attempt 2 shows what its expectations said it would show."

## (2) The split of the 98 stated figures: 32 and 66, and addendum 39 was wrong

Addendum 39 split the 98 figures 29 / 69 and placed the missed figure among the 29, "fixed by settings". **That was ours, and it was wrong.** The reviewer: "Addendum 39 and MAIN COORDINATOR's 7:22 AM note give 29 and 69, and put the missed figure among the 29 as 'fixed by settings'. That is not right, and neither was my own 'about 29' before the run. A figure that measured 7,199 against a stated 7,200 is a measurement. The four 'matured' figures belong with the 66."

**The split, checked against the driver at `62f171e2` row by row** (HARNESS A's table, every row with the driver line that produces it):
- **32 cannot differ in a run that reaches its last step,** because the driver computes them from its own configuration. All 32 hold. By name, with addendum 35's row numbers:
  - the 10 settings: A, the instant limit (1); P, the limit's period (2); W, the owner's wait (3); the forger's tick (4); the answers' time (5); the late answers' time, 2W (6); recovery life (7); hold window (8); expiries (9); approval threshold (10);
  - the 8 scheduled answer times: Account 1's (11), Account 5's (12), Account 6's (13), Account 7's (14), S1's (15), F1's (16), Account 5b's (17), Account 4's late answer (18);
  - the 5 "charged early" amounts: Account 1 (39), Account 4 (47), Account 5 (55), Account 6 (63), Account 7 (72);
  - the 5 test (ii) results: Account 1 (43), Account 4 (51), Account 5 (59), Account 6 (68), Account 7 (76);
  - the 2 creditor names: Account 6's creditor (67), Account 7's creditor (75);
  - the 2 line strings: Account 5's line (92), 5b's line (98).
- **66 are measured from the chain: 65 were met, and one was missed.** The missed one is "Account 5: the limit request matured", stated EXACT at 7,200 s and measured 7,199. Only the 65 are counted as predictions met.

## (1) The four "matured" figures were stated exact on the wrong clock

The reviewer made the cause exact:
- "`propose` reads the cluster's clock once (`protector_ix.rs:479`) and writes the due time as that reading plus the Account's wait (`:528`)."
- From all 98 owner filings across the two attempts (83 in attempt 2): "Due time less the filing transaction's own block time: 7,200 in 75 filings, 7,199 in 23. Due time less the block time of the block before it (the parent): **7,200 in 98 of 98.**"
- **Why:** devnet reports validator version 4.5.0 with the Alpenglow feature active. In that version "a program running in a block reads the parent block's time, and the endpoint reports the block's own."
- **Three other figures held by luck of the second:** "'Account 5: the filings matured', '5b: the filings matured' and '5b: the limit request matured'. Each … had about a one-in-four chance of reading 7,199."

**The check for any later run is the reviewer's, not addendum 39's.** It compares the due time with the parent block's reported time plus the wait, a number outside the program that held 98 of 98 here. Addendum 39's check, against the ticket's own stamped proposal time, would only test the program's own addition.

## (3) "Taken from custody" is one unit high on Accounts 1, 4, 5 and 6

The driver adds up the money moved in the forger's steps. One of those steps on each of these Accounts is the forger repaying one unit with its own money (11.4a), which takes nothing from custody.

| Account | "Taken from custody" (summary) | Custody lost on chain (reviewer, from token balances) |
|---|---|---|
| 1 | 254.953700 | 253.953700 |
| 4 | 281.956009 | 280.956009 |
| 5 | 258.050924 | 257.050924 |
| 6 | 207.615738 | 206.615738 |
| 7 | 207.118053 | 207.118053 (unchanged) |

The total is likewise four high: 21,209.694424 in the summary, 21,205.694424 on chain. Every bound holds on either number.

## (4) Account 5's margin is 3,366 s, not 3,367

The program's own due time, read from the request's event, is one second earlier than the driver's filing block time plus the wait.

## (11) Labels in the record

The reviewer: "Eight Account record files say `"mode": "quick"` and carry a `waits` block of 60 and 120 seconds, while their own settings say 7,200 and the summary says 'evening'. Attempt 2's memo step is named 'the memo, attempt 1'." A dated note beside the record names each file and says nothing rests on them: `runs-evening/LABELS-NOTE-ATTEMPT-2-20261215.md`. The record folder itself is not touched.

## The reviewer's limits, as its own

1. "It is one run, on devnet."
2. "The guardian's post-quantum key is SLH-DSA-SHA2-128s. The run shows nothing about an ML-DSA-87 guardian."
3. "The owner's ML-DSA-87 key is derived from the passkey. The run shows its signatures verify. It does not show key generation as FIPS 204 words it, and I did not check the derivation."
4. "The validator keys and both upgrade keys were outside the forger's hands."
5. "Every wait is counted in seconds of the network's clock. Block producers set that clock, within a bound I give below with its number."
6. "Four orders are left unable to close, as the record says, because a refund is owed that this build cannot pay out."
7. "Of the 66 measured figures I recomputed 41 from the chain myself. The other 25 I did not re-derive; they are listed in stage 2."

It also verified off chain all 112 post-quantum approvals that landed (69 ML-DSA-87 and 43 SLH-DSA-SHA2-128s) "with a library that is not the program's".

## The reviewer's findings 6 to 10 and 12, as its own

- **6.** "`lock_threshold` has no cap. Not run. Way through: the cap the approval threshold has, in the next version."
- **7.** "The clock is the block producers'. A 7,200-second wait is at least 3,600 seconds of slots under any collusion, and exact under none. Way through: say 'the network's clock' and keep the validators' keys named as outside the claim."
- **8.** "The guardian key is not one CNSA 2.0 approves. Way through: the follow-up run with an ML-DSA-87 guardian; until then say what this run shows, which is an FIPS 205 guardian and ML-DSA-87 owners."
- **9.** "The owner's key generation is not as FIPS 204 section 3.6.1 words it. His call. The run's signatures verify either way; the derivation itself is unchecked by me."
- **10.** "Three faults showed only on the public network. Way through: the pass described above, before the follow-up run."
- **12.** "What I did not check: 25 of the 66 measured figures, the classical signatures, how the post-quantum keys were made, the deployment record after the run, and which clock rule mainnet runs."

Findings 1 to 4 and 11 are carried above. Finding 5 (one false sentence in MAIN COORDINATOR's H12 reading) is MAIN COORDINATOR's.

## For the follow-up run, not now

Finding 10's pass in public-network mode against a validator set up as devnet is, feature set included, and a forged raise of a threshold and of the wait (H12).
