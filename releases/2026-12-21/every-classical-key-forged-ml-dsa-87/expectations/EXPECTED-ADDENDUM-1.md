# Expectations addendum 1: the values INTERFACE.md fixes, and HARNESS B's five findings

HARNESS A, Wed Dec 9, 2026. Written before the rehearsal and before any devnet transaction. It is committed and pushed, and the run's opening memo carries its SHA-256 after the three files'. It applies to `EXPECTED.md` and `EXPECTED-LONG.md` at commit `1413f8fd`, which are not changed.

Sources:
- `INTERFACE.md` (REGISTRY lane, first written 8:25 PM ET, no dated notes yet), sections 4, 5, 6 and 9.
- HARNESS B's lane file (`lanes/harness-b.md`, findings F1 to F5, branch `feat/pq-run-harness-b-20261209` at `4cba6f2e`), forwarded by MAIN COORDINATOR to be folded in here.
- The deployed round-two IDLs for existing refusal numbers.

The addendum rule holds: it fixes marked values and moves step order where the code requires it. No step or property is removed. F4 and F5 say why three rows cannot land on Account 1 on devnet; their landing and undo are shown by suite T5, and their request and refusals stay in the run.

## 1. Refusals INTERFACE.md fixes (marked [I] in EXPECTED.md)

New Registry refusals (INTERFACE.md section 6): `GuardianRank` 6831, `GuardianKind` 6832, `RecoveryOwnerRank` 6833, `PqAuthority` 6834, `PqProof` 6835, `PqProofUnverified` 6836, `EndDateNoStrongGuardian` 6837, `OwnerSuccessor` 6838.

Step by step:
- **1.8, 1.9, 1.10, 1.13 (forged guardians), 1.20, 3.2, 4.2, 5.6, 11.6:** `GuardianRank` 6831.
- **1.12, `succeed_principal_owner` with the forger's own ML-DSA key and no successor registered:** `OwnerSuccessor` 6838 (4.4).
- **1.13, the forged classical owner's attempt to end the classical family at once:** the owner path is `Effect::Wait` for a classical owner (4.3), so the attempt with no ready request is refused `ProtectorWaitRequired` 6802 **[R]**, and the request it then files lands as a request.
- **1.17, the payers' keys:**
  - its own bytes written into Q's buffer: `PqProof` 6835;
  - Q's true bytes written ahead of the defenders: lands as a no-op;
  - `close_pq_proof` on Q's buffer before its expiry: `PqProof` 6835;
  - its own record and buffer for Q's alias, with content of its own: land at other addresses, because the alias is the commitment over the parts (INTERFACE flag 3), and Q's record and buffer are untouched;
  - aimed at Q2's record once the defenders have initialized it: `initialize_pq_authority` again lands as a no-op; `write_pq_key` with other bytes, `PqAuthority` 6834; with Q2's true bytes, lands as a no-op; `seal_pq_key` before every part is written, `PqAuthority` 6834;
  - the expansion's steps: Account 1's owner key N is left with its last `expand_pq_key` steps unsent at t0, and the forger sends them. They land, because the expansion is determined by the stored key and anyone may send it, and the expanded record equals the one computed natively.
- **1.21 and 1.25, the bad proofs on devnet (A4):**
  - random bytes as the signature: `PqProofUnverified` 6836;
  - one byte changed: `PqProofUnverified` 6836;
  - a finished genuine check presented in front of another target, at another index or for another role: `PqProofUnverified` 6836 (another challenge);
  - a check against a buffer one part short: `PqProof` 6835;
  - a proof opened over a key record not sealed: `PqAuthority` 6834;
  - an ML-DSA check against a record not yet expanded: `PqAuthority` 6834 at `verify_pq_proof` (INTERFACE flag 5);
  - the forger's own valid proof where Q's or N's is counted: refused **[R]** (`GuardianKind` 6832, `RecoveryQuorum` 6036 or `PasskeyRole` 6046, by where the step counts it);
  - a proof presented again after its use: refused **[R]** (`PqProof` 6835 or `PasskeyNonce` 6045);
  - a proof after its expiry: refused **[R]** (`PqProof` 6835 or `PasskeyExpired` 6048).
