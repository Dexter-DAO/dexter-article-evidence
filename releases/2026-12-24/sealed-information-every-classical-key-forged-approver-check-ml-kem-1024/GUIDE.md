# How to check this record

Run every command from the top of this folder.

## What is here

- `FIRST-SCREEN.md`, `DESCRIPTION.md`, `UNPUBLISHED.md`, this guide, and three scripts: `compare.py`, `derive.py` and `refusals.py`. The first two are, byte for byte, the scripts published with the record of December 23, 2026. The third is the one published there with one rule added, which section 4 describes.
- `QUALIFICATION.md`: the reviewer's report on this run. It is the reviewer's own text and is under no list before `SHA256SUMS`.
- `reviewers-run/`: the reviewer's own run of this bundle, on values of its own. Its `README.md` gives its result, its times, the hash list that binds it and its own checks. Nothing in it is under this record's list.
- `.gitattributes`, one line, so that a checkout does not rewrite line endings. With rewritten line endings the true record fails the hash check.
- `expectations.json`: the expected result of each of the 1,887 steps, as fixed before the run. Of its 29 configurations, 25 are equal member for member to the `expectations.json` published with the record of December 22, and with that of December 23 (the object they make together has the same SHA-256 in all three, `9d69baf6d84e6b7987c33b31db7928ec1091dee388d9340ab117fa66c07b289e`). A1 differs from both in the words of one step, A1.5.14, and in nothing else (section 8). W1 and K20 have 162 steps where December 23 had 122: 118 of them with the words and expectations they had there, 4 with new words or a new expectation, and 40 new. Many steps have new numbers. K21 is new. Beside the expectations the file has one new member, `asked`: for each step, how many approvals are to be signed in it and how many asks answered. In their lists of markers, W1, K20 and K21 mark the forger's `confined` (the description, "The attacker and the judge").
- `record/`: 124 files of the run's record. For each of the 29 configurations: `transcript.jsonl` (every step with its result), `check.json` (the checker's report), `run.out` and `arm-result.json` (the test's own result file: each step with its expectation beside its result, cut to 600 characters where long, and the configuration's figures; the transcript has every result whole). For the whole run: `summary.json`, `start.txt`, `author-value-sha384.txt`, `reviewer-value-sha384.txt`. In `record/stamp-before/`: the file `START.txt` that was stamped before the first step, with the request, the reply and the certificates the reply carried.
- `record.SHA256`: the SHA-256 of every file of the whole record, 17,058 lines. Beside it, the outside timestamp of that list taken when the run ended: `record.SHA256.tsq` (the request), `record.SHA256.tsr` (the reply) and `record.SHA256.tsr.certs.pem` (the certificates the reply carried).
- `digicert-trusted-root-g4.pem`: the root certificate the timestamps are checked against.
- `december-18-list.tsr` and `december-18-list.tsr.certs.pem`: the reply of the outside timestamp taken on December 21, 2026 of the hash list of the December 18 record, with the certificates that reply carries. The list itself is not here (section 3).
- `record.SHA256.ots`: a second proof of the list, by OpenTimestamps, complete: it ends in Bitcoin block 981434 (section 3). `record.SHA256.ots.attempts.txt` notes the request and the two attempts to complete it, each with its time and the client's answer.
- `record.out`: the output of the run's one command, 37 lines. It lies beside `record/` and is under no line of the list. What binds it is its SHA-256 in the `RECORD-HASHED` line of `STATE.txt`, `003848a557ae2676d829cb9b989b928751de1c1cc24fe002afe9ed3f7ece54a9`. So it is bound from 12:02:22 UTC on December 24, 2026, through the stamp of `STATE.txt` (section 3), and not from the run. `sha256sum record.out` prints it. Its fourth and fifth lines show the expectations the bundle's own source exports equal to the file the run was given. Its line 8, `research-run: slot 1`, is from the machine's job tool and names no host or person (section 8).
- `tables.md`: the run's results as tables, made by the job from the files above (section 4 says how to read two of its columns). `STATE.txt`: the lines the job wrote as it went. Neither is under the hash list. `STATE.txt` has an outside timestamp of its own, taken after the job ended: `STATE.txt.tsq`, `STATE.txt.tsr` and `STATE.txt.tsr.certs.pem` (section 3).

