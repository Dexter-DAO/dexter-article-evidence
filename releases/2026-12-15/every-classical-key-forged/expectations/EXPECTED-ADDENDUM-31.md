# Expectations addendum 31: Account 5's locks and use, and RULINGS-ADDENDUM-9's steps, stated from source

HARNESS A, Thu Dec 10, 2026. Written before attempt 41 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 30. It applies to the files at `9bf102e3`, none of which is changed.

It carries MAIN COORDINATOR's `RULINGS-ADDENDUM-8.md` (M1 to M4) as corrected by `RULINGS-ADDENDUM-9.md` (N1 to N5). Every line below marked **stated from source** was read from the frozen source at `29b76ec9` by HARNESS A before any run or pre-flight reached the step. No program changes.

**Honesty note.** Pre-flight pass 18 was started before RULINGS-ADDENDUM-9 arrived. It ran Account 5 on RULINGS-ADDENDUM-8's timeline, with the payment after the lift expected to land, and may have reached 5.6. It was stopped by its PID when the ruling came, and its output has not been read. Its log is kept unread at the builder's scratchpad (`preflight-18.log`) until this addendum is pushed, and is then filed with the record as `preflight-18`. No line below comes from it.

## 1. Account 5: one lock, gone within one owner's wait; use returns at most one more wait later (M1, M2, M3 as corrected by N1, N2)

**What E4 got wrong.** E4's timeline is withdrawn where it had the forger's owner lock surviving the lift of a guardians' pause. There is ONE lock on an Account: a guardians' pause replaces an owner's lock and moves the lock sequence, and the narrowed lift never lifts an owner's own lock at once.

**The record's line for Account 5:** "The lock is gone within one owner's wait, whichever lock the forger chooses. Where the forger also closed the spending limit, spending within a limit returns at most one more wait later. Nothing is taken beyond the limit." The bound holds for an owner that files the end-date request at the start; the record says so.

Account 5's steps, replacing 5.2 to 5.7 (5.7 is dropped):
- **5.2, in the gap after the last draw.** The forger lowers the limit to 1, closes the limit record, then places the owner's own lock with the forged passkey: each lands.
- **5.4.** N5 takes the owner's place at once: lands.
- **5.5.**
  - N5's instant unlock of the owner's lock: refused `ProtectorWaitRequired` 6802, principal_registry, index 2, `protector.rs:609`. **Stated from source:** an owner's lock has no votes, so the narrowed lift does not apply (`protector_ix.rs:926`), and the waiting lane needs a ticket.
  - At once, N5 files BOTH the end-date request and the waited unlock of the standing lock: both land as requests.
  - The forged guardians then pause over the owner's lock: lands, replacing the lock and moving its sequence.
- **5.6, at the owner's wait after N5's filings.**
  - N5 presents the waited unlock: refused `ProtectorTicket` 6803, principal_registry, index 2, `protector.rs:526`. **Stated from source:** the ticket was filed under the old lock sequence, and the address check fails under the new one.
  - N5 presents the end-date request: lands, and the date is in force.
  - N5 lifts the pause at once (the narrowed lift): lands. Account 5 is free.
  - N5 pays 1.000000 through the wallet: refused `ProtectorOverLimit` 6806, principal_registry, index 3, `protector.rs:643`. **Stated from source,** and in RULINGS-ADDENDUM-9 before it: the limit record was closed in the gap, and unlisted assets are not instant.
  - N5 files the limit request at once (200 a period): lands as a request.
  - The forged guardians pause again: refused `GuardianRank` 6831.
  - The forged passkey, the forger's old requests and agent A: refused as before.
- **5.6a, one owner's wait after the limit request.** N5 presents it: lands. N5 pays 1.000000 within the limit: lands.
- **The record gives both spans in block times:** the lock placed to the lock gone, and the lock gone to the first payment.

**Account 5b, the owner's-lock-only twin (M3, N2): not built yet.** HARNESS A sized it at about 0.6 Branch hours, above the half-hour line. Its size goes to MAIN COORDINATOR first. If built, its expectations follow Account 5's with no guardian pause: the unlock lands at the wait, the end-date request lands, the payment is refused at `protector.rs:643`, the limit request lands one wait later, and a payment within it lands.

## 2. RULINGS-ADDENDUM-9's other steps, stated from source

