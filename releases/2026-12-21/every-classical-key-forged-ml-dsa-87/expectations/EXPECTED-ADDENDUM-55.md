# Expectations addendum 55: one node's own slot, the sixteen figures, the sweep-back, the stops, and the pause's price

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings after research's third read of `d54129ec` (findings 33 to 38). It changes no step, no outcome and no refusal row. Sixteen stated figures are now read from the chain; their names, kinds and stated values are unchanged. Nothing pushed is edited. **Every sentence below that could be lifted into public text is Branch's to word.** Source lines are from the frozen build `29b76ec9`, `programs/principal-registry/src/`.

## 1. "Never landed" rests on the answering node's own slot (finding 33)

Addendum 54 took "never landed" only from a host whose own block height was past the old blockhash's last valid height. A host is a URL, and a public URL answers from a pool of nodes. The height could come from a node that was caught up, and the status, one call later, from a pool-mate that lagged.

**Now:**
- **One status answer per host.** Each host's status of the old signature, with history, is one answer. It keeps the slot that answer was given at (its own `context.slot`).
- **A slot known to be past the last valid height (the mark)** comes from one `getEpochInfo` answer (at confirmed), which pairs a slot (`absoluteSlot`) with its block height (`blockHeight`). The mark is the smallest such slot whose height is past the last valid height.
- **"Never landed" is taken only from a status answer whose own slot is at or past the mark** and whose history has no such signature. An answer given at an earlier slot decides nothing, whatever height another node of the same URL reported.
- **Unchanged:**
  - a landing seen by any host is settled and never sent again;
  - with no verdict for the blockhash's life and the 10-minute window after it, the run stops; it never re-sends.

`test_reads.py` section 9 sets two nodes behind one URL: heights and epoch information come from a node that holds the landing, and statuses come from a pool-mate at height 900 for the first 40 s. On `d54129ec` the step would have been signed again. Now the landing is found once the pool-mate stops answering, and the step is not sent again. Section 8's cases are unchanged.

**Every pair of calls to one URL in the send and confirm path:**

| # | Pair | Now |
|---|---|---|
| 1 | Height, then status (the re-sign check) | One status answer, judged at its own slot; the mark from one `getEpochInfo` answer |
| 2 | The transport's `wait()`: height, then status with history | The read rule's `wait` judges "expired" only from one `getEpochInfo` answer. Its "not landed" is no verdict: the re-sign check above gives the verdict |
| 3 | Blockhash, then send (and the simulation of an expected refusal) | The send and the simulation carry the blockhash answer's own slot as `minContextSlot`. A pool-mate that has not reached that slot answers -32016, which is retried; it no longer answers "blockhash not found" |
| 4 | A resumed run's pending step: status, then height | The height is now one `getEpochInfo` answer; the verdict is the check above |
| 5 | Account reads after a landing | Already one answer each, carrying `minContextSlot` set to the last landed slot; a node behind it answers -32016 and is retried. No change |
| 6 | Reading a landed transaction back (`getTransaction`) | One answer; an empty one is asked again, on the next host every 20 tries, for 10 minutes. No change |
| 7 | The clock reads (a block, then its parent) | Each answer is about a named slot and stands alone; an empty one moves to the next host. No change |

## 2. The sweep-back and D1's funding (finding 35)

Both now decide a transfer as the run's own steps are decided:
- **Landed** if any host shows it.
- **Never landed** only from a status answer at its own slot past the transfer's own last valid height. That height is taken from the same `getLatestBlockhash` answer that gave the blockhash.
- **Otherwise asked again,** for the blockhash's life and the 10-minute window. After that the outcome is recorded as undecided, never as "not confirmed".

Each send carries its blockhash answer's slot as `minContextSlot`. The outcomes recorded are "landed", "refused: …", "never landed" and "undecided: …". The person who funds D1 reads "undecided" as "read D1's balance before sending again".

## 3. The sixteen figures, and addendum 53's sentence (finding 34)

Addendum 53 says every stated figure is a chain read that the attempt line counts. For 16 of the 114 that was not true: they rested on amounts the driver wrote into steps it saw land. Each is now read from the chain, as a counted figure read, NOT READ by name if the read fails:

