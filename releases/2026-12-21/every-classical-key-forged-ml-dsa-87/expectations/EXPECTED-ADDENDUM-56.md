# Expectations addendum 56: the confirmed chain's answer, Account 9 frozen by its own passkey, and three corrections

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings after research's fourth read of `dfeb1ec6` (findings 40 to 45). Nothing pushed is edited.
- One set of steps is added to the run, on Account 9, after A9.2 and before A9.3, so no pushed row moves.
- Four refusal rows are added in `REFUSAL-LINES-56.md`.
- Six stated figures are added.

**Every sentence below that could be lifted into public text is Branch's to word.** Program lines are from the frozen build `29b76ec9`, `programs/principal-registry/src/`; node lines are from Agave v4.4.0's `rpc/src/rpc.rs`.

## 1. The status of an old signature is asked of the confirmed chain (finding 40)

**The problem.** At v4.4.0 the node answers `getSignatureStatuses` from the bank the caller's commitment names, and from its newest processed bank when none is named (`rpc.rs:1698-1707`). The answer's context slot is that bank's slot (`rpc.rs:146-151`, `:1751`). A node whose newest block sits on a short fork that skipped the landing block could answer "no such signature" at a slot past the mark.

**Now.** The re-sign check asks each node at commitment confirmed, with `minContextSlot` set to the mark once the mark is known:
- The node answers from its confirmed bank.
- It refuses with -32016 when that bank's slot is below the mark (`rpc.rs:275-290`).
- The settings carry both fields at v4.4.0 (`rpc-client-types/src/config.rs:12-20`).
- The comparison of the answer's own slot with the mark stays, for a node that ignores the two fields.

`test_reads.py` section 10 models one node with two banks, as v4.4.0 chooses them:
- its newest processed bank is past the mark, on a fork without the landing;
- its confirmed bank is past the mark and holds the landing.

On `dfeb1ec6` the step would have been signed again. Now the landing is found and the step is not sent again.

## 2. Account 9 frozen by its own passkey: run (findings 41 and 42)

Under the run's own threat model, with no stolen guardian key, the forged passkey can freeze Account 9 with the owner's own lock. The steps are run after A9.2's presentations and before A9.3, so that no row of A9.2 moves.

| Step | Outcome, from source |
|---|---|
| A9.2a The forged passkey places the owner's own lock | **Lands.** The owner's path asks only the owner's proof (`protector_ix.rs:712-714`). The owner's lock is a protective action (`owner.rs:263`), not a waiting one, so the date does not touch it. `place` sets it (`protector_ix.rs:735-736`, `:779-800`): locked, `lock_votes` 0, `lock_quorum` false, `lock_sequence` one higher. The quorum-lock sequence does not move (`:800`), so the forger's six earlier requests are not killed |
| A9.2a A payment by the passkey under the lock | **Refused** `ProtectorLocked` 6801 at `protector.rs:616`, index 3: the first check of a counted action |
| A9.2a The passkey's unlock at once | **Refused** `ProtectorWaitRequired` 6802 at `protector.rs:609`, index 2. The owner's unlock is a waiting action for a classical owner (`protector_ix.rs:856-870`). It is admitted under a lock (`protector.rs:428-431`), and no ticket came with it |
| A9.3 Q9a and Q9b lock and recover to N9 (as built) | **Lands over the owner's lock, with no unlock first.** A guardians' quorum replaces a lock below quorum (`recovery.rs:625-627`; `protector_ix.rs:774-776`, `:786-789`). The quorum-lock sequence moves (`:800`), which kills every request filed before it (`protector.rs:536-537`). The recovery is bound to the lock (`recovery.rs:643`) |
| A9.3a The passkey lifts the lock, under the recovery | **Refused** `ProtectorQuorumLock` 6822 at `protector_ix.rs:850`, index 2 |
| A9.3a The passkey cancels the recovery | **Refused** `RecoveryBound` 6821 at `recovery.rs:849`, index 2 |
| A9.3 The forger's draw under the lock (as built) | Refused `ProtectorLocked` at `protector.rs:616`, as `REFUSAL-LINES-47.md` states |
| A9.4 (as built) | The recovery completes and lifts the lock in the same instruction (`recovery.rs:805-810`, `lift_on_completion` at `:814-826`). The forged owner's own lock is gone: the guardians' quorum lock replaced it, and completion lifted that. The old passkey is refused `PasskeyGeneration` at `passkey.rs:515`, index 1. N9's payment lands as before, after completion, with Q9a's and Q9b's approvals |

The lock's state is read from the chain before and after the owner's lock, and the Protector again at the end. Each is a counted figure read:

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 9 locked after the forged passkey's lock | EXACT | True | account_9.freeze.locked | the Protector read after the lock |
| Account 9's owner lock is below quorum | EXACT | False | account_9.freeze.lock_quorum | the Protector read after the lock |
| Account 9's owner lock carries no votes | EXACT | 0 | account_9.freeze.lock_votes | the Protector read after the lock |
| Account 9's lock sequence moved by the owner's lock | EXACT | 1 | account_9.freeze.lock_sequence_moved_by | the Protector read before and after the lock |
| Account 9's quorum-lock sequence moved by the owner's lock | EXACT | 0 | account_9.freeze.quorum_lock_sequence_moved_by | the Protector read before and after the lock |
| Account 9 unlocked at the end | EXACT | False | account_9.freeze.locked_at_end | the Protector read at the end |

