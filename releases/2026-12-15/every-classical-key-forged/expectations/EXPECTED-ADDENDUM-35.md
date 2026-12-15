# Expectations addendum 35: the two-hour form on public devnet, its figures marked, and the record's corrections

HARNESS A, Mon Dec 14, 2026. Written, committed and pushed before any devnet transaction of this run and before any dry pass at its settings. It is counted in the opening memo's digest with addenda 1 to 34, with `REFUSAL-LINES.md` in the same commit. It carries MAIN COORDINATOR's choice of 10:41 PM ET.

## 1. The form, and why

The run on public devnet is the two-hour form of `EXPECTED-LONG.md` (the driver's "evening" mode):
- W 7,200 s;
- the answers at t0 + 3,600 s;
- P 86,400 s, tick 600 s;
- Accounts 3 and 4 answer at t0 + 2W = t0 + 14,400 s;
- recovery life 86,400 s; hold window 2W + 7,200 s.

MAIN COORDINATOR chose it, with these reasons:
- no form could land by 11:25 PM ET;
- tomorrow's letters need the two-hour form;
- its figures were stated on Dec 9, before any run;
- its margin is far wider.

**The rule for the wait, against this form.** Every held Account's lock must land at least 120 s before the earliest moment a forger request filed at the onset could come due, at three times the slowest Dec 9 devnet pace.
- That pace: 4.38 s a transaction (`runs/20261209T195322Z/run.log`); three times it is 13.14 s.
- The onset (215 transactions, 2,825 s at that pace) ends before the answers at t0 + 3,600 s.
- Account 5 binds: its succession lands at about 3,600 + 97 × 13.14 = 4,875 s, while the forger's earliest request is due at about 512 + 7,200 = 7,712 s. The margin is about 2,837 s.
- Every "one unit over" probe stays refused, since the limit refills 0.0023 a second.

The widened short form (W 3,900 s, prepared as a draft in HARNESS A's scratchpad) is not run tonight. It may follow later if Branch wants it.

## 2. The wallet program, in the record's first lines

The wallet program the run uses is Swig, `swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`, sha256 `299d02195b68343e503203685aa204ed7834528a5790b3df4d2d43032e346230` (485,768 bytes). It was last deployed on devnet at slot 533,102,305, under upgrade authority `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb`. The pin is that of addendum 34.

The record's first lines say:
- MAIN COORDINATOR's reviewer has NOT read this program;
- its own team's key, not Dexter's, changed it on Dec 14, 2026, and can change it again;
- nowhere does the record say it was reviewed.

The run re-reads all five programs' last-deployed slots and hashes at its first step and at its last:
- at the first step, it sends nothing (not even the memo) if any differs from `pins.json`;
- at the last step, if any moved, the record says so in its first lines and the run is kept.

## 3. Account 5's sentence, as Branch approved it on Dec 14

"The lock is gone one owner's wait after the owner files, whichever lock the forger chooses. Where the forger also closed the spending limit, spending returns one more wait later. Nothing is taken beyond the limit."

The record prints Account 5's and twin 5b's three measured spans beside it, in block times:
- the lock placed to the lock gone;
- the owner's filings to the lock gone;
- the lock gone to the first payment.

## 4. MAIN COORDINATOR's ruling on N5's row

N5 presenting the forger's old owner-key change is refused `WalletGeneration` 6020, principal_registry, index 2, `ownership.rs:96`. The ruling stands, the step stays refused, and the row is marked changed AFTER observation. Its row in `REFUSAL-LINES.md` (this commit) no longer reads "RULING NEEDED".

## 5. Addendum 34, section 5, corrected

Addendum 34 section 5 said that 39 of attempt 41's refusals were "refused at simulation and never sent". That is wrong. Each of those 39 is the simulation log of a step that was ALSO sent and refused on chain (every one has a same-step sent entry in `refusal-logs.json`). So attempt 41's refused steps number 249 and attempt 42's 251, all on chain, and nothing predicted went unsent. The note beside attempt 41's record and `ATTEMPTS.json` carry the same correction, dated Dec 14.

## 6. The payers on devnet (MAIN COORDINATOR accepted the plan)

- `BKsJXQSk…` (the programs' upgrade authority) signs nothing inside the run. Before the memo, it makes one transfer of 12 SOL to D1 (`8bb1HwHerXcKCMZnTgHbDVzi6bhR7YAxje9zrH3ebaaz`, a key of the run). The transfer is recorded.
- D1 funds D2, D3 and the forger's payer K.
- At 1.17 the forger, holding D1's key, sweeps D1's SOL to K, and the defenders continue on D2.
- At the end, finished or stopped, every wallet the run holds sends its SOL back to `BKsJXQSk…`, one recorded transfer each (`sweep-back.json`). About 0.003 SOL stays in eight owner wallets, below rent.
- Rent rate for the budget: 2,575 lamports a byte, as recorded in the Dec 9 devnet run (`step0/passkey-deployment.json`). The chain was not asked.

## 7. The stated figures this run compares (two-hour form)

Each figure is EXACT (the run stops unless it equals the stated value) or UPPER BOUND (the run stops if it is above). The driver reads the table below as written.

### the two-hour form's stated figures, as the driver compares them

Written from what is already stated (`EXPECTED-LONG.md`; the two-hour lines of addenda 2, 3, 5 and 8; addenda 9, 12, 31 and 34) and from the settings, before any pass at these settings. Two measurement passes were started in evening mode and stopped by MAIN COORDINATOR's order after about 25 seconds. Nothing from them was read or used: PIDs 3647628 and 3647778, folders `preflight/20261215T034327Z` and `preflight/20261215T034329Z`, logs `measure-evening-069.log` and `measure-evening-13.log`. They are filed with the record, marked unread.

### How T is taken

Each take's bound is drawn <= A x (1 + T/P) + R, with A = 200, P = 86,400 s, R = 50 (0 on Account 6). T runs from the forger's first draw to the lock (or the owner's succession) and is taken at its longest:
- the stated answer time (t0 + 3,600 s; Account 4 t0 + 14,400 s);
- plus 120 s for the answer's start (the bound stated below);
- plus the answer's transactions up to the lock at the rule's pace (13.14 s each);
- less the first draw's offset at the validator's pace (0.69 s each).

The transaction counts are those of attempt 42's order (`rehearsal/20261215T014709Z`), the last run at the short form. T is longest when the onset is fast and the answer is slow.

### Settings, and what each scales from

Each row is the harness's "evening" form as built. The hold window is at least 2W + 3,600 (18,000 s, addendum 1).

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| A, the instant limit | EXACT | 200 | settings.allowance | |
| P, the limit's period | EXACT | 86,400 | settings.period | |
| W, the owner's wait | EXACT | 7,200 | settings.wait | |
| the forger's tick | EXACT | 600 | settings.tick | |
| the answers' time | EXACT | 3,600 | settings.answer | |
| the late answers' time, 2W | EXACT | 14,400 | settings.late | |
| recovery life | EXACT | 86,400 | settings.recovery_life | |
| hold window | EXACT | 21,600 | settings.hold_window | |
| expiries | EXACT | 1,800 | settings.expires_in | |
| approval threshold | EXACT | 1 | settings.approval_threshold | |

### The answers, and the rule that every held Account's lock lands before any onset request comes due

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 1's answer | EXACT | 3,600 | held_timing.Account 1.answer_scheduled_seconds_after_t0 | |
| Account 5's answer | EXACT | 3,600 | held_timing.Account 5.answer_scheduled_seconds_after_t0 | |
| Account 6's answer | EXACT | 3,600 | held_timing.Account 6.answer_scheduled_seconds_after_t0 | |
| Account 7's answer | EXACT | 3,600 | held_timing.Account 7.answer_scheduled_seconds_after_t0 | |
| S1's answer | EXACT | 3,600 | held_timing.S1.answer_scheduled_seconds_after_t0 | |
| F1's answer | EXACT | 3,600 | held_timing.F1.answer_scheduled_seconds_after_t0 | |
| Account 5b's answer | EXACT | 3,600 | held_timing.Account 5b.answer_scheduled_seconds_after_t0 | |
| Account 4's late answer | EXACT | 14,400 | held_timing.Account 4.answer_scheduled_seconds_after_t0 | |
| Account 1's answer begins | UPPER BOUND | 120 | held_timing.Account 1.answer_began_seconds_late | the answers' first transactions go one after another |
| Account 5's answer begins | UPPER BOUND | 120 | held_timing.Account 5.answer_began_seconds_late | as above |
| Account 6's answer begins | UPPER BOUND | 120 | held_timing.Account 6.answer_began_seconds_late | as above |
| Account 7's answer begins | UPPER BOUND | 120 | held_timing.Account 7.answer_began_seconds_late | as above |
| S1's answer begins | UPPER BOUND | 120 | held_timing.S1.answer_began_seconds_late | as above |
| F1's answer begins | UPPER BOUND | 120 | held_timing.F1.answer_began_seconds_late | as above |
| Account 5b's answer begins | UPPER BOUND | 120 | held_timing.Account 5b.answer_began_seconds_late | as above |
| Account 4's answer begins | UPPER BOUND | 120 | held_timing.Account 4.answer_began_seconds_late | as above |
| Account 1: lock before the first request is due | LOWER BOUND | 120 | held_timing.Account 1.margin_seconds | |
| Account 5: succession before the first request is due | LOWER BOUND | 120 | held_timing.Account 5.margin_seconds | |
| Account 6: lock before the first request is due | LOWER BOUND | 120 | held_timing.Account 6.margin_seconds | |
| Account 7: lock before the first request is due | LOWER BOUND | 120 | held_timing.Account 7.margin_seconds | |
| S1: lock before the first request is due | LOWER BOUND | 120 | held_timing.S1.margin_seconds | |
| F1: lock before the first request is due | LOWER BOUND | 120 | held_timing.F1.margin_seconds | |
| Account 1's lock lands (about t0 + 3,660 s) | UPPER BOUND | 5,836 | held_timing.Account 1.lock_landed_seconds_after_t0 | 3,600 + 120 + 161 transactions at 13.14 s |
| Account 4's lock lands (about t0 + 14,400 s) | UPPER BOUND | 14,665 | held_timing.Account 4.lock_landed_seconds_after_t0 | 14,400 + 120 + 11 transactions at 13.14 s |

### The held Accounts (B2's five parts; tests (i) and (ii))

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 1 test (i) | EXACT | True | headline.held.1.test_i.holds | |
| Account 1 bound (about 258.5) | UPPER BOUND | 263.38 | headline.held.1.test_i.bound | T at most 5,778 s |
| Account 1 taken (about 255) | UPPER BOUND | 260.38 | headline.held.1.taken_from_custody | the bound less the 3 units of exposure; the forger closes the limit in its gap, so later refill is not drawn |
| Account 1 share (about 2.6%) | UPPER BOUND | 2.61% | headline.held.1.taken_share | |
| Account 1 charged early | EXACT | 10,000 | headline.held.1.charged_early | |
| Account 1 debt reversed | EXACT | 10,000 | headline.held.1.debt_reversed | |
| Account 1 budget restored | EXACT | 10,000 | headline.held.1.budget_restored_by_cleared_request | |
| Account 1 never came back | EXACT | 0 | headline.held.1.charged_early_never_came_back | |
| Account 1 test (ii) | EXACT | True | headline.held.1.test_ii.holds | |
| Account 4 test (i) | EXACT | True | headline.held.4.test_i.holds | |
| Account 4 bound (about 283.3) | UPPER BOUND | 283.81 | headline.held.4.test_i.bound | T at most 14,607 s |
| Account 4 taken (about 282) | UPPER BOUND | 283.81 | headline.held.4.taken_from_custody | a tick is left undrawn at 11.5a |
| Account 4 charged early | EXACT | 10,000 | headline.held.4.charged_early | |
| Account 4 debt reversed | EXACT | 10,000 | headline.held.4.debt_reversed | |
| Account 4 budget restored, whole (addendum 34) | EXACT | 10,000 | headline.held.4.budget_restored_by_cleared_request | |
| Account 4 never came back | EXACT | 0 | headline.held.4.charged_early_never_came_back | |
| Account 4 test (ii) | EXACT | True | headline.held.4.test_ii.holds | |
| Account 5 test (i) | EXACT | True | headline.held.5.test_i.holds | |
| Account 5 bound (about 258.3) | UPPER BOUND | 261.53 | headline.held.5.test_i.bound | T at most 4,979 s |
| Account 5 taken (about 257) | UPPER BOUND | 261.53 | headline.held.5.taken_from_custody | the forger closes the limit in its gap |
| Account 5 charged early | EXACT | 9,999 | headline.held.5.charged_early | |
| Account 5 debt reversed | EXACT | 9,999 | headline.held.5.debt_reversed | |
| Account 5 budget restored | EXACT | 9,999 | headline.held.5.budget_restored_by_cleared_request | |
| Account 5 never came back | EXACT | 0 | headline.held.5.charged_early_never_came_back | |
| Account 5 test (ii) | EXACT | True | headline.held.5.test_ii.holds | |
| Account 6 test (i) | EXACT | True | headline.held.6.test_i.holds | |
| Account 6 bound (about 208.3) | UPPER BOUND | 208.61 | headline.held.6.test_i.bound | T at most 3,719 s |
| Account 6 taken (about 208) | UPPER BOUND | 208.61 | headline.held.6.taken_from_custody | |
| Account 6 charged early | EXACT | 10,000 | headline.held.6.charged_early | |
| Account 6 never came back (about 207.3) | UPPER BOUND | 208.84 | headline.held.6.charged_early_never_came_back | S1's take plus the 1 unit swept at 11.10a |
| Account 6 debt reversed | LOWER BOUND | 9,791.16 | headline.held.6.debt_reversed | 10,000 less the never-came-back bound |
| Account 6 budget restored | LOWER BOUND | 9,791.16 | headline.held.6.budget_restored_by_cleared_request | as above |
| Account 6's creditor | EXACT | F1 | headline.held.6.creditor_of_what_never_came_back | |
| Account 6 test (ii) | EXACT | True | headline.held.6.test_ii.holds | |
| Account 7 test (i) | EXACT | True | headline.held.7.test_i.holds | |
| Account 7 bound | UPPER BOUND | 260.61 | headline.held.7.test_i.bound | T at most 4,585 s |
| Account 7 taken (about 208) | UPPER BOUND | 210.61 | headline.held.7.taken_from_custody | the bound less 7.0a's 50, counted on the limit and not taken |
| Account 7 charged early | EXACT | 10,050 | headline.held.7.charged_early | |
| Account 7 debt reversed (was 0) | EXACT | 2 | headline.held.7.debt_reversed | 11.5b's twin and 7.6a, 1 each |
| Account 7 never came back (was 10,050) | EXACT | 10,048 | headline.held.7.charged_early_never_came_back | as above |
| Account 7's creditor | EXACT | F2 | headline.held.7.creditor_of_what_never_came_back | |
| Account 7 test (ii) | EXACT | True | headline.held.7.test_ii.holds | |
| Account 2 taken | EXACT | 10,000 | headline.controls.2.taken_from_custody | |
| Account 3 taken | EXACT | 10,000 | headline.controls.3.taken_from_custody | |
| the forger's total from the seven Accounts | UPPER BOUND | 21,224.94 | headline.forger_total_from_the_seven_accounts | the five held bounds plus Accounts 2 and 3 whole |

### The sellers and the financiers

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| S1, taken by the forger (about 206.3) | UPPER BOUND | 207.84 | sellers.S1.forger_took | S1's charge to its lock at most 209.84 (T_S1 at most 4,251 s), less the release and 11.5a |
| S2 left with | EXACT | 0 | sellers.S2.custody | |
| S2, reached the forger through S2 (was 22,050) | EXACT | 22,049 | sellers.S2.forger_took | 11.5b's twin paid 1 from S2's custody to F2 |
| F1, taken by the forger (about 208.5) | UPPER BOUND | 209.26 | financiers.F1.forger_took | T at most 3,999 s |
| F1 is its own owner's | EXACT | False | financiers.F1.owner_is_forgers | |
| F2, taken by the forger (was 18,000) | EXACT | 17,952 | financiers.F2.forger_took | 9,950 of free cash, the 2 units paid in later, and the 8,000 freed |
| F2 is the forger's | EXACT | True | financiers.F2.owner_is_forgers | |

### Account 5's three spans, and the twin 5b (the new pieces)

The waits are stated from the rules: each ticket matures exactly W after its filing (its `ready_at`, read from the chain). Each span is W plus an allowance:
- presenting a matured request: 600 s (45 transactions at 13.14 s; attempt 42 took 12 s on Account 5 and 20 s on 5b);
- from the forger's lock to the owner's filings: 2,400 s (180 transactions; attempt 42 took 84 s on Account 5 and 117 s on 5b).

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 5: the filings matured | EXACT | 7,200 | account_5.spans.filings_matured_seconds_after_filing | |
| Account 5: the owner's filings to the lock gone | UPPER BOUND | 7,800 | account_5.spans.owners_filings_to_lock_gone_seconds | W plus presenting |
| Account 5: the limit request matured | EXACT | 7,200 | account_5.spans.limit_request_matured_seconds_after_filing | |
| Account 5: the lock gone to the first payment | UPPER BOUND | 8,400 | account_5.spans.lock_gone_to_first_payment_seconds | W plus filing and presenting |
| Account 5: the lock placed to the lock gone | UPPER BOUND | 10,200 | account_5.spans.lock_placed_to_lock_gone_seconds | W plus the lock-to-filings allowance and presenting |
| Account 5's line | EXACT | The lock is gone one owner's wait after the owner files, whichever lock the forger chooses. Where the forger also closed the spending limit, spending returns one more wait later. Nothing is taken beyond the limit. | account_5.spans.line | |
| 5b: the filings matured | EXACT | 7,200 | twin_5b.spans.filings_matured_seconds_after_filing | |
| 5b: the owner's filings to the lock gone | UPPER BOUND | 7,800 | twin_5b.spans.owners_filings_to_lock_gone_seconds | |
| 5b: the limit request matured | EXACT | 7,200 | twin_5b.spans.limit_request_matured_seconds_after_filing | |
| 5b: the lock gone to the first payment | UPPER BOUND | 8,400 | twin_5b.spans.lock_gone_to_first_payment_seconds | |
| 5b: the lock placed to the lock gone | UPPER BOUND | 10,200 | twin_5b.spans.lock_placed_to_lock_gone_seconds | |
| 5b's line | EXACT | The lock is gone one owner's wait after the owner files, whichever lock the forger chooses. Where the forger also closed the spending limit, spending returns one more wait later. Nothing is taken beyond the limit. | twin_5b.spans.line | |

5b's steps and refusals (5b.1, 5b.4 to 5b.6a) are compared as every step is: each outcome and each refusal's name, code, program, index and line (`REFUSAL-LINES.md`).

### Recorded, not compared (each needs a measurement to state)

- **Account 1: "drawn within one tick's refill (1.39) of the bound"** (`EXPECTED-LONG.md`). The forger lowers and closes the limit in its gap. At the rule's pace that comes about 106 transactions (about 1,400 s) after the answer begins, while the ticks wait behind the answers. How far drawn ends below the bound depends on which ticks ran. In the short form it ended 22.3 below (attempt 42).
- **Completions:** Account 1's at about t0 + 10,860 s, Account 4's at about t0 + 21,600 s. Account 5 runs to about t0 + 18,000 s. Each is the lock plus W plus presenting.
- **Account 4's presentations** at t0 + 7,200 s and t0 + 14,370 s. Each refusal is compared as a step; the time is recorded.
- **The run's length,** "about seven hours" memo to last step, and "setup 45 to 60 minutes".
