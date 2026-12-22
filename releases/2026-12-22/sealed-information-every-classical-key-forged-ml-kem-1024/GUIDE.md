# How to check this record

Run every command from the top of this folder.

## What is here

- `FIRST-SCREEN.md`, `DESCRIPTION.md`, `UNPUBLISHED.md`, this guide, `compare.py` and `derive.py`.
- `QUALIFICATION.md`: the reviewer's report on this run. It is the reviewer's own text and is under no list before `SHA256SUMS`.
- `reviewers-run/`: the reviewer's own run of all 26 configurations from this bundle, on values of its own (December 22, 2026, 15:25 to 17:04 UTC; 1,401 of 1,401 as expected), with a stamped hash list of its own (17:05:04 UTC) and its own page of what to check. `python3 compare.py reviewers-run/out` prints the same line as for the run. Nothing in it is under this record's list; its own list binds 27 of its files, and its `README.md` gives its checks.
- `.gitattributes`, one line, so that a checkout does not rewrite line endings. With rewritten line endings the true record fails the hash check.
- `expectations.json`: the expected result of each of the 1,401 steps, as fixed before the run.
- `record/`: 112 files of the run's record. For each of the 26 configurations: `transcript.jsonl` (every step with its result), `check.json` (the checker's report), `run.out` and `arm-result.json` (the test's own result file: each step with its expectation beside its result, cut to 600 characters where long, and the configuration's figures; the transcript has every result whole). For the whole run: `summary.json`, `start.txt`, `author-value-sha384.txt`, `reviewer-value-sha384.txt`. In `record/stamp-before/`: the file `START.txt` that was stamped before the first step, with the request, the reply and the certificates the reply carried.
- `record.SHA256`: the SHA-256 of every file of the whole record, 14,266 lines. Beside it, the outside timestamp of that list taken when the run ended: `record.SHA256.tsq` (the request), `record.SHA256.tsr` (the reply) and `record.SHA256.tsr.certs.pem` (the certificates the reply carried).
- `digicert-trusted-root-g4.pem`: the root certificate the timestamps are checked against.
- `december-18-list.tsr` and `december-18-list.tsr.certs.pem`: the reply of the outside timestamp taken on December 21, 2026 of the hash list of the December 18 record, with the certificates that reply carries. The list itself is not here (section 3).
- `record.SHA256.ots`: a second proof of the list, by OpenTimestamps. It is not complete (section 3). `record.SHA256.ots.attempts.txt` notes each attempt to complete it, with its time and the client's answer.
- `record.out`: the output of the run's one command, 34 lines. It lies beside `record/` and is under no line of the list. What binds it is its SHA-256 in the `RECORD-HASHED` line of `STATE.txt`, `f84f10555ba5920bd7eaf91d5db0233389a786443161d6691a50e93545584d75`. So it is bound from 15:47:20 UTC, through the stamp of `STATE.txt` (section 3), and not from the run. `sha256sum record.out` prints it. Its fourth and fifth lines show the expectations the bundle's own source exports equal to the file the run was given. Its line 8, `research-run: slot 1`, is from the machine's job tool and names no host or person (section 8).
- `tables.md`: the run's results as tables, made by the job from the files above. `STATE.txt`: the lines the job wrote as it went. Neither is under the hash list. `STATE.txt` has an outside timestamp of its own, taken after the job ended: `STATE.txt.tsq`, `STATE.txt.tsr` and `STATE.txt.tsr.certs.pem` (section 3).

The texts, the two scripts and the root certificate are under none of those lists. They are under `SHA256SUMS`, the list of this folder as published, which was stamped when the folder was complete (section 9). Before that list nothing bound them. Its stamp is after the run and binds them from its own time only.

- `SHA256SUMS`, `SHA256SUMS.tsq` and `SHA256SUMS.tsr`: the SHA-256 of every file of this folder as published, and the request and reply of the outside timestamp of that list.

## 1. Nothing published was altered

    sha256sum -c --ignore-missing record.SHA256 | grep -c ': OK'
    find record -type f | wc -l
    sha256sum record.SHA256 expectations.json

The first two print 112: every published file matches its line, and no file is in the folder that the list does not name. The third prints `b16b12e3cd08545185045484ea2ea59c914b65aebd6b155d089d3e5a4cd83f4f` for the list and `425f87f64a33d25237d32c05d774661161363d47ce002f28743d52faa35db5ff` for the expectations.

The other 14,154 lines are files that are not published. Each is still bound by its line: if one is published later, it must match. `UNPUBLISHED.md` names them by kind, with the reason.

