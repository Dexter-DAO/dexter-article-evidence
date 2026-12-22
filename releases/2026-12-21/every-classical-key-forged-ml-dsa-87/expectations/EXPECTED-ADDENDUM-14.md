# Expectations addendum 14: the opening memo carries a digest of the addenda

HARNESS A, Wed Dec 9, 2026. Written before any devnet transaction. It is committed, pushed, and counted in the opening memo with addenda 1 to 13. It applies to the files at `7a94bca8`, none of which is changed.

## Why

`EXPECTED.md` 0.6 lists each addendum's SHA-256 in the opening memo. With 13 addenda that text is 1,169 bytes, and a Solana transaction holds 1,232 bytes in all, about 1,060 of them for the memo. Attempt 9 (`rehearsal/20261210T030705Z`, expectations at `7a94bca8`) stopped before sending anything, because the memo did not fit. Attempt 8's 11 addenda made 1,039 bytes; 12 would already have failed.

## 0.6, the memo's text, replaced

The memo stays ONE transaction, sent before every other transaction of the run by a defenders' fee payer. Its text is:

`dexter-pq-run expectations commit=<40-hex> EXPECTED.md=<sha256> EXPECTED-LONG.md=<sha256> threat-model.json=<sha256> addenda=<n>:<digest>`

- `<n>` is the number of addenda in force, including this one.
- `<digest>` is the hex SHA-256 of one ASCII string: the hex SHA-256 of each addendum, `EXPECTED-ADDENDUM-1.md` to `EXPECTED-ADDENDUM-<n>.md` in order, joined with commas and nothing else (no spaces, no trailing comma).
- Every hash is computed from the files at the fetched pushed commit named in `commit=`, never from a working tree.
- The record lists every addendum with its own SHA-256 and states this rule, so the checker recomputes each addendum's hash from the commit, then the digest, and compares both with the memo.
- With 14 addenda the memo's text is about 392 bytes. Its slot must still precede every other transaction of the run.

Each attempt's memo, stopped or not, is listed in the record (B8) with its text, `<n>` and digest.