N9's payment after the freeze is the figure already stated, "Account 9: N9's payment landed with two post-quantum approvals" (addendum 47, read as addendum 55 says).

## 3. Stated from source, not run

**The lift-and-lock-again loop.**
- Two post-quantum guardians lift the owner's lock by their own unlock, in one transaction: `unlock_principal` with no owner, behind Q9a's and Q9b's approvals, index 4. It lands (`protector_ix.rs:876-882`, `:888-891`).
- The forged passkey locks again at once. That lands as in A9.2a: nothing sets a pause between an unlock and the next lock, and nothing counts the owner's locks.
- Its old unlock request does not carry over. The request's decision names the lock's sequence (`protector_ix.rs:123-124`), so presented under the new lock it is refused `ProtectorTicket` 6803 at `protector.rs:526`, index 2.
- So lifting is not the answer; the recovery is.

**While the owner's lock stands, from source:**
- any waiting request presented is refused `ProtectorLocked` at `protector.rs:600`, index 2;
- any new request filed but the unlock and the end-date request is refused `ProtectorLocked` at `protector_ix.rs:500-502`, index 2;
- the passkey's second lock is refused `ProtectorAlreadyLocked` at `protector_ix.rs:788-789`;
- the passkey's unlock filed as a request lands as a request (`protector_ix.rs:498-502`); when its wait has passed it is refused `ProtectorNotReady` at `protector.rs:546`, because past the date a classical owner's request never matures by waiting;
- G1 and G2 clearing that request, unlocking, or pausing are each refused `GuardianRank`, as in A9.1.

**A stolen post-quantum guardian key (not run).**
- The freeze survives the recovery. The recovery replaces the owner and leaves the guardian list as it is; completion lifts the lock (`recovery.rs:810`), and the stolen key can pause at once alone (`protector_ix.rs:725-731`, with `lock_threshold` 1).
- Each round that tries to remove it costs the guardians two approved targets, the unlock and the list change, with four post-quantum approvals, against the stolen key's one target with one approval.
- **Raising the pause threshold would not stop the forged owner's own lock,** which counts no votes (`protector_ix.rs:766-767`).
- **No order of the guardians' two actions is safe:**
  - no list change lands under any lock: a cleared one at `recovery.rs:508`, a waiting one at `protector.rs:600`;
  - the owner's unlock may not change the post-quantum set while a date is set (`protector_ix.rs:900-904`);
  - a quorum lock shuts the list change out too;
  - and the two cannot share a transaction (`passkey.rs:446-476`, addendum 55 §5).
- **A lasting cure is a program change.** It belongs on the before-mainnet list.

## 4. The cost, in these words

- Under attack, the owner cannot count on a payment from the prepared Account until the recovery completes.
- The forged passkey's lock adds no time to what the recovery already takes.
- Nothing is taken.
- A stolen post-quantum guardian key is what makes the freeze outlast the recovery, at four post-quantum approvals for each lift against its one.
- A lasting cure is a program change.

## 5. Three corrections to addendum 55

- **§5, the price of the pause.** "It comes from the pause threshold of 1, and from the classical end date being in force under a classical owner key" is incomplete. The forged owner's own lock is a third cause, and raising the pause threshold would not touch it (section 3).
- **§5, the count.** "Each round costs the guardians two transactions and the stolen key one" counts targets. Corrected: each round costs the guardians two approved targets with four post-quantum approvals, against the stolen key's one target with one approval.
- **§7.** "Finding 13's correction, withdrawn by the reviewer" is not what happened. Corrected: the reviewer corrected its own sentence about when four parties' dates begin. Finding 13 and addendum 50 stand.

## 6. A read that came back wrong is OFF (finding 45's note)

A counted figure read can end three ways:
- **No answer came:** NOT READ, by name, and counted among the figures not yet read.
- **An answer came and failed its check:** OFF, with what was read set against what was stated. Examples are a record that is not there or not of its kind, a missing event, or a restore not made with its request's ticket.
- **Otherwise:** the value read.

This holds for every counted figure read (`harness_a_reads.stated_read`) and for the margins, where a first request read back without its `ProtectedActionProposed` event is OFF. `test_reads.py` section 11 failed on `dfeb1ec6` and passes now.

**Not changed in this tip.** Two clock reads still mark NOT READ where an answer came:
- a block that reports no time;
- a transaction whose events cannot be decoded.

On those two, NOT READ can mean "read, and not as expected".

## 7. The file this addendum binds

The memo counts this addendum in its digest, so it binds the new refusal file by its sha256, as addendum 51 binds the others:

| File (its path in the release) | sha256 | Released or held | Bytes |
|---|---|---|---|
| `expectations/REFUSAL-LINES-56.md` | `9024bba66e2e377254235db0bc0a4eb7cea69dd3f8ebe229f7c14b3a60902bd9` | released | 2,282 |
