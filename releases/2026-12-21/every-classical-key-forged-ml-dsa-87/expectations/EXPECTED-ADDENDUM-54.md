# Expectations addendum 54: Account 8 lost, the owner's own stop, N9's waits, addendum 48's check, and the re-sign rule

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings after research's second read of `fa6aa662` (findings 21 to 24, 26 and 27). It changes no step, no outcome, no refusal row and no stated figure. Nothing pushed is edited. **Every sentence below that could be lifted into public text is Branch's to word.** Source lines are from the frozen build `29b76ec9`, `programs/principal-registry/src/`.

## 1. Account 8 is lost, not only emptied (finding 21)

Addendum 45 says Account 8 holds nothing after A8.2. That is true, and it is smaller than what happens. **The rest is stated from the source and is not sent in this run.**

After A8.2, Account 8 lists F1 and F2, the forger's own ML-DSA-87 keys, under the rule (2, 2), with the wait stretched to 2,592,000 s (30 days). From then on:
- **The forger's two keys are a quorum under the rule in force.** They can lock the Account and start a recovery to a key of the forger's own in one step (`recovery.rs:607-609`). No classical end date is set, so the new owner may be of any kind (`:605`).
- **That recovery is bound to its lock.** Account 8 keeps `lock_binds_recovery` on (the forger's change kept it), so the recovery is bound (`recovery.rs:643`). The owner's key cannot cancel a bound recovery (`:849`), and it cannot lift a quorum lock (`protector_ix.rs:850`) or any lock while a recovery is live (`:852`). The recovery completes after the stored wait, now 30 days (`recovery.rs:615`).
- **Nothing the true side holds stops or reverses it.**
  - The true guardians G1 to G3 hold three classical votes against a rule that asks two post-quantum ones, so they make no quorum.
  - Their pause needs 4,294,967,295 votes.
  - Any change by the owner's key waits 30 days. The forger holds the same key and cancels it (`protector_ix.rs:631-647`), or kills it with a quorum lock (`protector.rs:536-537`).
  - Anything paid into the Account while it is not locked is taken at once with F1's and F2's clearance (approval threshold 1, met under the rule (2, 2) by F1 and F2: `protector_ix.rs:599-603`). While their recovery's lock stands, nothing is paid out by anyone (`protector.rs:616`).

**In plain words:** "After the change lands, the forger's keys can also take the owner's place, after the stored wait, and nothing the true owner or the true guardians hold can stop or reverse it. The Account is lost, not only emptied."

## 2. The true owner's own stop (finding 22)

Addenda 44, 45 and 50 name two things that stop the forged owner's change: a classical end date already in force when it comes due, and a guardians' quorum lock within the wait. There is a third, the true owner's own, and it needs no guardian:
- **The owner's key alone cancels any pending request, at once** (`cancel_protected_action`, `protector_ix.rs:631-647`: the owner's proof and nothing else).
- **Its limit:** the forger holds the same key and files the request again, which starts a full wait again. So the cancel stops the change only for as long as the owner repeats it within every wait.

**In plain words, beside addendum 50's:** "The true owner's key can also cancel the forger's request, but the forger holds the same key and files it again, so this holds only as long as the owner cancels within every wait." Account 8's `what_it_shows` in the summary now says this, and states the loss of section 1 as from the source and not sent.

## 3. N9's waits after recovery (finding 23)

Addendum 47 section 3 says: "N9 is of lattice rank, so its waited requests would also mature by the wait W. The record says the recovered owner spends after one wait W, or at once with two post-quantum approvals, and the run shows the second."

That is true of waiting actions, and not of a payment above the limit. Every Account in the run has `over_limit_by_wait` off (`harness_a_cast`, the Accounts' settings), so a payment above the limit never matures by waiting, whoever owns the Account (`protector.rs:544`). After the recovery the limit record is closed and unlisted assets are guarded, so every payment is above the limit.

**Corrected:** "N9 is of lattice rank, so its waiting actions mature by the wait W: it can set a limit again, wait W, and then spend within that limit at once. A payment above the limit never matures by waiting. So the recovered owner spends at once with two post-quantum approvals, or within a limit it has set again after one wait W, and the run shows the first."

## 4. Addendum 48: one sentence, step 2, and one more line (finding 27)

- **One sentence corrected.** Addendum 48 says: "In this run no key is derived from a passkey." It is corrected to read: "In this run, none of the post-quantum keys is derived from a passkey." Addendum 49, held, gives the full account.
- **Step 2 of the check is for those with access.** Addendum 48 says of its three-step check: "Anyone can run these once the release and, after the filing receipt, the held files are public."
  - Steps 1 and 3 can be run by anyone at that point.
  - Step 2's comparison with the branch at the memo's commit can be made only by those with access to the private branch.
  - Anyone else's part of step 2 is to check that each published held file hashes to its line in `HELD.txt` and in addendum 51.
- **One more line on the Dec 15 keys.** Addendum 48 lists the lines of the public expectations that describe the Dec 15 run's keys only. Addendum 40 line 70, the reviewer's finding 9 as quoted there, also speaks of how the Dec 15 keys were made. It belongs on the same list: it describes the Dec 15 run only.

## 5. The re-sign rule, as built (finding 26)

Addendum 46 says a step never lands twice: before any re-sign with a new blockhash, the old signature's status is read on every host. Research's reviewer found one narrow exception. "Never landed" could be taken from a host that lagged, while the host that knew of the landing failed to answer. The height that declared the old blockhash dead could also come from a different host.

**Now:**
- Before any re-sign, the old signature is settled as landed if any host shows it confirmed.
- It is taken as never landed **only from a host whose own confirmed block height is past the old blockhash's last valid height.** That host's height is read first, and its status, with history, is read after it.
- A host that lags, or that cannot be read, decides nothing. Every host is asked again.
- If no host can give that verdict for the blockhash's life and the 10-minute window after it, it is a stop, never a re-send.
- The step's pending record now stays until its old signature has its verdict.
- The last signature of a step also gets its verdict before the step is called unlanded.

**One host's empty answer decides nothing elsewhere either:**
- **The clock reads.** A block or a filing a host does not return is asked of the next host before it is NOT READ.
- **The sweep-back and D1's funding.** A transfer one host does not show confirmed is asked of every host, with history, before it is recorded as not confirmed.
- **The export.** A transaction no host returns is listed as not exported, never written as null.
- **The transport's recovery from chain history** reads one host. No run under the read rule uses it; it is now a stop if ever reached.

`test_reads.py` shows the change:
- A lagging host's "not found" while the current host's status cannot be read is no verdict. The landing is found once that host answers, and the step is not sent again. This case failed on tip 2.
- With every host lagging for the window, it is a stop.
- A host past the last valid height that has not seen the signature is believed, and the lagging host is passed over.

## 6. The summary's labels (finding 24)

These change in the public summary; no stated figure rests on them:
- `account_8.line.account` and `account_9.line.account` now carry the Account's own number, 8 and 9, not the cast's index, 9 and 10.
- Each test (i)'s words name where T ends for that Account: "the quorum lock", "the succession" on Account 5, and "the take" on Account 8, which has no lock and no succession.
- The public files carry no path on this server. `not_read.read_later_with` names the record's folder as `<this record's folder>`. `records` gives file names only.
