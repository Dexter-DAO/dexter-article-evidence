# Expectations addendum 33: pre-flight pass 19, the recovered financier re-approves its facility, one name seen first

HARNESS A, Thu Dec 10, 2026. Written before attempt 41 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 32, with the corrected `REFUSAL-LINES.md` in the same commit. It applies to the files at `b6baefa8`, none of which is changed apart from that table.

Pre-flight pass 19 (`preflight/20261210T084307Z`, 1,739 transactions, the whole run to the summary on the frozen binaries in one process) ran addenda 31 and 32.

## 1. Held as stated from source (addenda 31 and 32)

- 4.5c: `EndDateNoStrongGuardian` 6837, index 2, `recovery.rs:1079`.
- 1.13a presented at 1.20: `ProtectorLocked` 6801, index 2, `protector.rs:600`.
- FP.3b: `FundingCashShortfall` 6033, claims_core, index 3, `funding_state.rs:162`.
- 5.6, the dead unlock: `ProtectorTicket` 6803, index 2, `protector.rs:526`.
- 5.6, the payment: `ProtectorOverLimit` 6806, index 3, `protector.rs:643`.
- 1.21 and 1.25, the wrong key's valid signature: `PqProofUnverified` 6836, index 1, `pq.rs:713`. The check transaction landed and recorded the signature invalid.
- Account 5's line held: Account 5 is free after the lift and refused at 643. One owner's wait after the limit request, the limit and a payment within it land.

## 2. Row 4 (1.20) and 1.23: the recovered financier must re-approve its facility; FP.5a (new)

Both X1 orders, with NS1's and NF1's ML-DSA consents, were refused `FundingAuthorityGeneration` 6068, claims_core, index 4, `funding_state.rs:31` (`FacilityAuthority::check`), before the Reserve call where the stated checks sit. The source says why (`funding_state.rs:18-19`): "Recovery invalidates this approval without moving or releasing any backing". F1's facility was approved under the old owner generation.

That is a property of the program, and the record states it: **a recovery voids the financier's standing approval of new risk; the backing stays put**. It is not what row 4 and 1.23 test. So a defender step is added and the expectations stay as stated:
- **FP.5a (new), after F1's recovery completes (FP.5).** NF1 re-approves F1's facility with `manage_funding_facility`, at the same commitment limit and the same enabled flag, so nothing is counted against F1's Protector (`funding.rs:465-474`). The approval is restamped at F1's new generation (`funding.rs:476-477`): lands. The record says that the recovered financier re-approved its facility before taking new risk.
- **Row 4 (1.20)** then expects `ProtectorLocked` 6801, principal_registry, `protector.rs:403`, through Reserve, index 4.
- **1.23** expects `AuthorityEpoch` 6034, principal_registry, Reserve, index 4, `lib.rs:846`.

Both are as stated from source in addendum 31. If another check comes first, the next pre-flight shows it and it comes to MAIN COORDINATOR before the attempt.

## 3. Seen first in the pre-flight (Account 5's steps that had been 5.7's)

- **The forged passkey withdraws:** `PasskeyGeneration` 6047, index 1, `passkey.rs:515`. The name is `EXPECTED.md`'s; the line was seen first.
- **Agent A sends after the succession:** `WalletGeneration` 6020, index 0, `spending.rs:537`. Its name was marked [R]; the name and line were seen first.
- **N5 presents the forger's old owner-key change:** `WalletGeneration` 6020, index 2, `ownership.rs:96`, not the `ProtectorTicketExpired` 6805 that `EXPECTED.md` wrote.
  - `rotate_principal_owner` checks the request's own expected owner generation before the guard reads the ticket. This is the same family as 1.24's stale rebind (addendum 1, F2).
  - Refused stays. The name and line are marked "seen first in the pre-flight", as a value changed after observation.

## 4. The table

`REFUSAL-LINES.md` in this commit is the table at `b6baefa8` plus the ten rows above, each with its first-stated column. Two changes come with them:
- Accounts 3's and 4's numbered tick rows are folded into one "draw tick <k>: one unit over" row per party. The driver matches any tick number to it (`c52ff3b9`). The number of ticks drawn depends on the run's pace, so numbered rows would break on the validator.
- Row 4's and 1.23's rows carry the stated lines of section 2, marked not yet reached.
