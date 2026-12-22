# Expectations addendum 16: the frozen build's pins, before the run that counts

HARNESS A, Wed Dec 9, 2026. Written before the local run on the frozen build and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 15. It applies to the files at `4eac8502`, none of which is changed.

## 1. The programs (0.1), pinned from INTERFACE.md Note 9

The run that counts is on the programs built from `29b76ec9`. The Registry lane's tree is at `301edbc2`, which adds only the generated client manifest. They were built through acct-heavy at 10:06 PM ET:
- `principal_registry.so`: 1,887,072 bytes, sha256 `63937de741338d31dc5fdda354859c7f4aa67c4ca7e4e4b34afdc085fbaedf29`
- `claims_core.so`: 2,472,808 bytes, sha256 `ab86e31c30814307dd8fd98dd89c845375ddf903d5c59ecfd0371d3fe0ea16d4`
- `pool_issuer.so`: 197,416 bytes, sha256 `a6929268f541503808f90abebe28cff040f56e3f101e0a7b6193afa4601f772f`
- `delivery_rules.so`: 265,344 bytes, sha256 `7e3073687c18a4bef64822eb2b6b34c9b49524fe63365db037a18e7e5a3bddc7`

The local run loads exactly these bytes, copied read-only from the Registry lane's tree, with each hash checked before the validator starts. Its IDLs are the ones in `post-quantum-run/idl/`, copied at 10:10 PM ET.

For the devnet run, the deployer's clean-tree rebuild of `29b76ec9` must produce these four hashes (A10). If any differs, nothing is sent.

Swig stays pinned as before: `4bed1e8b3ad367bc2bd05aacf7d1ffccae0d4f2c3109f1983d5c2b94fd025b60`, 473,064 bytes, last deployed at slot 531,291,113, read again at step 0.

## 2. What the run on this build must reach, on real transactions

- An ML-DSA-87 verification, in two transactions of five steps each.
- A `close_pq_proof` after a buffer's use, with the rent going to its opener or to the key's record (addendum 6, G6).
- A post-quantum approval landing under a payer other than the one it was prepared with: 1.17's sweep of D1, then D2, and 1.18a's K. Under Note 9, the payer's flags byte at its position is masked to the signer bit alone.

## 3. The expectations in force for this run

`EXPECTED.md`, `EXPECTED-LONG.md` and `threat-model.json` (at `1413f8fd`), and addenda 1 to 16. Among them:
- addendum 11: FP.2 refused `GuardianRank` at index 0;
- addendum 12: the S3 guard, the line's sentence, N6's refused closes (11.10c) and K3's fact;
- addenda 13 and 15: Account 4's refusal names.

**4.5b (ii) is still held for MAIN COORDINATOR's ruling.** If no ruling arrives before the run, the step is skipped, and the record says "skipped pending ruling".
