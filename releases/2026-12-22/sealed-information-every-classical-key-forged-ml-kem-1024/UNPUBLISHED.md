# What is not published

`record.SHA256` lists 14,266 files. 112 are published in `record/`. The other 14,154 are not. Each stays bound by its line in the list: if it is published later, its SHA-256 must be the one listed.

Counts are of lines in the list. `<configuration>` stands for each of the 26 folders (A1, A2, T1, X1, X2, P1, P2, K1 to K19).

**Left out because the file carries details of the machine the test ran on**

- `listeners-before.txt` (1): every listening port of the machine before the run.
- `<configuration>/logs/` (1,674): each container's output and its inspection record.

Some published files still carry figures of the machine and nothing that names it (`record.out` also carries one line from the machine's job tool, `research-run: slot 1`, which names no host or person): `start.txt` (the start time, free disk and load), the summary and result files (free disk, load and the seconds waited for a lock, for each configuration; the test's working folder, `/var/tmp/sealed-information-test`), and `STATE.txt` (load, idle processors, free disk and memory, the job's process number, and the path of the machine's own copy of the root certificate, `/etc/ssl/certs/DigiCert_Trusted_Root_G4.pem`). No address, host name or user name is in any published file.

**Left out at this size: the rest of the record, which can be checked only with the code**

- `<configuration>/volumes/` (6,962): every volume of every part and device, the network captures among them.
- `<configuration>/checkpoint-*/` (3,710): a copy of everything in the attacker's hand at each checkpoint.
- `<configuration>/cfg/` (696): the configuration each part and device was started with.
- `<configuration>/ledgers/` (437): each device's ledger of the secrets it drew, which exists for the judge.
- `<configuration>/samples/` (435): signatures, messages and public keys exported for the stock `openssl` command.
- `<configuration>/judge/` (104): the scanner's search strings, its lists of required and permitted places, and its report.
- `<configuration>/memory-images/` (45): images of the gatekeeper's memory.
- `<configuration>/orchestrator.log` (26): the record of each container's start.
- `bundle/` (64): the bundle's manifest, the source the run was made from and the test vectors.

**Named by hash in the stamped `START.txt`, and not published**

- The bundle of code and images the run was made from: 510,566,400 bytes, SHA-256 `b660d719e756b49e0d7c835817a60d086a6cb1af57b05057b23777f3b78556e3`.
- The job's script: SHA-256 `ce41858f10434199e2342b870d544316152f2595ae19079e781fc52fa376265c`. It names folders of the machine.

**Not under the hash list at all**

Every file of this folder as published, these texts included, is under one more list, `SHA256SUMS`, stamped when the folder was complete (the guide, section 9). It binds each file from that stamp's time and no earlier. What follows says what bound each before that.

- `QUALIFICATION.md`, the reviewer's report: published, the reviewer's own text, bound by nothing before `SHA256SUMS`.
- `reviewers-run/`, the reviewer's own run of this bundle (December 22, 2026, 15:25 to 17:04 UTC; 1,401 of 1,401 as expected): published, the reviewer's own. It holds the 26 transcripts and the summary of that run, and a list of that run's 14,194 files stamped by an outside service at 17:05:04 UTC. 27 of those files are in the folder; the other 14,167 are not published, and each stays bound by its line in that list. This record's list covers none of them.

- `expectations.json`: bound instead by its hash in `START.txt`, which is under the list and was stamped before the first step.
- `tables.md`: published, and bound by no stamp before `SHA256SUMS`.
- `STATE.txt`: published, and not under the list. An outside service stamped it at 15:47:20 UTC on December 22, 2026, 24 minutes after the job's last line. That fixes the file as it stands from that time. It does not show that its lines about the morning are true.
- `record.SHA256.ots`: published. An OpenTimestamps proof of the list, requested at 15:47 UTC and not complete as of 17:52 UTC on December 22, 2026. The note of attempts beside it, `record.SHA256.ots.attempts.txt`, is published. Today it proves nothing a reader can check without trusting a calendar.
- The record of the job's dress rehearsal on other values. Not published.
- `record.out`, the output of the run's one command: published. It is under no line of the list. It is bound only by its SHA-256 in `STATE.txt`, `f84f10555ba5920bd7eaf91d5db0233389a786443161d6691a50e93545584d75`: from 15:47:20 UTC, through that file's stamp, and not from the run.
- The records of what ran before the stamp: the reviewer's start of the parts from this bundle's images and its copy of the bundle's source, with no step, and the two trials of K12 and K5 from the December 18 bundle. Not published.
- The records of the runs before this one: December 18, 2026, and the reviewer's run of the December 18 package, earlier on December 22. Not published. Of the December 18 record, the list of its hashes is not here either: only that list's SHA-256, on the first screen, and the reply of the outside stamp of it taken on December 21, 2026 (`december-18-list.tsr`, with its certificates), which publishes a hash and a time and nothing of the files.
