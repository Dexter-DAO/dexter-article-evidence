# Expectations addendum 41: the follow-up run

HARNESS A, Wed Dec 16, 2026, on MAIN COORDINATOR's rulings of 2:22 AM ET. Read whole by HARNESS A and pushed to the private harness branch before any measurement pass, as those rulings direct. MAIN COORDINATOR reads it whole, and research's reviewer reads its differences from attempt 2's predictions, before any GO. Nothing earlier is edited, addendum 40 and REFUSAL-LINES.md included. The plan is `FOLLOW-UP-RUN-PLAN.md` (sha a703059f…). Every prediction below is stated from the frozen source (29b76ec9) and the run's configuration. None is taken from a pass. Attempt 2's figures are quoted from its record, `runs-evening/20261215T050524Z`.

**Private until the filing receipt is in.** This addendum lives on the private harness branch. Nothing about how the post-quantum keys are kept (section 5) goes into any public record, memo text or public repository until MAIN COORDINATOR says the filing receipt is in. The run writes the specimen's values and the figures W1 to W7 to its private state only. The memo carries the expectations commit and the addenda digest, as before.

## 1. What carries over unchanged

Every outcome stated in EXPECTED.md, EXPECTED-LONG.md and addenda 1 to 40 holds in the follow-up run, with the same error, code, program, index and source line, except where this addendum restates it. The two-hour form runs again with every setting as in attempt 2 (A 200, P 86,400, W 7,200, tick 600, answers at 3,600, late answers at 14,400, recovery life 86,400, hold window 21,600, expiries 1,800, approval threshold 1).

## 2. Every post-quantum guardian on ML-DSA-87

- Every Q, and Account 1's Q2, is an ML-DSA-87 key of guardian kind 4, rank lattice (recovery.rs:30-38). No SLH-DSA key acts as a guardian anywhere in the run.
- **1.27** names Q and Q2 at rule (2, 2), not (3, 2). EXPECTED 1.27's words, "threshold 2, `strong_votes` 2", hold as written. Only `strong_rank` drops from 3 to 2, the highest rule two lattice-rank guardians allow (recovery.rs:88-93).
- **Q's door set gains one door**, "A4 Q: unexpanded key record" on Account 1. Like N's door of the same name, it is refused `PqAuthority` 6834 by principal_registry at instruction 0 (`VerifyPqProof`), raised at programs/principal-registry/src/pq.rs:599. It is EXPECTED 1.25's row, and its row is in REFUSAL-LINES-41.md (section 8).
- Q's "wrong key" doors now use the forger's own ML-DSA-87 key, already registered. Their outcomes are unchanged.
- The specimen's SLH-DSA key is dropped (section 6), so S7 registers one key record, not two.

## 3. The forged owner raises the rules (H12)

At the onset, after each party's own opening steps, the forged owner of Accounts 1, 4, 6 and 7, S1 and F1 files four requests. Each lands as a request (a proposal with a digest; nothing is checked until it is presented, protector_ix.rs:474-546):

- (a) **the guardian threshold**, raised to the guardian count (`configure_recovery_policy`);
- (b) **the rank rule**: the forger's own ML-DSA-87 key added as a guardian and the rule raised to (2, 2) (`configure_recovery_policy`). On Account 6, which lists no strong guardian, the key is the first strong guardian and (2, 1) is the most it allows;
- (c) **the owner's wait**, raised to 2,592,000 s (30 days, `MAX_OWNER_WAIT`, protector.rs:46; `change_protector`);
- (d) **`lock_threshold`**, raised to 4,294,967,295 (`change_protector`). Nothing in this build caps it: protector.rs:80-83 and :104-107 never read it.

Each is presented when it matures, exactly as filed, by the forged owner. The forger's own key casts no vote in (b): a vote would need its key record under each principal, and no outcome turns on one.

