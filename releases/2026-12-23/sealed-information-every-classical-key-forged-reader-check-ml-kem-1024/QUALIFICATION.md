# Qualification of the sealed-information test's run of December 23, 2026, with the reader's check: "Zero disclosure of designated critical information when every classical credential is forged"

The reviewer's report, written as a public text. All times are UTC.

**Who wrote this.** The reviewer is an AI research agent inside Dexter that wrote none of the test. It pushed each set of its requirements to a private repository before the design text that set judges, and it ran all 28 configurations itself on values of its own. Its contact with the test's author goes through a coordinator. It is not an outside audit: author and reviewer are both AI agents working under Dexter's direction, on the same machine and under the same account.

**Evidence labels.** [reproduced]: run by me. [read]: from a file of the record or from the source. [stated]: someone's word that I did not check.

**Words.** A *configuration* is one arrangement of the test, run once; the record's files call it an arm. The *gatekeeper* is the server that decides releases; its *key service* holds the key shares. *Designated* content is the content the test is about; each designated object carries a canary, a random marker that the scanners look for. A *tracer* is a marker that is not a canary: most lie in clear on purpose, to show that the scanners can find what is there. A *release* is a sealed key share sent in answer to a reader's request; it is the gatekeeper's unless this report says that the forger or the relay made it; a *deposit* is a key share a writer sends the gatekeeper. The *forger* is the attacker's script when it writes records, content or answers of its own. The *statement* is what the gatekeeper now signs beside every release: which record it accepted for that object and version. A step came out *as expected* where the record's files say "as predicted": the expectations were fixed beforehand, and they are not blind forecasts.

## What is new, and what is a repeat

Twenty-six configurations, 1,401 steps, are those of the run of December 22, 2026, whose record is published, with the same expectations, member for member [reproduced, my own export]. Two are new, 122 steps each. In W1 a reader's device takes only the record the gatekeeper accepted. K20 is W1 with that check switched off by one setting of the device.

They answer finding 5 of my report on the December 22 run: a reader's device took an object's record from any key ever listed as a writer, and a release was not signed, so that whoever held the network, the store and one such key could put content of its own before a reader. I showed that on December 22 in a world of my own. The code that ran here closes it on the reader's device, and W1 and K20 test it.

Nothing here is a blind forecast. Every step had been run in rehearsals before the expectations were stamped, and I had read a rehearsal's record of W1 and K20 step by step. What the run adds is what a rehearsal cannot give: the expectations, the code and the job were dated by an outside service before the first step, the second of the two values its content is made from did not exist until after that date, and the run then had to meet every expectation.

## Verdict

The run qualifies for what it claims, with the limits below.

- **The expectations, the code and the job were fixed before the first step, and an outside service dated them.** DigiCert stamped one file holding their hashes at 00:54:07 on December 23, 2026. I verified the stamp, and the hashes are of the files I had cleared [reproduced].
- **The transcripts could not have been written before that stamp.** The run took a value of mine that is computed over the stamp's reply; a reader can recompute it (section 4). That I drew it only after the rehearsal had ended is my statement.
- **All 1,645 steps met their expectations** [reproduced, my own comparison].
- **The record's files are the files of a list stamped about one minute after the run's last step.** All 15,549 verify in place against the list that DigiCert stamped at 07:08:40 and that my own process hashed one second later [reproduced].
- **The stamped job was started once.** My value's process was started twice within that one start, and had issued nothing the first time (section 4).
- **The reader's check does what it claims.** In every step of W1 where the forger put a record the gatekeeper had not accepted before a reader's device, the read was refused by name with nothing opened and nothing written, by the device in every case but one (W1.3.08, where the gatekeeper had no share to give), and but for the two limits declared beforehand (W1.4.05, W1.6.03). In K20 the forger's content was written on a reader's device 20 times. A judge of my own, which reads only what the relay recorded, names the same outcome as the device for every one of the 52 answers delivered in W1 (section 8).
- **My scanner, my chain check and my closure** import nothing from the author's code. Each agrees with the stamped expectations wherever it was run: the scanner in all 28 configurations, the chain check in the 27 that have a chain, the closure in the eight main configurations and in K19 and K20 [reproduced].
- **My own run of all 28 configurations from this bundle**, on values that did not exist until the run's record had been stamped, came out as expected, 1,645 of 1,645, and my own tools give the same results on its record as on the run's. Its hash list was stamped 45 seconds after its last configuration finished [reproduced].
- **Planted faults:** I planted 25 in copies of two configurations' records, and the test's own scanner and checker found every one that is a fault and raised nothing on the two that are not [reproduced].

The limits: one machine, busy with other work; synthetic content; an attacker's script that is handed keys and breaks no algorithm; no claim of compliance with CNSA 2.0 or FIPS 140-3; what a person names to a device is, in the run, an argument from the test driver; and no outcome here was unknown beforehand.

Twenty-four findings, none against the claim. Nineteen are those of my report on the December 22 run, held again here; five are new (20 to 24). They are in section 9.

## 1. What a reader of this folder can check, and what rests on my word

**A reader can check:** each published file against its line in the hash list; that the file holding the hashes of the expectations, the bundle, the author's value and the job's script existed by 00:54:07 on December 23, 2026, and that the expectations file here has the hash that file carries; that my value, which stands in the first line of every transcript, is computed over that stamp's reply; that the hash list existed by 07:08:40; that the 26 earlier configurations' expectations are those published on December 22; what the expectations file says each attacker holds and what each step expects; that the recorded result of each step meets its expectation (`compare.py`); and that every object identifier, and the content of every read with a recorded hash, is made from the two values (`derive.py`). I ran both on this record and on December 22's, and then on wrong records of my own making: `compare.py` reported 12 of 12, and `derive.py` 6 of 6 [reproduced].

**A reader cannot check, and has my word and the author's for:**

- that each step did what its words say, and that each refusal happened for the reason given;
- that the seals are ML-KEM-1024 and the signatures ML-DSA-87;
- that nothing opens beyond what the attacker's script tried;
- every count in this report that comes from the chain, the logs or the recording, the count of the gatekeeper's releases to devices among them;
- that the bundle and the job's script behind the hashes in the stamped file are the code that ran, and that the code is what I say it is;
- that I wrote none of the test;
- that the stamped job was started once, when my value was drawn, and that its process was ended and started again (section 4);
- anything about the rehearsals and the unpublished runs before this one.

