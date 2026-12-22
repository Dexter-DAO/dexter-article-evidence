# Expectations addendum 24: F2's free cash is swept before F.3 and F.4, and the defenders answer on time

HARNESS A, Wed Dec 9, 2026. Written before attempt 20 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 23. It applies to the files at `ad457a10`, none of which is changed. No expectation of a refusal changes.

## 1. Two rules of addendum 21 collided at F.3: the forger sweeps what S2's corrections paid F2

Attempt 19 (`rehearsal/20261210T041523Z`, frozen build `29b76ec9`, addenda 1 to 23) read F2's free cash at 1.000000 just before F.3. So it stopped, as addendum 21 (b) requires, and sent nothing. That unit is the 11.5b twin's (addendum 21 (d)): S2 funded a 1-unit correction of Account 7's run, and the correction paid the run's creditor, F2, so the unit became F2's free cash. 7.6a later pays F2 one more unit the same way.

The precondition stays exactly as written (F2's free cash reads 0 just before each ask). New steps make it hold:
- **F.2b (new), just before F.3.** The forger, as F2's forged owner, takes the free cash S2's corrections paid in, by F.2's route: a request, F2's forged guardian's clearance (approval threshold 1, no rule), then the withdrawal. Each lands. The record names the units and their source, the 11.5b twin. F2's free cash then reads 0, and F.3 asks for one unit of the backing: refused `FundingCashShortfall` 6033.
- **F.4b (new), just before F.4's ask.** The same for 7.6a's unit, and for any other unit S2's corrections paid F2 since F.2b: lands. F2's free cash reads 0, and F.4 asks as F2's new owner: refused `FundingCashShortfall` 6033.
- **Figures.** These units moved from S2 to F2 and back to the forger, which held both. The forger's total does not change, and the record says so.

## 2. The defenders' answers are sent at their scheduled times

Attempt 19 showed the cooperative scheduler still sending forger steps on Accounts 2, 3, 4 and 7 and on S1 and F1 at t0 + 150 s, when the true guardians of Accounts 1 and 6, S1 and F1, and Account 5's owner were due to begin. A late answer on Account 1 lengthens T in the bound. Past the first maturity of the forger's waiting requests (about t0 + 300 s plus their filing time), it would turn the held Account into Account 3.

So the driver gives each defender's answer priority at its scheduled time. The forger's remaining onset steps on other parties wait until that answer's transactions have gone. The record gives each answer's scheduled time and the block time of its first transaction.

The expectations are unchanged:
- **Account 1:** its quorum lock (1.19) lands before the first of the forger's waiting requests on Account 1 comes due. If it does not, the run stops there, and the record shows why.
- **The bound:** every Account's figures are recomputed from block times with the actual T, as before.
