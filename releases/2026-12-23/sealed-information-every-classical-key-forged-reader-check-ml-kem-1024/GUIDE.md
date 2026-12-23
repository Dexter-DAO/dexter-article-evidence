# How to check this record

Run every command from the top of this folder.

## What is here

- `FIRST-SCREEN.md`, `DESCRIPTION.md`, `UNPUBLISHED.md`, this guide, and three scripts: `compare.py`, `derive.py` and `refusals.py`. The first two are the scripts published with the record of December 22, 2026, each changed before this run began, and the third is new; sections 4 and 5 say what changed and why. The times this guide gives for those changes are of commits in a private repository: they rest on our word and the reviewer's (section 6).
- `QUALIFICATION.md`: the reviewer's report on this run. It is the reviewer's own text and is under no list before `SHA256SUMS`.
- `reviewers-run/`: the reviewer's own run of this bundle, on values of its own. Its `README.md` gives its result, its times, the hash list that binds it and its own checks. Nothing in it is under this record's list.
- `.gitattributes`, one line, so that a checkout does not rewrite line endings. With rewritten line endings the true record fails the hash check.
- `expectations.json`: the expected result of each of the 1,645 steps, as fixed before the run. Of its 28 configurations, 26 are equal member for member to the `expectations.json` published with the record of December 22 (the object they make together has the same SHA-256 on both sides, `a6e5754dfa3a1b7c2c3b91f34effc2811c433f77df5d80071e0818fe4e17902a`); W1 and K20 are new. In their lists of markers, W1 and K20 mark the forger's `confined` (the description, "The attacker and the judge").
- `record/`: 120 files of the run's record. For each of the 28 configurations: `transcript.jsonl` (every step with its result), `check.json` (the checker's report), `run.out` and `arm-result.json` (the test's own result file: each step with its expectation beside its result, cut to 600 characters where long, and the configuration's figures; the transcript has every result whole). For the whole run: `summary.json`, `start.txt`, `author-value-sha384.txt`, `reviewer-value-sha384.txt`. In `record/stamp-before/`: the file `START.txt` that was stamped before the first step, with the request, the reply and the certificates the reply carried.
- `record.SHA256`: the SHA-256 of every file of the whole record, 15,549 lines. Beside it, the outside timestamp of that list taken when the run ended: `record.SHA256.tsq` (the request), `record.SHA256.tsr` (the reply) and `record.SHA256.tsr.certs.pem` (the certificates the reply carried).
- `digicert-trusted-root-g4.pem`: the root certificate the timestamps are checked against.
- `december-18-list.tsr` and `december-18-list.tsr.certs.pem`: the reply of the outside timestamp taken on December 21, 2026 of the hash list of the December 18 record, with the certificates that reply carries. The list itself is not here (section 3).
- `record.SHA256.ots`: a second proof of the list, by OpenTimestamps. As it stands here it is not complete; the completed proof is published beside this folder (section 3). `record.SHA256.ots.attempts.txt` notes the request, with its time and the client's answer.
- `record.out`: the output of the run's one command, 36 lines. It lies beside `record/` and is under no line of the list. What binds it is its SHA-256 in the `RECORD-HASHED` line of `STATE.txt`, `0a97877aa5a96ca65a2145b2bb6bba01d95972bab05aeda59e3a3c00196d3c44`. So it is bound from 07:12:15 UTC on December 23, 2026, through the stamp of `STATE.txt` (section 3), and not from the run. `sha256sum record.out` prints it. Its fourth and fifth lines show the expectations the bundle's own source exports equal to the file the run was given. Its line 8, `research-run: slot 1`, is from the machine's job tool and names no host or person (section 8).
- `tables.md`: the run's results as tables, made by the job from the files above (section 4 says how to read two of its columns). `STATE.txt`: the lines the job wrote as it went. Neither is under the hash list. `STATE.txt` has an outside timestamp of its own, taken after the job ended: `STATE.txt.tsq`, `STATE.txt.tsr` and `STATE.txt.tsr.certs.pem` (section 3).