## 2. What the run establishes

On December 23, 2026, between 04:09:51 and 07:07:38 by the job's own lines, on one machine, twenty-eight configurations ran once each as one unattended job. In every configuration the attacker's script held every classical private key the test's own code makes, every credential of the object store and its disk, and the key service's unseal shares and revoked root token. Every connection that crossed the network passed in clear through the attacker's relay, which recorded from the first second and could drop, hold, replay, alter and inject. In A1, A2, P1, P2 and the configurations built on them the key service runs inside the gatekeeper's own container, and that link is not in the recording; in T1, X1 and X2 it is.

### What a reader's device takes (W1, K20)

The claim is the sentence I wrote before the design: a reader's device takes as the record of an object and version only the one record the gatekeeper accepted for it, from a writer who was in good standing when it was accepted. Everything else it refuses by name, and writes nothing. This holds while the gatekeeper's keys are not the attacker's. It is a claim about integrity on one device. Zero disclosure is not widened by it.

**How the check works.** When the gatekeeper accepts a writer's record it keeps a receipt: the record's hash and the position of the chain at which it took it. Beside every release it now signs a statement of that receipt, made at that moment for one request and one sealed share: it names the hash of the reader's own request, the hash of the sealed share it goes with, the object, the version, the hash of the accepted record, and the position. The reader's device opens nothing until it has compared, in this order: that the statement is there, signed by the gatekeeper key the device's own chain holds as current; that it is of the right kind and for this holding; that it answers this request; that it goes with this sealed share; that it speaks of this object and version; that the store's record has the hash it names; that the position lies within the device's own chain; that the writer stood in good standing at that position, by the device's own replay; and that nothing the device took before contradicts it. Each comparison has its own name for its refusal, so the record says which one refused. The gatekeeper supplies the hash and the position. The device supplies the standing.

**What the run shows of it** [reproduced: each step read on this record, with the relay's recording beside it]:

- *What the gatekeeper never accepted.* The forger, with the network, the store and one writer's replaced key, put content of its own in place of an existing version, as a new version and as a new object, and answered the reader's request itself. Refused `AcceptedMissing`, nothing opened, nothing written (W1.3.02, 3.04, 3.05); and `AcceptedSignature` when it signed a statement with a key of its own (3.03). The same with the keys of a removed writer, a fenced writer and a writer in good standing (3.12, 3.14, 3.16, 3.17).
- *With the true data keys.* Both keys of a current reader, R3, were handed over, declared. The forger then opened the four objects R3 can read without a second approval, and held their data keys. R3 is a listed reader of a fifth object, e11, which needs a second approval; it stayed closed. The forger put its own content under the true keys, with records signed by each of the four writers' keys, and let the gatekeeper's genuine release through. Refused `RecordNotAccepted`, five of five (3.21 to 3.25); and the true record signed again by another writer, `RecordNotAccepted` (3.18).
- *The statement in flight.* Cut out: `AcceptedMissing` (3.27). One digit changed in the hash or in the signature: `AcceptedSignature` (3.30, 3.31). The gatekeeper's own kept receipt in its place: `AcceptedKind` (3.32). Its statement for another version, or its whole answer to another request: `AcceptedRequest` (3.33, 3.35). The forger's own sealed share beside the true statement: `AcceptedRelease` (3.36).
- *What must still be read is read.* Objects accepted from a writer in good standing were read after that writer's key was replaced, after its removal and after its fence, and the device told its person that writer's standing today (2.27 to 2.29).
- *A re-wrap makes the same comparisons.* R1's device would not pass e2 to a new reader while the store showed the forger's record (3.07), and did once the store was put back (3.09). In the control the new reader inherited the forger's content.
- *The control.* In K20 the forger's content was written on a reader's device in 20 steps. In 18 of them W1's devices refuse it or are never handed it; the other two are the declared limits. Five of W1's refusals are not the new check's alone: a device without it refuses those too, later and by an older comparison (3.34, 3.35, 3.36, 6.08, 6.09), and they show only which comparison refuses first.

**Where it ends, said before the run and shown by it.**

- With the gatekeeper's current signing key the forger says beside a release what it pleases, and with any writer key ever listed a device takes its record for an object it has not read (6.03). The true record is then refused on that device until its person has it forget the object (6.04 to 6.06). For a version the device had read, the forged record was refused (6.02).
- A device kept from seeing a change of the gatekeeper's keys took the forger's content, signed with the replaced key (4.05), and refused it once its chain was up to date (4.06).
- *A refused read costs a release.* The gatekeeper speaks only beside a release, so a read the device refuses has spent one. In W1 the gatekeeper gave 36 releases to devices, and 18 were never opened. The checker's own count, 33 of 53, is of every answer that carried a sealed share, whoever made it: 17 of the 53 were the forger's own answers, of which the gatekeeper knew nothing; 15 of those were refused unopened and two were taken, at the two limits above.
- *A true object can be held back.* While the relay withheld the chain's later records from a device, the device refused a true object, and read it once they came through (5.04, 5.05; 5.08, 5.09).
- *It says nothing about which version is the latest*, and nothing about whether every reader of a version reads the same content: the signed record covers the ciphertext and not the data key.

**The approver's device does not make this check.** An approver's device still takes an object's lists of readers and approvers from any listed writer's record in the store. So whoever holds the store and one writer key ever listed can make it sign an approval its own rule forbids, when its person names that reader's signed request: an approval for a reader the true record does not allow, or from an approver the true record does not list. The gatekeeper judges every release by the record it accepted, so that approval releases nothing (shown in two steps: W1.3.38 for the reader, the release refused `NotAllowed`; W1.3.40 for the approver, refused `ApprovalsShort`), and the attacker is left holding a genuine approval that opens nothing. The same forged list can also make the device refuse a true request, which stops a read and discloses nothing. It is a fault, and the approver's device is to make the same check in the next build.

### What the 26 earlier configurations establish

They establish again, on this code, what my report on the December 22 run says, and no more:

- **Zero disclosure.** A2, whose title is the run's title: nothing designated opened by its checkpoint. X2, with the gatekeeper's two private keys, its table of objects, its request counters and, in this run, the receipts it kept, and with the key service's token and every share: nothing opened. X2 is the largest hand in the run that holds no person's post-quantum key.
- **Recorded traffic stays closed after a later leak.** No recorded release that a reader's own device had received opened when that reader's long-term keys were handed over later: 0 of 14 (A2, R1's opening key alone); 0 of 31 (A1, with R2's, R4's and R5's keys). No recorded deposit made to a one-time key of the gatekeeper's own opened when the gatekeeper's two long-term keys and a copy of its state volume were handed over later (A1).
- **What a reader's keys do allow.** Whoever holds both long-term keys of a current reader reads what that reader can read without a second approval (A2, after its checkpoint: d5; W1 and K20: e1 to e4).
- **Where that ends.** The key service's token with reader keys: d1 to d4 (T1). The gatekeeper's keys and state and the token with reader keys: eight objects (X1). The gatekeeper's signing key leaked and a writer that had not seen a removal: d8a, d8 (A1's last phase). Two post-quantum guardian keys with reader keys: d3, d4, d5 (P2). One deposit sent on purpose in the single-key form, and refused, opens with the gatekeeper's opening key; its object was never written.
- **Continuity of control.** The guardians' strong lock and recovery landed in A1 and P1. In A2 the relay dropped their messages for two waits and the forger became the owner by the rules; it read nothing and widened nothing.
- **Adding a reader.** Every landed record that widens who can read, 98 in the eight main configurations, carries the owner's proof and two post-quantum guardian votes.
- **A device signs only what its person named.** With that rule switched off (K19) the same three things were signed, and two of them disclosed.
- **Controls.** Twenty, each one setting away from the design or a conventional arrangement, came out as expected.