The texts, the three scripts and the root certificate are under none of those lists. They are under `SHA256SUMS`, the list of this folder as published, which was stamped when the folder was complete (section 9). Before that list nothing bound them. Its stamp is after the run and binds them from its own time only.

- `SHA256SUMS`, `SHA256SUMS.tsq` and `SHA256SUMS.tsr`: the SHA-256 of every file of this folder as published, and the request and reply of the outside timestamp of that list.

## 1. Nothing published was altered

    sha256sum -c --ignore-missing record.SHA256 | grep -c ': OK'
    find record -type f | wc -l
    sha256sum record.SHA256 expectations.json

The first two print 124: every published file matches its line, and no file is in the folder that the list does not name. The third prints `a0b4cf5a3d940dc28f815991e8b4c6a3936069705975d308eca9ace2b6479d58` for the list and `12335d77f7bab1e5bbd5b7384aa78b566caf162ee5fe83b8d3e26cd70e8afa6d` for the expectations.

The other 16,934 lines are files that are not published. Each is still bound by its line: if one is published later, it must match. `UNPUBLISHED.md` names them by kind, with the reason.

## 2. The expectations, the code and the job were fixed before the first step

    cat record/stamp-before/START.txt
    openssl ts -verify -data record/stamp-before/START.txt -in record/stamp-before/START.txt.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record/stamp-before/START.txt.tsr.certs.pem
    openssl ts -reply -in record/stamp-before/START.txt.tsr -text | grep 'Time stamp'

`START.txt` holds four hashes: of the expectations file, of the bundle of code and images the run was made from, of the author's value, and of the job's script. The second command prints `Verification: OK` and the third `Dec 24 07:01:35 2026 GMT`. OpenSSL 3.0 prints a warning line first, that the responder's certificate "is not a CA cert"; that is expected.

Check the root certificate against your own system's copy of DigiCert Trusted Root G4: `openssl x509 -in digicert-trusted-root-g4.pem -noout -fingerprint -sha256` prints `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`, and the reply verifies against the system's own copy too.

Of the four hashes you can check two here. The expectations file's is the one section 1 printed. The author's value is given in section 5 with the line that computes its hash. The bundle and the job's script are not published at this size.

**What this stamp proves:** those four hashes, and so the expectations file in this folder, existed at 07:01:35 UTC on December 24, 2026.

**What ties the run to a time after it:** the reviewer's value. It is in the first line of every transcript. The reviewer's report (`QUALIFICATION.md`, section 4, "My value") gives its five inputs and this line, which reads two files of this folder, the expectations and the reply of this stamp, and computes it:

    python3 -c "import hashlib;f=bytes.fromhex;h=lambda p:hashlib.sha256(open(p,'rb').read()).digest();print(hashlib.sha384(b'zd/reviewer-value/stamp-bound/v1'+f('59e9185f6bf69e42c8d024c8d60900e6ff5f7c074691b8cefa06637b06de003f')+f('786385673b50e7d0018c6f5f117b8c473e147f0c')+h('expectations.json')+h('record/stamp-before/START.txt.tsr')).digest()[:32].hex())"

It prints `a4198c901761c93af147a12457e8919909f481df0094e99ada0d5ce073e8f306`, the `reviewer_value` in all 29 first lines. Because the hash of this stamp's reply goes into it, the value cannot have existed before 07:01:35 UTC on December 24. Section 5 shows what in the steps is made from it.

**What it does not prove:** that no step had been run before. Every step had. The 1,401 steps of the 26 earlier configurations had run in rehearsals, in the run of December 18, in the records of December 22 and December 23, and in the reviewer's own run of each of those three packages, on code that differs from this bundle's in the parts under test (the first screen says how). All 1,887 had run in rehearsals of this bundle's own code, the last a full pass of the 29 that ended at 01:34 UTC on December 24, and in this job's own dress rehearsal on other values after the stamp. The first screen says so. The expectations file speaks of "rehearsals of the same code": for this record that is exact, since the code of that last pass is the code in this bundle, file for file. The images that ran are the same file, by hash, as the December 18 bundle's.

