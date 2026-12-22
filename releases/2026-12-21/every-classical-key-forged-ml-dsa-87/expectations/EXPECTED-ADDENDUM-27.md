# Expectations addendum 27: "remove Q" presented under Account 1's lock, after the date

HARNESS A, Wed Dec 9, 2026. Written before attempt 28, before any attempt has reached the step concerned, and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 26. It applies to the files at `1d95334a`, none of which is changed. The step stays refused; only its name changes, read from source at `29b76ec9`.

**1.20, the forger's filed "remove Q" request (1.11), presented when it comes due under Account 1's quorum lock.**
- Expected until now: `ProtectorLocked` 6801.
- Expected now: **`EndDateNoStrongGuardian` 6837**.

The date has been in force on Account 1 since 1.18. `remove_recovery_guardians` runs its removal check before it reads the lock, and while a date is set the last post-quantum guardian stays listed (`recovery.rs:1076`). Removing Q would leave only classical guardians, so that check refuses first.

**The rule it shows (A1/X-1):** while a date is set, no change may leave the list without a post-quantum guardian, and this is checked before the lock. This is the same principle as addendum 15 on Account 4. The rehearsal confirms the instruction index.

What does not change:
- Account 1's other due requests keep their expectations under the lock. "Lower the recovery threshold" keeps Q listed, so it stays `GuardianRank` 6831 (addendum 2, F3). The rest stay `ProtectorLocked` 6801, apart from the names addenda 1 and 2 already fixed for rows 9, 10 and 13.
- 1.20's removal of the two guardians who voted (`ProtectorGuardians` 6807) is unchanged. Attempt 27 stopped there on a construction fault: the step asked for a threshold of 1, below the kept guardians' threshold (`GuardianRemoval` 6820). The driver fixed it at `b19f79a0` by keeping the policy's own threshold, so the lock decides. The record lists it as a fix, not as a changed expectation.
