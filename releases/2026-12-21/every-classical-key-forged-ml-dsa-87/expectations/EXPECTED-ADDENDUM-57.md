# Expectations addendum 57: one figure's name, one sentence of addendum 56, and the record's transaction totals

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's ruling after research read `afdb8ff0`. It changes no step, no outcome and no refusal row. It changes no stated value and no summary field. Nothing pushed is edited. **Every sentence below that could be lifted into public text is Branch's to word.**

## 1. A figure renamed

Addendum 56 states a figure named "Account 9 unlocked at the end", stated False, at the field `account_9.freeze.locked_at_end`. The field and the value are right: at the end Account 9 is not locked. The name says the opposite of what the figure shows.

**How the rename is made.**
- The driver reads the stated tables by figure name (`harness_a_stated.parse_stated`): a later row with the same name replaces an earlier one, and a row of kind WITHDRAWN takes a name out of the comparison.
- So this addendum withdraws the old name and states the same field under the right name.
- What is compared is one row, at the same field and value. The old name is listed with the withdrawn figures, as every withdrawn figure is, and is never compared.
- The name is in the stated table only: no text of the driver prints it, so no code changes.

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 9 unlocked at the end | WITHDRAWN | — | account_9.freeze.locked_at_end | renamed below: the name said the opposite of what the figure shows |
| Account 9 locked at the end | EXACT | False | account_9.freeze.locked_at_end | the Protector read at the end (addendum 56 section 2) |

## 2. Addendum 56 section 4, one sentence corrected

Addendum 56 section 4 says: "A stolen post-quantum guardian key is what makes the freeze outlast the recovery, at four post-quantum approvals for each lift against its one."

A lift alone is one approved target with two post-quantum approvals. Four is the cost of each attempt to lift the pause and remove the key, which takes two approved targets, as addendum 56 section 3 says.

**Corrected:** "A stolen post-quantum guardian key is what makes the freeze outlast the recovery: each lift takes two post-quantum approvals, and each attempt to lift the pause and remove the key takes four, against the stolen key's one."

## 3. The record's transaction totals (research's finding 48)

The record carries one total per list it publishes, each counted by the record's own files, and never a sum a reader has to reconcile:
- **The run's steps:** `transactions.json`, one row for each transaction the run sent, from the memo to its last step, landed or refused.
- **The sweep-back:** `sweep-back.json`, one row for each transfer that returned SOL after the run, each named by its wallet, with its own outcome.
- **D1's funding,** the one transfer that pays for the run, made before the memo by the payer that deployed the programs. It is recorded in its own funding file and published beside the record as one more named line.

Before the memo, a run on a local validator also makes the passkey deployment record (`run.py attest-local`, paid by the upgrade key). That transaction is setup of the local chain, not part of the run, and on devnet the record already exists.

**How the builder's account of tip 5 differs.** It gave 2,233 transactions (1,934 landed), the in-process node's count of everything sent to it. `transactions.json` lists 2,218 (1,919 landed, 299 refused). The 15 between them are exactly:
- the 14 landed sweep-back transfers in `sweep-back.json`;
- the one deployment-record transaction of the in-process chain's setup.