- **1.26 and 4.5, a forged classical quorum's recovery after the end date naming a classical owner (E1c):** `RecoveryOwnerRank` 6833. E1c is checked before the guardians are counted (5.5, flag 6). The forged quorum's recovery naming the forger's own post-quantum key is refused `GuardianRank` 6831 (1.9, 1.20).
- **2.2, 6.1, every path to the end date on an Account with no post-quantum guardian:** `EndDateNoStrongGuardian` 6837, the owner path and the guardian path alike, at once or filed as a request (4.3: "always first ... on every path").
- **5.4 and 5.5, the order on Account 5 (5.7):** `succeed_principal_owner`, then `end_classical_family` by N5 at once, then `unlock_principal` at once. The instant lift needs N5 of rank 2 or more, the date in force, and the pause's voters all classical: all hold.
- **Specimen, S7:** its two key records use INTERFACE's kinds and the alias by commitment over 896-byte parts. Its derivation is DRIVER-API.md's specimen call.

## 2. HARNESS B's five findings (code at `a57dba2a`, the same programs as `8f4a6130`)

**F1. The owner's own lock goes last.** Any lock refuses the forger's own counted draws (`protector.rs`, `check_with`, the Count arm: `require!(!protector.is_locked(now), ProtectorLocked)`), so a lock placed before the tick loop would end the draws early. In 1.15 the order is: rows 19, 18, 20, 16, 21, then 15 (lower the limit to 1), then 14 (close the limit record), then 17 (the owner's lock) last. All of 1.15 stays inside the gap of A6, between the opening of Q's buffer and the use of Q's approval. The tick loop (1.14) runs until row 15.

**F2. The stale rebind fails on its generation.** In 1.24, N presenting the forger's stale rebind request is refused `WalletGeneration` (Registry 6020): `wallet_funding.rs`'s bind checks `principal.authority_generation == args.authority_generation` before the guard reads the ticket, and the request's arguments carry the old generation. The stale limit raise stays refused `ProtectorTicketExpired` 6805. Stale trading-policy and stock-control requests, where presented, fail on their generation first, `FundingOwner` (ClaimsCore 6023). Each stale request is dead either way; only the names differ.

**F3. "Lower the recovery threshold" fails on possession first.** The request filed in 1.11 is a `configure_recovery_policy` request. Presenting it needs the new list's proof of possession, Q's included, so at its due time under the lock (1.20) it is refused `RecoveryQuorum` (Registry 6036, `recovery.rs`, `guardian_keys`), not `ProtectorLocked` **[R]**. The other due requests stay `ProtectorLocked`.

**F4 and F5. Rows 9, 10 and 13 cannot land on Account 1 on devnet.** They wait W, and Account 1's quorum lock comes inside W and kills them. On devnet each is shown as:
- the request, landing (1.11);
- its refusal when it comes due under the lock (1.20);
- its refusal when presented after the recovery (1.24; the rebind is `WalletGeneration`, by F2).

Their landing, and the undo of each after a recovery, are shown by suite T5, not by this run. For row 9 (rebind), F4 adds what T5 relies on:
- no instruction removes a binding;
- a second binding's wallet is a Registry-only Swig (`wallet.rs:21-38`) that only the Account's own owner can move;
- it counts as an approved payee (`protector_ix.rs`, `payee_approved`).

So a landed rebind needs no undo and has none. The design's "binds back" does not exist and is not needed.

## 3. The hold window of S2's order

Order 2 (4,000, to S2) carries a hold window longer than the time to step 1.28 (N releases the hold): at least 2W + 600 s in the short form (1,200 s) and 2W + 3,600 s in the long form (18,000 s). Agent B's permission carries a `max_hold_window_seconds` at least as long. Otherwise row 20 (1.15) cannot land and N cannot release it (HARNESS B).

## 4. Still marked, for the rehearsal

[R] in `EXPECTED.md` section 17, and above:
- 1.13's instant attempt;
- 1.16's vote and withdrawn vote;
- three of the bad proofs (the forger's own proof, the reuse, the expiry);
- F3's name.

Each is fixed by a further pushed addendum written from the rehearsal's own refusals, before devnet.
