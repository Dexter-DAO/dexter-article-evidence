# Expectations addendum 58: the wallet program pinned to devnet's build, every start condition read again, and the pins read from these files

The harness, Mon Dec 21, 2026, for run 3. Written and committed on branch `feat/pq-run-harness-a-run3-20261221`, which is cut from `79d2a7e8`, before run 3's pre-flights, and pushed before any devnet transaction of run 3. It is counted in the opening memo's digest with addenda 1 to 57. It edits nothing pushed. It changes no step, no outcome, no refusal row and no stated figure.

## 1. Why

The Dec 17 devnet run (memo `4TgtZCLNwYUhxV7qPD66rTFv5U1BCnnzVx4E7eoLqfjt1UgzYAaJuKUp5QQ3j9ngHm6XJ6NpyxwJ7LABL8zjuHrH`, slot 534,152,058) ran on the wallet program build `536ca747…`. The files its memo binds pinned `299d0219…` (addendum 34 section 1, addendum 35 section 2). EXPECTED.md 0.2 says: "If Swig differs at the start of the run, nothing is sent." The run's start check compared the chain with a pins file outside these files, and that file named `536ca747…`. By the record's own rule, that run should not have been sent.

This addendum does two things. It pins the wallet program, under 0.2, to the build devnet holds now, and restates every other start condition as devnet shows it today. It also makes the start check read its pins from these files (section 3).

## 2. The pins (EXPECTED 0.1, 0.2 and 0.4)

Read from devnet (`https://api.devnet.solana.com`, read only) on Dec 21, 2026 at about 06:45 UTC, at finalized slot 535,417,145. Each program's bytes are read the way `solana program dump` writes them: the program account, its ProgramData account, and the bytes after the 45-byte header.

| Program | Id | sha256 | Bytes | Last-deployed slot | Upgrade authority |
|---|---|---|---|---|---|
| principal_registry | `4ikc5Menb2RUKLxiQLT67dRD5QW2YGseWHpkAvFzXaUQ` | `63937de741338d31dc5fdda354859c7f4aa67c4ca7e4e4b34afdc085fbaedf29` | 1,887,072 | 533,199,844 | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| claims_core | `HrxvHHcgf5Xfzh6KEgseJ6mwC8Vy1P24epF3ZQQtNG7U` | `ab86e31c30814307dd8fd98dd89c845375ddf903d5c59ecfd0371d3fe0ea16d4` | 2,472,808 | 533,199,684 | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| pool_issuer | `BtSYvQKLKMC3fFxoivGxm2yDqwySJ2YtVC4BxfFJ4Pg5` | `a6929268f541503808f90abebe28cff040f56e3f101e0a7b6193afa4601f772f` | 197,416 | 533,200,021 | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| delivery_rules | `F1fbwywXosN2YVaRGGGfVFmmiMBUkSK2Vmj7ThuaTZ1a` | `7e3073687c18a4bef64822eb2b6b34c9b49524fe63365db037a18e7e5a3bddc7` | 265,344 | 533,199,935 | `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR` |
| swig | `swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB` | `536ca747a38d2f50b82422c4b5eabd6eb75473bdb1c16797bdac5825e56a3405` | 485,680 | 533,459,968 | `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb` |

**The wallet program.**
- This replaces the pin of addenda 34 and 35 (`299d0219…`, 485,768 bytes, slot 533,102,305), which no longer matches the program devnet holds.
- Devnet gives slot 533,459,968 the block time 2026-12-15T20:19:28Z. The program was redeployed after both Dec 15 memos (slots 533,219,031 and 533,231,278) and before the Dec 17 memo. Its upgrade authority is the same key as before.
- The rehearsal loads a dump of exactly this build (0.2): 485,680 bytes, sha256 `536ca747…`, the same bytes devnet holds.
- On this build, the Dec 17 devnet run (2,276 transactions) and the Dec 17 real-node pass (2,271) found no outcome other than the one stated. Addendum 34 section 1's rule carries over: if any step behaves differently from its statement, the run stops, and no expectation, driver code or schedule is changed to get past the difference.