| Party | (a) the guardian threshold | (b) the rank rule | (c) the wait | (d) `lock_threshold` | Why |
|---|---|---|---|---|---|
| Account 1, Account 7, S1, F1 | `GuardianRank` 6831, recovery.rs:163 | `GuardianRank` 6831, recovery.rs:163 | `ProtectorLocked` 6801, protector_ix.rs:206 | `ProtectorLocked` 6801, protector_ix.rs:206 | The end date is in force at maturity, so the forger's classical votes alone are "blocked" (E1b), whatever the new list. The quorum lock stands, and under it the owner's key changes no setting. |
| Account 6 | `RecoveryQuorum` 6036, recovery.rs:164 | `RecoveryQuorum` 6036, recovery.rs:164 | `ProtectorLocked` 6801, protector_ix.rs:206 | `ProtectorLocked` 6801, protector_ix.rs:206 | Its guardians are honest: the new list gathers no vote and is short of its own threshold. The quorum lock stands. |
| Account 4 | `GuardianRank` 6831, recovery.rs:163 | `GuardianRank` 6831, recovery.rs:163 | `ProtectorNotReady` 6804, protector.rs:546 | `ProtectorNotReady` 6804, protector.rs:546 | The date has been in force since setup, and there is no lock yet. E1a: a classical owner's request never matures by waiting. |

Every refusal is at instruction 2, behind the forged owner's passkey proof. Before G2, configure_recovery_policy checks the owner (recovery.rs:455), the authority generation (:456), the terms (:458), the date's strong guardian (:471) and the policy revision (:487). None of these moves between filing and maturity on these parties:

- the generation moves only when an owner change completes (ownership.rs:33-37), after maturity here;
- a recovery's start records the policy revision and does not move it.

**Account 4 presents its raises in its t0 + W round, at their maturity, before 4.5.** 4.5b (ii) lands a guardian-list change, which moves the policy revision. A raise presented after it would be refused `RecoveryRevision` (recovery.rs:487) before G2. 4.5 follows at once. Its order relative to 4.4's two rounds, 4.6 and the answer at 2W is unchanged.

**The finding, in plain words.** A forged owner cannot raise the guardian threshold or the rank rule over a guardian list holding a guardian it does not control, because a new list must sign as its own quorum. Where a lock or the end date stands, it cannot raise the wait or `lock_threshold` either.

## 4. Account 8: the rules raised where nobody locks inside the wait

