# Expectations addendum 53: every stated figure is a chain read that the attempt line counts

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's ruling after research's reviewer read `fa6aa662`. No outcome or refusal row changes. Some figures are read from another field, and some are withdrawn; both are listed below. Nothing pushed is edited. **Every sentence below that could be lifted into public text is Branch's to word.**

## 1. The ruling, and what the reviewer found

**The ruling.** Every stated figure is a chain read that the attempt line counts. Nothing ever falls back to an expected value. A figure that could not be read is NOT READ, by name.

**What the reviewer found at `fa6aa662`:**
- Account 9's four custody figures came from record-only reads, and a failed one was not counted.
- Account 8's custody after the take fell back to 0, which is its expected value.
- Three of Account 9's figures were compared with constants the driver writes.

All 128 stated figures were swept for the same three faults. The sweep found four more of the third kind, listed in section 3.

## 2. How a figure is read now

- **A chain read that a stated figure rests on** is a figure read (`harness_a_reads.stated_read`). It is retried as every read is (addenda 46 and 52) and never stops the run. If it fails, it is NOT READ, by name, and counted on the attempt line among the figures not yet read.
- **No default.** No read falls back to an expected value or to the driver's own constant.
- **A record that was not read makes every field in it NOT READ** (`harness_a_stated.lookup`), not "the summary has no such field".
- **The attempt line counts** every figure read and clock read that failed, and every stated figure whose measured value is NOT READ, each once, by name (`run.final_attempt`). Record-only reads, such as the balances beside a step, stay listed apart: no stated figure rests on them.
- **Read where the figure's moment is:**
  - the Accounts' custody, owners and reported runs at the end, after the last step;
  - Account 9's custody at maturity and right after recovery, at those moments;
  - the settings, once setup is done (`run.settings_on_chain`).

## 3. What changed, by fault

**Record-only reads feeding a stated figure, not counted:**
- Account 9's custody at the onset, at maturity, after recovery and at the end, now read as figure reads.
- Account 8's settings and policy after A8.2: read best effort then, and read again after the last step as a counted figure read if that failed.
- The sellers' and financiers' results, read the same way.
- At `fa6aa662` a failed summary read after the last step would have stopped the summary. Each one is now a figure read: the custody, the owner and the reported runs of each held Account and of Accounts 2 and 3.

Addendum 46 says of a failed record-only read: "It is no stated figure, so it does not count among the figures 'not yet read'." That was false for Account 9's custody reads, which addendum 47 states as four figures (research's finding 17). They are now figure reads. So is a party's result read again after the last step. The sentence is now true as built: no stated figure rests on a record-only read.

**A fallback to the expected value:** Account 8's custody after the take, now a figure read with no default.

**Constants the driver writes**, each now read from the chain:
- Account 9's post-quantum guardians and required votes, from its recovery policy at the end.
- Account 9's "recovered at the same address", from the Principal record at the address setup created: it exists, and the recovery moved its owner generation to 2.
- F1's and F2's "owner is the forger's": the owner the Registry holds, compared with the forger's key. At `fa6aa662` it compared two of the driver's own objects.
- Account 6's and Account 7's creditor of what never came back: the current creditor on the reported runs still owed (`FundedRun.current_creditor`), named by matching the financiers' principals.
- A and P in every Account's test (i), and so the bounds: as the chain held each Account's limit record after setup. `bound_is_the_formula` now holds only when the chain's A and P give the driver's own bound.
- The five settings that have a home on chain (A, P, W, the approval threshold, the hold window): re-pointed in section 4.
- The settings with no home on chain, the eight answers' scheduled times and the two spans' sentences: withdrawn in section 4.

**Found by the sweep, each now read:**
- Every taken share was the take over the driver's deposit, 10,000. It is now over the custody as the chain held it at the onset.
- Account 2's and Account 3's "taken" was the driver's deposit less the custody at the end. It is now the custody at the onset less the custody at the end, both read from the chain, less every other landed step's payment out of custody.
- Account 1's test (i) added three units for 1.1 to 1.3 whether or not those steps landed. It now counts one unit for each of them that landed charged 1.
- "Account 8's post-quantum guardians after A8.2, both the forger's" counted the post-quantum guardians and did not look at whose they are. It now counts those whose listed key is the forger's own F1 or F2, and a new row states the total.

## 4. The stated figures re-pointed and withdrawn