| Figures | Now read from |
|---|---|
| Charged early, Accounts 1, 4, 5, 6 and 7 (5) | Each reported run's `FundedRun` record: the principal it originated. It is read right after the report and its collection land, while the record exists (corrections close some runs before the end). It is the record the summary reads, at the end, for what is still owed |
| Test (ii), the same five (5) | Charged early as above, against O. O is the cap of each accepted order, from that order's `Reservation` record, read at the onset before any order closes. The order accepted after the onset (Account 7's K6) is read right after it is accepted |
| Budget restored, Accounts 1, 4, 5 and 6 (4) | The run's own two transactions for each restore, read back from the chain by their signatures. The amount comes from the restoring request's own `ProtectedActionProposed` event, and it is counted only where the restoring transaction landed using that ticket (`ProtectedActionUsed`) |
| Account 9's payment at setup, and N9's payment, each "landed with two post-quantum approvals" (2) | The run's own transactions, read back by their signatures. The presenting transaction landed without error, using a ticket whose clearing transaction landed and carries a `ProtectedActionCleared` event with at least two post-quantum votes |

**Addendum 53's first sentence, corrected:** "Every stated figure is one of:
- a chain read that the attempt line counts;
- a block time or a landing's own event, counted as a clock read;
- the amount of a transaction the run itself sent and saw land (the forger's takes and draws, and R in test (i)), each Account's anchored by a counted chain read: its custody at the onset less its custody at the end must equal the take plus the other payments out."

Addendum 53's section 5 table is corrected to match. These rows now carry the reads above, not "no read":
- charged early;
- test (ii);
- budget restored;
- Account 9's payments landed.

## 4. The stops addendum 52 left unnamed, and two costs (finding 37)

Addendum 52 says a stop before the last step is left only for an outage of every host lasting more than 10 minutes, or for a refused outcome. As a list of every stop, it leaves out three:
1. **A step expected to be refused whose simulation would land.** It is not sent, and the run stops ("REFUSAL WOULD NOT REFUSE").
2. **A transaction that does not land within 10 minutes of re-signing.** The last signature first gets its verdict, and the run stops only if it never landed.
3. **The re-sign check's own stop.** No answer at a slot past the last valid height can be had within the blockhash's life and the 10-minute window.

The rule as built has two costs. Neither is a fault:
- **A permanent error answer now takes up to 10 minutes to stop the run**, where it stopped at once. An example is a malformed request.
- **A node's "blockhash not found" at preflight now costs up to a blockhash's life before the re-sign**, where it cost one second, because the old signature first gets its verdict. An answer's start is a stated figure bounded at 120 s late. Section 1's `minContextSlot` makes this answer rare: a node that has not seen the blockhash's slot now answers -32016 and is retried.

## 5. The price of the pause, and what removes a stolen key (finding 36)

**Corrected.** Addendum 50 §3 ends: "That is part of the price of the zero." The pause's cost does not come from the zero limit. It comes from the pause threshold of 1, and from the classical end date being in force under a classical owner key. On an Account with a limit of 200 and the same date, the same stolen key would do the same.

**In the owner's favour, from the source.** The two remaining post-quantum guardians can lift the stolen key's pause by their unlock (`protector_ix.rs:876-882`). With the owner's passkey presenting it (`recovery.rs:505-507`), they can also clear at once a list change that removes the stolen key (`recovery.rs:491-495`). That list change lands only while the Account is not locked (`recovery.rs:508`).

**Not in one transaction.** A transaction can carry only one target that needs post-quantum approvals, and the unlock and the list change are two such targets:
- The approval envelope (`passkey.rs:446-476`) requires every instruction before such a target to be an approval pair naming that same target.
- Each key may approve once in that envelope.

So the guardians send the unlock first, then the list change. Between the two, the stolen key can pause the Account again:
- it takes nothing (§3 of addendum 50 stands);
- the list change is then refused `ProtectorLocked` (`recovery.rs:508`);
- the guardians unlock and try again.

Each round costs the guardians two transactions and the stolen key one. No sentence of the record says the stolen key can be removed in one transaction.

## 6. The leak check (finding 38)

The check that a release, or a run's record, carries no private value is exact:
- private values match only as whole hex or base64 values;
- labels and private file names match only as exact, case-sensitive strings;
- the three method words are counted case-sensitively, at a word boundary.

Every hit is reported with its file and its context. A chance spelling of a word inside a signature or an address is reported beside the scan, as what it is, and never as a hit. The check itself names the private labels, so it is not released.

## 7. No change

Research's third read agrees that addendum 50 is right: Accounts 1 and 7, S1 and F1 get their date at the answer, t0 + 3,600 s (finding 13's correction, withdrawn by the reviewer).
