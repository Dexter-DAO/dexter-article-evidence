# Expectations addendum 15: two refusals' names on Account 4

HARNESS A, Wed Dec 9, 2026. Written before attempt 11 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 14. It applies to the files at `bcb87b09`, none of which is changed. Each step below stays refused; only its name changes (B5).

Both changes are read from source at `85842310`, `recovery.rs:471`. While a classical end date is set, the program refuses any guardian list without a post-quantum guardian before it reaches the waiting lane: `EndDateNoStrongGuardian` 6837. On Account 4 the date is in force from before t0.

1. **4.2, "replace the guardians at once" (1.10's first door, tried on Account 4).** The forged owner key and the forged guardians replace the list with the forger's classical keys in one step.
   - Expected until now: `ProtectorWaitRequired` 6802.
   - Expected now: **`EndDateNoStrongGuardian` 6837 at instruction 2**.
   - This is a value an addendum changed after an attempt reached it: attempt 10 (`rehearsal/20261210T030842Z`, expectations at `63b2bdbf`) stopped on it.
   - The filing of the same replacement as a request still lands, and the forged guardians' approval of that request stays `GuardianRank` 6831.
2. **4.4, the presentations of that filed replacement** (at t0 + W and at t0 + 2W − 30 s).
   - Expected until now: `ProtectorNotReady` 6804.
   - Expected now: **`EndDateNoStrongGuardian` 6837**, because the same check runs before the request is read. The rehearsal confirms the index.
   - Every other request 4.4 presents stays `ProtectorNotReady` 6804, including 4.1a's swap of Q and 4.1b's added guardian, whose lists keep a post-quantum guardian.

**4.5b (ii) is not ruled here.** It is the change that keeps Q with `strong_votes` 0, cleared at once by G1 and Q. The source reading predicts it lands, which is an outcome change, not a name. MAIN COORDINATOR rules on it, and the ruling comes in a further addendum before the step runs. Until then the driver skips 4.5b (ii), and the record says it was skipped pending that ruling. 4.5b (i), the removal of Q, stays refused 6837, as addendum 11 says.