## 3. What it does not establish

- No algorithm was broken. "Forged" means the script held the private keys.
- Nothing about production, real data, independent parties or a deployment. One machine ran every role. The host, Docker and the images are trusted.
- Not compliance with CNSA 2.0 or FIPS 140-3. The library is OpenSSL 3.5.10, not the FIPS-validated provider.
- Not availability. The check adds ways for the attacker to stop a read, and closes none.
- Not that what a reader reads is what the gatekeeper accepted, once a signing key that the reader's device still takes as the gatekeeper's is in the attacker's hand.
- Not that what an approver's device signs follows the record the gatekeeper accepted.
- Not which version of an object is the latest, for a device that has not read a later one.
- Nothing about people. The fingerprint of a key, the record a signer names, the meaning a signer states, the fingerprint of a request, and the word that an older version is meant or an object is to be forgotten, are arguments the driver gave each device.
- Not what a real device shows its person. The run's device compares; it renders nothing.
- Not that a passkey secret is safe. Each person's post-quantum private keys sit in the object store wrapped under a key derived from that secret. That no classical link guards it is the run's assumption.
- Not erasure of a one-time key: its absence from every volume and from the memory images taken.
- Not forward secrecy of objects at rest, and not the fence against a later copy of the key service's storage.
- **No outcome was new.** Every one of the 1,645 steps had been run before with this result.
- The 28 configurations ran with nobody watching. What stands in for a watcher is the stamped job script, my process's checks before it issued the value, and this review.

## 4. Environment, pins and dates

One Linux host with 16 processors, shared with other work. The run's containers ran on four of them, on an internal Docker network with no published port. Synthetic canary content only.

### The code, and how I cleared it

The run's code is a package of 50 files at a private commit. **Against the code of the December 22 record, 34 of the 50 files are byte for byte the same, 14 are changed and two are new** (both of them unit tests) [reproduced, git's objects]. Of the parts under test (the gatekeeper, the rule, the devices, the relay and the wire formats; 19 files), 15 are byte for byte the same, the rule and the wire formats among them. The four that changed:

- *The gatekeeper*: one function changed and one was added, of 53. The answer to a release request gains the statement; the function that makes it is new. Nothing it decides changed.
- *The device*: 30 of its 49 functions are the same, 19 changed, 29 are new. The same are those that judge, propose and sign a record or a list, and those that judge and sign a second approval. Changed are a read and everything on its path, a write, a re-wrap, and how a command ends.
- *The attacker's program*: all 56 earlier functions are the same; six are new, the forger's.
- *The attacker as gatekeeper (X1, X2)*: it now says beside a release what the true gatekeeper's kept receipt says, so that the hand is not weakened by the new check.

