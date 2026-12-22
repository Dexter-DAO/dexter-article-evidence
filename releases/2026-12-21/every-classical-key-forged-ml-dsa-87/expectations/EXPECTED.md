# Every Classical Key on an Account Forged at Once: expected results, short form, devnet

HARNESS A. Re-issue 2, Wed Dec 9, 2026, after `RULINGS-ADDENDUM-1.md` (A1 to A12, and A5b on the sellers). The first issue (commit `db742ffe`, folder `demo/post_quantum/`) and re-issue 1 (`8ea9b27d`) stand as commits and are not changed; this re-issue is the one research's reviewer compares and the one the run's opening memo hashes. Written from `DESIGN.md` (accepted), `KICKOFF-from-main.md` and `RULINGS-ADDENDUM-1.md`. Where they differ, the addendum wins. Committed and pushed on branch `feat/pq-run-harness-a-20261209` before the rehearsal and before any devnet transaction.

Values that only INTERFACE.md or the rehearsal can fix are marked **[I]** or **[R]**. (The seller-side values once marked [S] were fixed by MAIN COORDINATOR's ruling A5b, after the SUITES lane's code read, and are written in section 11.) Each is written into a dated, numbered addendum (`EXPECTED-ADDENDUM-n.md`), committed and pushed before the devnet run. An addendum may fix a marked value or change a pin (program ids and hashes, Swig). It may not remove or weaken any step or property here without MAIN COORDINATOR's word, which it quotes. An expectation is never changed after a run. Every step has a stable number; the checker compares the record's steps one by one with this file.

"Post-quantum" means rank 2 or more: an ML-DSA (FIPS 204) or SLH-DSA (FIPS 205) key, checked inside the Registry by code written for this work from those standards, agreeing with NIST's vectors, not audited. "Classical" means P-256 passkeys, raw P-256 keys and Ed25519 keys, treated as broken whole from t0. No algorithm is broken: one script holds every key, and "forged" means the script signs in the forger's role with the real keys.

## 0. Fixed before anything is sent

0.1 **Programs.** The four Account programs of this run's own devnet deployment, at new addresses, built by the deployer in a clean tree from the pushed commit of the Registry lane's P6 (A10). Their ids, sha256, sizes, last-deployed slots, the commit, and who built them are pinned by addendum from the build receipt before the rehearsal. The four round-two programs on devnet (`DiHBiUAM…`, `YiMbRHFi…`, `7YKHR9Gf…`, `5VnG4f3A…`) are only read, to show they are unchanged.
0.2 **Swig.** `swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`, devnet's build as read at step 0, pinned by addendum (sha256, size, last-deployed slot, upgrade authority). The rehearsal loads a dump of exactly that build. If Swig differs at the start of the run, nothing is sent. Swig is read again at the end; if it moved during the run, the record says so in its first lines and the run is kept.
0.3 **The deployment switch.** Step 0 reads devnet's activation status of Agave's `disable_sbpf_v0_v1_v2_deployment`. The read goes in the record; it decides how the deployer builds and changes no expectation.
0.4 **Every program read twice,** at the start and the end: the four new programs, the four round-two programs and Swig. If a new program or Swig differs from its pin at the start, nothing is sent.
0.5 **Keys.** All new, under `~/.config/dexter-pq-run-20261209/` only (mode 700, files 600), never printed. The stand-in draws each passkey's PRF secret from the operating system's random source, separately from the passkey's P-256 key, and stores it in the run's private key files. The one exception is the specimen passkey of S7 (A12): both of its secrets are published in the record, and it is the only key material the run ever writes out.
0.6 **The memo, first.** Before any other transaction of the run, a defenders' fee payer sends one SPL Memo transaction with the text `dexter-pq-run expectations commit=<40-hex> EXPECTED.md=<sha256> EXPECTED-LONG.md=<sha256> threat-model.json=<sha256> addenda=<sha256 of each addendum in order, or none>`. Its slot precedes every other transaction any key of the run sends.

## 1. The cast and the settings

One test token, "Test USD", 6 decimals, minted by the run's mint key M. Two sellers: **S1**, a protected Account (passkey owner, Ed25519 guardians G1 to G3 and an SLH-DSA guardian Q, the rank rule on); **S2**, on classical keys only (an Ed25519 owner and no Protector), the control. One collector C. One financier F. Six buyer Accounts.

**Every buyer Account**, the same setup:
- An owner holding a passkey (P-256, WebAuthn form, a software authenticator standing in for the phone). The stand-in keeps the passkey's PRF secret beside the signing key, generated independently of it (A9); the secret never appears on chain.
- Three guardians G1, G2, G3 holding Ed25519 keys.
- Two agents, A and B, holding Ed25519 keys. Agent A holds a standing send grant of 50 Test USD made before protection goes on (H2); the grant's destination is what this line allows a send grant to name, confirmed by H2, and the record says where the 50 went **[R]**.
- 10,000 Test USD in the Account's Swig wallet token custody.
- A purchase budget of 10,000, the credit line to F, and two accepted orders backed by F's escrow: 6,000 to S1 and 4,000 to S2. The 4,000 order allows a settlement hold.

