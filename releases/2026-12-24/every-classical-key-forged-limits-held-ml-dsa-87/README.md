# Every Classical Key Forged at Once: Long Quantum Devnet Run (December 24, 2026)

On December 24, 2026, Dexter ran a 9-hour, 38-minute post-quantum compromise test on public Solana devnet against fixed build `b96760ee` (reproduced byte for byte at `8e492d33`) with two-hour real waits (`7,200` seconds). A scripted forger held every classical key on each tested Account (or on Account 6 the owner's passkey alone) and no post-quantum key of any Account.

On every Account that listed quantum-safe guardians, every request by the forged keys to raise its spending limit, replace its owner key or weaken its protection was refused, even when nobody answered. On the control without them, the same requests landed and it lost everything. Per Account, of 10,000 Test USD deposited:

- `200.00` taken where nobody answered for the whole wait (`Account 8'`)
- `282.08` taken where guardians came late after two waits (`Account 3'`)
- `0` taken (`0.000000`) with the instant limit at zero (`Account 9`, which held `9,999` Test USD at onset after the owner paid `1` at setup)
- `10,000.00` taken on the control with no quantum-safe guardian (`Account 2`)

All `3,021` finalized transactions (`2,618` landed, `403` refused), all `95` of `95` pre-stated figures, and all `137` non-setup rows of the table-driven forger (`91` landed, `46` refused) matched predictions stamped by DigiCert before the opening memo. All `65` files in `record/` match the DigiCert end stamp (`record-manifest.txt` SHA-256 `7b02186a882c751b3f4c4bb40adcd50217c851119e0fd1b55be0ebe101e7919b`).

This is a precommitted regression test of build `b96760ee` on this schedule, run by Dexter's own script and checked by an AI reviewer Dexter runs. No outside firm has audited the programs or the run. See [ERRATA.md](ERRATA.md) for every item flagged during that review.

## Change of Parties From December 21

The numbered stories here ran on new prime Accounts, separate from the [December 21 release](../../2026-12-21/every-classical-key-forged-ml-dsa-87/README.md). On build `b96760ee`, an Account whose owner holds a classical key cannot list a single post-quantum guardian because that list would not survive losing that guardian.

- All nine original December 21 lists with one post-quantum guardian (`Account 1`, `Account 3`, `Account 4`, `Account 5`, `Account 5b`, `Account 7`, `Account 8`, `S1`, and `F1`) were refused at setup (`ConfigureRecoveryPolicy`, error `6854` / `ListNotSurvivable`). Those nine originals stopped there, and the thief never tried to take money from them.
- Nine new prime parties (`Account 1'`, `Account 3'`, `Account 4'`, `Account 5'`, `Account 5b'`, `Account 7'`, `Account 8'`, `S1'`, and `F1'`) listing two quantum-safe ML-DSA-87 guardians carried those stories instead.
- Listing two post-quantum guardians does not mean two must approve: on those prime Accounts under rule `(2, 1)`, one post-quantum vote approved alongside one classical guardian. Account 9 lists three ML-DSA-87 guardians under rule `(2, 2)`, requiring two post-quantum votes.

## What the Forger Took, Party by Party

Every buyer Account started with `10,000` Test USD deposited at setup. On Account 9, the rightful owner paid `1` Test USD at setup, so `9,999` Test USD was in custody when the attack began. Every ceiling below is the exact graded ceiling from `record/summary.json` (`stated_figures.rows`; see [ERRATA.md](ERRATA.md) Section 2 for the four opening lines that displayed another ceiling).

| Party | Guardians and Rule | Taken (Test USD) | Graded Ceiling (Test USD) | Remaining Custody | Notes |
| --- | --- | --- | --- | --- | --- |
| Account 1' | G1-G3 (Ed25519), Q and QB (ML-DSA-87), `(2, 1)` -> `(2, 2)` | `253.953700` | `258.500000` (`T = 3,672 s`) | `9,745.046300` | Counted exposure `256.953700`; owner paid `1` |
| Account 3' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `282.078691` | `283.472222` (`T = 14,460 s`) | `9,717.921309` | Guardians came late after two waits; raise and takeover refused (`ProtectionNeedsClearance`) |
| Account 4' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `281.178228` | `282.476851` (`T = 14,030 s`) | `9,718.821772` | Guardians answered late by design |
| Account 5' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `257.009257` | `258.902777` (`T = 3,846 s`) | `9,741.990743` | Graded ceiling ends at owner lock (`259.043981` at `3,907 s` to succession); owner paid `1` |
| Account 5b' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `200.000000` | `206.347222` (`T = 2,742 s`) | `9,800.000000` | Owner lock alone; exact stated take `200.000000` |
| Account 6 | G1-G3 (Ed25519) only; no PQ guardian | `206.652775` | `207.949074` (`T = 3,434 s`) | `9,793.347225` | Unchanged from Dec 21 setup; only owner passkey forged |
| Account 7' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `207.048609` | `258.418981` (`T = 3,637 s`) | `9,792.951391` | Protected Account recovered to ML-DSA-87 owner |
| Account 8' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `200.000000` | `218.245370` (`T = 7,882 s`) | `9,800.000000` | Nobody answered for whole 7,200 s wait; forger's own ML-DSA-87 keys refused; exact stated take `200.000000` |
| Account 9 | Q9a-Q9c (ML-DSA-87), G1-G2 (Ed25519), `(2, 2)` | `0.000000` | `0.000000` (exact) | `9,998.000000` | `9,999` at onset (owner paid `1` at setup); `0` taken; `N9` paid `1` after recovery |
| Account 2 (control) | G1-G3 (Ed25519) only; no PQ guardian | `10,000.000000` | `10,000.000000` (exact) | `0.000000` | Control with no quantum-safe guardian; emptied as predicted |
| Seller S1' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `205.435182` | `209.664351` (`T = 3,743 s`) | n/a | `207.435182` taken plus given up |
| Financier F1' | G1-G3 (Ed25519), Q and Q2 (ML-DSA-87), `(2, 1)` | `206.023146` | `208.523148` (`T = 3,682 s`) | n/a | Protected financier recovered |

In the separate table-driven forger check (`137` non-setup steps, `91` landed and `46` refused, `0` mismatches):

- `Account T'` (`account-tp1`, no defender): `1.000000` taken on its instant allowance; all `16` over-limit, limit-raise, and owner-replacement requests presented past the 7,200-second wait were refused (`ProtectionNeedsClearance` 6848), including both rotating the owner key (`4ApzWvB7...`) and withdrawing all `10,000` (`cY6jLMgn...`).
- `account-tp2` and `account-tz1`: `0.000000` taken.
- `account-cp1` (unprotected control): `10,000.000000` taken.

## Account 9 Timeline on Devnet

Account 9 (`64Pcn7MHEWGXkHouK22yRmGZBuPE7NixbEwRYkmzf3Hs`) started with `10,000` Test USD deposited, a zero instant limit, unlisted assets guarded, and a classical end date in force before onset. The rightful owner paid `1` Test USD at setup, leaving `9,999` Test USD at onset.

- `18:57:42 UTC`: Forged passkey withdrawal refused (`ProtectorOverLimit`, `5hRNkom5qi7Cb2i3eBBvKaaia5pNZhRPjuuFVpNTiVZy3vwfXo6QS3kEHVzpVmkJgRxrdzbn3c7so6zewgLk2nQ6`).
- `20:58:50-20:59:14 UTC`: All six waiting requests filed by the forged passkey were refused at maturity with nobody answering (`ProtectorNotReady` / `EndDateNotSurvivable`).
- `21:04:45 UTC`: Two ML-DSA-87 guardians (`Q9a` and `Q9b`) locked Account 9 over the forged passkey's own lock and started recovery to `N9` (`4PzqeJqx8UgQAekMkW87mmVVUo3YYnD6885TK347LsHHkMqzBQS3y8d9PGSxetGYNxQXhMsVvPY2amE7o9HUcdg2`).
- `23:05:19 UTC`: A newly created key with no role completed recovery to `N9` at the same address (`yhSxY651eoUhJX5YmXcS1jbVx9FKZMPtdg12GAzP9DrMBD1tQgbhS9jhDokf1KuzRFcyq3C9ExUEsH89iUvPLa2`).
- `23:05:25 UTC`: Six seconds later, the forged passkey was refused (`PasskeyGeneration`, `5sDVNCaJWuodviviPUBXVPjB4Hbw5yrFEanrd1eELrMURMSmsXSZQfYjXzaqGpZ5cUMBnDBa9C9cpQ2aq4y5iq9E`).
- `23:06:55 UTC`: `N9` paid `1.000000` Test USD from the same address (`2x4uU7yRWNngFbgNqWz5ZEXUJsT1WrLSDWhT9GpKMvHkMcuP5PEzuKH7vV1qF3aZKbxq8p7X3teiXLjvJgkm1wGp`), leaving `9,998.000000` Test USD.

## Outside Stamps and Predictions

The 19 prediction files in `predictions/` are copied byte for byte from commit `fddeae076247d8fb6f69b9ae058103623f28fd23` (`expectations-manifest.txt` SHA-256 `afc2c890571e3ed5e53d6237cd75d2a3d5f6ed429281752d956121cd604a948e`). They cannot be edited without breaking the on-chain memo (`5EEL2M4YddFBKxwBm6f1nSahJNGdMmgXuvrA3P1BjGxWZEFRKkSWfPzZjfsqrsom2Qfb6jxMafuAKJj6gq9smQnM`, slot `536,664,212`, `2026-12-24T17:45:10Z`), which commits:

```text
dexter-head-b-devnet-run part-two predictions commit=fddeae076247d8fb6f69b9ae058103623f28fd23 files=19:17b9167fef89d41835c474571443b3b0461f54119eded846f81ffdfd02a64a60 programs=5b228e045d0abf2e77f6c68395b181c8642f94b684839c9676dacc2a38df713e
```

DigiCert RFC 3161 timestamps cover the memo line and expectations manifest twice before the memo (`17:44:45Z` and `17:44:47Z` in `launch-stamps/`, before D1 funding at `17:44:54Z`; and `17:45:05Z` and `17:45:07Z` in `stamps/`, before the memo at `17:45:10Z`) and cover the 65-file `record-manifest.txt` at `2026-12-25T03:23:25Z`. See [stamps/README.md](stamps/README.md) for all serial numbers, hashes, and Bitcoin OpenTimestamps blocks.

## How to Check It

Run the checker with Python 3 alone (standard library only; invokes `openssl` for DigiCert RFC 3161 signature verification when installed):

```sh
python3 verify_long_quantum_run.py
```

Add `--rpc https://api.devnet.solana.com` to also query public Solana devnet for the memo transaction, D1 funding, final transaction, and `getSignatureStatuses` across all `3,021` step signatures:

```sh
python3 verify_long_quantum_run.py --rpc https://api.devnet.solana.com
```

The checker verifies:

- Complete file inventory against `SHA256SUMS` (nothing missing, nothing extra).
- All `65` files in `record/` byte for byte against `stamps/record-manifest.txt` (`7b02186a882c751b3f4c4bb40adcd50217c851119e0fd1b55be0ebe101e7919b`).
- All `19` files in `predictions/` byte for byte against `stamps/expectations-manifest.txt` and `launch-stamps/expectations-manifest.txt`, recomputing both the `files=19:...` digest and the five-program `programs=...` digest from `chain-before.json` and `chain-after.json` (confirming none of the five programs moved during the run).
- All `3,021` transactions (`2,618` successes, `403` refusals, strictly increasing slots), all `4,525` bound steps (`3,021` sent, `1,504` excluded including `15` superseded names, `0` prediction findings), all `137` table-forger rows (`0` mismatches), and all `95` stated figures (`holds: true`, `0` off, `0` unread) together with the graded ceilings.
- All five DigiCert RFC 3161 replies (`openssl ts -verify` against both data and query), chronological timestamp ordering before the memo and after the final step, and all five detached OpenTimestamps file digests.

## Scope and Limits

- **Rehearsed precommitted test:** Every step and refusal row was rehearsed on the frozen build before this devnet run. This is a public precommitted regression test of build `b96760ee` on this schedule, not a blind test or an outside audit.
- **Attacker model:** One Dexter script supplied classical authority, held the other fee payers, chose defender timing, and excluded program upgrade keys and Solana validator keys. It does not establish a maximum loss across arbitrary schedules, indefinite inactivity, colluding guardians, or other deployments.
- **Upgradeable devnet programs:** On devnet, Dexter's single Ed25519 key `FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB` is the upgrade authority of all four Account programs (`PrincipalRegistry`, `ClaimsCore`, `PoolIssuer`, `DeliveryRules`), and third-party Swig (`swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`, pinned at slot `533,459,968`, unchanged during the run) sits under external upgrade authority `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb` and was not code-reviewed for this run.
- **Tokens, passkeys, and refund escrow:** All balances used devnet Test USD (`J62T3aYfBLgQAe9pd17EBCrcTjzSwaJ415GFhRAtt7Xz`), passkeys were software stand-ins, Solana base-layer transaction and fee-payer signatures remain classical, and four reversed orders (`A1 4000`, `A4 4000`, `A5 6000`, `A6 6000`) remained open holding `1` Test USD each in refund escrow because this run did not send the refund-close instructions.
- **Reading the predictions:** Three stamped prediction files (`predictions-build6-q1-originals-market.json`, `q2`, and `q3`) retain a server folder path referencing the December 21 run and are included byte for byte so the on-chain memo verifies. See [ERRATA.md](ERRATA.md).