**The four Account programs.** Their sha256 and sizes are addendum 16's build hashes, unchanged. EXPECTED.md 0.1 asks that their ids, last-deployed slots and upgrade authority also be pinned by addendum. Until now those values were in the deployer's pins file only. They are pinned here, as devnet shows them.

**The round-two programs** (read only, to show they are unchanged, EXPECTED 0.1). Each equals what the Dec 17 run read at its first step. The run records whether each still equals this table. That decides nothing.

| Round-two program | Id | sha256 | Bytes | Last-deployed slot | Upgrade authority |
|---|---|---|---|---|---|
| principal_registry | `DiHBiUAMbZHov7nQsLRHRhVjjhbv8gme3j2g1zSHfFGK` | `26e3b625b1d6e3512a19d30b6f4740a60337f1f58473cc5341283c50945350f9` | 1,641,512 | 530,037,252 | `FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB` |
| claims_core | `YiMbRHFihEyfJrkecECbWbPzgEJeaaameFxotCr3NPG` | `9b0279f5a60a0dbb930bdc41ddc9e3ce2c51ad1afc93ff6589d69df0cb94b069` | 2,442,920 | 530,037,603 | `FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB` |
| pool_issuer | `7YKHR9Gf6HB1SETTigZRW5K8sjSf6q9Zo9AMof4Q25J1` | `b01ed4ddb5ecb5c61f9bd4731cbd8bcfc75b5c436ee79e4b262691ac9865db3d` | 197,416 | 530,037,356 | `FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB` |
| delivery_rules | `5VnG4f3ANN6GQHt61CW19b5Vh7GXfBXxANrChu89Jwqb` | `13f1ecc77fba8db67c6af74831f8ea959e7b7cb83e2f819e86f216818ff658ca` | 265,344 | 530,037,439 | `FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB` |

**The build** (EXPECTED 0.1, A10).

| Build | Value |
|---|---|
| commit | `29b76ec9f441cc1f57db46cb2c2bba58a649a3b1` |
| builder | built twice from the commit, once in a clean tree for the deployment (cargo-build-sbf 4.5.0, platform tools v1.57, --arch v3); the two builds are byte-identical, and each program's bytes on devnet are the build's |
| build receipt sha256 | `01e4cc0e3428c8f65cf5b896ce950a216a10f5ccf2aba737910a76d0d685b49a` |

**The chain.** The start check compares the genesis hash. The other rows are recorded, as EXPECTED 0.3 says of the deployment switch: they change no expectation.

| Start condition | Value |
|---|---|
| genesis hash | `EtWTRABZaYq6iMfeYKouRu166VU2xqa1wcaWoxPkrZBG` |
| passkey deployment record | `3CvaaX2YVCqdFkmhCJpUopGRDuF5fFZdt7GtNAWwwW5c`: 115 bytes, owned by principal_registry, holding the genesis hash above |
| deployment switch, `disable_sbpf_v0_v1_v2_deployment` (SIMD-0500, `B8JJXCy5amZyWG9r7EnUYLwzXSXTxG7GZ1qZ1qggo83g`) | active since slot 528,768,000 |
| devnet's version | solana-core 4.5.0, feature set 1114245175; Alpenglow (SIMD-0326, `A1pengvuM6JEcyNuTnMqepBKhwHE3N6PmUrdATGawhJS`) active since slot 504,144,000, as addendum 40 found. Which block's time a program reads is decided by the run at its first filing (the CLOCK RULE line), not by this row |
| rent | 2,575 lamports a byte (625,725 lamports for 115 bytes), asked of the chain |

## 3. The start check reads its pins from these files

**How it reads them.** It reads EXPECTED.md and then every addendum at the expectations commit, in number order. A later statement of a value replaces an earlier one, as EXPECTED.md section 0 allows ("an addendum may ... change a pin"). It reads:
- EXPECTED.md 0.2's wallet program id;
- addendum 16's build list (the four programs' sha256 and sizes) and its build commit;
- the lines of addenda 16, 34 and 35 that pin the wallet program in words;
- the tables of this addendum.

At this addendum's commit, every pin in force is this addendum's.

