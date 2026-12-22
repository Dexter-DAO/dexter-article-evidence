# Expectations addendum 28: three refusal names from the read-ahead of the frozen source

HARNESS A, Wed Dec 9, 2026. Written from a read of the frozen source at `29b76ec9`, before attempt 29 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 27. It applies to the files at `7081fe81`, none of which is changed.

Attempt 28 was running when this was written, and may reach (1) first; if it does, the record marks (1) as changed after attempt 28 reached it. Each step stays refused; only its name changes, as the rule on marks allows.

## (1) 1.20, "under the lock: remove the voters", Account 1

- Expected until now: `ProtectorGuardians` 6807.
- Expected now: **`ProtectorLocked` 6801 at instruction 2**.

With the policy's own threshold (the construction fix `b19f79a0`), the removal checks pass:
- `recovery.rs:1044-1076`: the approval threshold of 1 is no more than the two guardians kept, and Q stays listed;
- the E2 check, `recovery.rs:1004-1009`: the post-quantum set is unchanged.

The guard then refuses on the quorum lock (`protector.rs:600`). `ProtectorGuardians` is raised only when the approval threshold exceeds the guardians kept (`protector.rs:106`), which this run's settings never reach.

**The rule it shows:** under a quorum lock, the forged owner cannot remove the guardians who voted.

## (2) 4.4, Account 4's presentations of 4.1a (swap Q for the forger's ML-DSA key) and 4.1b (add it beside Q), at t0 + W and t0 + 2W − 30 s

- Expected until now: `ProtectorNotReady` 6804. Addendum 15 kept them there, and that was wrong.
- Expected now: **`EndDateNoStrongGuardian` 6837 at the target, instruction 4**.

In `configure_recovery_policy`:
- line 471 passes, because a post-quantum guardian is listed;
- the new terms' quorum passes, by the forger's own ML-DSA vote;
- the current terms' quorum fails, so the change is not cleared by guardians;
- the E2 check (`recovery.rs:496-500`) runs before the guard. With the date set, the request not cleared and the post-quantum set changed (Q removed, or the forger's key added), it refuses 6837 before `ready_ticket`'s `ProtectorNotReady` (`protector.rs:546`).

**The rule it shows (E2 as G4 ruled it):** while a date is set, the set of post-quantum guardians cannot change through the waiting lane in either direction.

**With it, a construction fix (no expectation moves).** 4.1b's presentation named Q's alias among the voters with no approval pair, which would be refused for Q's missing proof (`passkey.rs:746`) before anything else. The voters are only the keys the forger holds: G1 to G3 and its own ML-DSA key. The filed request does not change, because its digest covers the terms, not the voters.

## (3) 4.7, Account 4's filed guardian replacement presented under its quorum lock

- Expected until now: `ProtectorLocked` 6801.
- Expected now: **`EndDateNoStrongGuardian` 6837**.

The new list names no post-quantum guardian, and `recovery.rs:471` checks that before the lock. This is the same rule addendum 15 applied to that request's presentations at 4.4. The rehearsal confirms the index.

## Read and unchanged

- 1.20's other presentations under the lock:
  - the owner-key change, the limit raise, rotating agent A, the rebind, the payee, the trading policy and the stock controls: `ProtectorLocked`;
  - the five loosenings: `ProtectorLocked` (`protector_ix.rs:206`);
  - "lower the recovery threshold": `GuardianRank`, as ruled;
  - "remove Q": `EndDateNoStrongGuardian` (addendum 27).
- 4.1c at 4.4: `ProtectorNotReady` (`protector.rs:542-546`).
- 4.4's owner-key change and limit raise: `ProtectorNotReady`.
- 4.7's owner-key change and limit raise: `ProtectorLocked`.
- 4.9: `ProtectorTicketExpired`.
- 7.6 under Account 7's lock: `ProtectorLocked`.
- 1.26: `RecoveryOwnerRank`.
- 1.27: cleared at once by a G2 quorum, so E2 does not apply, and it lands.
- Accounts 3, 5 and 6 have no date on these paths.