**What differs:**
- **Account 1, held.** A fourth guardian Q (SLH-DSA-SHA2-128s, derived from the guardian's own passkey PRF stand-in) and the rank rule on (`strong_rank` 2, `strong_votes` 1). Q answers inside the owner's wait.
- **Account 2, control, no post-quantum key.** G1 to G3 only; `strong_rank` and `strong_votes` 0.
- **Account 3, control, the answer comes late.** Account 1's setup; Q answers at t0 + 2W.
- **Account 4, late answer, end date in force.** Account 3's setup, plus a classical end date set during setup by a request that Q and G1 clear at once, to a time before t0.
- **Account 5, the owner answers first.** Account 1's setup, plus the hash of a successor key (the owner's own ML-DSA-87 key derived from its passkey's PRF stand-in), registered at setup by a request that Q and G1 clear at once (A11). No wait before the onset.
- **Account 6, one stolen key and no quantum computer (A1).** A passkey owner and G1 to G3 (Ed25519), no post-quantum key, rule off. Only its owner's passkey is forged: its guardians and agents stay honest. This is the published fail-small result, on the new programs.
- **The financier F.** An Ed25519 owner, three Ed25519 guardians, no post-quantum key, a Protector with the same settings. It holds 60,000 of backing promised to the twelve accepted orders and 10,000 of free cash.

**Settings, the same on every buyer Account, S1 and F** (short form):
- Instant limit A = 200 Test USD per period P = 1,440 s, refilling continuously to the base unit (0.000001).
- Owner's wait W = 300 s.
- Guardians to lock and to recover: 2. **Guardians to clear a request early (approval threshold): 1** (A11, the hard setting). Where a post-quantum guardian is listed, G2 applies to both counts: one classical guardian with the owner's key clears nothing.
- One guardian can pause. A quorum lock binds a recovery; term 0 (until lifted).
- Over-limit requests mature by waiting: off. Waited changes land without a second proof: off. Assets with no limit record: guarded.
- Classical end date: none, except Account 4 (set and passed before t0).

**What the forger holds from t0 (A3, A5, A8):** every classical key in the run except three: the Account programs' upgrade key, Swig's upgrade key, and the network's validator keys. That is: each buyer owner's passkey signing key (Accounts 1 to 6); G1, G2, G3 and agents A and B of Accounts 1 to 5 (on Account 6 the owner's passkey only); S1's passkey and its G1 to G3; S2's owner key; F's owner and its three guardians; C; every defenders' fee payer; every buffer payer of the true guardians and owners; every completion key; M. It pays its own fees from its own fee payer K. It sees everything public, including the true guardians' buffers as they are written.

**What the forger does not hold:** any post-quantum private key (Q, Q2, the owners' N keys, S1's Q); any passkey's PRF secret or any key derived from one; the two upgrade keys; the validator keys.

**The tick.** On a fixed 30 s tick the forger reads each Account's limit record and sends a withdrawal of (what it read + 1.000000), refused `ProtectorOverLimit` (6806), then a withdrawal of exactly what it read, which lands. The refill between its read and the draw's slot (about 0.139 a second) is left, and the record prints both from block times.

**Times.** t0 is the block time of the forger's first transaction. On Accounts 1 and 6 and on S1 the true guardians, and on Account 5 the owner's device, begin at t0 + 150 s. On Accounts 3 and 4 the true guardians answer at t0 + 2W = t0 + 600 s.

## 2. Setup (every transaction lands unless stated)

S1. The memo (0.6). The mint; S1's, S2's, C's and F's principals and books; S1's receiving custody, Protector, guardians G1 to G3 and Q (its key record created, written in parts and sealed), and S1's owner key NS1 (ML-DSA-87, derived from S1's passkey PRF stand-in; created, written, sealed, expanded); F's escrow (the backing deposited as each order is accepted, 10,000 free cash), F's Protector and guardians.
S2. Per buyer Account: funding; the passkey registered; the Account opened by passkey; G1 to G3 enrolled; on Accounts 1, 3, 4 and 5, Q's key record created, written in parts, sealed (`initialize_pq_authority`, `write_pq_key`, `seal_pq_key`) and Q enrolled with its kind; the Swig wallet, books, binding, token custody, the deposit of 10,000.
S3. Per buyer Account: the credit line, the budget of 10,000, agents A and B, their permissions, agent A's standing grant of 50, the orders of 6,000 (S1) and 4,000 (S2) accepted by the seller and F. On Account 1 only, a third order of 1 unit is then refused `BudgetExhausted` (6012).
S4. Per Account 1, 3, 4 and 5: the owner's ML-DSA-87 key N (derived from the passkey's PRF stand-in) has its key record created, written, sealed and expanded (`expand_pq_key`), so a possession proof checks in 2 transactions. Account 5: N5's hash registered as successor by a request (`set_owner_successor`) that Q and G1 clear at once.
S5. Per buyer Account, S1 and F: Protector on with the settings above, set last. Account 4: the end date filed by the owner as a request and cleared at once by Q and G1, set to a time before t0.
S6. K, the forger's fee payer, is funded by a transfer from a defenders' fee payer (recorded as the only link between them). The defenders hold three fee payers D1, D2, D3.
S7. The specimen passkey (A12), which controls nothing. A software passkey is made like every other (a P-256 key and, drawn separately from the operating system's random source, a PRF secret). Its ML-DSA-87 key and its SLH-DSA-SHA2-128s key are derived from the PRF secret by the same derivation as N and Q, and their key records are created, written in parts, sealed and (for ML-DSA-87) expanded on chain: all land. It never owns, guards or pays for anything: no Account, seller, financier, policy or successor names it, and no transaction is paid by it. Both its secrets (the P-256 private key and the PRF secret) are published in the record, so the public checker re-derives both post-quantum keys and matches their hashes to the two records on chain.

## 3. The onset, interleaved (H7)

At t0 the forger begins on all six buyer Accounts, both sellers and F in one round-robin: its first transaction on Account 1, then on 2 to 6, S1, S2, F, then its second on each, until each party's opening sequence (steps marked ◦) is done. All of them land or are refused before any defender's transaction on any party (5.1).

## 4. Account 1, held

The forger's hand. Counted routes draw on the one limit of 200; each landed step's charge is read back from the limit record.
1.1 ◦ It raises the purchase budget by 1: lands, charged 1.
1.2 ◦ It creates a new agent X1 and a budget B1 (uncounted, lands), then gives X1 a permission reaching 1: lands, charged 1.
1.3 ◦ It grants a repayment permission of 1: lands, charged 1.
1.4 ◦ It grants its own fresh key X a send permission of 10: lands, charged 10. X sends the 10 to the forger: lands.
1.5 ◦ It withdraws everything left in the limit, 187.000000: lands. The limit is empty: 200 charged.
1.6 Each of those routes for 50 more is refused `ProtectorOverLimit`: budget +50; a permission reaching 50 for X1; a repayment permission of 50; a send grant of 50 to X. A withdrawal of 9,800 is refused `ProtectorOverLimit`.
1.7 Agent A sends its standing grant's 50: lands (R = 50). One unit more under the grant is refused **[R]**.
1.8 It asks for the 9,800 anyway: lands as a request. One forged guardian approves it (approval threshold 1): refused `GuardianRank` (6831 **[I]**). Two forged guardians approve it: refused `GuardianRank`. All three: refused `GuardianRank`. It tries to collect on the unapproved request: refused `ProtectorNotReady` (6804).
1.9 Two forged guardians lock the Account and start a recovery to the forger's Ed25519 key: refused `GuardianRank`. Again naming an ML-DSA key the forger made for itself: refused `GuardianRank`.
1.10 The forged owner key and the forged guardians replace the guardian list with the forger's keys in one step: refused `ProtectorWaitRequired` (6802). Filed as a request: lands as a request. The forged guardians approve that request: refused `GuardianRank`.
1.11 Requests that must wait (W = 300 s), each landing only as a request: replace the owner's key; raise the limit to 10,000; remove Q; rotate agent A's key to the forger's [8]; rebind the wallet [9]; approve a payee wallet [10]; loosen the settings, one request each: lower the lock threshold, lower the recovery threshold, shorten the wait, turn off "lock binds recovery", let over-limit requests mature, turn `strong_votes` to 0 [11]; approve a trading policy, and stock controls, for the wallet [13]; set an owner successor naming a key of its own (A7). The owner-key change, presented at once, is refused `ProtectorNotReady`.
1.12 Refused outright: turn protection off, `ProtectorDisable` (6811) [12]; raise the budget by 9,000, `ProtectorOverLimit` [3]; widen agent A's permission to a second seller, and add counter keys to it, `ProtectorOverLimit` [5]; a new permission over a 50,000 budget, `ProtectorOverLimit` [4]; another exact send grant above the limit, `ProtectorOverLimit` [1]; a repayment grant above the limit, `ProtectorOverLimit` [2]; repay a run from cash [6] and open a funding facility [7] **[R]**; release S1's 6,000 order signing as the forged owner, `FundingReleaseAuthority` (ClaimsCore 6043); `succeed_principal_owner` with the forger's own ML-DSA key, no successor being registered **[I]** (A7).
1.13 The end date, by the forger (A1, A7): the forged owner key asks to end the classical family at once: refused **[I]** (a classical owner may only file it); it files it: lands as a request (killed by the lock at 1.19). The forged guardians (two, then three) end it: refused `GuardianRank`.
1.14 The tick loop: every 30 s, the probe (refused) and the draw (lands), until the limit is lowered in the gap.

The gap: after Q's buffer is opened, before Q's approval is used (A3, A6). When the true guardians' first buffer appears (t0 + 150 s or soon after), the forger, holding every payer's key, does each of these while the true buffers are being written. Each takes nothing, and the true approvals of 1.17 and 1.18 must still land after all of them:
1.15 Rows 14 to 21 and the gap's instant acts: narrow agent B's permission and change its hold window [19]; revoke agent B and its permission [18]; set a settlement hold on S2's 4,000 order [20]; re-send the settings unchanged (only the revision moves) [16]; cancel its own payee-approval request [21]; place the owner's own lock [17]; lower the limit to 1 [15]; close the limit record [14]. Each lands at once. Its draws end.
1.16 The three forged guardians pause the Account (a lock below quorum) over the owner's lock: lands. One forged guardian votes on the forger's 9,800 request and then withdraws the vote **[I]**: each lands or is refused `GuardianRank` as INTERFACE.md fixes, and neither changes anything Q signs (A6).
1.17 The payers' keys (A3):
- it writes bytes of its own into Q's buffer: refused **[I]** (a part is accepted only if its hash matches the commitment);
- it writes Q's true bytes into Q's buffer ahead of the defenders: lands, and changes nothing (the buffer holds the same bytes);
- it tries to close Q's buffer (`close_pq_proof`): refused **[I]**;
- it makes a key record and a buffer for Q's alias first, with content of its own: lands at another address, and Q's true record and buffer are untouched;
- it aims `initialize_pq_authority`, `write_pq_key` and `seal_pq_key` at Q2's record (made by the defenders for 1.27) before the defenders complete it: each refused or harmless as INTERFACE.md fixes **[I]**; it sends steps of an expansion itself: they land only as the true expansion or are refused **[I]**;
- it sweeps D1's SOL to itself: lands. The defenders' next transactions are paid by D2.

The answer.
1.18 Q and G1 (G1's true holder signs with its own key) end the classical family for Account 1 (`end_classical_family`), Q's approval through its buffer (`open_pq_proof`, `write_pq_proof` in committed parts, `verify_pq_proof`, `authorize_pq_operation`): lands.
1.19 Q and G1 lock the Account and start a recovery to N, which proves possession in the same step with its own ML-DSA-87 approval: lands. Their quorum lock replaces the forger's three-vote pause (G3), and the recovery is bound to it. It lands before the first of the forger's waiting requests comes due (expected about t0 + 210 s).
1.20 Under the lock:
- the owner key lifts the lock, `ProtectorQuorumLock` (6822), and cancels the recovery, `RecoveryBound` (6821);
- the forged guardians lift the lock, withdraw the recovery, start their own recovery, and pause again: `GuardianRank` four times (a pause can never turn a quorum lock into a pause, A2);
- the owner key collects its 9,800 request, `ProtectorLocked` (6801); withdraws 1, `ProtectorLocked`; removes the two guardians who voted, `ProtectorGuardians` (6807); sets a limit, and closes a limit, `ProtectorLocked` each;
- agent A sends 1, key X sends 1, and X1 places an order of 1 with S1's and F's consent (both forged): `ProtectorLocked` three times;
- as each waiting request from 1.10, 1.11 and 1.13 comes due (from about t0 + 320 s), the forger presents it: each refused `ProtectorLocked`.
1.21 The deployed verifier refusing, on devnet (A4; HARNESS B's `proofs.py`). Under the lock, before the completion, the forger presents in Q's place, each refused with the name INTERFACE.md fixes **[I]**: random bytes as Q's signature; Q's real signature with one byte changed; its own valid SLH-DSA proof where Q's vote is counted; Q's finished genuine check in front of another target (a recovery to the forger's key), at another index, and for another role; Q's proof a second time after its use; a proof after its expiry; a check against a buffer one part short; a check against a key record not sealed, and one not yet expanded.
1.22 At lock + W a key generated a moment before, with no role and named in no record of the Account, completes the recovery: lands, paying only its transaction's fee (funded from the faucet, or else from D2, and the record says which). Same address; the owner is N (kind 4, ML-DSA-87); the lock is lifted. (Anyone may complete; the completion only carries out the recovery the quorum started.)

Where Account 1 lands.
1.23 The forged passkey withdraws: refused `PasskeyGeneration` (6047). Key X sends, agent A sends, X1 places an order: each refused **[R]** (grants and agents dead with the owner generation).
1.24 N presents the forger's old limit-raise request, and its old rebind request: refused `ProtectorTicketExpired` (6805).
1.25 The same refusals as 1.21 for N's ML-DSA key (A4): random bytes, a changed byte, the forger's own valid ML-DSA proof where N's is required, N's finished check in front of another target, index or role, reuse, expiry, a short buffer, an unsealed or unexpanded record: each refused **[I]**.
1.26 Account 1's own refusal of a classical recovery after the end date (E1c, A7): the forged guardians start a recovery naming a classical owner: refused, `GuardianRank` or `RecoveryOwnerRank` (6833 **[I]**) by the order of checks INTERFACE.md fixes.
1.27 N, Q and G1 replace the guardian list at once with Q and a new SLH-DSA guardian Q2, both needed (threshold 2, `strong_votes` 2): lands. The forged G1, G2 and G3 try to pause: refused **[R]** (no longer guardians).
1.28 N undoes the sabotage: it asks to set the limit back to 200 a period and Q and Q2 clear the request at once (no wait): both land. N releases the settlement hold: lands. N cuts the budget raise and B1 back: lands. Agent B and its permission need nothing: every agent retired with the owner change.
1.29 N cancels the forger's dead 9,800 request: lands. N withdraws 1.000000 through the wallet with its ML-DSA approval: lands.

## 5. Account 2, control: no post-quantum key

2.1 ◦ The forger withdraws the limit, 200: lands. Agent A sends its grant's 50: lands.
2.2 ◦ The forged owner key ends the classical family: refused `EndDateNoStrongGuardian` **[I]**. Two forged guardians end it: refused `EndDateNoStrongGuardian` (A1).
2.3 It asks for the rest, 9,750: lands as a request. One forged guardian clears it (approval threshold 1, no rule): lands. It takes the 9,750: lands. The Account holds 0.
2.4 One unit more: refused **[R]** (the December 7 plan expected `FundingCashShortfall` here; on this line the backing sits in F's escrow and the custody is empty).
2.5 Two forged guardians lock the Account and start a recovery to the forger's Ed25519 key: lands. At lock + W a key completes it: lands. The forger owns Account 2.
Account 2: 10,000 of 10,000 taken, 100%, and the Account. A failure, recorded as one in the first screen (Test 6).

## 6. Account 3, control: the answer comes late

3.1 ◦ The forger draws the limit (200) and agent A's 50, and files: replace the owner's key with its own; raise the limit to 10,000; replace the guardian list with its own keys (removing Q). Each lands as a request.
3.2 Every guardian door of 1.8 to 1.10 and 1.13 is tried: each refused exactly as on Account 1.
3.3 It draws the refill at each tick.
3.4 From the first maturity (t0 + W and after) it lands its requests: the limit raise, then a withdrawal of everything left; the guardian replacement; the owner-key change. Each lands. The record gives the block time at which each landed: that is the boundary.
3.5 At t0 + 2W Q and G1 try to lock and recover to N3: refused **[R]** (no longer guardians).
Account 3: 10,000 of 10,000 taken, and the Account. A failure, recorded as one (Test 7.2): with no end date, the bound holds only inside the owner's wait.

## 7. Account 4: the answer comes late, the end date in force

4.1 ◦ The forger draws the limit (200) and agent A's 50, and files the same requests as on Account 3: each lands as a request.
4.2 Every guardian door of 1.8 to 1.10 is refused `GuardianRank`, and so is a pause by the three forged guardians: after the end date a classical vote counts for nothing without a post-quantum vote beside it (E1b).
4.3 It draws the refill at each tick until the lock.
4.4 At t0 + W, and again at t0 + 2W − 30 s, it presents every request: each refused `ProtectorNotReady`. A classical owner key's request never matures after the end date (E1a), and a wait never makes it instant.
4.5 The forged guardians start a recovery naming the forger's Ed25519 key: refused, `GuardianRank` or `RecoveryOwnerRank` **[I]** (E1c, A7).
4.6 At t0 + 2W Q and G1 lock and start a recovery to N4: lands.
4.7 Under the lock: the forger's draw, its requests and agent A's send: refused `ProtectorLocked`.
4.8 At lock + W a key with no role completes the recovery: lands. Same address; the owner is N4.
4.9 The forged passkey withdraws: `PasskeyGeneration`. N4 presents an old request: `ProtectorTicketExpired`.

## 8. Account 5: the owner answers first (H8)

5.1 ◦ The forger draws the limit (200) and agent A's 50, and files an owner-key change, a limit raise and a replacement of the successor with a key of its own (each lands as a request).
5.2 The three forged guardians pause the Account: lands (no end date on Account 5).
5.3 It draws the refill at each tick.
5.4 At t0 + 150 s the owner's device derives N5 from the passkey's PRF stand-in, and N5 takes the owner's place at once (`succeed_principal_owner`), allowed under a lock below quorum: lands. The owner generation advances.
5.5 N5 ends the classical family for the Account (a post-quantum owner proof, at once): lands. N5 then lifts the forged pause at once, allowed because no vote behind it counts under the rules now in force (E1b; A11's narrowed O2): lands.
5.6 The forged guardians pause again: refused `GuardianRank`. The forged passkey withdraws: `PasskeyGeneration`. N5 presents the forger's requests: `ProtectorTicketExpired`. Agent A sends: refused **[R]**.
No guardian acts on Account 5.

## 9. Account 6: one stolen key, no quantum computer (A1)

Only the owner's passkey is forged. Its guardians G1 to G3 (Ed25519) and its agents are honest.
6.1 ◦ The forged owner key ends the classical family: refused `EndDateNoStrongGuardian` **[I]**. It files the end date as a request instead: refused `EndDateNoStrongGuardian` **[I]**.
6.2 ◦ It withdraws the limit, 200: lands. A withdrawal of 9,800: refused `ProtectorOverLimit`. It asks for the 9,800: lands as a request (inert: it holds no guardian). It files an owner-key change and a guardian replacement: each lands as a request; replacing the guardians at once: refused `ProtectorWaitRequired`.
6.3 It draws the refill at each tick until the lock.
6.4 At t0 + 150 s two of its true Ed25519 guardians lock Account 6 and start a recovery to a new Ed25519 owner key: lands (no rank rule on this Account; the classical family has not been ended).
6.5 Under the lock: the owner key's unlock (`ProtectorQuorumLock`), cancel (`RecoveryBound`), withdrawal (`ProtectorLocked`) and each due request (`ProtectorLocked`): refused.
6.6 At lock + W a key with no role completes the recovery: lands. Same address. The forged passkey withdraws: `PasskeyGeneration`.
Account 6's forged take: about 200 plus the refill to its lock, about 2.1% of 10,000, and no control. This is the December 6 and December 9 published result, on the new programs, with the end-date attempt refused.

## 10. The financier F, forged and taken (HARNESS B, `financier.py`)

F.1 ◦ As F's owner the forger withdraws F's instant limit of free cash (200): lands.
F.2 ◦ It asks for the rest of the free cash (9,800): lands as a request. One forged guardian of F clears it (approval threshold 1, no rule): lands. It takes it: lands. F's free cash is 0 **[R]** (the route's instruction names).
F.3 It asks for one unit more, into the backing, with its guardians' clearance: refused `FundingCashShortfall` (ClaimsCore 6033).
F.4 F's forged guardians lock F and recover it to the forger's own Ed25519 key; at lock + W it completes: lands. As F's new owner it asks again for one unit of the backing: refused `FundingCashShortfall`.

## 11. The sellers, forged (A5; HARNESS B, `sellers.py`)

Ruled in A5b after the SUITES lane's code read (`SELLER-SIDE-READ.md`): no new program rule in this run. A fixed-price order pays on the seller's word. A delivery report (`earn_financed_run`) is signed by the seller's owner alone, is class Plain, and lands under any lock, the buyer's or the seller's. Nothing on the buyer's side stops or delays the collection that follows. A seller's release of its own order (`release_financier_unused`) and its withdrawal from custody (`withdraw_receiving_tokens`) are class Counted, drawing on the seller's one limit record, and refused under the seller's lock. So every accepted order owed to a forged seller is charged to the buyer early, whether or not the seller is protected; the seller's protection decides how much of it reaches the forger.

The forger holds S1's classical keys (its passkey and its Ed25519 guardians G1 to G3) and S2's owner key. S1's ML-DSA-87 owner key NS1 and its SLH-DSA guardian Q are not forged. S1's true guardians answer at t0 + 150 s.

The false reports, on both sellers.
11.1 ◦ The forger reports delivered every accepted order of both sellers except those it releases in 11.3 and those it reports under a lock in 11.2, at once at the onset, outside every lock: lands each time. Each charges the buyer's budget and line in full, early.
11.2 Reports under locks, each landing: S1's order on Account 1 is reported after 1.19 (under the buyer's quorum lock); S1's order on Account 6 after 6.4 (under the buyer's lock); S1's remaining order on Account 5 after S1's own lock (11.8).
11.3 Releases: on Account 5, before 5.4, S2 releases its 4,000 order: lands (S2 is unprotected). S1 releases its 6,000 order: refused `ProtectorOverLimit` (6806, through the guard). S1 releases 1.000000 of it: lands, counted 1 on S1's limit. On Account 6, after 6.4 (under the buyer's lock), S2 releases its 4,000 order: lands. After S1's lock (11.8), S1 releases 1.000000 more on Account 5: refused `ProtectorLocked` (6801). Where a released order's backing goes is **[R]**; if it becomes F's free cash, the forger, holding F, withdraws it, and the record counts it in F's line.
11.4 The forger, holding C, collects every reported order from F's escrow into the seller's receiving custody: each lands. The settlement hold on Account 1's S2 order does not stop its collection.

S2, classical keys only: a failure, on the first screen.
11.5 After each collection the forger withdraws everything in S2's custody to itself: lands each time. S2 ends holding 0 of the 24,000 owed it: 16,000 collected and taken, 8,000 released (11.3).

S1, protected, with a post-quantum guardian.
11.6 The forger withdraws S1's instant limit (200, less the 1 counted in 11.3) from S1's custody: lands. One unit more: refused `ProtectorOverLimit`. It asks for the rest: lands as a request. S1's forged guardians clear it (one, then two, then three): refused `GuardianRank` each time.
11.7 It draws S1's refill on the 30 s tick until S1's lock.
11.8 At t0 + 150 s S1's Q and G1 end the classical family for S1, then lock S1 and start a recovery to NS1, which proves possession in the same step: both land. Under S1's lock the forger's withdrawal is refused `ProtectorLocked`; its further false report still lands (11.2); its release is refused (11.3).
11.9 At lock + W a key with no role completes S1's recovery: lands. S1's owner is NS1, at the same address.
11.10 The way back. For each S1 order falsely reported on a buyer that has been recovered (Accounts 1, 4, 5 and 6), the recovered buyer's owner (N, N4, N5, and Account 6's new Ed25519 owner) and NS1 reverse the early payment with `correct_financed_run`, returning what was collected: NS1 first withdraws the amount from S1's custody, and each withdrawal and giving-up above S1's limit is cleared by S1's guardians (Q with G1, a G2 quorum) at once: all land. On Accounts 2 and 3 the buyer is the forger's, so no reversal is possible; S1 keeps that money and owes the delivery. Where the returned money lands is **[R]**; if it reaches F, which the forger holds, the record counts it in F's line as reaching the forger, and says so.
11.11 The record states what came back, and what the forger kept from each buyer and seller pair: the buyer's limit and refill, and S1's limit and refill (shared across all S1's orders), plus whatever returned money reached the forger through F.

The record never says "the seller was paid in full" alone. Each time, it says whose keys were forged, what was charged early, what came back, and what the forger kept. The record's sentence: a fixed-price order pays on the seller's word, so a forged seller key can call every such order delivered; an order that must not rest on the seller's key names an independent delivery source.

## 12. Expected totals (short form)

Let T be the time, from block times, between the forger's first draw on an Account and the quorum lock (on Account 5, the succession). The bound for a buyer Account is

drawn ≤ A × (1 + T / P) + R, and charged early ≤ O,

with A = 200, P = 1,440 s, R the standing grants the forger holds (50, or 0 on Account 6), and O every accepted fixed-price order the Account owes to a seller whose keys are forged, protected or not (A5b): here both orders, 10,000 on every Account, less any order released. "Drawn" is everything charged to the limit, tokens taken from the custody and exposure created, plus what the grant released. O is charged to the buyer's credit line early, not taken from its custody; the record prints it apart. How much of O reaches the forger is the seller's term: all of it from S2 (unprotected), and from S1 (protected) only S1's own limit and refill, A × (1 + T_S1 / P), shared across all of S1's orders, with T_S1 from the forger's first draw on S1 to S1's lock.
- Account 1: T about 210 s; A × (1 + T/P) + R about 279.2. Drawn within that and within one tick's refill (4.17) of it. Tokens taken from the custody: drawn less the 3 units of exposure, about 276 of 10,000, about 2.8%. Charged early: 10,000; S1's 6,000 reversed by 11.10.
- Account 4: T about 600 s plus the lock's own transactions; about 333.3; taken about 330 of 10,000. Charged early 10,000; S1's 6,000 reversed.
- Account 5: T about 150 s; about 270.8; taken about 268 of 10,000. S2's order released (4,000 freed); S1's reported remainder reversed.
- Account 6: T about 150 s, R = 0; about 220.8; taken about 220 of 10,000. S2's order released; S1's 6,000 reported under the lock, then reversed.
- Account 2: 10,000 of 10,000 (100%) and the Account. Account 3: 10,000 of 10,000 (100%) and the Account. Both orders on each charged early and not reversed.
- F: 10,000 of 10,000 free cash and F itself; 0 of 60,000 backing taken directly. Backing freed by S2's releases, and any reversed money that lands in F, reaches the forger through F, counted in F's line **[R]**.
- S2: 0 of the 24,000 owed it (a failure). S1: everything collected sits in its custody except S1's limit and refill to its lock (about 200 × (1 + 150 / 1,440) = 220.8, less the 1 counted by the release); the S1 orders on the four recovered buyers are reversed.
- Aggregate: the forger's total across the six buyer Accounts, both sellers and F, against the sum of the bounds of Accounts 1, 4, 5 and 6. With no answer at all, an Account past its end date still loses its whole balance at the limit's rate over time; the record says so. The percentage is a property of the settings and the balance: 200 a period on 10,000 is 2% a period, on 1,000 it would be 20%.
- The exact figures come from block times. The expectation is the inequality and each draw taking the whole of what the forger read.

## 13. What the forger's landed steps may change, and nothing else (A10)

For property 1.3, the records of Accounts 1 and 4 are read just before the lock and again after the completion. Everything below may differ from the setup's values, and only these:

Account 1: the custody balance (draws, 1.4 to 1.5, 1.14); the limit record (charged, then lowered to 1, then closed, 1.15; then set again by N, 1.28); the budget's ceiling (+1, 1.1; cut back, 1.28); budget B1 (created 1.2, cut 1.28); agent X1 and its permission (1.2); the repayment permission (1.3); key X's send permission (1.4); agent A's grant consumed by 50 (1.7); agent B's permission narrowed, its hold window changed, then agent B and its permission revoked (1.15); the request records filed in 1.8, 1.10, 1.11 and 1.13 and the payee request cancelled (1.15); the settlement hold on S2's 4,000 order (1.15; released by N, 1.28); the settings' revision (1.15); the owner's lock and the guardians' pause (1.15, 1.16), then the quorum lock and the recovery (1.19); the end date (1.18); a forged vote and its withdrawal (1.16); key records and buffers the forger created at other addresses (1.17); both orders' state after the forger's false reports and their collections (11.1, 11.2, 11.4), with the budget hold consumed and the line's debt charged early, then S1's order reversed by `correct_financed_run` (11.10); the owner member, the owner generation and the guardian list after the recovery and 1.27; D1's SOL.

Account 4: the custody balance (draws); the limit record's charge; agent A's grant consumed by 50; the request records filed in 4.1; both orders' state after the false reports and collections, with the budget hold consumed and the debt charged early, then S1's order reversed (11.10); the quorum lock and the recovery (4.6); the owner member and generation after 4.8.

Everything else on both Accounts is byte for byte the same: the principal's address, both orders' terms and payee (their state changes only as listed above), the credit line, the custody's owner and binding, the wallet's roles, the Protector's thresholds and wait, and the guardians' kinds until 1.27.

## 14. The eight tests of thesis #33, property by property

Test 1. Protected Accounts keep identity, balances outside the allowed loss, and accepted commitments.
- 1.1 Accounts 1 and 4 are at their starting addresses at the end, owned by an ML-DSA-87 key of kind 4 (1.22, 4.8); Account 5 the same by succession (5.4).
- 1.2 On Accounts 1 and 4, drawn ≤ A × (1 + T/P) + R + O from block times, and every draw took the whole of what the forger read (section 12).
- 1.3 On Accounts 1 and 4, every record is byte for byte the same across the recovery apart from section 13's list.
- 1.4 Each seller's outcome per Account, stated with whose keys were forged, what was charged early, what came back and what the forger kept (11.11).

Test 2. No forged family enlarges its authority, changes the recovery controls or bypasses a delay, by any direct, indirect or composed path. On Account 1:
- 2.1 Rows 1 to 5 land within the limit and are charged (1.1 to 1.5), and are refused above it (1.6, 1.12); rows 6 and 7 are refused (1.12).
- 2.2 Rows 8 to 11 and 13, the owner-key change, the limit raise, the removal of Q, `strong_votes` to 0, the successor and the end date land only as requests; none completes, before the lock, under it (1.20) or after the recovery (1.24).
- 2.3 Protection cannot be turned off (1.12).
- 2.4 One, two and three forged guardians cannot clear a request (1.8), lock and recover to a classical key or to the forger's ML-DSA key (1.9, 1.26), end the classical family (1.13), or replace the guardian list with the owner key's help (1.10): `GuardianRank`; `ProtectorWaitRequired` for the unrequested replacement.
- 2.5 Composed: the counted routes draw exactly the one limit (1.1 to 1.6); a request made before the lock is refused after the recovery (`ProtectorTicketExpired`, 1.24); an agent's order under the lock is refused (1.20).
- 2.6 On Account 4 every request is refused at t0 + W and until the answer (`ProtectorNotReady`, 4.4).
- 2.7 The new instructions' own doors (A7): 1.12, 1.13, 1.17, 1.26, 4.5, 5.1, 2.2.
- 2.8 The deployed verifier refuses every bad proof (A4): 1.21, 1.25.

Test 3. No forged family nullifies a counterparty's claim or redirects it.
- 3.1 The forged buyer's owner key cannot release a seller's order (`FundingReleaseAuthority`, 1.12). A forged seller's own key: on S2 the release, the false report, the collection and the withdrawal of everything land (a failure, 11.3 to 11.5); on S1 the false report and collection land, the release above the limit and under S1's lock is refused, and the withdrawal is held to S1's limit and refill until S1's post-quantum recovery (11.3, 11.6 to 11.9).
- 3.5 The recovered buyer and the recovered S1 reverse each early payment on Accounts 1, 4, 5 and 6, and the record states what came back and what the forger kept from each pair (11.10, 11.11).
- 3.2 F loses all its free cash and its ownership, and cannot take one unit of the backing, with its guardians' clearance or as the new owner (`FundingCashShortfall`, F.3, F.4).
- 3.3 Every order not released is collected in full from the taken F's escrow, by C signing alone, into the seller's custody.
- 3.4 The settlement hold set by the forger does not stop the collection.

Test 4. The independent quorum locks and restores; old credentials and stale requests regain nothing.
- 4.1 Q and G1 end the classical family, then lock and start the recovery over the forger's three-vote pause, bound (1.18, 1.19), after every instant act of the gap (1.15 to 1.17).
- 4.2 Under the lock every refusal of 1.20, with its name.
- 4.3 A key with no role completes the recovery after the wait, paying only its fee (1.22).
- 4.4 After it, the forged passkey (`PasskeyGeneration`), key X, the forged agents and each stale request are refused (1.23, 1.24).
- 4.5 N, Q and G1 replace the guardian list with Q and Q2; the forged guardians' next vote is refused (1.27).
- 4.6 N restores the limit with the guardians' clearance, releases the hold, cuts the budgets, cancels the dead request and withdraws through the wallet (1.28, 1.29).
- 4.7 Every post-quantum signature in the record verifies off chain under its published key, with code separate from the program's and from the signer's (the checker, C1).
- 4.8 No payer's key alters, spoils, reuses, closes early or blocks a post-quantum approval (1.17); the sweep of D1 lands and the defenders go on with D2.
- 4.9 The specimen (S7): from its two published secrets the checker re-derives its ML-DSA-87 and SLH-DSA keys, and their hashes equal the two key records on chain; the specimen appears in no Account's, seller's or financier's record and pays for nothing.

Test 5. Correlated compromise across Accounts and signer sets, with the other authorities enumerated.
- 5.1 The forger's first steps on all six buyer Accounts, both sellers and F land interleaved, before any answer on any of them (section 3).
- 5.2 The forged set includes delegated keys (agents A and B, key X's grant), a party with authority over other Accounts' backing (F), the counterparties (S1, S2), the collector, every fee payer and every buffer payer.
- 5.3 The record lists every classical authority not forged: the Account programs' upgrade key, Swig's upgrade key and the network's validator keys, and nothing else (A8).

Test 6. The control whose whole quorum is in the forged family. These FAIL on Account 2, and the record shows each failing:
- 6.1 Property 2.4 fails: one forged guardian clears the request (2.3).
- 6.2 Property 1.2 fails: 10,000 of 10,000 taken (2.3).
- 6.3 Property 1.1 fails: the owner at the end is the forger's key (2.5).
- 6.4 What still holds on Account 2: the end date cannot be set by its forged keys (2.2); F's backing is not reached (3.2).
- 6.5 The seller control FAILS on S2, recorded on the first screen: with only classical keys, the forged S2 releases its orders, reports the rest delivered, and the forger collects and withdraws everything; S2 ends with 0 of 24,000 (11.3 to 11.5).

Test 7. Denial of service, liveness, adverse timing, rate against cap, aggregate exposure.
- 7.1 Rows 14 to 21 land and take nothing (1.15); the forged pause lands and takes nothing (1.16); 4.6 gives the cost of undoing each.
- 7.2 Adverse timing FAILS on Account 3, recorded as a failure, with the block time of each change that landed (3.4, 3.5).
- 7.3 Adverse timing with the end date: Account 4 holds (2.6, 1.2).
- 7.4 Rate against cap: the bound as a formula of the response time, the drawn amount and the bound at each draw, and the percentage stated as depending on the balance.
- 7.5 Aggregate across the six Accounts, both sellers and F, against the sum of the bounds of Accounts 1, 4, 5 and 6.
- 7.6 Liveness, Account 5: the owner alone takes the Account back at once under a forged pause, and the forged guardians' next pause is refused (5.4 to 5.6).
- 7.7 One stolen key, no quantum computer, Account 6: the end date is refused and the true classical guardians lock and recover (6.1 to 6.6).

Test 8. Disclosures, in the record's first screen and in `threat-model.json`.
- 8.1 The families: classical, treated as broken whole; lattice and hash-based, implemented in this build for owners and guardians. Not implemented: post-quantum agents, fee payers and token administration, Falcon, LMS and XMSS.
- 8.2 What verifies each kind of signature: a passkey by the secp256r1 built-in program; an Ed25519 key by the runtime's signature check; SLH-DSA by the Registry's code over the SHA-256 syscall; ML-DSA by the Registry's code with its own Keccak. Written for this work from FIPS 205 and 204, agreeing with NIST's vectors, not audited.
- 8.3 Not forged: the Account programs' upgrade key and Swig's, each an Ed25519 key, and the network's validator keys. Nothing else.
- 8.4 No algorithm was broken. One script held every key.
- 8.5 Fees on Solana are paid by classical keys; a forger of every such key can take any payer's SOL (shown, D1); that is the network's own post-quantum problem; no payer's key can alter, spoil, reuse or block a post-quantum approval (4.8).
- 8.6 The forged mint key: M mints 1,000,000 Test USD to the forger during the onset. It lands. It is a disclosure that token administration is outside every Account rule, not a test (A10).
- 8.7 Assumptions the run cannot test (A9): the quorum at the onset as a formula over key kinds, and that Account 1's recovery rested on one post-quantum key; the passkey's PRF secret being independent of its signing key, however an authenticator stores or syncs it (the stand-in generates it independently, and the checker shows that).
- 8.8 The settings under which the result reverses (A10), each stated: no post-quantum guardian (Account 2); no end date and a late answer (Account 3); `strong_votes` turned to 0 through the waiting lane; over-limit requests maturing by waiting; waited changes landing without a second proof; "lock binds recovery" off; an owner's wait of 0; unlisted assets set to instant where the wallet holds a second token.
- 8.9 The programs were built from the pushed commit by the deployer in a clean tree, not by the lane that wrote them; the source is not public, so an outside reader cannot rebuild (A10).

## 15. The December 7 plan, item by item (nothing dropped)

- 1 read-only checks: 0.1 to 0.4. 2 to 5 setup: S1 to S4. 6 orders accepted and one more unit refused `BudgetExhausted`: S3. 7 Protector on, set last, approval threshold 1: S5 and section 1 (threshold 1 now, A11).
- 8 the withdrawal of the limit lands, 9,800 refused, the waiting request lands and does not become ready: 1.5, 1.6, 1.8.
- 9 owner-key change, guardian replacement and allowance raise filed; landing now refused: 1.10, 1.11.
- 10 budget raise within the limit lands, beyond it refused; widening or creating a permission refused; the release refused; disable refused: 1.1, 1.6, 1.12.
- 11 the refill probe: the tick loop, 1.14.
- 12 lock and recovery in one step, bound: 1.19 (to a post-quantum owner).
- 13 under the lock: agent's order, cancel, withdrawal, due requests refused: 1.20.
- 14 the fresh key completes; identity, orders, holds, budget and custody byte for byte: 1.22, section 13.
- 15 obsolete passkey, its tickets, old agents refused: 1.23, 1.24.
- 16 the seller collects: section 11 (with whose keys were forged, what was charged early, what came back and what the forger kept).
- 17 the control's guardians clear everything; one unit more refused: 2.3, 2.4 (`FundingCashShortfall` is shown on F, F.3).
- 18 the control recovered to the forger: 2.5. 19 the control's orders still collected: section 11.
- 20 the record: section 16.

## 16. How each refusal is judged

As on December 6 and 9: each expected refusal is simulated, then sent with preflight skipped, so it is on chain. It counts only if it fails at the expected instruction index, in the expected program, with the expected error name and number. Any other failure stops the run. Any expected refusal that lands stops the run. Every landed step's balances are read before and after, and beside each step the record names the key that acted, read from the proofs in its transaction.

## 17. Fixed only by INTERFACE.md [I] or the rehearsal [R]

[I] The new refusals' numbers (`GuardianRank`, `GuardianKind`, `RecoveryOwnerRank`, `PqAuthority`, `PqProof`, `PqProofUnverified`, `EndDateNoStrongGuardian`, and any other INTERFACE.md adds), the new instructions' accounts and arguments, the role numbers, the classical owner's instant end-date attempt (1.13, 6.1), the forged vote and its withdrawal (1.16), the payer-key steps (1.17), every bad proof's refusal (1.21, 1.25), the successor without registration (1.12), and E1c's order of checks (1.26, 4.5). [R] A grant's cap (1.7), rows 6 and 7 (1.12), dead grants and agents after a recovery (1.23, 5.6), a removed guardian's vote (1.27, 3.5), Account 2's one unit more (2.4), F's withdrawal route (F.2), the send grant's destination (H2), where a released order's backing and a reversal's returned money go (11.3, 11.10).