Account 8 is new (the cast's index 9). It has:

- Account 5's deal and settings, Q (ML-DSA-87) and N registered, the rule (2, 1) on;
- no end date, and no orders, agents or credit line;
- 10,000 in custody.

The forger holds its passkey and G1 to G3.

- **A8.1, at the onset:** the forger draws the limit: lands. The forged owner then files (a), (b), one request holding (c) and (d) together, and (c) past the cap at 2,592,001 s: each lands as a request. (c) and (d) go in one change because, filed as two, whichever landed first would move the settings' revision and leave the other refused `ProtectorRevision` (protector_ix.rs:208).
- **A8.2, at maturity:**
  - (a) is refused `RecoveryQuorum` 6036 at recovery.rs:164: three votes of four, and no date, so nothing is blocked;
  - (b) is refused `GuardianRank` 6831 at recovery.rs:165: no strong vote of the two the new rule needs;
  - **(c) and (d) together land**;
  - the wait past the cap is refused `ProtectorSettings` 6810 at protector.rs:81, the settings' own check, which comes before the revision.
- **What Account 8 stores after A8.2:** wait 2,592,000; `lock_threshold` 4,294,967,295; guardian threshold 2; rule (2, 1).
- **A8.3, 600 s after maturity, the defenders:**
  - G1 alone pauses: refused `ProtectorGuardians` 6807 at protector_ix.rs:729, instruction 0. One vote is below quorum, and no count reaches a `lock_threshold` of 4,294,967,295.
  - Q and G1 lock and start a recovery to N, which proves possession in the same step: **lands**. The quorum lock is not governed by `lock_threshold`. The recovery is due one stored wait after the lock (recovery.rs:615), 2,592,000 s. It is recorded, not completed in the run, and the forger is frozen meanwhile.
  - The guardians choose the recovery's expiry from the wait the Account now stores. A recovery must expire after it comes due (recovery.rs:670, `RecoveryExpired`). The usual expiry, the form's 7,200 s plus the recovery life, falls 29 days short and would refuse the whole step, lock included.

**The finding, in plain words.** Where nobody locks within the wait, a forged owner can stretch the wait to 30 days and switch off pauses below quorum. A guardian quorum still freezes the Account at once. Its recovery then takes the stretched 30 days.

## 5. Keys generated at random and kept wrapped (plan section 5)

**What the run does.** Every owner key N and every guardian key Q and Q2 is ML-DSA-87.
- Generation: FIPS 204 Algorithm 1, `ML-DSA.KeyGen`. The seed comes from the operating system's generator (`os.urandom`, Linux `getrandom`; not a CMVP-validated module). The pinned outside library (RustCrypto ml-dsa 0.1.3, `tools/pq-sign`) computes `KeyGen_internal` of it.
- The seed is kept wrapped under its holder's passkey secret:
  - the wrapping key is 32 bytes from HKDF with SHA-384 over the passkey's PRF output, the PRF evaluated at its own salt label (`DEXTER:PQ-KEY-WRAP-PRF-SALT:1`), never attempt 2's derivation salt;
  - the cipher is AES-256-GCM with a 96-bit random nonce;
  - the associated data binds the scheme, the parameter, the principal, the role and the key record's on-chain commitment.
- Each blob is 64 bytes: a 4-byte header, then nonce, ciphertext and tag.
- The run holds the blobs in its private state (`wrapped-keys.json`, mode 600) and opens a key at each use. No seed is written to disk.
- The frozen key record has no field for the blob, so the wrapped keys are kept off chain in this run. Their on-chain home is on the next version's list.

**Outcomes:**
- No key in the run can be recomputed from a passkey.
- A holder who has its passkey opens its key and signs.
- Anyone without the passkey's secret holds a blob that does not open, the forger included.
- The forger, holding every classical key, gains nothing from the wrapped keys.
- Every forged-owner outcome of attempt 2 is unchanged, because the forger never held N.

**n from the cast:** 19 keys, each under its own holder's passkey.
- 9 owner keys N: Accounts 1, 3, 4, 5 and 7, 5b, Account 8, S1, F1.
- 10 guardian keys: Q on Accounts 1, 3, 4, 5 and 7, 5b, Account 8, S1 and F1 (9), and Account 1's Q2.

**m:** what the forger holds, counted from the run's key file at the end:
- every Ed25519 key of the run;
- every passkey's P-256 key;
- the forger's own post-quantum seeds;
- never a passkey's PRF secret.

These figures are checked in the run's private state (`private-figures.json`), not in the public summary. The table's last column says where each is measured, so the public stated-figures comparison does not read it.

| # | Figure | Kind | Stated | Measured in the private state |
|---|---|---|---|---|
| W1 | each key record's public key, read from chain, differs from what attempt 2's derivation gives from its holder's passkey | EXACT | 19 of 19 | private-figures.W1 |
| W2 | each blob opens with its holder's passkey secret, and the opened key equals the key read from chain | EXACT | 19 of 19 | private-figures.W2 |
| W3 | no blob opens under another holder's passkey secret | EXACT | 342 of 342 refused (19 × 18) | private-figures.W3 |
| W4 | no blob opens under the forger's material, each piece put through the same HKDF | EXACT | 19 × m of 19 × m refused | private-figures.W4 |
| W5 | the public keys are pairwise distinct | EXACT | 19 distinct | private-figures.W5 |
| W6 | blob size | EXACT | 64 bytes each | private-figures.W6 |
| W7 | the specimen: the unwrap matches, the signature verifies outside the Registry, and the three negatives are refused at the GCM tag check | EXACT | all hold | private-figures.W7 |

A public key is read from chain only if its committed parts hash to the record's own `key_hash` (pq.rs:178-180, :460-464).

## 6. 4.9 and 8.2, as ruled (the specimen is ML-DSA-87 only)

- **4.9** The specimen (S7) is a throwaway passkey PRF secret and one ML-DSA-87 key generated at random and wrapped under it. Its key record is created, written, sealed and expanded under a principal no Account, seller or financier uses. It appears in no Account's, seller's or financier's record and pays for nothing.
  - Its values go to the run's private state, and are copied into the record when MAIN COORDINATOR says the filing receipt is in: the PRF secret, the salt, the PRF output, the wrapping key, the nonce, the associated data and the blob.
  - From them a checker redoes the wrap and the unwrap, and the opened key's hash equals the specimen's key record on chain.
  - Its signature over the fixed message verifies outside the Registry.
  - The blob does not open (a) under another, random PRF secret, (b) with another principal in the associated data, or (c) with one bit flipped. Each fails at the GCM tag check.
- **8.2** What verifies each kind of signature: a passkey by the secp256r1 built-in program; an Ed25519 key by the runtime's signature check; ML-DSA by the Registry's code with its own Keccak. Written for this work from FIPS 204, agreeing with NIST's vectors, not audited. No SLH-DSA key is registered or used in the run.

## 7. The stated figures

### 7.1 Attempt 2's 98 carry over, with four changes of measurement and none of value

All 98 rows of addendum 35's tables (with addendum 36's) stand as stated. Attempt 2 measured 65 of the 66 chain figures as met; the 32 configuration figures hold by construction. Four measurements change; no stated value does:

- **The four "matured" figures** (EXACT 7,200: Account 5's filings and limit request, 5b's filings and limit request) are measured from the filing block's **parent** time. On devnet that is the time the program read (addendum 40 (1): 98 of 98 filings). The filing's own block time is recorded beside each. Attempt 2 measured 7,200, 7,199, 7,200 and 7,200 against the block's own time.
- **The six margins** (LOWER BOUND 120: Accounts 1, 6 and 7, S1, F1, and Account 5's succession) are measured from the due time the filing's `ProtectedActionProposed` event states, not from the filing's block time plus W. The lock's parent block time is recorded beside each. Attempt 2 measured 3,682, 3,367, 3,705, 3,634, 3,827 and 3,651. On devnet each reads 0 or 1 s lower against the event's due time.
- **"Taken from custody"** no longer counts the forger's own K4 repayments, which leave the forger's token account, not the Account's custody. On Accounts 1, 4, 5 and 6 the figure reads 1.000000 lower than attempt 2's 254.953700, 281.956009, 258.050924 and 207.615738. Every stated UPPER BOUND holds a fortiori. The forger's total from the seven Accounts (UPPER 21,224.94; attempt 2 measured 21,209.694424) reads at most 4.000000 lower.
- **Labels:** the summary and every Account record name the form as "the two-hour form". Each record's `waits` are the run's own (attempt 2 printed 60 and 120). The memo's step names the attempt as ATTEMPTS.json numbers it within the night.

### 7.2 New stated figures

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 1: the custody change on chain is taken plus the owner's own payments | EXACT | True | headline.held.1.custody_change_on_chain.relation_holds | |
| Account 4: the custody change on chain is taken plus the owner's own payments | EXACT | True | headline.held.4.custody_change_on_chain.relation_holds | |
| Account 5: the custody change on chain is taken plus the owner's own payments | EXACT | True | headline.held.5.custody_change_on_chain.relation_holds | |
| Account 6: the custody change on chain is taken plus the owner's own payments | EXACT | True | headline.held.6.custody_change_on_chain.relation_holds | |
| Account 7: the custody change on chain is taken plus the owner's own payments | EXACT | True | headline.held.7.custody_change_on_chain.relation_holds | |
| Account 8 stores the wait | EXACT | 2,592,000 | account_8.after_maturity.owner_wait | |
| Account 8 stores lock_threshold | EXACT | 4,294,967,295 | account_8.after_maturity.lock_threshold | |
| Account 8's guardian threshold, unchanged | EXACT | 2 | account_8.after_maturity.guardian_threshold | |
| Account 8's rule rank, unchanged | EXACT | 2 | account_8.after_maturity.rule_rank | |
| Account 8's rule votes, unchanged | EXACT | 1 | account_8.after_maturity.rule_votes | |
| Account 8's recovery is due one stored wait after the lock | EXACT | 2,592,000 | account_8.recovery_due.ready_at_seconds_after_lock | measured from the lock block's parent time |
| Account 8 test (i) | EXACT | True | account_8.line.test_i.holds | |
| Account 8 bound | UPPER BOUND | 220.84 | account_8.line.test_i.bound | T at most 9,000 s: the draw in the onset's first round, the raises filed by the onset's end, W, 600 s, and the answer's 12 transactions |
| Account 8 taken | UPPER BOUND | 200 | account_8.line.taken_from_custody | one draw of the full limit at the onset; Account 8 has no ticks |

Each filing's clock record is kept as a record only: ready_at less W, beside the filing's block time and its parent's. No figure is stated on it.

## 8. The refusal rows: `REFUSAL-LINES-41.md`

The follow-up run's refusal rows are in their own file, `REFUSAL-LINES-41.md`, beside REFUSAL-LINES.md, which is not edited. The driver reads the two together (`harness_a_world.REFUSAL_LINES_LATER`). A step stated in both is an error, so no row of REFUSAL-LINES.md can be replaced. The table's digest is the sha256 of the two files' bytes in order, and the run records both sources.

There are 29 rows, each stated from source before any pass:
- 24 for H12 on Accounts 1, 4, 6 and 7, S1 and F1;
- 3 for A8.2;
- 1 for A8.3;
- 1 for Q's door, "A4 Q: unexpanded key record" (EXPECTED 1.25).

That is the Q door row included, not added to the 29. `fixed-by-rehearsal.json` gains ("account-1", "A4 Q: unexpanded key record"): 40 entries.