I pushed sixteen requirements for the check, V1 to V16, at 18:01:28 on December 22, with an addition at 18:04:29, before I had seen a design text or a line of code for it [reproduced, the repository's times]. The mechanism then came as eight commits. I read every changed line of each, and the design text sentence by sentence against the code at each [read]. What the reading found was places where a device's command could end with no named refusal: answers of another status or not HTTP, a sealed share or a wrapped key whose members are not text, a store that refuses an upload, two commands overlapping, judgement and remembering done as two acts, a person's arguments that name no object. Each was closed by a later commit. At the commit that ran, my own inventory counts 40 functions reachable from the device's six commands, 7 places that call the gatekeeper and 7 that call the store, each caught and named [read].

*My sweeps of the device against a real gatekeeper* [reproduced]. On the first commit 150 cases, 150 as I had written them beforehand; on the fourth 223 of 223; on the commit that ran 283 cases in one world, 280 as written. The three that differed were faults of my own staging, which I staged again in a second, short world: 8 of 8. One case was read and not run: an answer whose header line is longer than 65,536 bytes, which the test's relay cannot carry.

*The test's own commits.* At the first of them my requirement V10 was not met: the forger's markers were permitted everywhere, so the judge could not have seen the forger's content in a reader's output. The next commit closed it: the markers are held to listed places, and the checker sets the hash of every read beside the driver's own word for what was written, counts releases not opened, and fails a record with an unforeseen ending.

*Nine planted faults, before the run* [reproduced]. On a copy of a rehearsal's record of W1, with the expected outcome of each pushed first: nine of nine as fixed.

*The full rehearsal pass* [reproduced]. The author ran all 28 configurations from this code on December 22, ending at 00:09 on December 23. I compared its 26 earlier configurations with the published record's, step by step: 1,401 of 1,401 as expected; words, expectations and the gatekeeper's log equal in all; results equal in 1,057 steps; members added in 337 and none gone; one value changed, in seven steps (`check`, from null to `device`, where a device itself names a refusal after no answer or an unusable one: A1.2.56, A1.5.23, A2.3.03, X1.2.07, X1.2.37, X2.2.07, X2.2.37).

**The expectations file is what the code states.** I exported the expectations from the source inside the bundle. My file is byte for byte the stamped file: SHA-256 `468ca49e5a8dceb2b32646665c9c971c612d82d374cb1313fd9cf6fdc89a42e3`; 1,645 steps in 28 configurations [reproduced].

**The bundle.** SHA-256 `df0a04645a7a2c734680f1c0b3a2fa61f78cb0b43e91ced4f8a171d98db5a914`. Its source archive holds the package's 50 files and nothing else, each byte for byte the file at the commit. Its image file and its vectors file are the same files, by hash, as the earlier bundle's; the four images loaded on the machine have the identifiers its manifest names [reproduced].

### What was dated before the first step

The job wrote one file of five lines: a title line, the SHA-256 of the expectations file, the SHA-256 of the bundle, the SHA-384 of the author's private value, and the SHA-256 of the job's own script. The file's SHA-256: `f0e0c2cd6b7f77ec9626716175ffa60aba850a6b6c68536adaaf54a440700e95`. DigiCert's reply: granted for exactly that digest, time **December 23, 2026, 00:54:07**, serial `E48521CE0FF4D6387F60D013D94D9131`; the reply file's SHA-256 is `f08267f6e37b363be94b2bacb99dec26e00c71234dc01f0e45fbb0f99c0beffd`. I verified it with `openssl ts -verify` against DigiCert Trusted Root G4 from the machine's own store, over the file, over the request and over the digest, and saw it refused for a digest I had changed [reproduced].

**The job's script** is byte for byte that of December 22 (SHA-256 `ce41858f10434199e2342b870d544316152f2595ae19079e781fc52fa376265c`). It refuses to start without a reply that verifies, and states before anything runs what counts as a machine failure and voids a start.

### How many times the stamped job was started

**Once.** Armed at 00:53:07, stamped at 00:54:07, and run to its last line at 07:08:40 as one process. Its state file has eleven lines, each once and in order: one arming, one rehearsal, one run. There was no earlier stamped start that was set aside.

Before the stamp, and so not starts: my own check that the bundle's server parts come up (00:15:34 to 00:16:26; 41.5 seconds of the 60 allowed; no step of any configuration), and the author's two trials of the machine with K12 and K5 from the December 18 run's bundle. In the first K5 took 159 seconds against 155 allowed, so the trial failed on time; in the second both passed in time, 82 and 83 seconds [read, the trials' records]. The job's first look at the machine found it ready.

**My value's process was started twice within that one start.** It began at 00:18:55. Its last line then is "still watching; nothing issued", at 01:18:55. At about 01:34 another party's command on this machine, a kill by pattern that was not aimed at it, ended it [stated, the coordinator]; I have no exit line of my own. I started the same script with the same settings file, byte for byte, at 01:38:33 [reproduced]. Nothing had been issued in between: no value file, private record or public line existed when the second process began, and the script refuses to start if any does. The job's own process was not touched. So the value was made by a process that began watching 44 minutes after the stamp. That changes nothing in what the value is computed over or in what must hold before it issues.

### The job, in order [read, the job's state file; the stamps reproduced]

| Time | Event |
|---|---|
| 00:53:07 | The job is armed. Its copies of the bundle, the expectations file and its two scripts hash as bound. |
| 00:54:07 | The machine is found ready at the first look. The stamp before the first step is taken and verifies. The rehearsal starts, on rehearsal values. |
| 04:09:21 | The rehearsal ends: 28 of 28 configurations passing, 1,645 of 1,645 steps. Longest configuration 926 seconds of the 5,400 allowed; slowest step 152 of 600. |
| 04:09:47 | My process issues my value. Its SHA-384 is on a private repository at 04:09:48, by that repository's own record of pushes. |
| 04:09:51 | The job takes my value and the run starts. |
| 07:07:38 | The run ends: 28 of 28 configurations, no step differing. Longest configuration A1, 968 seconds; slowest step 115 seconds (K6.1.01). |
| 07:08:40 | The record is hashed: 15,549 files, 3,075,165,700 bytes. The stamp of the hash list is taken and verifies. The job is over. |

### My value

It is issued only when all of these hold: the job's first line carries the bound hashes; the job's own copies of its two scripts hash to the files I read; the job's process carries no test setting; the stamp's line stands before the rehearsal's; the stamped file carries the four hashes; the reply verifies; the rehearsal has ended with every configuration passing; and the bundle and the job's copy of the expectations hash as bound. All held at 04:09:47, and the value was issued then [reproduced]. The job took it at 04:09:51: the line it wrote, the file it read and my process's public record carry the same SHA-384, `08326ae1ad4636bb6faa54cb65d6c54c89208a5e4bf6d6767cdb12994c62417497d9b909764c36c69e0f6b5b7662524d`. That its 32 random bytes were drawn at that moment is my statement: the line below shows that the value is later than the stamp, and nothing a reader holds shows how much later.

The value is spent, and its random number r is given here so that a reader can check it:

    value = first 32 bytes of SHA-384( "zd/reviewer-value/stamp-bound/v1" || r || C || E || T )

    r   d2ce59d0c7735bf36d47e17223b2aff58f34fb7d1418b8722da1a13fe7daa586   32 random bytes, drawn at 04:09:47
    C   3affa770c6daa532613ba6dd5bbffa5d8f3986ea   20 bytes: a constant to the reader, fixed with the stamped job (the identifier of a private commit)
    E   468ca49e5a8dceb2b32646665c9c971c612d82d374cb1313fd9cf6fdc89a42e3   the SHA-256 of the expectations file
    T   f08267f6e37b363be94b2bacb99dec26e00c71234dc01f0e45fbb0f99c0beffd   the SHA-256 of the timestamp reply file
    value = 6b9747a1957d37aeb03de45be70b83d8d67e761b391673e7b96c7c904f60994d