**What it compares.**
- **On devnet** (its genesis hash), it compares each of the five programs' id, sha256, size, last-deployed slot and upgrade authority, and the genesis hash. If any value differs, or is not pinned by these files, nothing is sent, not even the memo. The run names each such pin, the file that states it, and both values.
- **On a local chain** (the rehearsal's validator, or the in-process pre-flight), it compares each program's sha256 and size. The local chain has its own deployment slots and upgrade key, and the run records them.
- **A pins file** (`--pins`) decides nothing. It is a cross-check: every value it states for a compared field, each id, and the build commit must equal the pins here, or nothing is sent.

This restates addendum 35 section 2's "if any differs from `pins.json`": the comparison is with these files. `test_pins.py` checks it. Its first case fails on the code at `79d2a7e8`.

## 4. Outside time stamps before the memo, and of the record at the end

Dexter approved hash-only stamps of these runs by Dec 17, 2026.

**Before the memo**, after every other check, two files are stamped:
- `memo-line.txt`: the memo's text, the exact bytes the memo carries, with no trailing newline;
- `expectations-manifest.txt`: every file the memo binds, one line each, as `sha256  path` (two spaces), sorted by path. The paths are the release's. At this addendum's commit it lists 69 files: the 3 base files, the 58 addenda, and the 8 files bound by their sha256 in addenda 51 and 56.

Each goes to DigiCert's RFC 3161 authority (`http://timestamp.digicert.com`, no account). The query carries the file's sha256 and a nonce. The reply is verified with `openssl ts -verify` twice, against the file's own bytes and against the query, using the root DigiCert Trusted Root G4 (sha256 fingerprint `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`), pinned in the driver. Each is also submitted to OpenTimestamps.

**Unless both replies are verified, nothing is sent.** The memo is not sent, and no attempt is recorded. D1's funding, made before the run by its own transfer, stays at D1, and `run.py sweep-back` returns it.

**At the end**, the record's manifest (`record-manifest.txt`, every file of the record folder, `summary.json` included) is stamped the same way. It is the run's last act, so no record file changes after it. A failure there is recorded, not a stop, and `run.py stamp-record` can redo it.

**Where the receipts go.** They go in a folder beside the record folder, named after it with `-stamps` added, so they change no record file.

**Who sees what.** Only hashes leave the server. curl's user agent is "client/1.0", and the OpenTimestamps client sends its default, "python-opentimestamps". The public path is taken only on devnet's genesis. On any other chain, a local OpenSSL time-stamp authority answers instead: nothing leaves the server, OpenTimestamps is not submitted, each such file is named `*.mock.*`, and the folder's `MODE.txt` says so.

**What the stamp before the memo shows.** The prediction files' hashes existed no later than DigiCert's time, which comes before the run's first transaction. That time does not rest on devnet's ledger.

## 5. The earlier devnet attempts, in the record

Run 3's record lists each earlier devnet attempt on these programs as one line, in the words its own record used at the time, in the form the Dec 15 record listed its earlier attempt. Anyone can see them on devnet.

| Attempt | Memo | Slot | What it reached |
|---|---|---|---|
| 1, Dec 15 | `2N16XxvcXS6vmY89i51LC4iECMknd7VD54AcBRUjjbuAramVPHzriAooKPKbjc8EwrEPkGJ2mpkXkTAEVVwvHehx` | 533,219,031 | stopped at G5 A4 6000: above S1's limit ("its refusal is fixed by the rehearsal and is not pinned; nothing sent"); 424 sent, 414 landed, 10 refused on chain |
| a launch, Dec 15 | none | — | stopped before the memo; not an attempt (at the run's first world, after the first-step read found the five programs equal to their pins); no transaction of the run; its funding of 12 SOL returned, less the fee |
| 2, Dec 15 | `3du3hyy9fQTAYnAXmGrriGvNEXnTPkojGA7Wt1kegsRsJLeQ29Dpo9Vsqhe3i2dPRhrUz6mCnEqFui5SkhXYCb6u` | 533,231,278 | stopped at the stated figures (addendum 35): "Account 5: the limit request matured: stated EXACT 7,200, measured 7199"; 1,915 sent, 1,633 landed, 282 refused on chain |
| 3, Dec 17 | `4TgtZCLNwYUhxV7qPD66rTFv5U1BCnnzVx4E7eoLqfjt1UgzYAaJuKUp5QQ3j9ngHm6XJ6NpyxwJ7LABL8zjuHrH` | 534,152,058 | reached its last step; every stated figure held; 2,276 sent, 1,948 landed, 328 refused on chain |

Run 3 is attempt 4 of the list.

## 6. Account 9's setup payment, read back at landing

The figure `account_9.prepared_account.owner_payment_at_setup.landed` (addendum 55) rests on two transactions read back from the chain. They are now read right after the payment lands, while the node still holds both slots.
- On the Dec 17 real-node pass this read came about four hours later, after the local ledger had purged the slot, and the figure was NOT READ.
- An answer at landing stands at the end, and so does an answer that came back wrong (OFF, addendum 56).
- With no answer at landing, the figure is read at the end and counted as before (addenda 46 and 53).
- The figure, its field and its stated value do not change.

## 7. Older lines restated

- **Addendum 35 section 2, the record's first line.** "Its own team's key, not Dexter's, changed it on Dec 14, 2026" names the Dec 14 deployment of `299d0219…`. The line now reads: "The wallet program (Swig, `swigypW…`) ran as sha256 `<hash>`, last deployed at devnet slot `<slot>` by its upgrade authority (`<key>`), a key that is not Dexter's and can change it again. Its code was not reviewed for this run." It keeps everything addendum 35 asks the line to say.
- **Addendum 35 section 6, the funding.** "It makes one transfer of 12 SOL to D1." The Dec 17 run's transfer was 10.13 SOL, and run 3's is the same: D2 1.58, D3 0, K 3.27, D1 keeps 5.28. The in-process devnet-mode pre-flight checks that split, with D1 holding 10.13 at the start. D1 is the same key, `8bb1HwHerXcKCMZnTgHbDVzi6bhR7YAxje9zrH3ebaaz`. The rent rate "the chain was not asked" for was asked on Dec 21: 2,575, as section 2 gives.
- **EXPECTED.md 0.1.** "Pinned by addendum from the build receipt before the rehearsal": the ids, the slots and the upgrade authority are pinned here (section 2).

## 8. The record's own new text

The text the driver itself writes into the record names no internal role and no repository folder:
- the refusal rows' source reads `<commit>: REFUSAL-LINES.md + REFUSAL-LINES-41.md + …`;
- the build's fields are section 2's;
- the attempts list is section 5's;
- the wallet program's first line is section 7's.

The text of every file the memo binds is unchanged.

## 9. What does not change

- Every step, outcome, refusal row, stated figure (its kind, value and field) and setting is as in EXPECTED.md, EXPECTED-LONG.md and addenda 1 to 57.
- Addenda 41 and 49, the held module and the held plan are unchanged and stay held.
- The memo has EXPECTED 0.6's form, with `addenda=58:<digest>`.

## 10. Every stated start condition, against what the driver enforces

| Condition | Stated in | At `79d2a7e8` the driver | Now |
|---|---|---|---|
| The four programs' sha256 and sizes | 0.1, addendum 16 | compared them with a pins file | compares them with this addendum (on every chain) |
| Their ids, last-deployed slots and upgrade authority | 0.1 (by addendum) | compared them with a pins file | compares them with this addendum (devnet) |
| The wallet program's id, sha256, size, slot and upgrade authority | 0.2, 0.4, addenda 34 and 35 | compared them with a pins file | compares them with this addendum (devnet; sha256 and size on every chain) |
| The round-two programs unchanged | 0.1 | read them only | reads them and records whether each equals this addendum |
| The deployment switch | 0.3 | read it only | reads it only |
| The genesis hash | addendum 9, connect | compared it with the driver's constant | compares it with the driver's constant and with this addendum |
| The passkey deployment record exists | addendum 38, addendum 57 | stopped at the first world if absent | the same |
| This tree's program ids and IDLs are the pinned build | 0.1 (A10) | compared them with a pins file | compares them with this addendum |
| The memo is the run's first transaction | 0.6 | sent it first | sends it first, after the stamp gate |
| The refusal rows and the stated figures are at the commit | addenda 35, 38 | refused to start without them | the same |
| The memo's line and the prediction files' hashes stamped before the run | this addendum | did not | refuses to send without a verified RFC 3161 reply |
