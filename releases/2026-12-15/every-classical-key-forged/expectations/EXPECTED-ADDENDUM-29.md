# Expectations addendum 29: an order the expectations left open, two marks, and the source line of every refusal

HARNESS A, Wed Dec 9, 2026 (pushed Dec 10 UTC). Written before attempt 40 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 28, together with `REFUSAL-LINES.md` in the same commit. It applies to the files at `2847d930`, none of which is changed. No refusal becomes a landing, and no program changes.

## 1. The order of S1's forged release and S1's report on Account 1 (seen at attempt 39)

Attempt 39 (`rehearsal/20261210T065557Z`) stopped at "S1 (a) release A1 1 under S1's lock". It was refused `FundingRevision` 6039 at instruction 2, raised by `claims-core/src/funding_servicing.rs:180`. That line at `29b76ec9` is `require!(amount>0 && amount<=a.claim.remaining, CoreError::FundingRevision)`: the check that a release asks for no more than is left unearned on the order. It compares no revision; only the error's message mentions one. The stop was first misread as a stale revision, and that reading is withdrawn.

The cause:
- Both of Account 1's S1 orders had been reported before the release: the 4,000 at the onset (11.1), and the 6,000 under Account 1's lock (11.2).
- So the release named an order with nothing left, and the amount check fired before S1's lock was reached.

The expectations never fixed the order of 11.2's report and 11.3's release on Account 1. This addendum fixes it. It is marked as fixing an order the expectations left open, seen at attempt 39:
- **11.3, on Account 1, after S1's lock.** S1's forged release goes BEFORE 11.2's report of the order it names. The driver reads that order's remaining amount from the chain first, and keeps the release's amount within it (1.000000).
- The expected refusal does not change: `ProtectorLocked` 6801, by S1's lock. The raising program and line are given in `REFUSAL-LINES.md`.
- 11.2's report of that order follows and lands, as written.

**The same rule for every forged step that names an order or a limited amount:** the driver reads what is left before building the step, and keeps the amount within it, unless the step's expectation is the amount check itself. The pre-flight lists any step whose amount check would fire before the check its expectation names.

## 2. Two values changed AFTER observation, marked

The record marks both "changed AFTER observation", in those words, beside attempt 3's credit line (addendum 10) and the others already marked.
- **Attempt 27, 1.20 "under the lock: remove the voters".** Attempt 27 reached this step. Its refusal was then renamed by addendum 28, to `ProtectorLocked` 6801 at instruction 2 from `ProtectorGuardians`, after that observation. Addendum 28 had said attempt 28 might reach it first; in fact attempt 27 had already reached it, on a construction fault (`GuardianRemoval` 6820, fixed at `b19f79a0`).
- **Attempt 36, 1.20's row 4 under the lock** (X1's order of 1 with S1's and F1's consent). Attempt 36 saw `ProtectorLocked` 6801 at the expected index, raised by claims_core: `AcceptFinancedTab` calls the Registry's `require_unlocked` (`protector.rs:403`). The driver had named principal_registry. The driver's expected program was then changed to claims_core, after that observation, in a driver commit with no addendum. This addendum records it: the refusal is `ProtectorLocked` 6801, raised inside claims_core's call.

## 3. The source line of every expected refusal (`REFUSAL-LINES.md`)

