# Expectations addendum 12: the last before the final local run

HARNESS A, Wed Dec 9, 2026. Written before the final local run and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 11. It applies to the files at `4261c699`, none of which is changed.

It carries MAIN COORDINATOR's three points after research's reviewer closed K1 to K6, G5 and G6. FP.2's index (`GuardianRank` at instruction 0, marked as changed after attempts 6 and 7 reached it) is in addendum 11, section 1, and stands. No step or property is removed.

## 1. What happened to the guard named for S3's third order, said plainly

- `BudgetExhausted` 6012, the refusal of S3's third order, was named in `EXPECTED.md` at `1413f8fd`, before attempt 1.
- Under the first setup that named guard was wrong. In attempt 3 the credit line refused the third order first (`FundingCreditLine` 6026, `funding.rs:740`), because the setup had sized the line at the budget.
- The SETUP was changed, not the expectation. Addendum 7 set the line at twice the budget and each facility's commitment at its cash, so that the budget is the guard `EXPECTED.md` names.
- Attempt 4 then showed the third order refused `BudgetExhausted`, as written.
- Addendum 7's words "the fourth local rehearsal" and "the fifth local rehearsal" are to be read as **the third and the fourth attempts**, as `rehearsal/ATTEMPTS.json` records them (addendum 10).

**The line's sentence, corrected.** Addendum 8's sentence "The credit line … never bind[s] in this run" is replaced by:

> "The credit line (twice the purchase budget) and each facility's commitment (its cash) do not bind in this run's steps. But the line is a guard: attempt 3 showed it refusing an order the budget would have allowed. A line sized to the accepted orders would refuse 7.0a's post-onset order. No instruction on this line raises an existing line, and a new line needs the financier's consent (`open_customer_credit_line`, `owner.rs:197`), so the buyer's forged key cannot change the line alone. On Account 7 the forger holds the financier F2 too, which is why 7.0a's order needed the room the setup left."

No refused step is added for it: the cast has no line-raising instruction to refuse, and a second line would disturb the rest of Account 7's setup.

## 2. N6: the forger's 1-unit repayment leaves each reversed order unclosable

From source, at the final build:
- a refund left owed under K4 is never paid or written off on this build;
- a repayment record with anything owed never closes (`tab_close.rs:138`);
- an order closes only when it has no open records.

So the forger's 1.000000 repayment (11.4a) leaves each of the four reversed orders unable to close, for good. No money moves, and the reversal is not blocked.

Under each of the four orders (Account 1's 4,000 run, Account 4's 4,000, Account 5's 6,000 and Account 6's 6,000), the expectations and the record carry this line:

> "This order cannot close: the forger's 1-unit repayment left a refund owed that nothing on this build pays or writes off. No money moved. Paying or escrowing an owed refund so the order can close is on the main build's list."

**11.10c (new), on each of the four, after its reversal (11.10) and its budget restoration (11.10b).**
- The close of that order is attempted. It is refused, and the record gives the refusal's name and number; the rehearsal on the final build fixes the name.
- If the program treats the close as a no-op instead of a refusal, the step's expectation is the same in substance: the order is still open afterwards, and the record shows its open records, the repayment record with its `principal_refund_owed` among them.

## 3. Correction to K3: a correction counts nothing on the buyer

Addendum 8, section 3, said a correction is counted on the buyer's side too. That is wrong, per the suites lane and HARNESS B, from source: a correction needs the buyer's owner's proof but counts nothing on the buyer's limit, and the funder's (the seller's) rule decides. So:
- **11.5a:**
  - within S1's limit, it lands, charged 1 to S1's limit record only;
  - above S1's limit, it is refused `ProtectorOverLimit` by S1's rule;
  - with forged S1 clearance, it is refused `GuardianRank` by S1's quorum rule;
  - under S1's lock, it is refused `ProtectorLocked` by S1's lock.

  Account 4's limit room is still read and recorded before each step, to show it is not the cause. Nothing is charged to Account 4.
- **11.10:** each reversal is counted on S1 alone, cleared by S1's guardians where it exceeds S1's limit. The buyer's owner proves, and its limit is not charged.
- **The two-way case** (the seller over its limit with room on the buyer's: refused; the buyer's limit spent with room on the seller's: lands) is suite T5's, and the record says so in those words.
- **Figures:** Account 4's "taken from custody" returns to about 330, because addendum 8's 329 subtracted a charge that does not exist. Every other figure of addendum 8, section 5, stands as corrected by addenda 9 and 11 (Account 1 about 276; the forger's four repaid units owed in the books).
