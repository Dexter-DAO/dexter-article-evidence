# Expectations addendum 36: the draw ticks' rows, and Account 4's second presentation round moved earlier

HARNESS A, Mon Dec 14, 2026. Written after the dry pass `preflight/20261215T034829Z` (two-hour form, at three times devnet's pace) and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 35, with `REFUSAL-LINES.md` in the same commit. No stated figure changes.

## 1. That dry pass was not clean, and why

- A timing fault in HARNESS B's door sequence (`proofs.py:159`). One clock reading served the whole sequence, so at 13.14 s a transaction a door outlived its fixed expiry. Fixed as a build fault at `03107037`; no expectation changes.
- Missing table rows for the forger's draw ticks (section 2).
- Account 4's late answer began 367 s after its time, against the 120-s bound of addendum 35 (section 3).

## 2. The draw ticks' rows (a table addition; no expectation changes)

In the two-hour form the forger draws refill ticks on Accounts 1, 5, 6 and 7, on S1 and on F1, before the answers. In the short form most never ran. Each tick's "one unit over" probe is refused `ProtectorOverLimit` 6806 at `protector.rs:257`, the same line as Accounts 3's and 4's existing tick rows.
- Account 1's ticks were seen first in that dry pass (ticks 1 to 5, each at this line).
- The others' rows are stated from source before any run reached them.
- 5b has no tick script and needs no row.

The rows are added to `REFUSAL-LINES.md` in this commit, one per party, matching any tick number.

## 3. Account 4's second presentation round moves from t0 + 2W − 30 s to t0 + 2W − 600 s

**Why the answer was late.** Account 4's 367 s came from its own script. Its second round of presentations (4.4: every filed request presented again before the answer) was set at t0 + 2W − 30 s = t0 + 14,370 s in `EXPECTED-LONG.md`. The round is about 28 transactions, including the swap-Q proofs, so at 13.14 s a transaction it ran from about t0 + 14,386 s to about t0 + 14,760 s. It must come before the answer in the same script, so no scheduling of other parties could start the answer on time.

**The change.** The round now starts at **t0 + 2W − 600 s = t0 + 13,800 s**.
- The round's outcomes do not depend on its time: the onset filings are mature by about t0 + 8,500 s, and the end date keeps them `ProtectorNotReady` (or `EndDateNoStrongGuardian` for the replacement).
- So the answer can begin within the stated 120 s, and the stated bounds of addendum 35 stand: Account 4's lock ≤ t0 + 14,665 s, and its take ≤ 283.81.
- This changes a time stated on Dec 9 in `EXPECTED-LONG.md` ("again at t0 + 14,370 s"), after the dry pass saw the old time make the answer late. The record marks it so.
- The time is "recorded, not compared" (addendum 35); the round's refusals are compared as steps.