## 2. The expectations, the code and the job were fixed before the first step

    cat record/stamp-before/START.txt
    openssl ts -verify -data record/stamp-before/START.txt -in record/stamp-before/START.txt.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record/stamp-before/START.txt.tsr.certs.pem
    openssl ts -reply -in record/stamp-before/START.txt.tsr -text | grep 'Time stamp'

`START.txt` holds four hashes: of the expectations file, of the bundle of code and images the run was made from, of the author's value, and of the job's script. The second command prints `Verification: OK` and the third `Dec 22 11:15:55 2026 GMT`. OpenSSL 3.0 prints a warning line first, that the responder's certificate "is not a CA cert"; that is expected.

Check the root certificate against your own system's copy of DigiCert Trusted Root G4: `openssl x509 -in digicert-trusted-root-g4.pem -noout -fingerprint -sha256` prints `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`, and the reply verifies against the system's own copy too.

Of the four hashes you can check two here. The expectations file's is the one section 1 printed. The author's value is given in section 5 with the line that computes its hash. The bundle and the job's script are not published at this size.

**What this stamp proves:** those four hashes, and so the expectations file in this folder, existed at 11:15:55 UTC on December 22, 2026.

**What ties the run to a time after it:** the reviewer's value. It is in the first line of every transcript. The reviewer's report (`QUALIFICATION.md`, section 4, "My value") gives its five inputs and this line, which reads two files of this folder, the expectations and the reply of this stamp, and computes it:

    python3 -c "import hashlib;f=bytes.fromhex;h=lambda p:hashlib.sha256(open(p,'rb').read()).digest();print(hashlib.sha384(b'zd/reviewer-value/stamp-bound/v1'+f('25f8945e33b6c9f2b20a428e62b091c4169661d23b39936e090017f4e88c50a1')+f('cfb56451f935bed6f19a72b330ca1a17043f654e')+h('expectations.json')+h('record/stamp-before/START.txt.tsr')).digest()[:32].hex())"

It prints `11a3cfef58c247c20bd8a829690c8cc71eec8f9a505682f9591aefd34906fd58`, the `reviewer_value` in all 26 first lines. Because the hash of this stamp's reply goes into it, the value cannot have existed before 11:15:55 UTC. Section 5 shows what in the steps is made from it.