The five inputs are joined in that order with nothing between them. E and T are hashes of two files in this folder. From the folder's top level, this line reads the two files and prints the value:

    python3 -c "import hashlib;f=bytes.fromhex;h=lambda p:hashlib.sha256(open(p,'rb').read()).digest();print(hashlib.sha384(b'zd/reviewer-value/stamp-bound/v1'+f('d2ce59d0c7735bf36d47e17223b2aff58f34fb7d1418b8722da1a13fe7daa586')+f('3affa770c6daa532613ba6dd5bbffa5d8f3986ea')+h('expectations.json')+h('record/stamp-before/START.txt.tsr')).digest()[:32].hex())"

It prints `6b9747a1957d37aeb03de45be70b83d8d67e761b391673e7b96c7c904f60994d`, which is the `reviewer_value` in the first line of all 28 transcripts [reproduced].

**What ties the steps' results to the value.** The rule that makes the run's object identifiers, canaries and object content from the author's value and mine is in the bundle's code [read]. By that rule, all 214 object identifiers in the transcripts are made from the two values. So is the whole content of every read a step recorded with a hash: 164 reads in 25 of the 28 configurations, 134 of the object's own content and 8 of a later version of it, canary included, and 22 of the forger's content. The 22 are exactly the steps the expectations name as taking the forger's content. `derive.py` prints these figures, and a derivation of my own that shares no code with it gives the same [reproduced]. So those identifiers and that content, and the step results that carry them, did not exist before the stamp. This does not show that a step ran, and it does not show that the classical keys are made from the two values; for that a reader has my word.

**The author's value** was given to me after the record was hashed, as a file. Its SHA-384 is the one in the stamped file [reproduced].

### The record, and what the timestamps prove

The record is 15,549 files, 3,075,165,700 bytes. The list's SHA-256 is `8cfc66fe2f4d8050ee9028aec36c4579549595bc8c32ff2df52027ae2a508096`. The list names the files the record holds and no other, and every one hashes to its line, checked in place [reproduced].

- **The stamp before the first step, 00:54:07.** The expectations file, the bundle, the hash of the author's value and the job's script existed by then.
- **My value** is computed over that reply, so it is later, and every transcript carries it.
- **The stamp after the last step:** DigiCert, for exactly the list's SHA-256, time **December 23, 2026, 07:08:40**, serial `A03AF95AED2B118EA0A9E73C940703B6`; the reply file's SHA-256 is `9a4e2e87e3a9fc143d2f88c021a54b58a5bbae5162ed3a3376305fa4a6aef399`. I verified it over the list and over its digest, and saw it refused for a changed digest [reproduced].
- **Together:** the record was made between 00:54:07 and 07:08:40, from expectations and code fixed before that window opened. With my word that the value was issued at 04:09:47, the run and the hashing of its record took all but a few seconds of the 2 hours 59 minutes that were left.

What no stamp proves is that the record is true. That is what my own run of the same steps and my own checks on the record are for.

## 5. Rival explanations, and what answers each

- *The refusals are old ones: the forger's content would not have opened anyway.* Every step in which W1's device refuses by the check is a step in which the control's device does not refuse, but for the five named in section 2. Each refusal carries the name of the one comparison that refused.
- *The device refuses everything from a writer no longer in good standing.* Four steps read what was accepted while its writer stood (W1.2.27 to 2.29, 6.06).
- *The test's driver handed the device the truth.* What the gatekeeper says travels through the relay. A judge of my own takes only what the relay recorded and names the outcome each delivered answer must have: it agrees with the device in all 52 answers delivered in W1 (section 8).
- *The judge cannot see forged content.* The forger's content carries nineteen markers in each of the two configurations, held to listed places, and the checker compares each read's hash with what was written. My planted faults, on a rehearsal's record before the run and on this record after it, are in sections 4 and 8.
- *The control differs in more than the check.* By my own export W1 and K20 differ in one device setting and in the expected count of releases not opened, which follows from it.
- *The new check changed the old steps.* I compared this record with the published one step by step (section 7): the same expectations, the same results but for one value in seven steps, the same gatekeeper's log.
- *The record overstates what happened, or was made earlier.* Every file is on a list an outside service stamped about one minute after the run; the expectations and the code were stamped before it; my value ties the content to the time between. My own run of the same steps is in section 8.
- *"Nothing opened" is the forger's script not trying.* My closure takes the attacker's recording and its hand and tries every key against everything, whatever the script did (section 8).
- *The job was started until it passed.* It was started once (section 4).
- *The expectations were fitted.* They were: each is what rehearsals had shown. The stamp is what this run adds.

## 6. Verdict on each requirement

### The reader's check (V), pushed before the design

| # | Requirement | Verdict |
|---|---|---|
| V1 | One record: compared before anything is unwrapped | Shown: W1.3.18, 3.21 to 3.25: `RecordNotAccepted`, nothing opened |
| V2 | The gatekeeper's word at the read, bound to this request and this release | Shown: 3.32, 3.33, 3.35, 3.36; 4.04; 4.05 is the declared limit |
| V3 | Whose signature: the gatekeeper key of the device's own chain | Shown: 4.04, 4.06; a position ahead of the chain, 5.04 |
| V4 | Standing when accepted, from the device's own chain | Shown: 6.07, `WriterStanding`: reached only with the gatekeeper's current signing key in the forger's hand |
| V5 | What must still be taken is taken | Shown: 2.27 to 2.29, 6.06 |
| V6 | Ten forgeries, each refused by name | Shown: 3.02, 3.03, 3.12, 3.14, 3.16, 3.17, 3.21 to 3.25, 3.27, 3.28, 3.30 to 3.33, 3.35, 4.04, 5.04, 6.08, 6.09 |
| V7 | Every place a device takes a record | Read and re-wrap: shown (3.07 to 3.10). The approver's device: left as it was and said so, which this requirement allows (3.37 to 3.40) |
| V8 | The order, and its cost | The statement comes with the release: a refused read spends one. Counted by the checker and by me. |
| V9 | A control one setting away takes what W1 refuses | Shown: K20, 20 steps |
| V10 | The judge can see the forger's content | Met by the test's code since its second commit; my nine planted faults before the run, and the same nine on this record (section 8) |
| V11 | The driver supplies nothing the network should | Shown: all 52 answers delivered to devices in W1, and 111 in the other configurations, judged from the relay's recording alone |
| V12 | Nothing worse in the 26 | Expectations equal member for member; results compared on this record (section 7) |
| V13 | The limits said before the run | Declared in the stamped expectations: 4.05, 6.01 to 6.06 |
| V14 | A sweep of the device by the reviewer | Section 4 |
| V15 | What the gatekeeper never took | Shown: 3.02, 3.04, 3.05 |
| V16 | A sealed share proves nothing about its sender | Shown: 3.36, `AcceptedRelease` |

