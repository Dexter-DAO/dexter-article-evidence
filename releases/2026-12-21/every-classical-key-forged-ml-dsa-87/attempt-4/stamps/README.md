# The run's outside stamps: two before the memo, one at the end

The run made these stamps itself. Two came before its memo was sent: the memo's line and the list of every prediction file the memo binds. The third came at its end: the record's fingerprint. Only sha256 hashes were sent to the stamping services. Every file here is the run's own, byte for byte, except this README, written for the release, and `digicert-trusted-root-g4.pem`, the root the run pinned.

## Before the memo

1. `memo-line.txt`: the memo's line, the exact bytes the memo carries on chain, 392 bytes with no trailing newline.
   - sha256 `a024b1d05890d61ca7613179c14efb21fd7308c960266c249fe9b7c7038980ba`
   - DigiCert RFC 3161: granted at 2026-12-21T14:53:07Z, serial 0x42362C43BAD955E1B5B2CAAAFDB9DCEF.
2. `expectations-manifest.txt`: every file the memo binds, one line each, `sha256  path`, sorted by path, with the paths of this release: 69 files. They are the 3 base files, the 58 addenda, and the 8 files that addenda 51 and 56 bind by their sha256. Two of those 8 are bound by hash and not shown; `../../HELD.txt` gives the same two lines.
   - sha256 `a680fb6f1ea872bfef72ede3e6865a2bb8fae4809d749d4bb07f92ae96fcabd7`
   - DigiCert RFC 3161: granted at 2026-12-21T14:53:09Z, serial 0x985F111DB248B584CEAA076B1CF2E70F.

The memo, devnet transaction `64BVZb2XAoZduHYjPKs1cEszoNRJfg83qSTTbkt1Tt7HKs4pCAA3mB2ewWjKqss5cwXWKqUSwFAtNsrcieDKTc3q`, is in the block at slot 535,538,880, whose block time is 2026-12-21T14:53:11Z (`../../chain-anchor/`). Both stamps are earlier than that block time, so the prediction files' hashes existed no later than DigiCert's times. Those times come from DigiCert, not from devnet's ledger.

## At the end

3. `record-manifest.txt`: every file of the run's record folder as the run left it, `sha256  name`, sorted by name: 34 files. This release publishes 13 of them in `../`, each byte for byte. The other 21, among them the per-party records and the run's log, are not published.
   - sha256 `97782223fae13772fdb6d90b72788bbc0931373e300b7d3fa815730f4549316e`
   - DigiCert RFC 3161: granted at 2026-12-21T22:10:23Z, serial 0x48656A1D8EC39E1AC15A15FD410B8FB2. The run's last step is in the block at slot 535,647,835, block time 2026-12-21T22:07:30Z.

## The files beside each stamped file

- `.tsq`, the request: the file's sha256 and a nonce, with the certificate requested.
- `.tsr`, DigiCert's reply.
- `.certs.pem`, the certificate chain the reply carried: the responder "DigiCert SHA256 RSA4096 Timestamp Responder 2026 1"; the intermediate "DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1"; and a copy of "DigiCert Trusted Root G4" cross-signed by "DigiCert Assured ID Root CA".
- `.verify.txt`, the run's own `openssl ts -verify` output at the time, against the file and against the request.
- `.ots`, the OpenTimestamps proof. All three were submitted to four calendars (a.pool.opentimestamps.org, b.pool.opentimestamps.org, a.pool.eternitywall.com, ots.btc.catallaxy.com), at 14:53:08Z, 14:53:10Z and 22:10:25Z. Their Bitcoin attestations, after `ots upgrade` on December 22, 2026 (UTC): `memo-line.txt.ots` and `expectations-manifest.txt.ots` each attest blocks 981,080 (block time 15:38:23 UTC on December 21), 981,081 (15:46:15 UTC), 981,112 (23:57:20 UTC) and 981,114 (00:18:05 UTC on December 22), and `record-manifest.txt.ots` blocks 981,112, 981,114 and 981,116 (00:29:23 UTC). The two proofs in `../launch-stamps/` attest the same four blocks as the first two. The script's `OTS_BITCOIN_REQUIRED` names each block and the merkle root it must carry.

`../launch-stamps/` holds the launch's own stamps of the same two files, byte for byte, granted by DigiCert at 14:52:34Z (serial 0x66EDDAF8F0B311CA2EF1F50BEB10A188) and 14:52:36Z (serial 0xA7CC273ED017AF18C5A5C868312010BE), before D1's funding transaction, whose block time is 14:52:44Z (`../../funding-anchor/`). The same commands check them.

`digicert-trusted-root-g4.pem` is the self-signed "DigiCert Trusted Root G4", sha256 fingerprint `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`, the fingerprint addendum 58 line 83 pins. `stamps.json` is the run's log of the three stamps, and `MODE.txt` says they went to the public services.

## How to check them

1. The hashes: `sha256sum memo-line.txt expectations-manifest.txt record-manifest.txt`. `../../verify_post_quantum_run.py` also checks that `memo-line.txt` is the memo on chain, that `expectations-manifest.txt` lists exactly the files the memo binds with the hashes this folder gives them, and that `record-manifest.txt` matches the published record files.
2. RFC 3161, with any OpenSSL, for each of the three:
   - `openssl ts -verify -in memo-line.txt.tsr -data memo-line.txt -CAfile digicert-trusted-root-g4.pem -untrusted memo-line.txt.certs.pem` prints "Verification: OK".
   - `openssl ts -verify -in memo-line.txt.tsr -queryfile memo-line.txt.tsq -CAfile digicert-trusted-root-g4.pem -untrusted memo-line.txt.certs.pem` checks the reply against its request.
   - `openssl ts -reply -in memo-line.txt.tsr -text` shows the time, the serial, the nonce and the hash.
   - Check the root against your own trust store, not only the copy here.
   - `../../verify_post_quantum_run.py` runs both `openssl ts -verify` commands for every reply in the release, as its check (l), when `openssl` is installed.
3. OpenTimestamps: `ots verify -f memo-line.txt memo-line.txt.ots` checks a proof's Bitcoin attestation with a Bitcoin node, and the same for the other proofs. `ots upgrade` rewrites a proof file in place, so upgrade a copy if this folder is to stay as published. If the files here are upgraded, `../../verify_post_quantum_run.py` names them as changed against `SHA256SUMS` and walks them again; compare the blocks and merkle roots it prints.