**What it does not prove:** that no step had been run before. Every step had: in rehearsals, in two earlier full runs of the December 18 package (the run of December 18, and the reviewer's own on December 22, 01:24 to 03:12 UTC), and in this job's own dress rehearsal on other values after the stamp. The first screen says so. The expectations file speaks of "rehearsals of the same code": the code of those rehearsals and runs was the same as this bundle's but for wording, in 58 steps, six titles, seven notes and one rule sentence of the expectations, and in the source's comments and descriptions; for one line of the script that starts a run, which gives the code folder's new name; and for the script that builds a bundle, which now takes the images from the December 18 bundle by hash and builds none. The images that ran are the same file, by hash, as that bundle's.

## 3. The whole record existed two minutes after the run ended

    openssl ts -verify -data record.SHA256 -in record.SHA256.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record.SHA256.tsr.certs.pem
    openssl ts -reply -in record.SHA256.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 22 15:23:37 2026 GMT`. The record's own files give the run's first configuration as started at 13:15:02 UTC and its last as finished at 15:21:27 UTC.

**What this stamp proves:** this exact list, and so every file it names, existed by 15:23:37 UTC on December 22, 2026. `record/stamp-before/` is under the list, so the list binds the first stamp to this record.

**A second proof of the list, not complete.** `record.SHA256.ots` is an OpenTimestamps proof of the same list, requested at 15:47 UTC on December 22, 2026. Only the list's hash was sent. It is not complete as of 17:52 UTC that day: the proof file holds four calendar servers' pending attestations and nothing else, so today it proves nothing that a reader can check without trusting a calendar. The note of attempts gives what each calendar answered. If the proof is completed, the completed proof and a note of what it then proves are added as new files, under a new list, and no file that `SHA256SUMS` names is changed. `ots info record.SHA256.ots` shows its state.

**The hash the first screen gives for the December 18 record.** The first screen says that the list of the December 18 record's hashes has SHA-256 `155e0cfabe101d6d308f6137a84c33e40cc8a2051cb9ecef36c4b129c6f2c0cd` and was stamped on December 21, 2026. The list is not published, so this checks the reply against the hash alone:

    openssl ts -verify -digest 155e0cfabe101d6d308f6137a84c33e40cc8a2051cb9ecef36c4b129c6f2c0cd \
      -in december-18-list.tsr -CAfile digicert-trusted-root-g4.pem -untrusted december-18-list.tsr.certs.pem
    openssl ts -reply -in december-18-list.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 21 05:26:17 2026 GMT`. It proves that a file with that hash existed by then. It shows nothing of what the file holds, and nothing of the December 18 record is in this folder. If that record is published later, its list must have that hash.

**The job's state file.**

    openssl ts -verify -data STATE.txt -in STATE.txt.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted STATE.txt.tsr.certs.pem
    openssl ts -reply -in STATE.txt.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 22 15:47:20 2026 GMT`. It proves that `STATE.txt` as it stands existed by 15:47:20 UTC on December 22, 2026, 24 minutes after the job's last line. It does not prove that its lines about the morning are true, or that they were written when they say: nothing outside the machine saw the file before that time.

## 4. Every step came out as expected

    python3 compare.py

It prints `1401 steps expected; 1401 came out as expected; 0 things wrong`. `compare.py` is 32 lines; read it. Its rule is the expectations file's own: every key an expectation names must have that value in the step's recorded result, and other keys are free. It also refuses a step the expectations do not name, a step recorded twice, a transcript with no first line, and a step expected refused whose result lists something opened.

Two things `compare.py` does not look at, each one line to check. All 26 first lines carry one reviewer's value: `head -qn1 record/*/transcript.jsonl | cut -d'"' -f14 | sort -u | wc -l` prints 1. And the author's hash in them is the third line of `START.txt`: `grep -c "$(head -qn1 record/A1/transcript.jsonl | cut -d'"' -f10)" record/stamp-before/START.txt` prints 1.

This compares two files. A transcript written from the expectations would print the same line; what makes the run's transcripts more than that is the two stamps, and for everything else the reviewer's word.

To read one step by hand, find its identifier (for example `A2.5.10`) in the expectations and in that configuration's transcript. Each configuration's `check.json` and `arm-result.json` carry `predictions_sha256`: the SHA-256 of that configuration's entry in the expectations file, written as `json.dumps(entry, sort_keys=True)`. Those files are under the stamped list. `summary.json` and `check.json` give what the attacker's hand could open, and whether that was what was expected, for 25 of the 26 configurations. K7 has no holding: its `check.json` says the computation was skipped, the table says "not computed", and no signature of it was verified again. What K7 discloses, in three ways, is shown by its steps and the scan.

`tables.md` counts 292 "predicted refusals". Its rule: a step whose expectation gives `landed`, `released`, `read` or `written` as false.

## 5. The first line of each transcript

It carries two things. `author_value_sha384` is the hash of a private value the author fixed with the expectations; it is the third hash in `START.txt`. That value is spent and opens nothing. It is `b800ac8e720b6d3e0ac3adef141bf0e5f3ea13850db72bebe0319f28ac1b52da`, and `python3 -c "import hashlib; print(hashlib.sha384(bytes.fromhex('b800ac8e720b6d3e0ac3adef141bf0e5f3ea13850db72bebe0319f28ac1b52da')).hexdigest())"` prints the third hash in `START.txt`, which is also the hash in every transcript's first line. `reviewer_value` is a value the reviewer's own process issued. By the reviewer's statement, it was issued only after the job's dress rehearsal had ended, from 32 random bytes that the author never saw, so that nobody could have run the test on the run's values beforehand. That statement cannot be checked here (section 6). Both went into the seed of every classical key and every canary of the run. The post-quantum keys are not made from them: each is drawn on its holder's device. The reviewer's value is spent and is shown in clear; it opens nothing. `record/reviewer-value-sha384.txt` gives its hash and the second the job read it, 13:14:59 UTC. This prints that hash from a transcript: `python3 -c "import hashlib,json;print(hashlib.sha384(bytes.fromhex(json.loads(open('record/A1/transcript.jsonl').readline())['header']['reviewer_value'])).hexdigest())"`.

**What the steps wrote and read is made from the two values.** This one line makes, from the author's value above and the reviewer's value in the transcript, two things that stand in the results of steps of configuration A2:

    python3 -c "import hmac,hashlib,json,itertools;a=bytes.fromhex('b800ac8e720b6d3e0ac3adef141bf0e5f3ea13850db72bebe0319f28ac1b52da');t=[json.loads(l) for l in open('record/A2/transcript.jsonl')];r=bytes.fromhex(t[0]['header']['reviewer_value']);p=hmac.new(bytes(48),b''.join(len(x).to_bytes(4,'big')+x for x in(a,r,b'A2')),'sha384').digest();x=lambda i,n:b''.join(itertools.accumulate(range(1,n//48+2),lambda b,c:hmac.new(p,b+b'zd/v1/'+i+bytes([c]),'sha384').digest(),initial=b''))[:n];o='o-'+x(b'object-id/d5',12).hex();m=bytearray(x(b'filler/d5/0',1500).hex().encode());m[1468:1532]=x(b'canary/d5',32).hex().encode();h=hashlib.sha384(m).hexdigest();print(o,[s['step'] for s in t if s.get('got',{}).get('object')==o]);print(h,[s['step'] for s in t if s.get('got',{}).get('sha384')==h])"

It prints

    o-7bb7573a160b622dae9ab691 ['A2.4.13', 'A2.4.17', 'A2.4.23']
    6663dad3cf6003e224e38b9200d8ddd07c303461111a9bb89649fb0a30123d197ec146edf6a32d7c7d5ad52be1d9cab9 ['A2.4.17', 'A2.4.23']

The first is the identifier of object d5, with the three steps whose results carry it: the writer writes d5, and readers R1 and R3 read it. The second is the SHA-384 of d5's whole content, 3,000 characters with d5's canary in the middle, with the two steps whose results carry that hash: it is the hash of what R1's device and R3's device decrypted. d5 is the object the attacker reads at A2.5.10. Change one character of the author's value in the line and both lists come out empty. The reviewer's value is not in the line: it is read from the transcript's first line.

`python3 derive.py b800ac8e720b6d3e0ac3adef141bf0e5f3ea13850db72bebe0319f28ac1b52da` does the same for every configuration (29 lines; read it). It prints

    181 object identifiers in the transcripts; 181 are made from the two values
    100 reads that record the hash of what was read; 100 equal the content made from the two values, canary included; 66 objects

Where the names come from: 174 of the 181 identifiers belong to objects that the expectations file lists as markers. The other seven are one object, `li`, in K2, K3, K4, K6, K9, K10 and K11, which those configurations' lists do not name; the script finds it because it tries every short word in the expectations file as a name.

What this shows, in the reviewer's words: every object identifier in the transcripts (181), and the whole content, canary included, of every object whose reading a step recorded with a hash (100 reads of 66 objects, in 23 of the 26 configurations), are made from the reviewer's value by a rule a reader can run. So those identifiers and that content, and the step results that carry them, did not exist before the reviewer's value did (section 2).

What it does not show: the content of an object that was written and never read with a recorded hash, of which only the identifier is shown; anything in K7, which has no identifier, or a read in K5 and K8, which record none with a hash; that a step ran, or when after the stamp; and that the classical keys are made from the two values. Two limits of `derive.py` itself: it does not check that an identifier belongs to the object a step names, so a write step given another object's identifier of the same configuration still counts; and a read whose hash has been removed is not counted at all, so the counts (181 and 100) are the only signal. The hash check of section 1 catches both in the record.

## 6. What you cannot check here

Without the code and the rest of the record you cannot check:

- that a step did what its words say, or that a refusal happened for the reason named. That needs the gatekeeper's logs and the recordings of the network.
- the checker's and the scanner's work: that no canary was found where it should not be, that the attacker's hand opens only what is listed, that every signature verifies. You can read their reports; you cannot run them again.
- four things about the reviewer's value, each taken on word:
  - when its 32 random bytes were drawn. The line that computes the value shows it is later than the first stamp, 11:15:55 UTC. It does not show it is later than the dress rehearsal: anyone who held those bytes could have computed the value from 11:15:55 on, two hours before the job read it. That the bytes were drawn after the rehearsal, that they were random, and that the author did not know them are the reviewer's statements.
  - that the run's classical keys are made from it, and the canaries of objects that no step read with a recorded hash. For the object identifiers and the content that was read, section 5 gives a check.
  - the commit that goes into the value: 20 bytes that name nothing a reader can see.
  - the clock of the stamping service.
- that the bundle and the job's script behind the hashes in `START.txt` are the code that ran.
- what ran before the stamp, the dress rehearsal's outcome, and that the job was started once. `STATE.txt` is the job's own file. Its stamp was taken after the job ended, so the stamp fixes the file from 15:47:20 UTC and says nothing about the morning. Six of its twelve lines are borne out by files under the stamped list: the first stamp, the reviewer's value, the run's start, its end, the hashing of the record and the second stamp. The other six are not: the arming, the two looks at the machine, the dress rehearsal's start and end, and its limits. And some conditions on the first screen are in no file here and rest on word alone: the parts' start and the two trials before the stamp, the trial's limit of 155 seconds, the 75 percent required, the other work on the machine and its hourly backup.
- anything about the runs before this one.

For these you have the reviewer's report and nothing else. The record cannot be rerun at this size.

## 7. Words in the files

The texts here say configuration, attacker, expectations and search strings. The files use the test's own words:

- **arm:** a configuration.
- **predictions, predicted:** the expectations, expected. `expectations.json` keeps its steps under the key `predictions`.
- **adversary, forger:** the attacker. The forger is the attacker's script when it acts with the keys it was given.
- **needles:** the strings the scanner searches for: every canary and every piece of key material (but for one canary in seven controls; see the description, "The attacker and the judge").
- **closure:** what the checker computes that the attacker's hand can open, whatever its script tried.
- **state** (in the hand of X1 and X2, as the expectations file gives it in the two hands, "the gatekeeper's two private keys, its state, and the key service's token", and, in shorter words, in the two titles): what was handed over of the gatekeeper's stored state is its table of objects and its request counters. The rest of that state, the chain and its receipts, had already crossed the attacker's relay.
- **loot:** everything the attacker's script collected: its copies from the storage server, its recordings and the answers it was given.
- **dress:** the job's dress rehearsal, in `STATE.txt`.
- **the break:** in the titles of P1 and P2, the moment from which every classical key counts as forged.
- **family:** in K1's title, the kind of cryptography. "The whole family classical" is the control in which every key is classical.

## 8. Other things to know

- In `tables.md` the column "Canary scan" says "clean" for all 26 configurations. For K2, K3, K4, K6, K9, K10 and K11 that means clean for the strings in those configurations' lists, which did not hold the canary of the object li. The reviewer searched those seven for it afterwards and found it nowhere (the description, "The attacker and the judge"; the reviewer's report, finding 14).
- `arm-result.json` names the folder the job worked in, `/var/tmp/sealed-information-test`. That is the test's own working folder and says nothing else about the machine.
- In X1 and X2, `arm-result.json` carries a Docker error text under `memdump`, `gk`: "failed to join PID namespace ... is not running", with a container identifier. It is the attempt to image the gatekeeper's memory at the end of the configuration. In those two the gatekeeper was stopped at step 2.01, when the attacker took its place, so there was nothing to image; the image taken earlier, in calm time, exists and was scanned.
- `start.txt` gives the run's start in Eastern time; every other time in the record is UTC.
- `STATE.txt` shows the job's first look at the machine as not ready and its second as ready, the figures of the dress rehearsal, and the load at the configurations' starts (4.2 to 15.9). "Look 1 of 12": the job was set to look at the machine up to twelve times, five minutes apart, and to stop with nothing stamped if it was never ready.
- The "object" hash in the first line of `STATE.txt`, `a6e5754d...902a`, is the SHA-256 of the `predictions` object of `expectations.json` as `json.dumps(object, sort_keys=True)` writes it. The run's command checked it equal to what the bundle's own source exports.
- `waited_for_the_lock_seconds` in the summary and result files: the test takes a lock on the machine for one configuration at a time and releases it between configurations. After each, it waits until another job has taken the lock or 60 seconds have passed, so that a waiting job of the reviewer's can go next. Nothing else held the lock during this run; the 56 to 60 seconds are that wait.
- `research-run: slot 1`, line 8 of `record.out`, is a different thing: the machine's job tool gives each heavy job one of four slots and prints which. The whole run held one slot. It names no host or person.

## 9. The folder as published

    sha256sum -c SHA256SUMS | grep -c ': OK'
    find . -type f | wc -l
    sha256sum SHA256SUMS
    openssl ts -verify -data SHA256SUMS -in SHA256SUMS.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record.SHA256.tsr.certs.pem
    openssl ts -reply -in SHA256SUMS.tsr -text | grep 'Time stamp'

`SHA256SUMS` lists every file of this folder but three: itself, its request `SHA256SUMS.tsq` and its reply `SHA256SUMS.tsr`, which did not exist when it was made. The first command prints 169, the number of files it lists, and the second prints 172. The certificates the reply carries are the same file as the one beside the record's list, so the fourth command uses that file. It prints `Verification: OK`.

This guide is under the list, so it cannot give the list's own hash, which the third command prints, or the time of its stamp, which the fifth prints. That time is the latest in this folder: the list was made after the run, after the reviewer's report and after the last of these texts.

**What this stamp proves:** every file the list names, the texts and the reviewer's report among them, existed as it stands by that time. It binds the texts from its own time only. It adds nothing to what binds the record's own files, which the stamps of sections 2 and 3 bound when the run began and ended.