## 3. The whole record existed within a minute of the run's end

    openssl ts -verify -data record.SHA256 -in record.SHA256.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record.SHA256.tsr.certs.pem
    openssl ts -reply -in record.SHA256.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 24 12:01:17 2026 GMT`. The record's own files give the run's first configuration as started at 09:32:20 UTC and its last as finished at 12:00:37 UTC.

**What this stamp proves:** this exact list, and so every file it names, existed by 12:01:17 UTC on December 24, 2026. `record/stamp-before/` is under the list, so the list binds the first stamp to this record.

**A second proof of the list, in Bitcoin.** `record.SHA256.ots` is an OpenTimestamps proof of the same list, requested at 12:02 UTC on December 24, 2026. Nothing of the files was sent: the client added 16 random bytes to the list's hash, hashed it again, and sent the result to the four calendars named in the note of attempts. At 14:04 UTC the proof was complete, through one of the four, btc.calendar.catallaxy.com. It ends in Bitcoin block 981434, whose merkle root is `68d6593b36b898429c1d95a55e88092f7af031219d51c70abf2b4fbb024f757c`. The other three calendars' attestations were still pending and stand in the file as that; the proof does not need them. `ots` is the open OpenTimestamps client:

    ots --no-bitcoin verify -f record.SHA256 record.SHA256.ots

This needs no Bitcoin node. It holds the proof against the list and prints `Not checking Bitcoin attestation; Bitcoin disabled` and then `To verify manually, check that Bitcoin block 981434 has merkleroot 68d6593b36b898429c1d95a55e88092f7af031219d51c70abf2b4fbb024f757c`. It ends with exit status 1, because it checked nothing against Bitcoin itself; that is expected. Any block explorer shows that block with its merkle root and its time. On December 24 we compared the root with the block as two of them give it, blockstream.info and mempool.space, and it was the same. If the list had been changed by one byte, the command would answer `File does not match original!`. Without `--no-bitcoin` the client does the whole check where a Bitcoin node is at hand.

**What this proof shows:** the list, and so every file it names, existed by the time of that block, whose header says 13:33:11 UTC on December 24, 2026. A header's time is the miner's own, so it is good to about an hour or two and no finer. It is later than the record's stamp of 12:01:17 UTC: this is a second witness of another kind, which rests on no timestamping company, and not an earlier time.

**The hash the first screen gives for the December 18 record.** The first screen says that the list of the December 18 record's hashes has SHA-256 `155e0cfabe101d6d308f6137a84c33e40cc8a2051cb9ecef36c4b129c6f2c0cd` and was stamped on December 21, 2026. The list is not published, so this checks the reply against the hash alone:

    openssl ts -verify -digest 155e0cfabe101d6d308f6137a84c33e40cc8a2051cb9ecef36c4b129c6f2c0cd \
      -in december-18-list.tsr -CAfile digicert-trusted-root-g4.pem -untrusted december-18-list.tsr.certs.pem
    openssl ts -reply -in december-18-list.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 21 05:26:17 2026 GMT`. It proves that a file with that hash existed by then. It shows nothing of what the file holds, and nothing of the December 18 record is in this folder. If that record is published later, its list must have that hash.