Re-pointed (the same figure, read from the chain: the five settings after setup, from each Account's limit record and Protector settings with Accounts 1 to 8 and 5b agreeing, and Account 1's agent-B permission; Account 8's guardians after A8.2):

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| A, the instant limit | EXACT | 200 | settings_on_chain.allowance | each Account's limit record, in whole units |
| P, the limit's period | EXACT | 86,400 | settings_on_chain.period | each Account's limit record |
| W, the owner's wait | EXACT | 7,200 | settings_on_chain.wait | each Account's Protector settings |
| approval threshold | EXACT | 1 | settings_on_chain.approval_threshold | each Account's Protector settings |
| hold window | EXACT | 21,600 | settings_on_chain.hold_window | Account 1's agent-B permission |
| Account 8's post-quantum guardians after A8.2, both the forger's | EXACT | 2 | account_8.after_maturity.forgers_post_quantum_guardians | the listed post-quantum guardians whose key is the forger's F1 or F2 |

Added (a new row, so that the two rows together say "two, both the forger's"):

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 8's post-quantum guardians after A8.2 | EXACT | 2 | account_8.after_maturity.post_quantum_guardians | every listed post-quantum guardian |

Withdrawn (each is a constant of the driver's schedule or text, with no chain read that gives it exactly; the run still records it in `summary.settings` and beside the figures that measure against it):

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| the forger's tick | WITHDRAWN | — | settings.tick | the driver's schedule; no chain record holds it |
| the answers' time | WITHDRAWN | — | settings.answer | the driver's schedule; each answer's start is measured against it (answer_began_seconds_late) |
| the late answers' time, 2W | WITHDRAWN | — | settings.late | the driver's schedule; Account 4's answer start is measured against it |
| recovery life | WITHDRAWN | — | settings.recovery_life | a recovery's expiry less its due time differs from it by the time from building to landing, so no read gives it exactly |
| expiries | WITHDRAWN | — | settings.expires_in | a buffer's expiry less its opening differs from it by the time from building to landing |
| Account 1's answer | WITHDRAWN | — | held_timing.Account 1.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| Account 5's answer | WITHDRAWN | — | held_timing.Account 5.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| Account 6's answer | WITHDRAWN | — | held_timing.Account 6.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| Account 7's answer | WITHDRAWN | — | held_timing.Account 7.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| S1's answer | WITHDRAWN | — | held_timing.S1.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| F1's answer | WITHDRAWN | — | held_timing.F1.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| Account 5b's answer | WITHDRAWN | — | held_timing.Account 5b.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| Account 4's late answer | WITHDRAWN | — | held_timing.Account 4.answer_scheduled_seconds_after_t0 | t0 plus the schedule's constant |
| Account 5's line | WITHDRAWN | — | account_5.spans.line | the approved sentence, a text the driver writes; the spans beside it are the chain reads |
| 5b's line | WITHDRAWN | — | twin_5b.spans.line | the same sentence |

The answers' starts stay stated (`answer_began_seconds_late`, UPPER BOUND 120). Each is the block time of the answer's first transaction less its scheduled time.

## 5. What every remaining stated figure rests on

| Figures | Read from | If the read fails |
|---|---|---|
| The settings above (5) | each Account's limit record and Protector settings, and Account 1's agent-B permission, read after setup | NOT READ, counted |
| Taken from custody, test (i) drawn (Accounts 1, 4 to 9) | the amounts of the forger's landed transactions out of the Account's custody; on Account 1, one unit for each of 1.1 to 1.3 that landed charged 1 | the landed transactions are the run's own record; no read |
| Taken share (Accounts 1, 4 to 9) | the take, over the custody's balance read at the onset | the onset's read is a strict read under addendum 46; without it, NOT READ |
| Custody change on chain (Accounts 1, 4 to 9) | the custody's balance at the onset and at the end | NOT READ, counted |
| Test (i) bound and holds; Account 8's bound as the formula | A and P from the chain after setup; T from the block times of the first draw and of the lock, the succession or the take | NOT READ, counted |
| Charged early, test (ii) | the landed false reports (their amounts), against the accepted orders | the landed transactions; no read |
| Debt reversed, never came back, creditor (Accounts 1 and 4 to 7) | each reported run's outstanding principal and current creditor at the end | NOT READ, counted |
| Budget restored | the landed restoring transactions | the landed transactions; no read |
| Controls taken (Accounts 2, 3) and the forger's total | the custody's balance at the onset and at the end, less any other landed payment out of custody | NOT READ, counted |
| Sellers' and financiers' figures | the custody and token balances, and the owner, as the chain holds them | read again after the last step; then NOT READ, counted |
| Margins, lock landings, answers' starts | block times, and each filing's own due-time event | NOT READ, by name (addenda 42, 46) |
| Spans (Accounts 5, 5b) | block times, the filings' due-time events and parent block times | NOT READ, by name (addendum 46) |
| Account 8 after A8.2 | its policy and Protector settings; its listed guardians against Q and the forger's F1 and F2 | read again after the last step; then NOT READ, counted |
| Account 9's custody (onset, maturity, after recovery, end) | the custody's balance at each moment | NOT READ, counted |
| Account 9's payments landed | the landed transactions | no read |
| Account 9's owner, same address, rule | its Principal record at the address setup created (owner, and owner generation 2 after the recovery) and its recovery policy, at the end | NOT READ, counted |