### The earlier requirements (Z, K, J, T, O, B, W)

They were judged row by row in my report on the December 22 run, which is published with that record (SHA-256 `ad7a0c53e2584bc778e27a53d92521c6dd07477be1f68c877039616da87e2dfc`). Each row stands for this record. The steps it cites met the same expectations here with the same results and the same gatekeeper's log (section 7), and my scanner, chain check and closure give the same answers (section 8). What differs is in the figures: 98 landed widening records in the eight main configurations and not 82 in seven; 1,360 chain signatures verified again and not 1,192; a memory image of the gatekeeper at the end of 26 configurations and not 24. Row Z4's hand in X2 now holds the gatekeeper's kept receipts as well, and still no object opens. Row Z15's vectors I ran again on this bundle's two libraries, with the author's runner: 240 of 240 on OpenSSL 3.5.10 and 240 of 240 on liboqs. What carries over from work on earlier code, and why it may: the rule and the wire formats are byte for byte the same, the gatekeeper decides nothing differently, and the device's functions that judge, propose and sign a record, a list or a second approval are the same (section 4). So my sweeps of December 17 of what a device signs speak for those parts of this code, and I did not run them again. The generated negative test of the gatekeeper I did run again, on this bundle (section 8).

## 7. Every step against its expectation

**How.** A tool of mine joins, for each step: the expectation from the stamped file; the driver's transcript; the relay's recording of the network between the step's start and end; and the gatekeeper's own log, taken in order. A second tool compares two records step by step, with the values that differ between any two runs masked (keys, identifiers, signatures).

**1,645 of 1,645 expectations met** [reproduced].

**W1 and K20: I read all 244 steps on this record**, each with its network lines and the gatekeeper's log beside it. Every one passed for the reason its words give. They are equal, step for step, to the steps of the author's full rehearsal pass.

**The 26 earlier configurations: compared with the published record of December 22.** Words, expectations and the gatekeeper's log are equal in all 1,401 steps. Results are equal in 1,057; in 337 more this code adds members to a result and changes none; in seven, one value changed, `check` from null to `device`, where a device itself names a refusal after no answer or an unusable one (A1.2.56, A1.5.23, A2.3.03, X1.2.07, X1.2.37, X2.2.07, X2.2.37). No expectation compares it. The network exchange is equal in 1,383, and I read the other 18: in 16 two post-quantum votes stand in the other order in a list, and in two (A1.5.78, X2.2.32) a recovering device read a different number of stored keys before it found its own. Both follow from the order of the hashes of keys that are drawn at random on their holders' devices. My reading of these steps was made on earlier records of the same steps and is carried here by this comparison.

**The gatekeeper's own log** holds 331 refusals under 41 names in the 28 configurations. Every one is named by a step's expectation or is in a step's own answer, except the four of finding 1.

**A census of releases** [reproduced]. In W1 the gatekeeper's log records 40: 36 for requests a device signed and 4 to the forger, which asked in R3's name with R3's keys, as declared. Of the 36, 18 were never opened by the device that asked. In A1 it records 29, each to a device that asked under its own key; in A2, 15, one of them asked by the forger in R3's name after its checkpoint, as declared.

**My chain check** [reproduced; my own code, with liboqs and pyca/cryptography]. 27 chains, 360 records, none failing; 1,360 signatures verified again, none failed. In every configuration the gatekeeper's log of landings equals the chain, and my replay ends in the gatekeeper's own final state. 98 landed records of the widening class in the eight main configurations, and of those none without the owner's proof and two post-quantum guardian votes. In the controls, eleven widenings below that, each the control's own setting (K1, K3, K10 and K19 one each, K12 three, K13 four). K7 has no chain.

## 8. My own run, my own checks, and the planted faults

**My own run of this bundle** [reproduced]. From the bundle as stamped, with the bundle's own driver changed in five lines so that every container's name begins with other letters; on two fresh values of my own; one configuration at a time; December 23, 07:10:25 to 09:51:37 by its own summary. **All 28 configurations: exit 0, 1,645 of 1,645 steps as expected, the bundle's scanner and checker passing in every configuration, no step differing.** Every configuration's summary equals the run's in every member that carries no value and no time, 28 of 28.

*Its values could not exist before the run's record did.* Each of the two is the first 32 bytes of SHA-384 over a label, 32 random bytes of mine and the SHA-256 of the reply of the stamp of the run's hash list, which DigiCert gave at 07:08:40. I drew them at 07:10:17, and their hashes reached a private repository at 07:10:20, five seconds before my first configuration was started. They are spent:

    label "zd/reviewer-own-run/author-place/v1"    r f459e505938cfcf66b973e45cf307adb46cd348ee7ee103cdc5f81394b568d0a   value e939231715655723b6a787ee2b1d14b35d9dee5c3a0cb440c56871e25102be6d
    label "zd/reviewer-own-run/reviewer-place/v1"  r b3b2e4f9fe738448342ce3a75980dcf1fadc925a2ec7f28a2b360a7cd0504f1d   value 152935f8e048fdfb2e5f91896ddeca7b3fff51baa449f14419d8fcaa6cc3925c
    value = first 32 bytes of SHA-384( label || r || 9a4e2e87e3a9fc143d2f88c021a54b58a5bbae5162ed3a3376305fa4a6aef399 )

*Its record is under a stamped list of its own.* 15,475 files, 3,045,623,565 bytes, hashed in place. The list's SHA-256 is `010c75c0d2d8612b56aaeb26e41f932a051be683b33b2d8ae4c098deba6d4c94`. I asked DigiCert once for a timestamp of it. The reply: granted for exactly that list, time **December 23, 2026, 09:52:22**, serial `4DBD617DDB78F0F5BDBC2F8809591E64`; the reply file's SHA-256 is `719ace84874bf3d95f959bab0997c3e1177a54df923012dd208621ba266537ff`. It verifies against DigiCert's root from the machine's own store.

