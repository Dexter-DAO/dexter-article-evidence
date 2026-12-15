# Every Classical Key on an Account Forged at Once (Post-Quantum Devnet Run, December 14-15, 2026)

On December 14-15, 2026, Dexter ran a seven-hour compromise experiment with two-hour real waits (`7,200` seconds) on public Solana devnet. A scripted forger held classical signing capability across every classical key on each tested Account (both the owner's passkey and classical guardian keys), while defenders held post-quantum keys (`ML-DSA-87` for owners, `SLH-DSA-SHA2-128s` for guardians).

Across **1,915 finalized devnet transactions** in Attempt 2 (`1,633` succeeded, `282` refused), every transaction outcome matched the pre-run predictions committed to GitHub (`62f171e2c43cdc302c51ea1eea66660d4b5b4307`, containing all 38 pre-run addenda) **221 seconds before the opening memo landed on devnet**, and every refusal matched its predicted program, error code, instruction index, and source line. All **112 landed post-quantum approvals** (`69` `ML-DSA-87` owner approvals and `43` `SLH-DSA-SHA2-128s` guardian approvals) were independently verified off chain using `@noble/post-quantum 0.8.0` after validating the library against NIST ACVP test vectors (`15/15` `ML-DSA-87`, `14/14` `SLH-DSA-SHA2-128s`).

Under the experiment's restricted attacker model (excluding upgrade and validator keys), all five protected Accounts retained **97.19% to 97.93%** of their 10,000-unit starting balances and recovered at their fixed addresses, while both unprotected control Accounts lost **100%**.

## Quick Verification

Run the standalone Python 3 verifier in this folder (no third-party packages required):

```bash
python3 verify_post_quantum_run.py --rpc https://api.devnet.solana.com
```

It recomputes the SHA-256 digests over all 42 pre-run files in `expectations/`, checks that they reproduce the exact `EXPECTED.md`, `EXPECTED-LONG.md`, `threat-model.json`, and `addenda=38:fc13e30ad0374ef34b76b4d689b036763296a3de4333e63d289cc4c65d8f802b` tokens recorded in the opening devnet memo ([`3du3hyy9...`](https://solscan.io/tx/3du3hyy9fQTAYnAXmGrriGvNEXnTPkojGA7Wt1kegsRsJLeQ29Dpo9Vsqhe3i2dPRhrUz6mCnEqFui5SkhXYCb6u?cluster=devnet)), checks every transaction count and program pin, and checks `SHA256SUMS`.

## Run Timeline and Attempts

1. **Stopped pre-launch (11:10 PM ET, Dec. 14):** Halted before any memo because the Registry's devnet passkey deployment record had not yet been initialized. Record initialized at 11:14:55 PM ET ([`5aPTc1y9...`](https://solscan.io/tx/5aPTc1y9WSMEjhkjzq3n9mX5JSa8iybZDErd7FTYJQM7tc1fUhwkD86djUDm8E2DP4BNbSVf2coaPagJ6VMPHS8A?cluster=devnet)).
2. **Attempt 1 (11:16:33 PM to 11:50:56 PM ET, Dec. 14; see `attempt-1/`):** Opening memo [`2N16Xxvc...`](https://solscan.io/tx/2N16XxvcXS6vmY89i51LC4iECMknd7VD54AcBRUjjbuAramVPHzriAooKPKbjc8EwrEPkGJ2mpkXkTAEVVwvHehx?cluster=devnet) (`commit=6f625112...`, 37 addenda). Stopped itself on a driver guard before sending a step whose expected refusal had not been pinned to a local rehearsal file (`attempt-1/stop.json`). Sent **424 finalized devnet transactions** (`414` succeeded, `10` refused), all matching pre-run predictions.
3. **Attempt 2 (12:05:29 AM to 7:11:50 AM ET, Dec. 15; see `attempt-2/`):** Pre-run predictions commit `62f171e2` (38 addenda) pushed at `05:01:48Z`. Opening memo [`3du3hyy9...`](https://solscan.io/tx/3du3hyy9fQTAYnAXmGrriGvNEXnTPkojGA7Wt1kegsRsJLeQ29Dpo9Vsqhe3i2dPRhrUz6mCnEqFui5SkhXYCb6u?cluster=devnet) landed at `05:05:29Z` (slot `533,231,278`). Closing transaction [`ZQiHdVcH...`](https://solscan.io/tx/ZQiHdVcHPTVdWnME94FjfCKqm4UTgUZuzw882oCokgND1fF5BXjDszcHAqX9evx4TSS1rjY3246B959XW6EcHcr?cluster=devnet) landed at `12:11:50Z` (slot `533,337,943`). Sent **1,915 finalized devnet transactions** (`1,633` succeeded, `282` refused).

## Deployed Devnet Programs (Fixed Builds During the Run)

All four Dexter programs were deployed from commit `29b76ec9` under single devnet upgrade authority `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` (meaning they are **upgradeable on devnet**, not immutable, though their bytecode hashes remained identical before and after Attempt 2; see `attempt-2/chain-before.json` and `attempt-2/chain-after.json`). Accounts held tokens in the third-party Swig wallet program, upgraded externally by `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb` at slot `533,102,305` on December 14 (binary unread by Dexter's reviewer).

| Program | Devnet Address | Bytecode SHA-256 | Upgrade Authority |
| --- | --- | --- | --- |
| PrincipalRegistry | [`4ikc5Menb2RUKLxiQLT67dRD5QW2YGseWHpkAvFzXaUQ`](https://solscan.io/account/4ikc5Menb2RUKLxiQLT67dRD5QW2YGseWHpkAvFzXaUQ?cluster=devnet) | `63937de741338d31dc5fdda354859c7f4aa67c4ca7e4e4b34afdc085fbaedf29` | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| ClaimsCore | [`HrxvHHcgf5Xfzh6KEgseJ6mwC8Vy1P24epF3ZQQtNG7U`](https://solscan.io/account/HrxvHHcgf5Xfzh6KEgseJ6mwC8Vy1P24epF3ZQQtNG7U?cluster=devnet) | `ab86e31c30814307dd8fd98dd89c845375ddf903d5c59ecfd0371d3fe0ea16d4` | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| DeliveryRules | [`F1fbwywXosN2YVaRGGGfVFmmiMBUkSK2Vmj7ThuaTZ1a`](https://solscan.io/account/F1fbwywXosN2YVaRGGGfVFmmiMBUkSK2Vmj7ThuaTZ1a?cluster=devnet) | `7e3073687c18a4bef64822eb2b6b34c9b49524fe63365db037a18e7e5a3bddc7` | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| PoolIssuer | [`BtSYvQKLKMC3fFxoivGxm2yDqwySJ2YtVC4BxfFJ4Pg5`](https://solscan.io/account/BtSYvQKLKMC3fFxoivGxm2yDqwySJ2YtVC4BxfFJ4Pg5?cluster=devnet) | `a6929268f541503808f90abebe28cff040f56e3f101e0a7b6193afa4601f772f` | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| Swig (third-party wallet) | [`swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`](https://solscan.io/account/swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB?cluster=devnet) | `299d02195b68343e503203685aa204ed7834528a5790b3df4d2d43032e346230` | `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb` |

## Protected Account Outcomes vs. Unprotected Controls (On-Chain Token Balances)

Starting uncommitted balance: `10,000.000000` Test USD per Account. Note that `attempt-2/summary.json`'s `"taken_from_custody"` sums the forger's step amounts (which includes 1.000000 repaid from the forger's own funds on Accounts 1, 4, 5, and 6); the reviewer-verified on-chain token balance deltas below subtract only net custody loss (see `post-run-clarifications/EXPECTED-ADDENDUM-40.md`). Each observed loss stayed within its modeled metered-outflow bound under the experiment's restricted attacker model.

| Account | Role | Net Custody Outflow (On-Chain Balances) | Retained Share |
| --- | --- | --- | --- |
| Account 1 | Protected (post-quantum quorum recovery) | `253.953700` / `10,000` (`2.54%`) | `97.46%` |
| Account 4 | Protected (late response by design) | `280.956009` / `10,000` (`2.81%`) | `97.19%` |
| Account 5 | Protected (post-quantum owner succession) | `257.050924` / `10,000` (`2.57%`) | `97.43%` |
| Account 6 | Protected (true-guardian recovery) | `206.615738` / `10,000` (`2.07%`) | `97.93%` |
| Account 7 | Protected | `207.118053` / `10,000` (`2.07%`) | `97.93%` |
| Account 2 | Unprotected classical control | `10,000.000000` / `10,000` (`100%`) | `0.00%` |
| Account 3 | Unprotected classical control | `10,000.000000` / `10,000` (`100%`) | `0.00%` |

## Stated Figures and the One-Second Clock Discrepancy

Of the 98 figures stated before Attempt 2, **32** follow directly from the run's configuration and cannot differ in a run that reaches its last step, while **66** are measured from the chain:

- **65 of 66 measured figures were met.**
- **1 of 66 missed by one second:** `"Account 5: the limit request matured"` was stated as exact `7,200` seconds against the filing block's reported timestamp (`AeLSLi1V...`, slot `533,287,439`) and measured `7,199` seconds. On devnet (validator `v4.5.0`, Alpenglow active), programs read the parent block's timestamp while RPC reports the block's own timestamp (`0.24s` slot spacing). Against the program's clock reading (parent block timestamp), all 83 waiting requests in Attempt 2 came due exactly `7,200` seconds after filing. Three other `"matured"` figures measured against block time held by chance. See `post-run-clarifications/EXPECTED-ADDENDUM-40.md`.

## Scope Boundaries and Independent Reviewer Limitations

1. **Single devnet run:** Pre-mainnet, unaudited programs, valueless devnet tokens, single-script custody.
2. **Restricted attacker model:** Forger held classical signing capability across every classical key on each tested Account, excluding post-quantum keys, passkey-derived post-quantum secrets, both upgrade keys (`BKsJXQSk...`, `yRtJa2jb...`), and Solana validator keys.
3. **Unpublished source:** Source code and IDLs for build `29b76ec9` are not published in this repository (outside reviewers can verify deployed bytecode hashes and on-chain transactions, not compile `29b76ec9` from source).
4. **Third-party Swig binary:** Deployed at slot `533,102,305` by its external authority; unread by Dexter's reviewer.
5. **Post-quantum key generation and guardian suite:** Owner `ML-DSA-87` keys were derived from passkey PRF secrets (signatures verify off chain via `@noble/post-quantum 0.8.0` validated against NIST ACVP vectors, not standard FIPS 204 Section 3.6.1 key generation; a synthetic throwaway specimen vector appears in `attempt-2/summary.json`). Guardian `SLH-DSA-SHA2-128s` keys are not CNSA 2.0-approved (NSA CNSA 2.0 FAQ v2.2, p. 11); an `ML-DSA-87` guardian follow-up run is planned next.
6. **Unbuilt refund path and clock rule:** Four orders remained open because a principal refund payout path is unbuilt in `29b76ec9`; wait durations depend on validator clock rules; the independent reviewer recomputed 41 of the 66 measured figures.

## Folder Contents

- `expectations/`: All 42 pre-run prediction files copied byte-for-byte from commit `62f171e2` (`EXPECTED.md`, `EXPECTED-LONG.md`, `threat-model.json`, `REFUSAL-LINES.md`, `EXPECTED-ADDENDUM-1.md` through `EXPECTED-ADDENDUM-38.md`), plus `fixed-by-rehearsal.json`.
- `post-run-clarifications/`: Post-run addenda `EXPECTED-ADDENDUM-39.md` (`bbc974f4`), `EXPECTED-ADDENDUM-40.md` (`10dcbdad`), and `LABELS-NOTE-ATTEMPT-2-20261215.md` (**not pre-run predictions**).
- `attempt-2/`: Attempt 2 opening memo (`record-memo.json`), full `1,915`-transaction index (`transactions.json`), `282` refusal logs (`refusal-logs.json`), `123` post-quantum proof buffer records (`proofs.json`), `27` key records (`key-records.json`), program pins before/after (`chain-before.json`, `chain-after.json`, `chain.json`), timing/close records (`answers.json`, `closes.json`, `sweep-back.json`), and `summary.json` (sanitized to replace local build machine paths with relative filenames).
- `attempt-1/`: Aborted Attempt 1 disclosure (`record-memo.json`, `transactions.json`, `refusal-logs.json`, `stop.json`, `chain-before.json`, `sweep-back.json`).
- `verify_post_quantum_run.py`: Offline and live Solana devnet verification script.
- `SHA256SUMS`: SHA-256 manifest for every file in this release.