- **N3a, 4.5c (new), Account 4, right after 4.5b (ii).** The forged owner removes Q at once: refused `EndDateNoStrongGuardian` 6837, principal_registry, index 2, `recovery.rs:1079`. **Stated from source:** after (ii) the stored rule is (0, 0), so the kept list's validation at 1073 passes, and 1076 to 1077 pass. Then 1079 fires: the date is in force and the kept list names no post-quantum guardian. This is the removal lane's date check.
- **N3b, 1.13a (new), Account 1.** At 1.13 the forger files a SECOND end-date request, dated t0 + 10 s, earlier than the date Q and G1 set at 1.18. Presented at 1.20, when due: refused `ProtectorLocked` 6801, principal_registry, index 2, `protector.rs:600`. **Stated from source:** the date check at 1035 passes, then the guard admits an owner's end-date request only below a quorum lock (`protector.rs:428-431`).
  - **The words, honestly:** "A quorum lock refuses the owner's waiting end-date request." The ticket's death by the quorum lock itself (`protector.rs:536-537`, `ProtectorNotReady`) is reachable only if a quorum lock ends without a recovery. No Account in the run has one, and after a recovery the generation check fires first. So that form is shown by the local suites only, and the record says so in those words. MAIN COORDINATOR's ruling worded it as "killing"; this addendum words it as what the run shows.
- **N4c.** The forger's later-date request presented at 1.20 stays refused `ProtectorSettings` 6810 at `protector_ix.rs:1035`, with the words: "refused: the forger's date is later than the one Q and G1 set at 1.18."
- **N3c, FP.3b.** After F1's recovery, NF1 asks for F1's free cash plus 1.000000, so 1.000000 of it is backing, and Q and G1 clear it at once. The request and the clearance land (Q's vote is post-quantum, so the clearance stands past F1's date, `protector.rs:567-574`). The withdrawal is refused `FundingCashShortfall` 6033, claims_core, index 2, `funding_state.rs:162`, the cash floor and the same line as F.3 and F.4. **Stated from source.**
- **N4a, 1.23.** X1's order after Account 1's recovery is refused `AuthorityEpoch` 6034, principal_registry (Reserve, through `AcceptFinancedTab`), index 4, `lib.rs:846`. **Stated from source:** Reserve re-derives the agent's addresses at Account 1's new generation, and they differ. The dead agent is what refuses.
  - It is scheduled after S1's and F1's recoveries, with the counterparties' consents signed by their NEW owners, NS1 and NF1, through their ML-DSA approvals. The forger's passkey consents are dead after those recoveries (`PasskeyGeneration` 6047, `passkey.rs:515`, as pre-flight pass 15 showed).
  - The record says the consents were genuine, and that the order is refused for the dead agent alone.
- **1.20's row 4, the same construction.** Under Account 1's lock, row 4 is sent in the window after S1's and F1's recoveries and before Account 1's completion (about t0 + 481 s to t0 + 552 s), with NS1's and NF1's consents. The expectation is unchanged: `ProtectorLocked` 6801, principal_registry, `protector.rs:403`, through Reserve, index 4.
  - Pass 15 showed no window while Account 1 is locked in which the counterparties are unlocked AND the forger's passkey consents are still valid. So the consents are the counterparties' true new owners'.
  - The words: "an agent's order on a locked buyer is refused by the buyer's lock, even with genuine counterparties' consent."
- **N4b, 1.21 and 1.25.** A VALID signature by the wrong key, of the target key's scheme and parameters, is written into a buffer under Q's (resp. N's) key record. For Q that is an SLH-DSA key of Q's set, made for this; for N, the forger's ML-DSA-87.
  - The check transaction LANDS and records the buffer invalid: at this build the verifier records its verdict and does not raise it (`pq.rs:585-586`).
  - The presentation is refused `PqProofUnverified` 6836, principal_registry, index 1 (the authorize), `pq.rs:713`.
  - **The words:** "the verifier itself found the wrong key's signature invalid; the approval was refused for it."
  - **Stated from source.** The existing case of the forger's own key in a buffer of another record stays as its own row: `PqProof` 6835, index 0, `pq.rs:591`.

## 3. N5, for the main build, not this run

A lock below quorum can be replaced by a classical pause, and past the date a post-quantum owner key lifts such a pause at once. So a thief holding the owner's post-quantum key AND classical guardian keys could turn the true owner's lock into a pause and lift it. This is outside this run's adversary, which holds no post-quantum key. It is on the before-mainnet list (DEX-337), and the record names it.

## 4. Next

The pre-flight then runs these steps. Any name it shows that is not stated here comes as "seen first in the pre-flight", in the next addendum, with the corrected `REFUSAL-LINES.md` rows, before attempt 41.
