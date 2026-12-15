# Expectations addendum 7: the credit line and facility values

HARNESS A, Wed Dec 9, 2026. Written before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 6. It applies to the files at `6865075a`, none of which is changed.

## 1. The credit line and each facility (confirmed by MAIN COORDINATOR)

`EXPECTED.md` section 1 fixed each Account's purchase budget (10,000) and its two orders (6,000 and 4,000), but not the limits of its credit line or of the financier's facility. In the fourth local rehearsal the credit line refused the third order (`FundingCreditLine` 6026, ClaimsCore `funding.rs:740`) before the budget could. S3 expects that order to be refused by the budget, `BudgetExhausted` 6012. So the setup now fixes the values below, as MAIN COORDINATOR confirmed:
- **Each Account's credit line:** twice its purchase budget, 20,000. The line never binds before the budget, so the third order in S3 is refused by the budget (`BudgetExhausted` 6012 at its instruction), as `EXPECTED.md` says. The fifth local rehearsal showed exactly that.
- **Each facility's commitment:** equal to the cash behind it.
  - F1: its free cash plus the backing it puts up for the eight orders of Accounts 1, 4, 5 and 6.
  - F2: the same for the six orders of Accounts 2, 3 and 7.
  - No facility promises more than its financier holds, so every accepted order is fully backed at acceptance.

Neither value changes any step's outcome, the bound, or any figure in the expected totals. The record states both values and this reason.

## 2. Already carried, for the reader's map

- MAIN COORDINATOR's G5 (the changed correction in the forger's hand: 11.5a to 11.5c, the earmark hold as suite-only, 1.25a) is in addendum 6, at `31deaa39`, with sha256 `2662bb2f…`.
- So is G6 (the buffer's first opener, as a new 1.17 sub-step; closes after use; the re-enrolled policy as suite-only).
- 4.5b's account list is asked of the Registry lane in `lanes/harness-a.md`. It is written into an addendum pushed before 4.5b is rehearsed.