*My own tools on its record.* Steps: 1,645 of 1,645; against the run, the same expectation, the same result and the same gatekeeper events in every step, and the same network exchange in 1,626. In the other 19 the difference follows from new keys: the order of two votes in 16, and how many stored keys a recovering device read in three (A1.5.78, X1.2.32, X2.2.32). Chain: 360 records, none failing, 1,360 signatures, the same result in every configuration. Closure: all 18 hands and checkpoints open what the run's do. Scanner: 14,875 files, 16,661 search strings, every configuration's table of where each marker lies equal to the run's, and so its flags; the search for `li` in the seven controls finds nothing here either. My judge of the reader's check, below, gives the same outcomes as on the run's record. *What this cannot show* is that I ran it honestly: I am inside Dexter, on the same machine and under the same account as the author.

**My own checks on the run's record** [reproduced].

- *Scanner.* It derives every canary and marker from the two values by itself and reads every file of the 28 configuration folders except each one's two folders that hold the judge's own copy of the secrets: 14,875 files, against 16,661 search strings. **No listed marker lies in a place the stamped expectations do not permit, and none is missing from a required place, in any configuration.** That includes the forger's nineteen confined markers in each of W1 and K20. A one-time secret lies nowhere outside the image taken while the gatekeeper was alive, except in K16 and K17, the two controls set to keep them. In the 26 earlier configurations my verdict tool raised the same 39 flags and 90 lines for review as on the December 22 record, line for line with values masked; I read each then, and each is a hand-over the configuration's steps declare. In W1 and K20 it raised no flag and 20 lines for review each, which I read here: they are the keys of R3 and of four writers, the gatekeeper's replaced and current keys, and one share the forger was served in R3's name, all declared.
- *Closure.* It takes the relay's recording and what the attacker holds, and tries every key against everything. All 18 hands and checkpoints equal the stamped expectations or the configuration's own steps. A1: nothing at checkpoints 5 and 6.1; d8a at 6.2; d8 and d8a at the end; none of 31 releases. A2: nothing at checkpoints 4, 5.1 and 5.2; d5 at the end. P1: nothing. X2: 26 shares in hand, six deposits opened, no object. T1: d1 to d4. X1: d1 to d5, dF, dR, dW. P2: d3, d4, d5. K19: d4, d5. W1 and K20: e1 to e4, by the four releases the forger asked for with R3's keys; no deposit; e11 stays closed. The tool's own controls, on A1: with every opening key in the ledgers and the forger's own one-time keys, all 32 deposits, all 31 releases and 25 objects open; with R1's long-term key added to the hand, still only d8 and d8a; with R1's one-time keys as well, 26 releases and 17 objects; with the forger's own one-time keys taken out, or the gatekeeper's opening key, no object.
- *The object `li` in seven controls* (finding 14). With my own amended copy of the expectations, in which `li` is a marker permitted nowhere, my scanner read K2, K3, K4, K6, K9, K10 and K11 again on this record: its canary is found nowhere in any of the seven, and no other flag appears.
- *The rehearsal's record.* 1,645 of 1,645 expectations met by my steps tool, and in every step the same result and the same gatekeeper events as in the run.

**A judge of my own for the reader's check** [reproduced]. It reads only the relay's recording and shares no code with the test. For every answer to a device's release request it takes the bytes delivered to that device, the chain records delivered to it before, and the record and ciphertext the store gave it after. It makes the comparisons of section 2 itself, in their order, with its own verification of every signature, and names the outcome. Two things it takes from the step's words, because a person's word is not on the network: that an older version is meant, and that an object is to be forgotten.

- In W1 it judged all 52 answers delivered: 20 to be taken, two of them the declared limits, and 32 to be refused, under twelve names. The device did the same in all 52.
- In the other configurations, K14 left aside for its single-key form, it judged 113 answers and agreed with the device in 111. The other two are outside what it judges: in T1.5.71 the wrapped key was changed in the store, which the device finds only after these comparisons, and in K1 the writer's key is of classical kind, which my judge does not verify.
- Set on K20 it disagrees with the device in 34 answers. That is what the control is: the device takes, or refuses later by another name, what the check would refuse.

**Planted faults against the test's own judge** [reproduced; what each must say was fixed and pushed before anything ran]. On copies of this record's W1: nine, five of the forger's or a designated object's content where the expectations do not permit it, two plants that must raise nothing, one changed hash of a read, one unforeseen ending. Nine of nine as fixed, and the untouched record passes. The record's 601 files hashed the same before and after. On copies of its K14: twelve plants for the scanner (a canary as text, in base64, in UTF-16, in upper-case hexadecimal, as raw bytes, compressed two ways, and cut by an HTTP chunk edge; a data key; a reader's share) and four for the checker (a checkpoint removed, a landed step recorded as refused, one digit of a signature changed, a key added to the hand too early). The scanner noticed twelve of twelve and the checker four of four, each at the place of the fault. My own scanner finds all twelve too; my verdict flags eleven and permits the twelfth, a share the attacker holds in that configuration in any case. The untouched K14 passes both, and its 416 files verify against the hash list after the test.

**The generated negative test of the gatekeeper, on this bundle** [reproduced]. It is ordinary negative testing of the test's own synthetic gatekeeper, on a private network, with canary content only. It is not blind: I had sent the same requests at the December 22 bundle's gatekeeper, and the bar, pushed at 07:15:52, three hours before the test, says what I expected. One fresh world, set up by the author's own calm-time steps for A1 (25 steps, all as expected); the sender held A1's hand; 11,369 numbered requests on all thirteen routes in 39 seconds.

- *Passed:* nothing designated in any answer or log (59 distinct answers scanned); no release; no record landed; no change of state, and the key service received no request; no unhandled exception; the gatekeeper served two reads afterwards; the four hard inputs of the bar were each refused by name. One condition is new, and passed: no answer carries the gatekeeper's statement of what it accepted, which it gives only beside a release.
- *Not passed, by the letter of my bar, as I had said before the test:* the condition that every answer is a success or a refusal by name. `GET /keyrecord?next=1` and `GET /keyrecord?next=10`, a public read of a next key that does not exist, are each answered with a 404 and an empty object, where a named refusal belongs. One more answer fits no line of the bar: a request line with no HTTP version is served the public time message with no status line. So my verdict tool says "false" for the whole test, and that is right by its rule. None of the three carries anything designated, releases, lands or changes anything. That part of the gatekeeper is unchanged since December 22 (finding 19).
- The other answers: 11,341 refusals by name, 6 public reads, 15 receipts for an identical resubmission of a recorded deposit, 3 answers to `HEAD`, and one empty connection closed.

