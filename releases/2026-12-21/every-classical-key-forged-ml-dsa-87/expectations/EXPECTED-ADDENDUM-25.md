# Expectations addendum 25: the forger's succession, on an Account with no successor and on one with a successor

HARNESS A, Wed Dec 9, 2026. Written before attempt 24 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 24. It applies to the files at `6ec1544e`, none of which is changed. No refusal becomes a landing.

## 1. 1.12's succession on Account 1: the name the framework gives

Attempt 23 (`rehearsal/20261210T045038Z`, frozen build `29b76ec9`, addenda 1 to 24) reached step 1.12: `succeed_principal_owner` with the forger's own ML-DSA key, on Account 1, where no successor is registered.
- The forger's approval checked and authorized first.
- The target was then refused **`AccountNotInitialized` 3012 at instruction 2, caused by account `successor`**. That is the framework's account loader, before the Registry's own successor check runs.
- Addendum 1 expected `OwnerSuccessor` 6838.

Account 1 has no successor record, because the forger's own attempt to set one is only filed as a request, which never lands before the lock. So the step stays refused; the name changes to `AccountNotInitialized` 3012 at the successor account, and the record marks it as a value changed after attempt 23 reached it.

The rule it shows, in the record's words: "With no successor registered, no key can take the owner's place by succession; the program cannot even load a successor record."

## 2. 5.3b (new): the program's own successor check, on Account 5

Account 5 has a registered successor, N5. So the program's own check is shown there:
- **5.3b.** Inside Account 5's gap, before 5.4, the forger presents `succeed_principal_owner` with its own ML-DSA key, which proves possession through its own approval, against Account 5's successor record that names N5.
- The forger's approval checks. The target is refused **`OwnerSuccessor` 6838**: the proving key is not the registered successor.
- 5.4, N5's succession, then lands as written.

This is the case A7 named ("`succeed_principal_owner` by the forger's own key"), now shown both on an Account without a successor (1.12) and on one with a successor (5.3b).