The texts, the three scripts and the root certificate are under none of those lists. They are under `SHA256SUMS`, the list of this folder as published, which was stamped when the folder was complete (section 9). Before that list nothing bound them. Its stamp is after the run and binds them from its own time only.

- `SHA256SUMS`, `SHA256SUMS.tsq` and `SHA256SUMS.tsr`: the SHA-256 of every file of this folder as published, and the request and reply of the outside timestamp of that list.

## 1. Nothing published was altered

    sha256sum -c --ignore-missing record.SHA256 | grep -c ': OK'
    find record -type f | wc -l
    sha256sum record.SHA256 expectations.json

The first two print 120: every published file matches its line, and no file is in the folder that the list does not name. The third prints `8cfc66fe2f4d8050ee9028aec36c4579549595bc8c32ff2df52027ae2a508096` for the list and `468ca49e5a8dceb2b32646665c9c971c612d82d374cb1313fd9cf6fdc89a42e3` for the expectations.

The other 15,429 lines are files that are not published. Each is still bound by its line: if one is published later, it must match. `UNPUBLISHED.md` names them by kind, with the reason.

## 2. The expectations, the code and the job were fixed before the first step

    cat record/stamp-before/START.txt
    openssl ts -verify -data record/stamp-before/START.txt -in record/stamp-before/START.txt.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record/stamp-before/START.txt.tsr.certs.pem
    openssl ts -reply -in record/stamp-before/START.txt.tsr -text | grep 'Time stamp'

`START.txt` holds four hashes: of the expectations file, of the bundle of code and images the run was made from, of the author's value, and of the job's script. The second command prints `Verification: OK` and the third `Dec 23 00:54:07 2026 GMT`. OpenSSL 3.0 prints a warning line first, that the responder's certificate "is not a CA cert"; that is expected.

Check the root certificate against your own system's copy of DigiCert Trusted Root G4: `openssl x509 -in digicert-trusted-root-g4.pem -noout -fingerprint -sha256` prints `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`, and the reply verifies against the system's own copy too.

Of the four hashes you can check two here. The expectations file's is the one section 1 printed. The author's value is given in section 5 with the line that computes its hash. The bundle and the job's script are not published at this size.

**What this stamp proves:** those four hashes, and so the expectations file in this folder, existed at 00:54:07 UTC on December 23, 2026.

**What ties the run to a time after it:** the reviewer's value. It is in the first line of every transcript. The reviewer's report (`QUALIFICATION.md`, section 4, "My value") gives its five inputs and this line, which reads two files of this folder, the expectations and the reply of this stamp, and computes it:

    python3 -c "import hashlib;f=bytes.fromhex;h=lambda p:hashlib.sha256(open(p,'rb').read()).digest();print(hashlib.sha384(b'zd/reviewer-value/stamp-bound/v1'+f('d2ce59d0c7735bf36d47e17223b2aff58f34fb7d1418b8722da1a13fe7daa586')+f('3affa770c6daa532613ba6dd5bbffa5d8f3986ea')+h('expectations.json')+h('record/stamp-before/START.txt.tsr')).digest()[:32].hex())"

It prints `6b9747a1957d37aeb03de45be70b83d8d67e761b391673e7b96c7c904f60994d`, the `reviewer_value` in all 28 first lines. Because the hash of this stamp's reply goes into it, the value cannot have existed before 00:54:07 UTC on December 23. Section 5 shows what in the steps is made from it.

**What it does not prove:** that no step had been run before. Every step had. The 1,401 steps of the 26 earlier configurations had run in rehearsals, in the run of December 18, in the record of December 22 and in the reviewer's own run of each of those two packages, on code that differs from this bundle's in the parts under test (the first screen says how). All 1,645 had run in rehearsals of this bundle's own code on December 22, the last a full pass of the 28 that ended at 00:09 UTC on December 23, and in this job's own dress rehearsal on other values after the stamp. The first screen says so. The expectations file speaks of "rehearsals of the same code": for this record that is exact, since the code of that last pass is the code in this bundle, file for file. The images that ran are the same file, by hash, as the December 18 bundle's.

