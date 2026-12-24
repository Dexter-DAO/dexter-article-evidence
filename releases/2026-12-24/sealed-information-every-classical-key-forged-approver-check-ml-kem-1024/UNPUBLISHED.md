# What is not published

`record.SHA256` lists 17,058 files. 124 are published in `record/`. The other 16,934 are not. Each stays bound by its line in the list: if it is published later, its SHA-256 must be the one listed.

Counts are of lines in the list. `<configuration>` stands for each of the 29 folders (A1, A2, T1, X1, X2, P1, P2, K1 to K19, W1, K20, K21).

**Left out because the file carries details of the machine the test ran on**

- `listeners-before.txt` (1): every listening port of the machine before the run.
- `<configuration>/logs/` (1,926): each container's output and its inspection record.

Some published files still carry figures of the machine and nothing that names it (`record.out` also carries one line from the machine's job tool, `research-run: slot 1`, which names no host or person): `start.txt` (the start time, free disk and load), the summary and result files (free disk, load and the seconds waited for a lock, for each configuration; the test's working folder, `/var/tmp/sealed-information-test-3`), and `STATE.txt` (load, idle processors, free disk and memory, the job's process number, and the path of the machine's own copy of the root certificate, `/etc/ssl/certs/DigiCert_Trusted_Root_G4.pem`). No address, host name or user name is in any published file.

**Left out at this size: the rest of the record, which can be checked only with the code**

- `<configuration>/volumes/` (9,218): every volume of every part and device, the network captures among them.
- `<configuration>/checkpoint-*/` (3,710): a copy of everything in the attacker's hand at each checkpoint.
- `<configuration>/cfg/` (816): the configuration each part and device was started with.
- `<configuration>/ledgers/` (512): each device's ledger of the secrets it drew, which exists for the judge and the checker.
- `<configuration>/samples/` (489): signatures, messages and public keys exported for the stock `openssl` command.
- `<configuration>/judge/` (116): the scanner's search strings, its lists of required and permitted places, and its report.
- `<configuration>/memory-images/` (51): images of the gatekeeper's memory.
- `<configuration>/orchestrator.log` (29): the record of each container's start.
- `bundle/` (66): the bundle's manifest, the source the run was made from and the test vectors.

**Named by hash in the stamped `START.txt`, and not published**

- The bundle of code and images the run was made from: 510,842,880 bytes, SHA-256 `1bf0a797d16e4c42407b9d9cedcbb3069bfb713ae316c9ea358d8f46b7b78f2a`.
- The job's script: SHA-256 `ce41858f10434199e2342b870d544316152f2595ae19079e781fc52fa376265c`, the same script as on December 22 and December 23. It names folders of the machine.

**Not under the hash list at all**

Every file of this folder as published, these texts included, is under one more list, `SHA256SUMS`, stamped when the folder was complete (the guide, section 9). It binds each file from that stamp's time and no earlier. What follows says what bound each before that.

- `QUALIFICATION.md`, the reviewer's report: published, the reviewer's own text, bound by nothing before `SHA256SUMS`.
- `reviewers-run/`, the reviewer's own run of this bundle: published, the reviewer's own. Its `README.md` says which of that run's files are here and which list binds them. This record's list covers none of them.
- `compare.py`, `derive.py` and `refusals.py`, and the texts: published, and bound by no stamp before `SHA256SUMS`.
- `expectations.json`: bound instead by its hash in `START.txt`, which is under the list and was stamped before the first step.
- `tables.md`: published, and bound by no stamp before `SHA256SUMS`.
- `STATE.txt`: published, and not under the list. An outside service stamped it at 12:02:22 UTC on December 24, 2026, 64 seconds after the job's last line. That fixes the file as it stands from that time. It does not show that its lines about the night are true.
- `record.SHA256.ots`: published. An OpenTimestamps proof of the list, requested at 12:02 UTC on December 24, 2026 and complete at 14:04 UTC: it ends in Bitcoin block 981434 (the guide, section 3). The note of attempts beside it, `record.SHA256.ots.attempts.txt`, is published.
- The record of the job's dress rehearsal on other values. Not published.
- `record.out`, the output of the run's one command: published. It is under no line of the list. It is bound only by its SHA-256 in `STATE.txt`, `003848a557ae2676d829cb9b989b928751de1c1cc24fe002afe9ed3f7ece54a9`: from 12:02:22 UTC, through that file's stamp, and not from the run.
- The records of what ran before the stamp: the trial of K12 and K5 from the December 18 bundle, and the reviewer's start of the servers from this bundle's source and images, with no step. Not published.
- The records of December 22, 2026 and December 23, 2026: each published in a folder of its own, and not repeated here. The reviewer's run of each is in that folder.
- The rehearsals of this bundle's code before it was bundled, the full pass of all 29 configurations that ended at 01:34 UTC on December 24 among them, on values of their own. Not published.
- The code's history. Not published.
- The records of December 18, 2026, and of the reviewer's run of that package, early on December 22. Not published. Of the December 18 record, the list of its hashes is not here either: only that list's SHA-256, on the first screen, and the reply of the outside stamp of it taken on December 21, 2026 (`december-18-list.tsr`, with its certificates), which publishes a hash and a time and nothing of the files.
