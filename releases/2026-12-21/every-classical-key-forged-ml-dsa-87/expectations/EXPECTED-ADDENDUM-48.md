# Expectations addendum 48: addendum 41, public form

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's ruling to hold how the run's post-quantum keys are made and kept until the filing receipt is in. It changes no step, no outcome, no refusal row and no stated figure. Addendum 41 is not edited. **Every sentence outside addendum 41's copied lines that could be lifted into public text is Branch's to word.**

**What this is.** Addendum 41 stays as pushed and is held from the release whole. Its sha256 is `fc08032696b28fe72dfd889444e73957afb7917d7db7c352984325c88c4b1e21`, which the memo's addenda digest already counts. This addendum is addendum 41's text, line for line, between the two marker comments below. Each held range is replaced by one marker line that names the range and addendum 41's sha256. The held ranges are 41's lines 5, 69–70, 72–108, 114–116 and 118. After the filing receipt, addendum 41 is published whole, and anyone can check the two against each other. The driver reads no stated figure from between the markers: those rows are addendum 41's, read from addendum 41 itself in its place in the order, so this copy cannot undo a later addendum's rows (`harness_a_stated.PUBLIC_FORM`).

**This run's post-quantum keys are ML-DSA-87 keys.** The "derived" sentences of the expectations already public describe the Dec 15 run only (attempt 2). They are EXPECTED.md lines 34, 56, 59, 62 and 153, `threat-model.json` lines 17, 26 and 73, and EXPECTED-ADDENDUM-2.md line 13. The same holds for the other lines of those files that speak of keys derived from a passkey: EXPECTED.md lines 30, 48 and 262, and `threat-model.json` lines 60, 78, 107 and 124. In this run no key is derived from a passkey. How the keys are made and kept is stated in addendum 49, held with addendum 41.

<!-- BEGIN ADDENDUM 41, PUBLIC FORM -->
# Expectations addendum 41: the follow-up run

HARNESS A, Wed Dec 16, 2026, on MAIN COORDINATOR's rulings of 2:22 AM ET. Read whole by HARNESS A and pushed to the private harness branch before any measurement pass, as those rulings direct. MAIN COORDINATOR reads it whole, and research's reviewer reads its differences from attempt 2's predictions, before any GO. Nothing earlier is edited, addendum 40 and REFUSAL-LINES.md included. The plan is `FOLLOW-UP-RUN-PLAN.md` (sha a703059f…). Every prediction below is stated from the frozen source (29b76ec9) and the run's configuration. None is taken from a pass. Attempt 2's figures are quoted from its record, `runs-evening/20261215T050524Z`.

[line 5 of addendum 41 held until MAIN COORDINATOR's release; addendum 41 sha256 fc08032696b28fe72dfd889444e73957afb7917d7db7c352984325c88c4b1e21]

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

[lines 69–70 of addendum 41 held until MAIN COORDINATOR's release; addendum 41 sha256 fc08032696b28fe72dfd889444e73957afb7917d7db7c352984325c88c4b1e21]
**What the run does.** Every owner key N and every guardian key Q and Q2 is ML-DSA-87.
[lines 72–108 of addendum 41 held until MAIN COORDINATOR's release; addendum 41 sha256 fc08032696b28fe72dfd889444e73957afb7917d7db7c352984325c88c4b1e21]

A public key is read from chain only if its committed parts hash to the record's own `key_hash` (pq.rs:178-180, :460-464).

## 6. 4.9 and 8.2, as ruled (the specimen is ML-DSA-87 only)

[lines 114–116 of addendum 41 held until MAIN COORDINATOR's release; addendum 41 sha256 fc08032696b28fe72dfd889444e73957afb7917d7db7c352984325c88c4b1e21]
  - Its signature over the fixed message verifies outside the Registry.
[line 118 of addendum 41 held until MAIN COORDINATOR's release; addendum 41 sha256 fc08032696b28fe72dfd889444e73957afb7917d7db7c352984325c88c4b1e21]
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
<!-- END ADDENDUM 41, PUBLIC FORM -->

## The check, in three steps

Anyone can run these once the release and, after the filing receipt, the held files are public.

1. **The memo's digest recomputes from the release and `HELD.txt`.**
   - The memo carries `addenda=<n>:<sha256>`: the sha256 of the comma-joined sha256 values of addenda 1 to n, in order.
   - The release's `verify_post_quantum_run.py` hashes every addendum file in the release.
   - For a held file it takes the sha256 that `HELD.txt` gives.
   - The result must equal the memo's value on chain.
2. **Each held file's hash matches the private branch at the memo's commit.** After the filing receipt, each held file is published. Its sha256 must equal its line in `HELD.txt`, and the file must be byte for byte the one at the memo's commit on `feat/pq-run-harness-a-20261209`.
3. **Addendum 48 equals addendum 41 outside the marked ranges.** Run the script below with addendum 41 and this file:

```python
#!/usr/bin/env python3
"""Step 3 of the reviewer's check (EXPECTED-ADDENDUM-48): addendum 48 equals addendum 41 outside the marked ranges.
Usage: python check_48_against_41.py EXPECTED-ADDENDUM-41.md EXPECTED-ADDENDUM-48.md   (prints OK or fails)"""
import hashlib, re, sys

a41_bytes = open(sys.argv[1], "rb").read()
a41 = a41_bytes.decode().splitlines()
text = open(sys.argv[2], encoding="utf-8").read()
body = text.split("<!-- BEGIN ADDENDUM 41, PUBLIC FORM -->\n", 1)[1].split("\n<!-- END ADDENDUM 41, PUBLIC FORM -->", 1)[0]
marker = re.compile(r"\[lines? (\d+)(?:[–-](\d+))? of addendum 41 held until MAIN COORDINATOR's release; "
    r"addendum 41 sha256 ([0-9a-f]{64})\]")
line = 1
for row in body.splitlines():
    m = marker.fullmatch(row)
    if m:
        first, last = int(m[1]), int(m[2] or m[1])
        assert first == line, ("a marked range out of place", first, line)
        assert m[3] == hashlib.sha256(a41_bytes).hexdigest(), "the marker names another addendum 41"
        line = last + 1
        continue
    assert row == a41[line - 1], ("differs from addendum 41 at its line", line, row)
    line += 1
assert line == len(a41) + 1, ("addendum 48 stops early", line, len(a41))
print(f"OK: addendum 48 equals addendum 41 (sha256 {hashlib.sha256(a41_bytes).hexdigest()}) outside the marked ranges")
```
