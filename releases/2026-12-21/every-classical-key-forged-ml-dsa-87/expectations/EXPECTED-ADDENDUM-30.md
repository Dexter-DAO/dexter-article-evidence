# Expectations addendum 30: six rows of REFUSAL-LINES.md brought into line with addendum 29's rulings

HARNESS A, Thu Dec 10, 2026. Written before attempt 40 and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 29. It applies to `REFUSAL-LINES.md` as pushed at `63983325`. No expectation changes here: addendum 29, section 4, ruled each of these, and this brings the table into line with those rulings.

The table at `63983325` still carried the old expectation in six rows that addendum 29's rulings had changed. Only these columns change:
1. **Account 1, row 4: X1 orders 1 under the lock (1.20).**
   - Program: principal_registry, through Reserve, at `protector.rs:403`, instruction 4 (ruling 1).
   - First stated: seen first in attempt 36, by the seller's lock (claims_core, `funding.rs:714`), recorded as seen and not this step's expectation. The buyer's lock was observed first in the pre-flight.
2. **Account 1, "remove Q" presented when due (1.20):** `GuardianRemoval` 6820 at `recovery.rs:1073` (ruling 2).
3. **Account 1, the guardian replacement presented when due (1.20):** `EndDateNoStrongGuardian` 6837 at `recovery.rs:471` (ruling 3).
4. **Account 1, the end date presented when due (1.20):** `ProtectorSettings` 6810 at `protector_ix.rs:1035` (ruling 4).
5. **Account 1, the old rotate-agent-A request presented by N after the recovery (1.23/1.24):** `ConstraintSeeds` 2006 on `actor` (ruling 5).
6. **Account 7, the guardian replacement presented when due (7.6):** `EndDateNoStrongGuardian` 6837 at `recovery.rs:471` (ruling 3).

For rows 2 to 6, the pre-flight column reads "as expected" and the first-stated column reads "seen first in the pre-flight". The source lines were already in the table; only the names, codes and that one program change.

The ruling held for MAIN COORDINATOR (addendum 29, section 4, item 6: Account 5's 5.6 unlock filing and 5.7) changes no row: those steps' refusals were never in the table, and the driver skips them pending the ruling. F.5 (item 7) lands, so it has no row.

Pre-flight pass 13 (`preflight/20261210T075942Z`) ran against this corrected table, with the driver's file-and-line comparison on, and was clean: 1,602 transactions, 1,380 landed, 222 refused as expected; no exceptions, no mismatches, no missing fields, no payer shortfalls.
