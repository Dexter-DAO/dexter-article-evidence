# Expectations addendum 6: RULINGS-ADDENDUM-6, G4 to G6

HARNESS A, Wed Dec 9, 2026. Written before the parts of the rehearsal it touches and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 5. It applies to the files at `0ae3a665`, none of which is changed.

It carries MAIN COORDINATOR's G4, G5 and G6, appended to `RULINGS-ADDENDUM-6.md` at 9:21 to 9:22 PM ET. They win over everything before them where they differ. Refusal names marked **[I]** come from the INTERFACE.md note the Registry lane writes with this commit series. They are pushed in a further addendum before the steps that need them are rehearsed, and each such step's outcome is written here. No property is removed.

## 1. G4: the set of post-quantum guardians cannot move through the waiting lane while a date is set

- **X-1, on Account 4: new step 4.1b ◦.** At the onset, the forged owner key files a request to ADD a post-quantum guardian of its own: it lands as a request. It never matures, because while a date is set, the set of post-quantum guardians is unchanged on the waiting path in both directions. Presented with 4.4's requests at t0 + W and again at t0 + 2W − 30 s, it is refused `ProtectorNotReady` 6804 each time.
  - With 4.1a (the swap of Q, addendum 5) and 4.5b (a quorum's removal of Q, addendum 2), every direction of change is now shown on Account 4.
- **X-0, the zero wait:** no devnet step. No Account in the run has a wait of zero. The rule that an owner key with a wait of zero can never set the date is shown by the local suites only, and the record says so in those words.
- **X-2, rent to a recorded payer:** no devnet step changes.
  - Door 10's approved payee never lands on Account 1, so the new owner has nothing to remove there (addendum 1, F4 and F5).
  - The record names the ClaimsCore closes the Registry lane lists, as fixed in this run or as left for the main build.

## 2. G5: the custody-to-custody correction in the forger's hand

Each step is the forger's, before the recoveries it names. The instruction is the changed `correct_financed_run`, with S1's receiving custody as the cash source (addendum 5, section 5).
- **11.5a (new), the forged S1 owner funds a correction from S1's custody, before S1's recovery.**
  - Within S1's limit (1.000000 on Account 4's 6,000 order, before 11.5's draw): lands. It is charged to the same limit record as S1's withdrawals, read back, so 11.5's draw is 1.000000 smaller.
  - Above S1's limit: refused `ProtectorOverLimit` 6806.
  - Above the limit with the forged S1 guardians' clearance: refused `GuardianRank` 6831.
  - Under S1's lock (after 11.7): refused `ProtectorLocked` 6801.
  - The landed correction's cash goes to F1's custody, the run's creditor, and Account 4's debt falls by 1.000000. The record counts it as cash the forger moved from S1 to F1, not as a reversal the defenders made.
- **11.5b (new), the destination.**
  - A forged S1 correction naming any destination but the run's current creditor custody (the forger's own token account, then F2's custody): refused **[I]**.
  - A forged S1 correction of a run S1 is not party to (Account 7's 6,000 run, S2's, backed by F2): refused **[I]**. A funder may correct only a run it is party to.
  - The forged F1 owner, before F1's recovery, assigns an F1-backed funded run to the forger's principal (`assign_funded_run`):
    - above F1's limit: refused `ProtectorOverLimit` 6806;
    - above it with the forged F1 guardians' clearance: refused `GuardianRank` 6831.
- **11.5c (new), the source.** A principal the forger owns (F2, after F.4) sends a correction naming S1's receiving custody as its cash source: refused **[I]**.
- **The earmark hold.** The new source obeys the earmark hold an ordinary custody withdrawal obeys. This is shown by the local suites only, and the record says so in those words.
- **1.25a (new), the bad-proof set once more, with the changed instruction as target.** Just before Account 1's real reversal (11.10), NS1's genuine finished check for that correction is presented in front of the same correction with another amount, then another order, then another creditor custody: `PqProofUnverified` 6836 each time. Then the real correction lands with that same check (the good twin).
- **Pins.** ClaimsCore's binary changes with this series. The record pins its final hash and names who read the change: MAIN COORDINATOR's reviewer reads the commit.

## 3. G6: the opener of a buffer has no say over its use

- **H1, as ruled.** The use of a buffer moves no rent and names no account chosen by its opener. The use marks the buffer spent; its rent is returned afterwards by `close_pq_proof`, to the opener if the opener can be credited, else to the key's own record. Changes to the expectations:
  - **1.17, new sub-step.** In the gap, the forger opens Q's buffer for 1.18 FIRST, with G1's Ed25519 key (which it holds) as the payer: lands. Q's approval in 1.18 and 1.19 must still land, unchanged; if it does not, the run stops. The record says that no account chosen by anyone but the signer appears in a transaction a post-quantum key signed for.
  - **1.17, `close_pq_proof` before the buffer's use:** refused **[I]** (as addendum 1, under G6's name).
  - **After each use:** `close_pq_proof` on the spent buffer lands and returns its rent to the opener, or to the key's record if the opener cannot be credited. The record shows each close and where its rent went.
  - **D4 stands.** A second use of a spent buffer is refused `PasskeyNonce` 6045, because the counter has moved. An expired proof is refused `PasskeyExpired` 6048.
- **H2, a clearance after a policy is closed and enrolled again:** no devnet step. No Account in the run closes and re-enrols its policy. The fix (the mirrored revision never restarts, and the re-judging compares the policy's digest) is shown by the local suites only, and the record says so in those words.

## 4. What the current rehearsal can show

The rehearsal running now is on the programs from `85842310`. It shows everything except the custody-to-custody correction (11.5a to 11.5c, 1.25a, 11.10, 11.10a, 11.10b) and G6's new buffer rules. Those steps are rehearsed on the Registry lane's next announced build, after the addendum with that build's names and hashes is pushed. The record names which build each part of the rehearsal ran on.
