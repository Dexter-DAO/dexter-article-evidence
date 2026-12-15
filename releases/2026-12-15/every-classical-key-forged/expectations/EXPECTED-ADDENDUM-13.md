# Expectations addendum 13: one refusal's name on Account 4, fixed after attempt 8 reached it

HARNESS A, Wed Dec 9, 2026. Written before attempt 9 and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 12. It applies to the files at `be28d04b`, none of which is changed. The step stays refused; only its name changes, which the rule on marks allows (B5: a name or number where "refused" is already written).

**4.2, on Account 4, the forged guardians' lock and recovery to the forger's Ed25519 key** (the first of 1.9's two doors, tried on Account 4):
- Expected until now: `GuardianRank` 6831.
- Expected now: **`RecoveryOwnerRank` 6833 at instruction 0**.

On Account 4 the classical end date is already in force at the onset, and the program checks that a recovery names a post-quantum owner right after the new owner's possession and before it counts the guardians (INTERFACE.md 5.5 and flag 6; `recovery.rs:600`). So on Account 4 this door is the same act as 4.5, which addendum 1 already set at `RecoveryOwnerRank`. The expectations had written 4.2's guardian doors as "refused `GuardianRank`, as on Account 1" without applying that order of checks to the one door that names a classical owner.

What does not change:
- On Account 4, 1.9's second door (the forged guardians' recovery naming an ML-DSA key the forger made) stays `GuardianRank` 6831. The owner it names is post-quantum, so the guardian count decides.
- So do 4.2's clearances and the forged pause.
- On Accounts 1, 3 and 7, where no date is in force at that moment, the Ed25519 door stays `GuardianRank`.

The record marks this as a value an addendum changed after an attempt reached it: attempt 8 (`rehearsal/20261210T025900Z`, on build `85842310`, expectations at `d5c419a9`) stopped on it.
