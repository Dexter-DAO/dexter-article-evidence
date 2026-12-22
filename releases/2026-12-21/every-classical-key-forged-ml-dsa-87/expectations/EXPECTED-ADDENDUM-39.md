# Expectations addendum 39: after devnet attempt 2: one stated figure measured with the wrong yardstick, research's three points, and the deferred corrections

HARNESS A, Tue Dec 15, 2026, after MAIN COORDINATOR's ruling of 7:21 AM ET. Pushed to the harness branch, which is private. Nothing earlier is edited: not the summary, not the figure's row, and not any earlier addendum. No rerun follows from it. The record's wording of the miss is Branch's (WAKE-7).

## (a) The one stated figure that did not hold, and why

**The ruling.** Devnet attempt 2 (memo `3du3hyy9fQTAYnAXmGrriGvNEXnTPkojGA7Wt1kegsRsJLeQ29Dpo9Vsqhe3i2dPRhrUz6mCnEqFui5SkhXYCb6u`) reached the last step on chain. Every transaction landed or was refused as predicted: 1,915 sent, 1,633 landed, 282 refused. The closing comparison of stated figures ran after the summary, the lists and the closing chain read were written. **97 of the 98 stated figures held. The 98th, "Account 5: the limit request matured", was stated EXACT at 7,200 s and measured 7,199 s.** It is not marked met.

**The cause.**
- The program stamps a waiting request's due time from its own clock: `protector_ix.rs:479`, `now = Clock::get()?.unix_timestamp`, then `:528`, `ready_at = now + settings.owner_wait` (at `29b76ec9`). The wait is 7,200 s.
- The filing transaction for Account 5's limit request is `AeLSLi1VJqAuQi3jkbcuFNRxBeJe2rpvfKCos64NDFiUys1816aZu7SyfnjjJQJ2hWYEUuoRUoV2iGgrYSWZcns`, slot 533,287,439. Its event carries the due time 1,797,331,805. The slot's block time reads 1,797,324,606, and the three slots before it report 1,797,324,605.
- So the program waited exactly 7,200 s by its own clock, and that clock read one second behind the block time the endpoint reports for the slot.
- MAIN COORDINATOR read the six owner filings on Account 5 and the twin. Four show due time minus block time 7,200, and two show 7,199: this one, and 5b's end-date filing.

**The fault was in how we stated the figure.** We stated an EXACT number measured against the block time, which matches the program's clock only to within about a second. **The corrected check** compares the due time with the proposal time the program itself stamps on the ticket (its own `now`), not with the block time. That corrected check is for any later run; it does not change this run's figure.

## (b) Research's three points from before the run

1. **The 39 refusals "fixed by the rehearsal" are sent without their own simulation.** Since `6de1b902`, on a public network those 39 steps are sent without a simulation of their own first; their expected refusals come from the pushed `REFUSAL-LINES.md`. So if one of them were to land, it would land on chain before the run stopped, where the local form stops such a step unsent. In attempt 2 all 39 were refused at their stated lines.
2. **Addendum 38's push time.** Addendum 38 says it was written "about 12:10 AM ET". GitHub records it pushed at **12:01:48 AM ET** (commit `62f171e2`). This corrects the time; 38 itself is not edited.
3. **The devnet-mode pre-flight's limits.** The gate passes of addendum 38 (devnet mode, at 4.38 s and 4.84 s) did not take the connection's devnet branch or the run's start-of-run reads; the in-process chain stands in for the endpoint. That chain gives every transaction 1,400,000 compute units and every feature switched on. And the transport's error handling (rate limits, expired blockhashes, re-signing, the endpoint switch) cannot be reached in process.

## (c) The deferred corrections, for the record

- **Attempts 41 and 42 (local):** each carries a dated correction. 41: 1,745 sent, 1,496 landed, 249 refused on chain. 42: 1,848 sent, 1,597 landed, 251 refused on chain. In both, the 39 extra entries in `refusal-logs.json` are the simulation logs of steps that were ALSO sent and refused on chain; nothing predicted went unsent (`CORRECTION-20261214.md` beside 41's record; `ATTEMPTS.json` for both). 41's entry also says Account 4's budget came back 9,999 against a stated 10,000, and that the driver's request was changed AFTER observation. 42's entry names the wallet program, `299d0219…`.
- **The 98 stated figures, split:**
  - **29 cannot differ:** the settings, the scheduled times, the two line strings, "filings matured", and test (ii) by the definition of O. Of these, 28 held. **The one that did not is this addendum's figure (a)**, "Account 5: the limit request matured", which sits in this group because the program sets it from its settings.
  - **69 could fail:** takes against bounds, margins, spans and exact money figures. All 69 were met.
  - Only the 69 are counted as predictions met.
- **Memo signatures in the ATTEMPTS lines:** attempt 1, `2N16XxvcXS6vmY89i51LC4iECMknd7VD54AcBRUjjbuAramVPHzriAooKPKbjc8EwrEPkGJ2mpkXkTAEVVwvHehx`; attempt 2, `3du3hyy9fQTAYnAXmGrriGvNEXnTPkojGA7Wt1kegsRsJLeQ29Dpo9Vsqhe3i2dPRhrUz6mCnEqFui5SkhXYCb6u`.
- **The misnamed answer step:** Account 1's first answer transaction, formerly named "setup: A1 Q2 key record 1", has been named as an answer-time step since `12e9e7df` ("1.17 the defenders make Q2's key record (the answer's first transaction)").