## 3. The whole record existed one minute after the run ended

    openssl ts -verify -data record.SHA256 -in record.SHA256.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted record.SHA256.tsr.certs.pem
    openssl ts -reply -in record.SHA256.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 23 07:08:40 2026 GMT`. The record's own files give the run's first configuration as started at 04:09:54 UTC and its last as finished at 07:07:35 UTC.

**What this stamp proves:** this exact list, and so every file it names, existed by 07:08:40 UTC on December 23, 2026. `record/stamp-before/` is under the list, so the list binds the first stamp to this record.

**A second proof of the list, not complete.** `record.SHA256.ots` is an OpenTimestamps proof of the same list, requested at 07:12 UTC on December 23, 2026. Nothing of the files was sent: the client added 16 random bytes to the list's hash, hashed it again, and sent the result. It was not complete when it was made: the proof file holds four calendar servers' pending attestations and nothing else, so as it stands it proves nothing that a reader can check without trusting a calendar. The note of attempts gives the request, its time and the four calendars it was sent to. The completed proof, with a note of what it then proves, is published beside this folder, under a list of its own; no file that `SHA256SUMS` names is changed. `ots info record.SHA256.ots` shows its state.

**The hash the first screen gives for the December 18 record.** The first screen says that the list of the December 18 record's hashes has SHA-256 `155e0cfabe101d6d308f6137a84c33e40cc8a2051cb9ecef36c4b129c6f2c0cd` and was stamped on December 21, 2026. The list is not published, so this checks the reply against the hash alone:

    openssl ts -verify -digest 155e0cfabe101d6d308f6137a84c33e40cc8a2051cb9ecef36c4b129c6f2c0cd \
      -in december-18-list.tsr -CAfile digicert-trusted-root-g4.pem -untrusted december-18-list.tsr.certs.pem
    openssl ts -reply -in december-18-list.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 21 05:26:17 2026 GMT`. It proves that a file with that hash existed by then. It shows nothing of what the file holds, and nothing of the December 18 record is in this folder. If that record is published later, its list must have that hash.

**The job's state file.**

    openssl ts -verify -data STATE.txt -in STATE.txt.tsr \
      -CAfile digicert-trusted-root-g4.pem -untrusted STATE.txt.tsr.certs.pem
    openssl ts -reply -in STATE.txt.tsr -text | grep 'Time stamp'

This prints `Verification: OK` and `Dec 23 07:12:15 2026 GMT`. It proves that `STATE.txt` as it stands existed by 07:12:15 UTC on December 23, 2026, under four minutes after the job's last line. It does not prove that its lines about the night are true, or that they were written when they say: nothing outside the machine saw the file before that time.

## 4. Every step came out as expected

    python3 compare.py

It prints `1645 steps expected; 1645 came out as expected; 0 things wrong`. `compare.py` is 39 lines, seven of them a comment on the line that changed; read it. Its rule is the expectations file's own: every key an expectation names must have that value in the step's recorded result, and other keys are free. It also refuses a step the expectations do not name, a step recorded twice, a transcript with no first line, and a step expected refused whose result lists something opened. That last rule is the one line in which this script differs from the one published with the record of December 22, 2026, and the comment above the line says why: the results of this run carry a member that the earlier results did not have, `nothing_opened`, which is true exactly when nothing was opened, and the earlier line read any true member whose name contains "opened" as something opened. The member is left out of that rule; where an expectation names it, the script holds it to the value named, as it holds every other member. The corrected script was committed at 00:29 UTC on December 23, before the first stamp, and on the record of December 22 it prints the same line as the script published there. Reading `nothing_opened` the other way, as a fault wherever it is false in a refused step, would call four steps of control K20 wrong that are as expected (K20.3.34, K20.3.36, K20.6.08 and K20.6.09): the control's device refuses there only after it has opened a share. K20.3.34 says in its own words that the share was open by then; the other three say that the wrapped key does not open under the forger's share, which the device can find only with that share opened.

