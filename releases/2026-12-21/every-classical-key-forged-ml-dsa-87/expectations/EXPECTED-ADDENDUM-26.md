# Expectations addendum 26: the forged guardians' own recovery under Account 1's lock, after the date

HARNESS A, Wed Dec 9, 2026. Written before attempt 27 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 25. It applies to the files at `b5342563`, none of which is changed. No refusal becomes a landing.

Attempt 26 (`rehearsal/20261210T051156Z`, frozen build `29b76ec9`, addenda 1 to 25) reached 1.20, the doors under Account 1's quorum lock. On Account 1 the end date has been in force since 1.18. So the forged guardians' own recovery, naming the forger's Ed25519 key, was refused `RecoveryOwnerRank` 6833 at instruction 0 (`recovery.rs:605`) and not `GuardianRank` 6831. A recovery past the date must name a post-quantum owner, and that is checked before the guardians are counted, as on Account 4 (addendum 13).

1.20's "the forged guardians start their own recovery" becomes two steps, so that both rules are shown under the lock:
- **1.20 (i).** The forged guardians start their own recovery naming the forger's Ed25519 key: refused **`RecoveryOwnerRank` 6833 at instruction 0**. This shows E1c. The record marks it as a value changed after attempt 26 reached it.
- **1.20 (ii) (new).** The forged guardians start their own recovery naming the forger's own ML-DSA key, which proves possession through its own approval: E1c passes, and the guardians' count fails, refused **`GuardianRank` 6831**. This shows G2 under the quorum lock.

1.20's other doors keep their expectations:
- the forged owner's lift, `ProtectorQuorumLock`, and its cancel, `RecoveryBound`;
- the forged guardians' lift, their withdrawal of the recovery and their pause, each `GuardianRank`;
- the owner key's collection, withdrawal and limit changes, `ProtectorLocked`;
- the removal of the voters, `ProtectorGuardians`;
- each due request, `ProtectorLocked`;
- each agent's and grant's spend, `ProtectorLocked`.

1.26 (after the recovery, the forged guardians naming a classical owner) was already `RecoveryOwnerRank` (addendum 1), and is unchanged.
