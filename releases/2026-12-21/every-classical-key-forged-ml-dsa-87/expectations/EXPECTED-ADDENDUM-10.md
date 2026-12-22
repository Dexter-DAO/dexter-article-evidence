# Expectations addendum 10: two corrections of fact to addenda 8 and 9

HARNESS A, Wed Dec 9, 2026. Written before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 9. It applies to the files at `4cd48741`, none of which is changed. It changes no step's outcome and removes nothing.

1. **The attempt that reached the credit line was attempt 3, not 4.** Addendum 8, section 4, says attempt 4 reached the credit line's value before addendum 7 set it. The rehearsal record shows that it was attempt 3 (`rehearsal/20261210T022208Z`, on driver commit `e8c6c5cb`), stopped `FundingCreditLine` 6026. Attempts 3 and 4 are listed in that order in `rehearsal/ATTEMPTS.json` and `lanes/harness-a.md`. The value the record marks as "changed by an addendum after an attempt reached it" is the credit line, reached by attempt 3.

2. **The forger opens one principal per Account for its repayments, not one in all.** Addendum 9, section 1, says the forger opens a principal of its own "once" (11.4a(i)). As built (HARNESS B's `forgers_principal`), the forger opens one principal per Account whose reversal follows, four in all (Accounts 1, 4, 5 and 6). Each is owned by an Ed25519 key the forger holds, and each pays that Account's 1.000000 (11.4a(ii)). The record shows four. Nothing else in 11.4a changes.