Two things `compare.py` does not look at, each one line to check. All 28 first lines carry one reviewer's value: `head -qn1 record/*/transcript.jsonl | cut -d'"' -f14 | sort -u | wc -l` prints 1. And the author's hash in them is the third line of `START.txt`: `grep -c "$(head -qn1 record/A1/transcript.jsonl | cut -d'"' -f10)" record/stamp-before/START.txt` prints 1.

This compares two files. A transcript written from the expectations would print the same line; what makes the run's transcripts more than that is the two stamps, and for everything else the reviewer's word.

To read one step by hand, find its identifier (for example `A2.5.10`) in the expectations and in that configuration's transcript. Each configuration's `check.json` and `arm-result.json` carry `predictions_sha256`: the SHA-256 of that configuration's entry in the expectations file, written as `json.dumps(entry, sort_keys=True)`. Those files are under the stamped list. `summary.json` and `check.json` give what the attacker's hand could open, and whether that was what was expected, for 27 of the 28 configurations. K7 has no holding: its `check.json` says the computation was skipped, the table says "not computed", and no signature of it was verified again. What K7 discloses, in three ways, is shown by its steps and the scan.

**Two columns of `tables.md` that are easy to misread.** The job makes `tables.md` from the script inside the stamped bundle, so its columns are as they were on December 22. Both notes below were committed after the first stamp, during the dress rehearsal, and before the run's first step (01:17 UTC on December 23; the first was completed at 01:26, and the second corrected at 03:35 and 03:40 after the reviewer read it).