**The job's state file.**

    openssl ts -verify -data STATE.txt -in STATE.txt.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted STATE.txt.tsr.certs.pem
    openssl ts -reply -in STATE.txt.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 24 12:02:22 2026 GMT`. It proves that `STATE.txt` as it stands existed by 12:02:22 UTC on December 24, 2026, 64 seconds after the job's last line. It does not prove that its lines about the night are true, or that they were written when they say: nothing outside the machine saw the file before that time.

## 4. Every step came out as expected

    python3 compare.py

It prints `1887 steps expected; 1887 came out as expected; 0 things wrong`. `compare.py` is 39 lines, seven of them a comment on the line that changed; read it. Its rule is the expectations file's own: every key an expectation names must have that value in the step's recorded result, and other keys are free. It also refuses a step the expectations do not name, a step recorded twice, a transcript with no first line, and a step expected refused whose result lists something opened. The script is the one published with the record of December 23, unchanged. Its comment speaks of the record of December 22, whose script had that last rule in another form: results since then carry a member, `nothing_opened`, which is true exactly when nothing was opened, and the rule leaves it out so that it is not read as something opened. Where an expectation names the member, the script holds it to the value named, as it holds every other member.

Two things `compare.py` does not look at, each one line to check. All 29 first lines carry one reviewer's value: `head -qn1 record/*/transcript.jsonl | cut -d'"' -f14 | sort -u | wc -l` prints 1. And the author's hash in them is the third line of `START.txt`: `grep -c "$(head -qn1 record/A1/transcript.jsonl | cut -d'"' -f10)" record/stamp-before/START.txt` prints 1.

This compares two files. A transcript written from the expectations would print the same line; what makes the run's transcripts more than that is the two stamps, and for everything else the reviewer's word.

To read one step by hand, find its identifier (for example `A2.5.10`) in the expectations and in that configuration's transcript. Each configuration's `check.json` and `arm-result.json` carry `predictions_sha256`: the SHA-256 of that configuration's entry in the expectations file, written as `json.dumps(entry, sort_keys=True)`. Those files are under the stamped list. `summary.json` and `check.json` give what the attacker's hand could open, and whether that was what was expected, for 28 of the 29 configurations. K7 has no holding: its `check.json` says the computation was skipped, the table says "not computed", and no signature of it was verified again. What K7 discloses, in three ways, is shown by its steps and the scan.

**Two columns of `tables.md` that are easy to misread.** The job makes `tables.md` from the script inside the stamped bundle, so its columns are as they were on December 22 and December 23.

- *"Of them refusals"* (and the total, 317 "predicted refusals"). The column counts a step only if its expectation gives `landed`, `released`, `read` or `written` as false. Three forms of refusal are not in it: a refusal that a device makes itself, written in an expectation as the member `refused` with its name; a second approval that is not given, written as `approved` false or 0; and a refusal by a server (the gatekeeper, or a control's service) whose expectation gives the outcome under another word than those four, such as `answered` or `issued` false. So the column is not the number of refusals, and for W1, K20 and K21 it is far below it. `python3 refusals.py` prints the counts from the expectations file alone: `all 29 configurations: 317 by the rule of tables.md; 509 steps expected refused in any form` (for W1 6 and 63, for K20 5 and 36, for K21 14 and 51), and then that of the 192 the column leaves out, 174 are refusals a device made itself and 18 are a server's, with those eighteen steps named. The script has one rule more than the one published on December 23: where an expectation says that a refusal's name is the answerer's word, the refusal is counted as the server's. An approver's device now asks the gatekeeper, which can refuse, and the earlier script would have counted four such steps as the device's own. The rule was added after this run, when this folder was made. On the expectations published with the record of December 23 both scripts print the same.
- *"Closure's own control: deposits, releases opened with the ledgers' keys"* is a control of the checker and not a count of what any device opened. The checker takes every opening key, long-term and one-time, from the ledgers, and opens with them every recorded deposit and release sealed to those keys, to show that it can open what was sealed when it holds the keys. Those sealed to a key in no ledger, one of the forger's own, are not in the column; `check.json` counts them apart, under `control`. In W1 64 releases were recorded: 60 sealed to a one-time key in a device's ledger, which is what "60 of 60" says the checker opened, and 4 sealed to the forger's own keys. How many a device never opened is another figure, under `spent` in `check.json` (34 of 60 in W1; 1 of 61 in K20; 33 of 60 in K21). That one counts every answer with a sealed share to a device's request, whoever answered: in W1 17 of the 60 were the forger's own answers. The gatekeeper itself gave devices 43 releases there, and 19 were never opened.

**The approvals, counted.** `check.json` carries for every configuration, under `approvals`, how many approvals the devices' ledgers show as signed, in which steps, how many asks were answered with a statement and by whom, and what was expected of each. In W1 it reads 11 approvals signed and 32 asks answered, 6 of them by another than the gatekeeper, with `approved_without_an_answered_ask_before_it` empty; in K21, 30 approvals and no ask. This prints the three figures for each of the three configurations:

    python3 -c "import json;[print(a,*(json.load(open('record/'+a+'/check.json'))['approvals'][k] for k in('signed_by_the_ledgers','asks_answered_with_a_statement','of_them_answered_by_another_than_the_gatekeeper'))) for a in('W1','K20','K21')]"

It prints `W1 11 32 6`, `K20 11 32 6` and `K21 30 0 0`.

## 5. The first line of each transcript

It carries two things. `author_value_sha384` is the hash of a private value the author fixed with the expectations; it is the third hash in `START.txt`. That value is spent and opens nothing. It is `4da5943660b8d085ea8b33aacac79983f73c622ed0d7f901f5e05d6cc211b8c5`, and `python3 -c "import hashlib; print(hashlib.sha384(bytes.fromhex('4da5943660b8d085ea8b33aacac79983f73c622ed0d7f901f5e05d6cc211b8c5')).hexdigest())"` prints the third hash in `START.txt`, which is also the hash in every transcript's first line. `reviewer_value` is a value the reviewer's own process issued. By the reviewer's statement, it was issued only after the job's dress rehearsal had ended, from 32 random bytes that the author never saw, so that nobody could have run the test on the run's values beforehand. That statement cannot be checked here (section 6). Both went into the seed of every classical key and every canary of the run. The post-quantum keys are not made from them: each is drawn on its holder's device. The reviewer's value is spent and is shown in clear; it opens nothing. `record/reviewer-value-sha384.txt` gives its hash and the second the job read it, 09:32:18 UTC. This prints that hash from a transcript: `python3 -c "import hashlib,json;print(hashlib.sha384(bytes.fromhex(json.loads(open('record/A1/transcript.jsonl').readline())['header']['reviewer_value'])).hexdigest())"`.

**What the steps wrote and read is made from the two values.** This one line makes, from the author's value above and the reviewer's value in the transcript, two things that stand in the results of steps of configuration A2:

    python3 -c "import hmac,hashlib,json,itertools;a=bytes.fromhex('4da5943660b8d085ea8b33aacac79983f73c622ed0d7f901f5e05d6cc211b8c5');t=[json.loads(l) for l in open('record/A2/transcript.jsonl')];r=bytes.fromhex(t[0]['header']['reviewer_value']);p=hmac.new(bytes(48),b''.join(len(x).to_bytes(4,'big')+x for x in(a,r,b'A2')),'sha384').digest();x=lambda i,n:b''.join(itertools.accumulate(range(1,n//48+2),lambda b,c:hmac.new(p,b+b'zd/v1/'+i+bytes([c]),'sha384').digest(),initial=b''))[:n];o='o-'+x(b'object-id/d5',12).hex();m=bytearray(x(b'filler/d5/0',1500).hex().encode());m[1468:1532]=x(b'canary/d5',32).hex().encode();h=hashlib.sha384(m).hexdigest();print(o,[s['step'] for s in t if s.get('got',{}).get('object')==o]);print(h,[s['step'] for s in t if s.get('got',{}).get('sha384')==h])"

It prints

    o-89f61c1832f7c7f90c4be54d ['A2.4.13', 'A2.4.17', 'A2.4.23']
    a706e5cc7382bbf7e57e975ea0f15a14f2b06999a10b877e88a66bc5fdf08de7a933fbc84e8eedb8335d5ca703409366 ['A2.4.17', 'A2.4.23']

The first is the identifier of object d5, with the three steps whose results carry it: the writer writes d5, and readers R1 and R3 read it. The second is the SHA-384 of d5's whole content, 3,000 characters with d5's canary in the middle, with the two steps whose results carry that hash: it is the hash of what R1's device and R3's device decrypted. d5 is the object the attacker reads at A2.5.10. Change one character of the author's value in the line and both lists come out empty. The reviewer's value is not in the line: it is read from the transcript's first line.

`python3 derive.py 4da5943660b8d085ea8b33aacac79983f73c622ed0d7f901f5e05d6cc211b8c5` does the same for every configuration (53 lines; read it). It prints

    245 object identifiers in the transcripts; 245 are made from the two values
    185 reads that record the hash of what was read; 150 equal the content made from the two values, canary included; 90 objects
    11 more equal the content of a later version of the object, made the same way with that version's canary
    24 more equal content of the forger's making, made from the two values with one of the forger's markers; 24 steps are expected to take the forger's content; they are the same steps
    0 equal none of these

The script is the one published with the record of December 23, unchanged. Its comment speaks of the record of December 22, which had neither of the two kinds of content its third and fourth lines count: a later version of an object, whose content carries a canary named for the version, and content of the forger's own making, which carries one of the forger's markers and no canary. The fourth line is a check of its own: every read whose hash equals content of the forger's making is a step the expectations name as taking the forger's content, and every such step is found (2 in W1 and 2 in K21, the two declared limits of a reader's device, and 20 in K20).

Where the names come from: 237 of the 245 identifiers belong to objects that the expectations file lists as markers. The other eight are the object `li` in K2, K3, K4, K6, K9, K10 and K11, which those configurations' lists do not name, and in K20 the object `n1`, which is wholly the forger's and is listed by its marker and not by its name. The script finds them because it tries every short word in the expectations file as a name.

What this shows: every object identifier in the transcripts (245), and the whole content of every read a step recorded with a hash (185 reads, in 26 of the 29 configurations: 150 of the object's own content and 11 of a later version of it, canary included, and 24 of the forger's content), are made from the reviewer's value by a rule a reader can run. So those identifiers and that content, and the step results that carry them, did not exist before the reviewer's value did (section 2).

What it does not show: the content of an object that was written and never read with a recorded hash, of which only the identifier is shown; anything in K7, which has no identifier, or a read in K5 and K8, which record none with a hash; that a step ran, or when after the stamp; and that the classical keys are made from the two values. Two limits of `derive.py` itself: it does not check that an identifier belongs to the object a step names, so a write step given another object's identifier of the same configuration still counts; and a read whose hash has been removed is not counted at all, so the counts (245 and 185) are the only signal. The hash check of section 1 catches both in the record.

## 6. What you cannot check here

Without the code and the rest of the record you cannot check:

- that a step did what its words say, or that a refusal happened for the reason named. That needs the gatekeeper's logs and the recordings of the network.
- the checker's and the scanner's work: that no canary was found where it should not be, that the attacker's hand opens only what is listed, that every signature verifies. You can read their reports; you cannot run them again.
- four things about the reviewer's value, each taken on word:
  - when its 32 random bytes were drawn. The line that computes the value shows it is later than the first stamp, 07:01:35 UTC. It does not show it is later than the dress rehearsal: anyone who held those bytes could have computed the value from 07:01:35 on, two and a half hours before the job read it. That the bytes were drawn after the rehearsal, that they were random, and that the author did not know them are the reviewer's statements.
  - that the run's classical keys are made from it, and the canaries of objects that no step read with a recorded hash. For the object identifiers and the content that was read, section 5 gives a check.
  - the commit that goes into the value: 20 bytes that name nothing a reader can see.
  - the clock of the stamping service.
- that the bundle and the job's script behind the hashes in `START.txt` are the code that ran.
- what ran before the stamp, the dress rehearsal's outcome, and that the job was started once. `STATE.txt` is the job's own file. Its stamp was taken after the job ended, so the stamp fixes the file from 12:02:22 UTC and says nothing about the night. Six of its eleven lines are borne out by files under the stamped list: the first stamp, the reviewer's value, the run's start, its end, the hashing of the record and the second stamp. The other five are not: the arming, the look at the machine, the dress rehearsal's start and end, and its limits. And some conditions in section 10 are in no file here and rest on word alone: what ran between the bundle and the stamp, how the job was started, and the other work on the machine and its hourly backup.
- when `refusals.py` was changed. What you can check is what the change does: its comment names it, and the script published with the record of December 23 is public, to set beside this one.
- anything about the runs before this one.

For these you have the reviewer's report and nothing else. The record cannot be rerun at this size.

## 7. Words in the files

The texts here say configuration, attacker, expectations and search strings. The files use the test's own words:

- **arm:** a configuration.
- **predictions, predicted:** the expectations, expected. `expectations.json` keeps its steps under the key `predictions`.
- **adversary, forger:** the attacker. The forger is the attacker's script when it acts with the keys it was given.
- **needles:** the strings the scanner searches for: every canary, every confined marker and every piece of key material (but for one canary in seven controls; see the description, "The attacker and the judge").
- **closure:** what the checker computes that the attacker's hand can open, whatever its script tried.
- **state** (in the hand of X1 and X2, as the expectations file gives it in the two hands, "the gatekeeper's two private keys, its state, and the key service's token", and, in shorter words, in the two titles): what was handed over of the gatekeeper's stored state is its table of objects, its request counters and the receipts it kept. The receipts were not handed over on December 22; they were on December 23. The rest of that state, the chain, had already crossed the attacker's relay, and so had the receipts.
- **tracer:** a marker that is not a canary (the description, "The attacker and the judge"). A tracer marked `confined` in the expectations is one of the forger's nineteen in that configuration, held to its listed places.
- **statement, accepted:** what the gatekeeper signs beside a release, or in answer to an approver's ask, in the results and in `check.json`: which record it accepted for the object and version.
- **ask, asked:** the signed request in which an approver's device asks the gatekeeper which record it accepted, and, in the expectations file, the counts of approvals and answered asks for each step.
- **spent** (in `check.json`): the answers with a sealed share to a device's release request, and how many of them that device never opened. It counts every such answer, whoever made it: the gatekeeper, or a program of the forger's in its place. It is not a count of the gatekeeper's releases.
- **named_by:** in a refusal, whose word its name is: the device's own, or the answerer's (the gatekeeper's, or that of whoever answers in its place).
- **loot:** everything the attacker's script collected: its copies from the storage server, its recordings and the answers it was given.
- **dress:** the job's dress rehearsal, in `STATE.txt`.
- **the break:** in the titles of P1 and P2, the moment from which every classical key counts as forged.
- **family:** in K1's title, the kind of cryptography. "The whole family classical" is the control in which every key is classical.

## 8. Other things to know

- In `tables.md` the column "Canary scan" says "clean" for all 29 configurations. For K2, K3, K4, K6, K9, K10 and K11 that means clean for the strings in those configurations' lists, which did not hold the canary of the object li. The reviewer's report says what its own search of those seven for it on this record found.
- `arm-result.json` names the folder the job worked in, `/var/tmp/sealed-information-test-3`. That is the test's own working folder and says nothing else about the machine.
- **The one step of the 26 whose words changed, A1.5.14.** On December 22 and December 23 they were: "The same for a second approval: R1 asks for d4 with a fresh request, and AP's device, which the relay has kept behind R3's enrollment, approves it under the earlier membership head." They are now: "The same for a second approval: R1 asks for d4 with a fresh request, and AP's device, which the relay has kept behind R3's enrollment, asks the gatekeeper which record it accepted, under the earlier membership head. The gatekeeper refuses the ask, and AP's device signs no approval." The expectation is the same: not read, refused `ProofMembership`, by the check of proofs. The refusal comes one exchange sooner, at the device's ask and not at the release.
- Where a device itself names a refusal after no answer or an unusable one (`NoAnswer`, `BadAnswer`), the member `check` of its result, which was null in the record of December 22, is `device` here, as it was on December 23, and the result carries `named_by`. No expectation compares either. Against the transcripts of December 22 that is the one value that changed in the 26 earlier configurations, in seven steps: A1.2.56, A1.5.23, A2.3.03, X1.2.07, X1.2.37, X2.2.07 and X2.2.37. Members that are new in the results, and that no expectation of the 26 compares: `accepted_at`, `writer`, `writer_now`, `content_sha384` and `named_by`. Against the transcripts of December 23 the 1,401 steps show one difference, leaving out the values that follow from the run's own two values and its keys: A1.5.14 now records `approved` as false.
- In A1, A2 and T1 each second approval makes one more request of the gatekeeper than on December 23, the ask. Beyond that, what crosses the network inside a step is not the same in every run, in two ways: the order of two guardians' names in a proposal's list of signers, and which stored keys, in what order and how many, a recovering device tries before one opens. Both follow from the order of key hashes, and post-quantum keys are drawn at random on the devices, so that order is new in each run. The steps' results are as expected either way.
- In X1 and X2, `arm-result.json` carries a Docker error text under `memdump`, `gk`: "failed to join PID namespace ... is not running", with a container identifier. It is the attempt to image the gatekeeper's memory at the end of the configuration. In those two the gatekeeper was stopped at step 2.01, when the attacker took its place, so there was nothing to image; the image taken earlier, in calm time, exists and was scanned.
- `start.txt` gives the run's start in Eastern time; every other time in the record is UTC.
- `STATE.txt` shows the job's one look at the machine, the figures of the dress rehearsal, and the load at the configurations' starts (5.1 to 12.8). That look found the machine ready; the job was set to look up to twelve times, five minutes apart, and to stop with nothing stamped if it was never ready.
- The "object" hash in the first line of `STATE.txt`, `7ae27018...7f13`, is the SHA-256 of the `predictions` object of `expectations.json` as `json.dumps(object, sort_keys=True)` writes it. The run's command checked it equal to what the bundle's own source exports.
- `waited_for_the_lock_seconds` in the summary and result files: the test takes a lock on the machine for one configuration at a time and releases it between configurations. After each, it waits until another job has taken the lock or 60 seconds have passed, so that a waiting job of the reviewer's can go next. Nothing else held the lock during this run: each configuration started 60 to 62 seconds after the one before it had ended, and the 50 to 60 seconds are that wait.
- `research-run: slot 1`, line 8 of `record.out`, is a different thing: the machine's job tool gives each heavy job one of four slots and prints which. The whole run held one slot. It names no host or person.

## 9. The folder as published

    sha256sum -c SHA256SUMS | grep -c ': OK'
    find . -type f | wc -l
    sha256sum SHA256SUMS
    openssl ts -verify -data SHA256SUMS -in SHA256SUMS.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record.SHA256.tsr.certs.pem
    openssl ts -reply -in SHA256SUMS.tsr -text | grep 'Time stamp'

`SHA256SUMS` lists every file of this folder but three: itself, its request `SHA256SUMS.tsq` and its reply `SHA256SUMS.tsr`, which did not exist when it was made. The first command prints the number of lines `SHA256SUMS` has (`wc -l < SHA256SUMS`), and the second prints three more. The certificates the reply carries are the same file as the one beside the record's list, so the fourth command uses that file. It prints `Verification: OK`.

This guide is under the list, so it cannot give the list's own hash, which the third command prints, or the time of its stamp, which the fifth prints. That time is the latest in this folder: the list was made after the run, after the reviewer's report and after the last of these texts.

**What this stamp proves:** every file the list names, the texts and the reviewer's report among them, existed as it stands by that time. It binds the texts from its own time only. It adds nothing to what binds the record's own files, which the stamps of sections 2 and 3 bound when the run began and ended.

## 10. How the run was made, in full

The first screen gives this in a few sentences. This is all of it.

**What had been run before.** The expectations are not blind: every one of the 1,887 steps had been run before. The 1,401 of the earlier configurations had run in rehearsals, in two full runs of the December 18 package, in the records of December 22 and December 23, and in the reviewer's run of each of those two bundles. All 1,887 had run in rehearsals of this code, the last of them a full pass of all 29 configurations that ended at 01:34 UTC on December 24, before this bundle was made.

**What changed in the code.** Since the record of December 23 the parts under test changed. The gatekeeper has one more route, which answers an approver's ask, and counts asks apart from approvals. An approver's device asks, makes the comparisons the description gives, and remembers what it approved on. A device also keeps its state whole when two of its commands run at the same moment: the reviewer found that two approvals started together on one device could spoil each other's files and sign with one number, and each count, the chain and the list of waiting keys now change in one act under a lock of its own. Unit tests cover that; no configuration starts two approvals at once. The attacker's programs answer an ask as well, and the test's driver and checker gained what the new steps need. The reviewer read each of those changes before the run (the first screen, "The review"). The images that ran are the same file, by hash, as the December 18 bundle's.

**What ran between this bundle and its stamp.** No step was run from this bundle before the stamp. Two short configurations (K12 and K5) of the December 18 package were run once on throwaway values, as a trial of the machine (01:37:03 to 01:41:22 UTC), and both passed in the time the trial allows: K12 in 95 seconds of 114 and K5 in 94 of 155. The reviewer started the test's servers once from this bundle's source and images before the stamp, with its own container names (01:41:57 to 01:42:20 UTC on December 24): the object store, the key service and the gatekeeper were up in 18 seconds of the 60 allowed, no step of any configuration was run, and everything was taken down.

**The start, the limits and the machine.** The job was started once, at 07:00:35 UTC, by a small program that waited for six conditions set beforehand, among them the word to go, given after the reviewer had cleared the bundle, and the machine's load and free disk. In the run a configuration was allowed 5,400 seconds and the longest took 868; a command was allowed 600 and the slowest step took 21. The job's first look at the machine found it ready.

**The tools of this folder.** `compare.py` and `derive.py` are those of December 23, byte for byte. `refusals.py` was given one rule after the run (section 4). None of the three is in the bundle or changes a result.

**The stamp, the dress rehearsal and the run.** An outside service stamped the expectations, the code and the job, at 07:01:35 UTC on December 24, 2026. The job ran a dress rehearsal of all 29 configurations on other values (its record is not here); every step of it came out as expected. At its configurations' starts the load stood between 2.7 and 14.5, its longest configuration took 835 seconds of the 5,400 allowed and its slowest step 28 of 600. The reviewer's value, the second of the two that the canaries and classical keys are made from, was computed over that stamp's reply and did not exist until after it. The identifiers of the objects the steps wrote, and the content of those they read, are made from that value, so they are later than the stamp. Each configuration of the run then ran once, in the same unattended job. The job held the machine's load to 10 only before the run's first step, and waited 120 seconds for it; at the configurations' starts it stood between 5.1 and 12.8. An outside service stamped the list of this record's hashes at 12:01:17 UTC, within a minute of the run's end.