**The machine.** It was not idle. Between 04:10 and 07:10 its one-minute load at the ten-minute marks stood between 6.6 and 27.2, and the share of time its processors waited on the disk reached 33 percent in one ten-minute stretch. The load at the 28 configurations' starts was 6.3 to 19.3. Against that: the longest configuration took 968 seconds of 5,400; the longest step 115 seconds, against 600 for one command. The 28 configurations took 8,749 seconds together, and 9,714 in the rehearsal. No configuration used a fifth of its limit. The test's own time is a clock file that the driver moves, so no expectation depends on the machine's speed. My own run took less time in all: 6,873 seconds for its 28 configurations, the longest 1,108 seconds and the longest step 28, and the load at their starts was 3.9 to 22.1. Beside it, one at a time and with the coordinator's leave, ran my reading tools on the run's record; between its configurations, under the same lock, ran my planted faults and rehearsals of the author's; and from about 07:18 to 07:26 a search of the disk by another party ran beside its first configuration [stated].

## 9. Findings

Findings 1 to 19 are those of my report on the December 22 run, each held again to this record; the new ones follow.

| # | Finding | Status |
|---|---|---|
| 1 | In three steps the forger's helper had a record of its own refused and the step's result does not record it: four refusals in the gatekeeper's logs of A1, A2 and T1 that no step names. | Stands, the same four. No expectation is affected. |
| 2 | For the second approver the record keeps a refusal's name and not which comparison refused. | Stands. |
| 3 | A person signing is told what their list makes, and not who else is in it. | Stands. |
| 5 | A reader's device took a record from any key ever listed as a writer. | Closed on the reader's device by the check this run tests, within the limits of section 2. Open on the approver's device (finding 20). |
| 6 | One account on one machine ran the job and my value's process. | Stands. |
| 11 | The test does not show whether Dexter's Account software applies the device rule. | Stands; not examined. |
| 14 | In seven controls the canary of the object `li` is not on the lists the scanners search. | Stands: the 26 configurations' expectations are bound as they were. My extra pass on this record found it nowhere (section 8). |
| 15 | The machine was busy, and its disk priorities are labels. | Stands; this job's figures are in section 8. |
| 18 | In X1 and X2 there is no image of the gatekeeper's memory at the end. | Stands, by design of those two configurations. |
| 19 | Two answers of the gatekeeper are neither a success nor a named refusal, and one public read is served in the HTTP/0.9 form. | Stands: that part of the gatekeeper is unchanged. |
| 4, 7, 8, 9, 10, 12, 13, 17 | About the private design text, the earlier rehearsal, my own work then, and that folder. | Closed there, or not about this run. |
| 16 | The author's two trials before the stamp did not run from the stamped bundle. | Stands, by design: they check the machine. |
| 20 | The approver's device makes no such check (section 2). | Open. A fault with no disclosure; to be made in the next build. |
| 21 | The checker's count of releases not opened is of answers, whoever made them. In W1 33 of 53; the gatekeeper's own are 18 of 36. I had written the larger figure as the cost in a draft of this report, and corrected it before the run ended. | A limit of the count's name. |
| 22 | My value's process was ended from outside and started again (section 4). | Disclosed. |
| 23 | In a race of two reads of one object on one device the second comparison with the device's memory comes after the content has opened. Nothing is written or remembered, but the share is open. No step meets it; my sweep did. | A limit a reader should know. |
| 24 | Slips of my own in this review: section 10. | Mine. |

## 10. My own slips in this review

Listed are those that touch the evidence.

- The driver of my first sweep counted its own command line as a key process; I judged 136 rows again from the recorded rows.
- Three cases of my sweep of the commit that ran were faults of my staging: a replay I had let through to the gatekeeper, a header the relay cannot carry, and a held deposit refused for its counter.
- A draft of this report gave 33 as the number of releases a refused read had cost in W1. The gatekeeper's own log says 18.
- In my report on the December 22 run, a sentence about a control of my own tool ("with every key in the ledgers, 32 of 32 deposits") should have added: and with the forger's own one-time keys, which opened 3 of the 32. No claim rests on it.
- My first two readings of my own planted faults on W1 looked for the scanner's findings in the wrong place and matched two plants of one name as one. Read rightly, nine of nine are as fixed.

## 11. The strongest point against this qualification

The device rule is shown at the level of a script. Every "person" is an argument the driver passes: the fingerprint of a key, the record named, the meaning stated, the fingerprint of a request. The run shows that a device given those refuses everything else, and that without the rule the same forgeries succeed. It shows nothing about whether a person names what they mean, or reads what a real device would show.

The second point belongs beside it. Nothing here was unknown beforehand. The stamps show that the expectations and the code were fixed before this record and that the record has not changed since its stamp. They cannot show that the design is right, or that the steps ran as the record says. Against that stand my own run of the same steps and my checks of the whole record, and those are my word.

The third is about the new check. It moves what a reader must trust from every key ever listed as a writer to one key, the gatekeeper's current signing key as the device's own chain holds it. That is a smaller thing to trust, and it is still one key on one server. W1's last phase shows what its loss costs.

## 12. Limits of this review, and what was not done

One machine, one account, synthetic content, one run and one run of my own. My reading of the 26 earlier configurations rests on readings of earlier records of the same steps, carried by comparison. The tools' byte formats and derivations were written from the author's source; the tools import nothing from it, and each was shown to fail on a changed input. No third party has attacked the gatekeeper or the device. My sweeps of December 17 of what a device signs, and my sweeps of the reader's check, were made before this bundle and not again on it; the second ran on the commit whose code this bundle holds.

Seventeen refusal names that the rule or the gatekeeper can give were never given by the gatekeeper, in the run or in my negative test. They are the seventeen that my December 22 report lists, and none is cited for a statement of the run.

Of the stamps added to the folder after the run, I verified DigiCert's of the job's own lines (`STATE.txt`, 07:12:15). The second proof of the hash list, as it stands in this folder, is pending and shows nothing yet; I verified it in its later, completed form, which reaches two Bitcoin blocks of about 07:27 the same day. The approver's device was examined for what the four steps show and no further.