- *"Of them refusals"* (and the total, 303 "predicted refusals"). The column counts a step only if its expectation gives `landed`, `released`, `read` or `written` as false. Three forms of refusal are not in it: a refusal that a device makes itself, written in an expectation as the member `refused` with its name; a second approval that is not given, written as `approved` false or 0; and a refusal by a server (the gatekeeper, or a control's service) whose expectation gives the outcome under another word than those four, such as `answered` or `issued` false. So the column is not the number of refusals, for W1 and K20 it is far below it, and what it leaves out is not "the devices' refusals": some are a server's. `python3 refusals.py` prints the counts from the expectations file alone: `all 28 configurations: 303 by the rule of tables.md; 413 steps expected refused in any form` (for W1 6 and 40, for K20 5 and 14), and then that of the 110 the column leaves out, 96 are refusals a device made itself and 14 are a server's, with those fourteen steps named. On the expectations published with the record of December 22 the same script prints 292 and 359, and of the 67 left out 54 a device's own and 13 a server's.
- *"Closure's own control: deposits, releases opened with the ledgers' keys"* is a control of the checker and not a count of what any device opened. The checker takes every opening key, long-term and one-time, from the ledgers, and opens with them every recorded deposit and release sealed to those keys, to show that it can open what was sealed when it holds the keys. Those sealed to a key in no ledger, one of the forger's own, are not in the column; `check.json` counts them apart, under `control`. In W1 57 releases were recorded: 53 sealed to a one-time key in a device's ledger, which is what "53 of 53" says the checker opened, and 4 sealed to the forger's own keys. How many a device never opened is another figure, under `spent` in `check.json` (33 of 53 in W1; 1 of 54 in K20). That one counts every answer with a sealed share to a device's request, whoever answered: in W1 17 of the 53 were made by the forger with the gatekeeper never asked. The gatekeeper itself gave devices 36 releases there, and 18 were never opened.

## 5. The first line of each transcript

It carries two things. `author_value_sha384` is the hash of a private value the author fixed with the expectations; it is the third hash in `START.txt`. That value is spent and opens nothing. It is `ef2e1c4d833ecaf699a5772f35607f7caa72d0a06c3b7fb6aecf68cf70f353ec`, and `python3 -c "import hashlib; print(hashlib.sha384(bytes.fromhex('ef2e1c4d833ecaf699a5772f35607f7caa72d0a06c3b7fb6aecf68cf70f353ec')).hexdigest())"` prints the third hash in `START.txt`, which is also the hash in every transcript's first line. `reviewer_value` is a value the reviewer's own process issued. By the reviewer's statement, it was issued only after the job's dress rehearsal had ended, from 32 random bytes that the author never saw, so that nobody could have run the test on the run's values beforehand. That statement cannot be checked here (section 6). Both went into the seed of every classical key and every canary of the run. The post-quantum keys are not made from them: each is drawn on its holder's device. The reviewer's value is spent and is shown in clear; it opens nothing. `record/reviewer-value-sha384.txt` gives its hash and the second the job read it, 04:09:51 UTC. This prints that hash from a transcript: `python3 -c "import hashlib,json;print(hashlib.sha384(bytes.fromhex(json.loads(open('record/A1/transcript.jsonl').readline())['header']['reviewer_value'])).hexdigest())"`.

**What the steps wrote and read is made from the two values.** This one line makes, from the author's value above and the reviewer's value in the transcript, two things that stand in the results of steps of configuration A2:

    python3 -c "import hmac,hashlib,json,itertools;a=bytes.fromhex('ef2e1c4d833ecaf699a5772f35607f7caa72d0a06c3b7fb6aecf68cf70f353ec');t=[json.loads(l) for l in open('record/A2/transcript.jsonl')];r=bytes.fromhex(t[0]['header']['reviewer_value']);p=hmac.new(bytes(48),b''.join(len(x).to_bytes(4,'big')+x for x in(a,r,b'A2')),'sha384').digest();x=lambda i,n:b''.join(itertools.accumulate(range(1,n//48+2),lambda b,c:hmac.new(p,b+b'zd/v1/'+i+bytes([c]),'sha384').digest(),initial=b''))[:n];o='o-'+x(b'object-id/d5',12).hex();m=bytearray(x(b'filler/d5/0',1500).hex().encode());m[1468:1532]=x(b'canary/d5',32).hex().encode();h=hashlib.sha384(m).hexdigest();print(o,[s['step'] for s in t if s.get('got',{}).get('object')==o]);print(h,[s['step'] for s in t if s.get('got',{}).get('sha384')==h])"

It prints

    o-adaf420251be96c7bfc35ca0 ['A2.4.13', 'A2.4.17', 'A2.4.23']
    d364b396d7693f88c1dfc2794707131d4fd9a722b87153fdc6bec59d0092cc64d79933cdbe317eaf316ce6b2a14ae828 ['A2.4.17', 'A2.4.23']

The first is the identifier of object d5, with the three steps whose results carry it: the writer writes d5, and readers R1 and R3 read it. The second is the SHA-384 of d5's whole content, 3,000 characters with d5's canary in the middle, with the two steps whose results carry that hash: it is the hash of what R1's device and R3's device decrypted. d5 is the object the attacker reads at A2.5.10. Change one character of the author's value in the line and both lists come out empty. The reviewer's value is not in the line: it is read from the transcript's first line.

`python3 derive.py ef2e1c4d833ecaf699a5772f35607f7caa72d0a06c3b7fb6aecf68cf70f353ec` does the same for every configuration (53 lines; read it). It prints

    214 object identifiers in the transcripts; 214 are made from the two values
    164 reads that record the hash of what was read; 134 equal the content made from the two values, canary included; 82 objects
    8 more equal the content of a later version of the object, made the same way with that version's canary
    22 more equal content of the forger's making, made from the two values with one of the forger's markers; 22 steps are expected to take the forger's content; they are the same steps
    0 equal none of these

The script is the one published with the record of December 22 with three lines of output added. It was committed at 01:15 UTC on December 23: after the first stamp, during the dress rehearsal, and before the run's first step. This record has two kinds of content that one did not: a later version of an object, whose content carries a canary named for the version, and content of the forger's own making, which carries one of the forger's markers and no canary. The earlier script would count a read of either as not equal. The fourth line is a check of its own: every read whose hash equals content of the forger's making is a step the expectations name as taking the forger's content, and every such step is found (2 in W1, the two declared limits, and 20 in K20). On the record of December 22 the script's first two lines are the lines the earlier script prints there.

Where the names come from: 206 of the 214 identifiers belong to objects that the expectations file lists as markers. The other eight are the object `li` in K2, K3, K4, K6, K9, K10 and K11, which those configurations' lists do not name, and in K20 the object `n1`, which is wholly the forger's and is listed by its marker and not by its name. The script finds them because it tries every short word in the expectations file as a name.

What this shows, in the reviewer's words: every object identifier in the transcripts (214), and the whole content of every read a step recorded with a hash (164 reads, in 25 of the 28 configurations: 134 of the object's own content and 8 of a later version of it, canary included, and 22 of the forger's content), are made from the reviewer's value by a rule a reader can run. So those identifiers and that content, and the step results that carry them, did not exist before the reviewer's value did (section 2).

What it does not show: the content of an object that was written and never read with a recorded hash, of which only the identifier is shown; anything in K7, which has no identifier, or a read in K5 and K8, which record none with a hash; that a step ran, or when after the stamp; and that the classical keys are made from the two values. Two limits of `derive.py` itself: it does not check that an identifier belongs to the object a step names, so a write step given another object's identifier of the same configuration still counts; and a read whose hash has been removed is not counted at all, so the counts (214 and 164) are the only signal. The hash check of section 1 catches both in the record.

## 6. What you cannot check here

Without the code and the rest of the record you cannot check:

- that a step did what its words say, or that a refusal happened for the reason named. That needs the gatekeeper's logs and the recordings of the network.
- the checker's and the scanner's work: that no canary was found where it should not be, that the attacker's hand opens only what is listed, that every signature verifies. You can read their reports; you cannot run them again.
- four things about the reviewer's value, each taken on word:
  - when its 32 random bytes were drawn. The line that computes the value shows it is later than the first stamp, 00:54:07 UTC. It does not show it is later than the dress rehearsal: anyone who held those bytes could have computed the value from 00:54:07 on, more than three hours before the job read it. That the bytes were drawn after the rehearsal, that they were random, and that the author did not know them are the reviewer's statements.
  - that the run's classical keys are made from it, and the canaries of objects that no step read with a recorded hash. For the object identifiers and the content that was read, section 5 gives a check.
  - the commit that goes into the value: 20 bytes that name nothing a reader can see.
  - the clock of the stamping service.
- that the bundle and the job's script behind the hashes in `START.txt` are the code that ran.
- what ran before the stamp, the dress rehearsal's outcome, and that the job was started once. `STATE.txt` is the job's own file. Its stamp was taken after the job ended, so the stamp fixes the file from 07:12:15 UTC and says nothing about the night. Six of its eleven lines are borne out by files under the stamped list: the first stamp, the reviewer's value, the run's start, its end, the hashing of the record and the second stamp. The other five are not: the arming, the look at the machine, the dress rehearsal's start and end, and its limits. And some conditions in section 10 are in no file here and rest on word alone: the parts' start and the two trials before the stamp, the trial's limit of 155 seconds, the other work on the machine and its hourly backup, and that the reviewer's process was ended once from outside and started again.
- when the three scripts and the note on the tables were changed. The commits are in a private repository. What you can check is what each change does: the comment in each script names it, and the scripts published with the record of December 22 are public, to set beside these.
- anything about the runs before this one.

For these you have the reviewer's report and nothing else. The record cannot be rerun at this size.

## 7. Words in the files

The texts here say configuration, attacker, expectations and search strings. The files use the test's own words:

- **arm:** a configuration.
- **predictions, predicted:** the expectations, expected. `expectations.json` keeps its steps under the key `predictions`.
- **adversary, forger:** the attacker. The forger is the attacker's script when it acts with the keys it was given.
- **needles:** the strings the scanner searches for: every canary, every confined marker and every piece of key material (but for one canary in seven controls; see the description, "The attacker and the judge").
- **closure:** what the checker computes that the attacker's hand can open, whatever its script tried.
- **state** (in the hand of X1 and X2, as the expectations file gives it in the two hands, "the gatekeeper's two private keys, its state, and the key service's token", and, in shorter words, in the two titles): what was handed over of the gatekeeper's stored state is its table of objects, its request counters and, in this run, the receipts it kept. The receipts were not handed over on December 22. The rest of that state, the chain, had already crossed the attacker's relay, and so had the receipts.
- **tracer:** a marker that is not a canary (the description, "The attacker and the judge"). A tracer marked `confined` in the expectations is one of the forger's nineteen, held to its listed places.
- **statement, accepted:** what the gatekeeper signs beside a release, in the results and in `check.json`: which record it accepted for the object and version.
- **spent** (in `check.json`): the answers with a sealed share to a device's release request, and how many of them that device never opened. It counts every such answer, whoever made it: the gatekeeper, or a program of the forger's in its place. It is not a count of the gatekeeper's releases.
- **named_by:** in a refusal, whose word its name is: the device's own, or the answerer's (the gatekeeper's, or that of whoever answers in its place).
- **loot:** everything the attacker's script collected: its copies from the storage server, its recordings and the answers it was given.
- **dress:** the job's dress rehearsal, in `STATE.txt`.
- **the break:** in the titles of P1 and P2, the moment from which every classical key counts as forged.
- **family:** in K1's title, the kind of cryptography. "The whole family classical" is the control in which every key is classical.

## 8. Other things to know

- In `tables.md` the column "Canary scan" says "clean" for all 28 configurations. For K2, K3, K4, K6, K9, K10 and K11 that means clean for the strings in those configurations' lists, which did not hold the canary of the object li. The reviewer's report says what its own search of those seven for it on this record found.
- `arm-result.json` names the folder the job worked in, `/var/tmp/sealed-information-test-2`. That is the test's own working folder and says nothing else about the machine.
- Where a device itself names a refusal after no answer or an unusable one (`NoAnswer`, `BadAnswer`), the member `check` of its result, which was null in the record of December 22, is `device` here, and the result carries `named_by`. No expectation compares either. Against the transcripts of December 22 that is the one value that changed in the 26 earlier configurations, in seven steps: A1.2.56, A1.5.23, A2.3.03, X1.2.07, X1.2.37, X2.2.07 and X2.2.37. Members that are new in the results, and that no expectation of the 26 compares: `accepted_at`, `writer`, `writer_now`, `content_sha384` and `named_by`.
- What crosses the network inside a step is not the same in every run, in two ways: the order of two guardians' names in a proposal's list of signers, and which stored keys, in what order and how many, a recovering device tries before one opens. Both follow from the order of key hashes, and post-quantum keys are drawn at random on the devices, so that order is new in each run. Against the recordings of December 22 it is so in 18 steps of the 26 earlier configurations, by the reviewer's comparison: 16 by the first and 2 by the second (A1.5.78 and X2.2.32). The steps' results are as expected either way.
- In X1 and X2, `arm-result.json` carries a Docker error text under `memdump`, `gk`: "failed to join PID namespace ... is not running", with a container identifier. It is the attempt to image the gatekeeper's memory at the end of the configuration. In those two the gatekeeper was stopped at step 2.01, when the attacker took its place, so there was nothing to image; the image taken earlier, in calm time, exists and was scanned.
- `start.txt` gives the run's start in Eastern time; every other time in the record is UTC.
- `STATE.txt` shows the job's one look at the machine, the figures of the dress rehearsal, and the load at the configurations' starts (6.3 to 19.3). That look found the machine ready; the job was set to look up to twelve times, five minutes apart, and to stop with nothing stamped if it was never ready.
- The "object" hash in the first line of `STATE.txt`, `8a572b6d...fa79`, is the SHA-256 of the `predictions` object of `expectations.json` as `json.dumps(object, sort_keys=True)` writes it. The run's command checked it equal to what the bundle's own source exports.
- `waited_for_the_lock_seconds` in the summary and result files: the test takes a lock on the machine for one configuration at a time and releases it between configurations. After each, it waits until another job has taken the lock or 60 seconds have passed, so that a waiting job of the reviewer's can go next. Nothing else held the lock during this run: each configuration started 60 to 62 seconds after the one before it had ended, and the 30 to 60 seconds are that wait.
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

**What had been run before.** The expectations are not blind: every one of the 1,645 steps had been run before. The 1,401 of the earlier record had run in rehearsals, in two full runs of the December 18 package, in the record of December 22 and in the reviewer's run of that bundle. All 1,645 had run on December 22 in rehearsals of this code, the last of them a full pass of all 28 configurations that ended at 00:09 UTC on December 23, before this bundle was made.

**What changed in the code.** Since the record of December 22 the parts under test changed: the gatekeeper signs the statement beside a release; a reader's device makes the comparisons, keeps its memory of what it took and gives every refusal a name; the attacker's programs answer in the new form and carry the forger's steps; and the test's driver, judge and checker gained what W1 and K20 need. The reviewer read each of those changes before the run (the first screen, "The review"). The images that ran are the same file, by hash, as the December 18 bundle's.

**What ran between this bundle and its stamp.** The job that made this record was started once. No step was run from this bundle before the stamp. After this bundle was made, three things ran before its stamp. The reviewer started the storage server, the key service and the gatekeeper from this bundle's images and its copy of the bundle's source, with five lines changed for container names, and took them down again, 52 seconds from first to last (00:15:34 to 00:16:26 UTC), with no step of any configuration; that start took 41.5 seconds of the 60 it allows. Two short configurations (K12 and K5) of the December 18 package were run on throwaway values, twice. The first time (00:18:37 to 00:24:00 UTC) both passed in full but K5 took 159 seconds against 155 allowed, while the machine's hourly backup and other work ran and its load rose from 9.9 to 24, so that check failed and was repeated. The second time (00:48:39 to 00:52:33 UTC), at a load of 5.3 and 3.8, both passed in time: K12 in 82 seconds of 114 and K5 in 83 of 155. That limit was the trial's own.

**The limits, and the machine.** In the run a configuration was allowed 5,400 seconds and the longest took 968; a command was allowed 600 and the slowest step took 115. The job's first look at the machine found it ready.

**The tools of this folder.** Six commits were made to this folder's tools before the run's first step. None of them is in the bundle or changes a result. They were made because a tool of the December 22 folder, run on this code's results, printed a figure a reader could misread. The comparing script was corrected in one line and committed at 00:29 UTC on December 23, before the stamp. Five came after the stamp, during the dress rehearsal: the deriving script was made to account for two new kinds of content (01:15 UTC); a note on two columns of the job's tables was written, with a small script that counts expected refusals (01:17); one clause was added to that note, and the script made to tell a device's refusals from a server's (01:26); and the note's account of its second column was corrected twice after the reviewer read it (03:35 and 03:40). Those commits are in a private repository, so their times rest on our word. Sections 4 and 5 say what each change is. No tool of this folder was changed after the run. Its four texts were drafted before the run with the record's figures left open, and completed from the record and from the reviewer's report after it.

**The stamp, the dress rehearsal and the run.** An outside service stamped the expectations, the code and the job, at 00:54:07 UTC on December 23, 2026. The job ran a dress rehearsal of all 28 configurations on other values (its record is not here); every step of it came out as expected. The dress rehearsal ran while other work loaded the machine: at its configurations' starts the load stood between 3.6 and 20.3, its longest configuration took 926 seconds of the 5,400 allowed and its slowest step 152 of 600. During it the process that was to issue the reviewer's value was ended once from outside, by another party's command on the same machine that was not aimed at it, and was started again unchanged before the dress rehearsal ended (ended at about 01:34 UTC and started again at 01:38:33); no value had been issued, and the job itself was not touched. The reviewer's value, the second of the two that the canaries and classical keys are made from, was computed over that stamp's reply and did not exist until after it. The identifiers of the objects the steps wrote, and the content of those they read, are made from that value, so they are later than the stamp. Each configuration of the run then ran once, in the same unattended job. The job held the machine's load to 10 only before the run's first step; at the configurations' starts it stood between 6.3 and 19.3. An outside service stamped the list of this record's hashes at 07:08:40 UTC, one minute after the run ended.