An error's name is shared between checks; its source line is not. Attempt 39's misreading is exactly that case. So `REFUSAL-LINES.md`, pushed in the same commit as this addendum, gives one row per expected refusal case of the run, read from the frozen source at `29b76ec9`:
- the step;
- the expected error's name and code;
- the program;
- the file and line expected to raise it (the `require!` or `err!` line, not the error's definition);
- whether that line was stated before any run reached the step, or "seen first" in an earlier attempt's refusal log before it was written down.

Where a name is raised from several lines, the row gives the line this step reaches and why.

**Said plainly, so no reader takes the table for more than it is.** The table's 222 rows were drafted by HARNESS A from the pre-flight pass `preflight/20261210T074851Z`. That pass ran the whole run, setup to summary, in one process on LiteSVM, with the frozen `29b76ec9` binaries executing every transaction. Each "raised at" line is the `AnchorError thrown in <file>:<line>` line that pass logged. Each was then read in the frozen source: the 220 rows that have a line each match a `require!` or `err!` naming that error, and the other 2 are Anchor account checks.

So **every source line in the table was observed in the pre-flight before it was written down**. None was stated from the source alone in advance. The column "first stated" concerns the expected NAME and OUTCOME, not the line:
- 179 rows: the name and outcome were stated before any run reached the step;
- the others were seen first in an attempt or in the pre-flight, as each row says.

What the table fixes in advance is every LATER run: attempt 40, and the devnet run. Their refusal logs are compared with lines pushed here before those runs begin.

From this addendum, a refused step counts only if its refusal log names the expected program, error code, instruction index AND file and line. A mismatch in any of them, or a refused step with no row, stops the run like any other.

## 4. Seven questions the pre-flight raised, answered before attempt 40

Each step below stays refused unless it says otherwise. Each has its row in `REFUSAL-LINES.md`, and each was first seen in the pre-flight, marked there.
1. **1.20, row 4 under Account 1's lock** (X1's order of 1). The property is that an agent's order is refused under the BUYER's lock. ClaimsCore checks the seller's lock (`funding.rs:714`). The buyer's lock is checked in the Registry's reservation (`protector.rs:403`, through Reserve, instruction 4). The step is scheduled where the counterparties it names are not locked, so the buyer's lock decides:
   - expected `ProtectorLocked` 6801, principal_registry, `protector.rs:403`, instruction 4;
   - the driver picks that time and records the counterparties' lock state beside the step;
   - attempt 36's refusal by the seller's lock (claims_core, `funding.rs:714`) is recorded as seen, and is not this step's expectation.
2. **1.20, the forger's "remove Q" presented under Account 1's lock:** refused `GuardianRemoval` 6820 at `recovery.rs:1073`. That is the kept list's own validation: the rule asks a post-quantum vote that the kept list cannot give, and it is checked before the E2 check (`:1079`) that addendum 28 named. Refused stays; the name and line change; marked "seen first in the pre-flight".
3. **1.20 (Account 1) and 7.6 (Account 7), the forger's filed guardian replacement presented under the lock:** refused `EndDateNoStrongGuardian` 6837 at `recovery.rs:471`, not `ProtectorLocked`. The date is in force on both, and the new list names no post-quantum guardian. This is the same rule as addendum 28 (3) on Account 4.
4. **1.20, the forger's filed end-date request (1.13) presented on Account 1:** refused `ProtectorSettings` 6810 at `protector_ix.rs:1035`. 1.18 already set an earlier date, and an owner request may only move the date earlier.
5. **1.24, N presenting the forger's old rotate-agent-A request:** refused `ConstraintSeeds` 2006 on the account `actor`. The agent's address is derived with the owner generation (`lib.rs:1107-1108`), so the old generation's agent is not at the address the request names. That is checked before `ProtectorTicketExpired`. The request is dead by the generation either way.
6. **5.6 and 5.7, Account 5's waited unlock of the forger's owner lock: HELD for MAIN COORDINATOR.**
   - The pre-flight shows N5's narrowed lift (5.6) freeing Account 5 entirely, so the forger's owner lock does not survive it.
   - N5's filing of the waited unlock is then refused `ProtectorNotLocked` 6813 (`protector_ix.rs:510`), and 5.7 has nothing to unlock.
   - That differs from E4's timeline, and from the record line "two owner's waits where the forger placed the owner's own lock".
   - Until the ruling, the driver skips 5.6's unlock filing and 5.7, and the record says "skipped pending ruling".
7. **The order of F2's steps (addendum 24).** As scheduled, F.4's ask comes at about t0 + 430 s. So S2's releases fall where addendum 2 wants them: Account 3's at about 431 s, before 2W; Account 2's at about 476 s, under Account 2's lock from about 468 s.
   - 7.6a comes later, at about 855 s, so F.4b takes only the units paid before F.4's ask (the 11.5b twin's).
   - **F.5 (new):** at F2's last step, the forger as F2's owner takes 7.6a's unit by F.2's route: lands. The record names it.
   - The free-cash precondition reads before F.3 and F.4 stay as written (0).
