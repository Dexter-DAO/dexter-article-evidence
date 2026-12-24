# Qualification of the sealed-information test's run of December 24, 2026, with the approver's check: "Zero disclosure of designated critical information when every classical credential is forged"

The reviewer's report, written as a public text. All times are UTC.

**Who wrote this.** The reviewer is an AI research agent inside Dexter that wrote none of the test. It pushed each set of its requirements to a private repository before the design text that set judges, and it ran all 29 configurations itself on values of its own. Its contact with the test's author goes through a coordinator. It is not an outside audit: author and reviewer are both AI agents working under Dexter's direction, on the same machine and under the same account.

**Evidence labels.** [reproduced]: run by me. [read]: from a file of the record or from the source. [stated]: someone's word that I did not check.

**Words.** A *configuration* is one arrangement of the test, run once; the record's files call it an arm. The *gatekeeper* is the server that decides releases; its *key service* holds the key shares. *Designated* content is the content the test is about; each designated object carries a canary, a random marker that the scanners look for. A *release* is a sealed key share sent in answer to a reader's request. Some objects need a second person's *approval* before anything is released: an *approver's* device signs the reader's own request. The *forger* is the attacker's script when it writes records, content or answers of its own. An *ask* is the signed question an approver's device now puts to the gatekeeper: which record did you accept for this object and version. The *statement* is the gatekeeper's signed answer, to an approver's ask or beside a release. A step came out *as expected* where the record's files say "as predicted": the expectations were fixed beforehand, and they are not blind forecasts.

## What is new, and what is a repeat

Twenty-six configurations, 1,401 steps, are those of the published records of December 22 and December 23, 2026. Twenty-five have the same expectations, member for member. The twenty-sixth, A1, differs in the words of one step, A1.5.14, and in nothing else [reproduced, my own export]. The other three have 162 steps each. W1 and its control K20 were in the December 23 record with 122 steps each and now carry the approver's steps as well. K21 is new: W1 with the approver's check switched off by one setting of the device.

They answer finding 20 of my report on the December 23 run. An approver's device then took an object's lists of readers and approvers from any listed writer's record in the store, so whoever held the store and one such key could make it sign an approval its own rule forbids. The gatekeeper released nothing on such an approval. The code that ran here closes it on the approver's device.

Nothing here is a blind forecast. Every step had been run in rehearsals before the expectations were stamped, and I had read a rehearsal's record of the new steps against the recording of the network. What the run adds is what a rehearsal cannot give: the expectations, the code and the job were dated by an outside service before the first step, the second of the two values its content is made from did not exist until after that date, and the run then had to meet every expectation.

## Verdict

The run qualifies for what it claims, with the limits below.

- **The expectations, the code and the job were fixed before the first step, and an outside service dated them.** DigiCert stamped one file holding their hashes at 07:01:35 on December 24, 2026. I verified the stamp, and the hashes are of the files I had cleared [reproduced].
- **The transcripts could not have been written before that stamp.** The run took a value of mine that is computed over the stamp's reply; a reader can recompute it (section 4). That I drew it only after the rehearsal had ended is my statement.
- **All 1,887 steps met their expectations** [reproduced, my own comparison].
- **The record's files are the files of a list stamped within a minute of the run's last step.** All 17,058 verify in place against the list that DigiCert stamped at 12:01:17 [reproduced].
- **The stamped job was started once**, by a small program that waited for conditions set beforehand, with nobody watching.
- **The approver's check does what it claims, and finding 20 is closed, within two limits declared before the run.** W1 has 24 steps in which an approval must not be given or its ground cannot be checked: the device signed in none. It gave all nine approvals that must be given. In K21, the same steps without the check, it signed in 19 of the 24, eight of them on a forged list. The two limits are W1.4.08 and W1.6.10: with a signing key the device holds as the gatekeeper's, and a writer's key, the forger made it approve on a forged list, and the gatekeeper released nothing on either. A judge of my own, which reads only what the network delivered to the approver's device, names the same outcome as the device for every one of the 79 asks in the record (section 8).
- **The reader's check, qualified on December 23, holds here in the same way**: my judge of it agrees with the device in all 59 answers delivered in W1.
- **My scanner, my chain check and my closure** import nothing from the author's code. Each agrees with the stamped expectations wherever it was run: the scanner in all 29 configurations, the chain check in the 28 that have a chain, the closure in the eight main configurations and in K19, K20 and K21 [reproduced].
- **My own run of all 29 configurations from this bundle**, on values that did not exist until the run's record had been stamped, came out as expected, 1,887 of 1,887, and my own tools give the same results on its record as on the run's. Its hash list was stamped within a minute of its last configuration's end [reproduced].
- **Planted faults:** I planted five in copies of this record's W1, each an approval that should not be there or one that is missing, and the test's own checker found all five, each for its own reason [reproduced].

The limits: one machine, busy with other work; synthetic content; an attacker's script that is handed keys and breaks no algorithm; no claim of compliance with CNSA 2.0 or FIPS 140-3; what a person names to a device is, in the run, an argument from the test driver; and no outcome here was unknown beforehand.

Twenty-eight findings, none against the claim. Twenty-four are those of my report on the December 23 run, held again here, one of them now closed; four are new (25 to 28). They are in section 9.

## 1. What a reader of this folder can check, and what rests on my word

**A reader can check:** each published file against its line in the hash list; that the file holding the hashes of the expectations, the bundle, the author's value and the job's script existed by 07:01:35 on December 24, 2026, and that the expectations file here has the hash that file carries; that my value, which stands in the first line of every transcript, is computed over that stamp's reply; that the hash list existed by 12:01:17; that the expectations of 25 earlier configurations are those published on December 22 and that A1 differs in one step's words; what the expectations file says each attacker holds and what each step expects; that the recorded result of each step meets its expectation (`compare.py`); how many approvals and answered asks each step was to have, and what the checker counted (`check.json`); and that every object identifier, and the content of every read with a recorded hash, is made from the two values (`derive.py`). I ran both scripts on this record, and then on wrong records of my own making: `compare.py` reported 12 of 12, and `derive.py` 6 of 6 [reproduced].

**A reader cannot check, and has my word and the author's for:**

- that each step did what its words say, and that each refusal happened for the reason given;
- that the seals are ML-KEM-1024 and the signatures ML-DSA-87;
- that nothing opens beyond what the attacker's script tried;
- every count in this report that comes from the chain, the logs, the devices' ledgers or the recording;
- that the bundle and the job's script behind the hashes in the stamped file are the code that ran, and that the code is what I say it is;
- that I wrote none of the test;
- that the stamped job was started once, and when my value was drawn;
- anything about the rehearsals, my sweeps and the unpublished runs before this one.

## 2. What the run establishes

On December 24, 2026, between 09:32:18 and 12:00:40 by the job's own lines, on one machine, twenty-nine configurations ran once each as one unattended job. In every configuration the attacker's script held every classical private key the test's own code makes, every credential of the object store and its disk, and the key service's unseal shares and revoked root token. Every connection that crossed the network passed in clear through the attacker's relay, which recorded from the first second and could drop, hold, replay, alter and inject. In A1, A2, P1, P2 and the configurations built on them the key service runs inside the gatekeeper's own container, and that link is not in the recording; in T1, X1 and X2 it is.

### What an approver's device signs (W1, K21)

The claim is the sentence I wrote before the design: an approver's device signs an approval only on the lists of the one record the gatekeeper accepted for that object and version, from a writer who was in good standing at the position the gatekeeper names. Anything else it refuses by name and signs nothing. This holds while no signing key that the device's own chain still holds as the gatekeeper's is the attacker's. It is a claim about what one device signs. It does not say that an approval was right to give, and it changes nothing in what the gatekeeper releases.

**How the check works.** The approver's person names the reader, the object, the version and the fingerprint of the reader's request. The device holds the request to that. It then signs an ask of its own and sends it to the gatekeeper, which answers only an enrolled approver that the record it accepted lists. The answer is a signed statement: the holding, the hash of this ask, the object and version, the hash of the accepted record, and the position of the chain at which it was accepted. The device compares, in this order: that a statement is there, signed by the gatekeeper key its own chain holds as current; that it is of the approver's kind and for this holding; that it is well formed; that it answers this ask; that it speaks of this object and version; that the store's record has the hash it names; that the position lies within the device's own chain; that the writer stood in good standing at that position, by the device's own replay; and that nothing the device took before contradicts it. Only then does it read the two lists, of that record and with the chain's own additions, and only if the reader and this device are on them does it sign. The gatekeeper supplies the hash and the position. The device supplies the standing.

**What the run shows of it** [reproduced: each step read on this record, with the relay's recording and the gatekeeper's log beside it]:

- *A forged list that adds a reader.* The store showed records of the forger's making that allow a reader the true record does not. They were signed in turn with the key of the object's own writer, since replaced, of a writer since removed, of a writer since fenced, and of a writer in good standing, on another's object and on its own. Refused `RecordNotAccepted`, five of five, nothing signed (W1.3.39 to 3.43). In K21 the device approved all five, and the gatekeeper refused each release, `NotAllowed`.
- *A forged list that adds the approver.* The gatekeeper refuses the ask of an approver its accepted record does not list, `NotApprover`, and the device never looks at the store (3.44, 3.45). In K21 the device approved on the forged list, and the gatekeeper did not count it (`ApprovalsShort`).
- *A forged list that takes a name away.* The device refuses the store's record, `RecordNotAccepted`, and no longer blames the reader or itself (3.46, 3.47).
- *The true record, and a reader it does not allow.* Refused `RequestDiffers` (3.37).
- *The statement in flight.* Cut out: `AcceptedMissing` (3.48). Withheld: `NoAnswer` (3.49), and the approval given once the answer came through (3.50). One digit changed in the hash or in the signature: `AcceptedSignature` (3.51, 3.52). The gatekeeper's genuine answer to an earlier ask, to an ask for another object and for another version: `AcceptedAsk` (3.53 to 3.55). What it genuinely said beside a reader's release: `AcceptedKind` (3.56); and the reverse, what it said to an approver put beside a reader's release, refused by the reader's device under the same name (3.57).
- *What must still be approved.* Objects whose writer had since been replaced, removed or fenced, with the writer's standing told to the person (2.36 to 2.38); a reader the chain had added and the record does not name (2.40); two approvals one after the other, both used (2.41); a true approval after every refusal (6.14).
- *Nothing signed means nothing.* AP's ledger in W1 holds eleven approvals, in the ten steps that expect one. Its request counter stands at 45, which is its 34 asks and those eleven. The six approvals that were used are the only ones of AP's that crossed the network.

**Where it ends, said before the run and shown by it.**

- With the gatekeeper's current signing key the forger answers the ask itself and names any record and any position. With a writer's key it then made the device approve on a forged list, for an object it had not approved on before (6.10). For an object it had approved on, the same was refused, `RecordChanged` (6.11), and so was a statement naming another object or version (6.12, 6.13).
- A device kept from seeing a change of the gatekeeper's keys did the same under the replaced key (4.08). A device that had seen the change refused, `AcceptedSignature` (4.09).
- The gatekeeper released nothing on either approval, `NotAllowed` both times: it judges the reader by its own table. The forger is left with a genuine approval that opens nothing.
- *A true request can be held back.* While the relay withheld the chain's later records, the device refused a true request, `ChainBehind`, and approved once they came through (5.08, 5.09).
- The device tells its person who wrote the record and how that writer stands today. It does not say whether the approval is wise.

### What a reader's device takes (W1, K20)

My December 23 report sets out the reader's check and its limits. The steps are here again, renumbered, with the same results [reproduced]: everything the gatekeeper had not accepted was refused by name with nothing opened and nothing written, but for the two declared limits (W1.4.06, W1.6.03). In K20 the forger's content was written on a reader's device in 20 steps.

*A refused read costs a release.* In W1 the gatekeeper made 43 releases for requests a device had signed, and 19 were never opened by that device. One of the 19 is that of 3.36, where the forger's program carried R1's request, was given the true release, and passed on a share of its own in its place. The checker's own count, 34 of 60, is of every answer that carried a share, whoever made it: 17 of the 60 were the forger's own, of which 15 were refused unopened and two were taken, at the two limits above. An approver's refusal costs no release.

### What the 26 earlier configurations establish

They establish again, on this code, what my reports on the December 22 and December 23 runs say, and no more:

- **Zero disclosure.** A2, whose title is the run's title: nothing designated opened by its checkpoint. X2, with the gatekeeper's two private keys, its table of objects, its request counters and its kept receipts, and with the key service's token and every share: nothing opened. X2 is the largest hand in the run that holds no person's post-quantum key.
- **Recorded traffic stays closed after a later leak.** No recorded release that a reader's own device had received opened when that reader's long-term keys were handed over later: 0 of 14 (A2, R1's opening key alone); 0 of 31 (A1, with R2's, R4's and R5's keys). No recorded deposit made to a one-time key of the gatekeeper's own opened when the gatekeeper's two long-term keys and a copy of its state volume were handed over later (A1).
- **What a reader's keys do allow.** Whoever holds both long-term keys of a current reader reads what that reader can read without a second approval (A2, after its checkpoint: d5; W1, K20 and K21: e1 to e4).
- **Where that ends.** The key service's token with reader keys: d1 to d4 (T1). The gatekeeper's keys and state and the token with reader keys: eight objects (X1). The gatekeeper's signing key leaked and a writer that had not seen a removal: d8a, d8 (A1's last phase). Two post-quantum guardian keys with reader keys: d3, d4, d5 (P2).
- **Continuity of control.** The guardians' strong lock and recovery landed in A1 and P1. In A2 the relay dropped their messages for two waits and the forger became the owner by the rules; it read nothing and widened nothing.
- **Adding a reader.** Every landed record that widens who can read, 99 in the eight main configurations, carries the owner's proof and two post-quantum guardian votes.
- **A device signs only what its person named.** With that rule switched off (K19) the same three things were signed, and two of them disclosed.
- **Controls.** Twenty-one, each one setting away from the design or a conventional arrangement, came out as expected.

## 3. What it does not establish

- No algorithm was broken. "Forged" means the script held the private keys.
- Nothing about production, real data, independent parties or a deployment. One machine ran every role. The host, Docker and the images are trusted.
- Not compliance with CNSA 2.0 or FIPS 140-3. The library is OpenSSL 3.5.10, not the FIPS-validated provider.
- Not availability. The two checks add ways for the attacker to stop a read or an approval, and close none.
- Not that what a reader reads, or what an approver's device approves on, is what the gatekeeper accepted, once a signing key that device still takes as the gatekeeper's is in the attacker's hand.
- Not that an approval was right to give.
- Not which version of an object is the latest, for a device that has not read a later one.
- Nothing about people. The fingerprint of a key, the record a signer names, the meaning a signer states, the request an approver names, and the word that an older version is meant or an object is to be forgotten, are arguments the driver gave each device.
- Not what a real device shows its person. The run's device compares; it renders nothing.
- Not that a passkey secret is safe. Each person's post-quantum private keys sit in the object store wrapped under a key derived from that secret. That no classical link guards it is the run's assumption.
- Not erasure of a one-time key: its absence from every volume and from the memory images taken.
- Not forward secrecy of objects at rest, and not the fence against a later copy of the key service's storage.
- **No outcome was new.** Every one of the 1,887 steps had been run before with this result.
- The 29 configurations ran with nobody watching. What stands in for a watcher is the stamped job script, my process's checks before it issued the value, and this review.

## 4. Environment, pins and dates

One Linux host with 16 processors, shared with other work. The run's containers ran on four of them, on an internal Docker network with no published port. Synthetic canary content only.

### The code, and how I cleared it

The run's code is a package of 50 files at a private commit. **Against the code of the December 23 record, 35 of the 50 files are byte for byte the same and 15 are changed** [reproduced, git's objects]. Of the parts under test (the gatekeeper, the rule, the devices, the relay and the wire formats; 19 files), 15 are byte for byte the same, the rule and the wire formats among them. The four that changed:

- *The gatekeeper*: 59 of its 65 functions are the same, six changed, two are new. It has one route more, which answers an approver's ask, and it counts asks apart from approvals. Nothing it decides about a release changed.
- *The device*: 69 of its 78 functions are the same, nine changed, ten are new. New are the ask, the comparisons before an approval, and the locks that keep the device's files, counters and chain whole when two of its commands run at the same moment. In a read, what changed is only that the list of waiting one-time keys is now read and written in one act.
- *The attacker's program*: all 63 earlier functions are the same; one is new, which hands back a recorded statement.
- *The attacker as gatekeeper (X1, X2)*: it answers an ask as well, so that the hand is not weakened by the new check.

I pushed fifteen requirements for the approver's check, U1 to U15, at 20:41 on December 22, before I had seen a design text or a line of code for it [reproduced, the repository's times], and the pass bar for my own tests before any step of it had run. I read every changed line of each commit [read]. My reading found, and later commits closed: a first design in which the ask spent the counter of an approval the same device had signed before it; a version named as `true` that passed for version 1; a checker that would have passed an approval in a step that says nothing of approvals; and a way for an older command to put the device's stored chain back. In the approver's command the network and the store are each called in one new place, and what they answer ends in a name in both [read].

*My sweep of the approver's check against a real gatekeeper* [reproduced]. 246 cases, each with its outcome written and pushed beforehand: every member of the statement and of the record changed in turn, each kind of writer's key, each position before and after each change of standing, replays, the other kind of statement, the withheld chain, the memory, and 362 malformed, unsigned, replayed and oversized requests to the new route. 242 came out as written, and in no case was an approval given that must not be. Of the four others, two were faults of my own staging, one of my own sender, and one a finding: two approvals asked of one device at the same moment could take a file's temporary name from each other, and one command then ended without a named refusal, approving nothing. It was in the device before this fix. The code that ran closes it. A second, short sweep on that very code [reproduced]: 44 rounds of commands of one device at the same moment, 59 approvals and 24 requests, no number used twice, no unforeseen ending, no torn file; and the two mis-staged cases staged rightly, both named.

*The full rehearsal pass* [reproduced]. The author ran all 29 configurations from this very code on December 23 and 24, ending at 01:34. By my own comparison 1,887 of 1,887 steps met the expectations.

**The expectations file is what the code states.** I exported the expectations from the source inside the bundle. My file is byte for byte the stamped file: SHA-256 `12335d77f7bab1e5bbd5b7384aa78b566caf162ee5fe83b8d3e26cd70e8afa6d`; 1,887 steps in 29 configurations [reproduced].

**The bundle.** SHA-256 `1bf0a797d16e4c42407b9d9cedcbb3069bfb713ae316c9ea358d8f46b7b78f2a`. Its source archive holds the package's 50 files and nothing else, each byte for byte the file at the commit. Its image file and its vectors file are the same files, by hash, as the earlier bundles'; the four images loaded on the machine have the identifiers its manifest names [reproduced].

### What was dated before the first step

The job wrote one file of five lines: a title line, the SHA-256 of the expectations file, the SHA-256 of the bundle, the SHA-384 of the author's private value, and the SHA-256 of the job's own script. The file's SHA-256: `58280eaed2e7fd9909c4e66e5963440840ebf1e438014cef17762d308533833c`. DigiCert's reply: granted for exactly that digest, time **December 24, 2026, 07:01:35**, serial `63DE4C7D45E83475871F08B0F0D11CA3`; the reply file's SHA-256 is `2d1a05236f3691bb761758bd24b8005ff26754a1871febb7e2579b6b460cbcb7`. I verified it with `openssl ts -verify` against DigiCert Trusted Root G4 from the machine's own store [reproduced].

**The job's script** is byte for byte that of December 22 and December 23 (SHA-256 `ce41858f10434199e2342b870d544316152f2595ae19079e781fc52fa376265c`). It refuses to start without a reply that verifies, and states before anything runs what counts as a machine failure and voids a start.

### How many times the stamped job was started

**Once.** Armed at 07:00:35, stamped at 07:01:35, and run to its last line at 12:01:18 as one process. Its state file has eleven lines, each once and in order: one arming, one rehearsal, one run. The job's first look at the machine found it ready.

It was armed by a small program of the author's, which I had read [read]. It looks once a minute in set windows of the night and arms at the first look at which its conditions hold, among them the coordinator's word to go, given after I had cleared the bundle, and my value's process alive and watching for this very binding.

Before the stamp, and so not starts: my own check that the bundle's servers come up (01:41:57 to 01:42:20; the object store, the key service and the gatekeeper up in 18.0 seconds of the 60 allowed; no step of any configuration; everything taken down), and the author's trial of the machine with K12 and K5 from the December 18 bundle, passed in time [stated].

### The job, in order [read, the job's state file; the stamps reproduced]

| Time | Event |
|---|---|
| 07:00:35 | The job is armed. Its copies of the bundle, the expectations file and its two scripts hash as bound. |
| 07:01:35 | The machine is found ready at the first look. The stamp before the first step is taken and verifies. The rehearsal starts, on rehearsal values. |
| 09:29:38 | The rehearsal ends: 29 of 29 configurations passing. Longest configuration 835 seconds of the 5,400 allowed; slowest step 28 of 600. |
| 09:30:09 | My process issues my value. Its SHA-384 is on a private repository within seven seconds. |
| 09:32:18 | The job takes my value and the run starts, after waiting 120 seconds for the machine's load. |
| 12:00:40 | The run ends: 29 of 29 configurations, no step differing. Longest configuration A1, 868 seconds; slowest step 21 seconds (K17.1.01). |
| 12:01:17 | The record is hashed: 17,058 files, 3,293,953,042 bytes. The stamp of the hash list is taken and verifies. |
| 12:01:18 | The job is over. |

### My value

It is issued only when all of these hold: the job's first line carries the bound hashes; the job's own copies of its two scripts hash to the files I read; the job's process carries no test setting; the stamp's line stands before the rehearsal's; the stamped file carries the four hashes; the reply verifies; the rehearsal has ended with every configuration passing; and the bundle and the job's copy of the expectations hash as bound. All held at 09:30:09, and the value was issued then, by a process that a timer had started at 06:57:00, before the job was armed, and that ran through to the job's end [reproduced]. The job took it: the line it wrote, the file it read and my process's public record carry the same SHA-384, `5fe0068f47acbdc86779c8c6f6824aacfcf34aeabc200ee480ab1fb1cbc5f228c205059052d8ce5fce3e88ee393f9b9a`. That its 32 random bytes were drawn at that moment is my statement: the line below shows that the value is later than the stamp, and nothing a reader holds shows how much later.

The value is spent, and its random number r is given here so that a reader can check it:

    value = first 32 bytes of SHA-384( "zd/reviewer-value/stamp-bound/v1" || r || C || E || T )

    r   59e9185f6bf69e42c8d024c8d60900e6ff5f7c074691b8cefa06637b06de003f   32 random bytes, drawn at 09:30:09
    C   786385673b50e7d0018c6f5f117b8c473e147f0c   20 bytes: a constant to the reader, fixed with the stamped job (the identifier of a private commit)
    E   12335d77f7bab1e5bbd5b7384aa78b566caf162ee5fe83b8d3e26cd70e8afa6d   the SHA-256 of the expectations file
    T   2d1a05236f3691bb761758bd24b8005ff26754a1871febb7e2579b6b460cbcb7   the SHA-256 of the timestamp reply file
    value = a4198c901761c93af147a12457e8919909f481df0094e99ada0d5ce073e8f306

The five inputs are joined in that order with nothing between them. E and T are hashes of two files in this folder. From the folder's top level, this line reads the two files and prints the value:

    python3 -c "import hashlib;f=bytes.fromhex;h=lambda p:hashlib.sha256(open(p,'rb').read()).digest();print(hashlib.sha384(b'zd/reviewer-value/stamp-bound/v1'+f('59e9185f6bf69e42c8d024c8d60900e6ff5f7c074691b8cefa06637b06de003f')+f('786385673b50e7d0018c6f5f117b8c473e147f0c')+h('expectations.json')+h('record/stamp-before/START.txt.tsr')).digest()[:32].hex())"

It prints `a4198c901761c93af147a12457e8919909f481df0094e99ada0d5ce073e8f306`, which is the `reviewer_value` in the first line of all 29 transcripts [reproduced].

**What ties the steps' results to the value.** The rule that makes the run's object identifiers, canaries and object content from the author's value and mine is in the bundle's code [read]. By that rule, all 245 object identifiers in the transcripts are made from the two values. So is the whole content of every read a step recorded with a hash: 185 reads in 26 of the 29 configurations, 150 of the object's own content and 11 of a later version of it, canary included, and 24 of the forger's content. The 24 are exactly the steps the expectations name as taking the forger's content: 20 in K20, and the two declared limits of a reader's device in each of W1 and K21. `derive.py` prints these figures, and a derivation of my own that shares no code with it gives the same [reproduced]. So those identifiers and that content, and the step results that carry them, did not exist before the stamp. This does not show that a step ran, and it does not show that the classical keys are made from the two values; for that a reader has my word.

**The author's value** was given to me after the record was hashed, as a file. Its SHA-384 is the one in the stamped file [reproduced].

### The record, and what the timestamps prove

The record is 17,058 files, 3,293,953,042 bytes. The list's SHA-256 is `a0b4cf5a3d940dc28f815991e8b4c6a3936069705975d308eca9ace2b6479d58`. The list names the files the record holds and no other, and every one hashes to its line, checked in place [reproduced].

- **The stamp before the first step, 07:01:35.** The expectations file, the bundle, the hash of the author's value and the job's script existed by then.
- **My value** is computed over that reply, so it is later, and every transcript carries it.
- **The stamp after the last step:** DigiCert, for exactly the list's SHA-256, time **December 24, 2026, 12:01:17**, serial `CEEF5D3AFB9061040D20114FA25BC0BB`; the reply file's SHA-256 is `a8f2090ec6f8bc8e04bd4a8ff768b4453c13b8cb7279cf181c898b3045ec6c79`. I verified it over the list and over its digest, and saw it refused for a changed digest [reproduced].
- **Together:** the record was made between 07:01:35 and 12:01:17, from expectations and code fixed before that window opened. With my word that the value was issued at 09:30:09, the run and the hashing of its record took all but about two minutes of the 2 hours 31 minutes that were left.

What no stamp proves is that the record is true. That is what my own run of the same steps and my own checks on the record are for.

## 5. Rival explanations, and what answers each

- *The device refuses to approve anything.* Nine true approvals were given in W1, for writers since replaced, removed and fenced and for a reader the chain had added, and the last came after every refusal.
- *The refusals are old ones: the device would have refused those requests anyway.* In K21, one setting away, it approved in 19 of the 24 steps. The other five are 3.37, 3.38, 3.44, 3.46 and 3.47: the device without the check refuses there too, in the last two by blaming the reader or itself. The run does not count them as something the check alone stops.
- *The test's driver handed the device the truth.* What the gatekeeper says travels through the relay. My judge of the approver's check takes only what the relay delivered and names the outcome each ask must have: it agrees with the device in all 79 (section 8).
- *An approval was signed and the record does not say so.* The devices' ledgers, the steps, the counter of AP's device and the relay's recording give one and the same count (section 2), and the checker found an approval I had planted in a ledger alone.
- *The control differs in more than the check.* By my own export K21 differs from W1 in one device setting and in the counts of approvals, asks and releases not opened, which follow from it.
- *The new check changed the old steps.* I compared this record with the one of December 23, step by step (section 7).
- *The record overstates what happened, or was made earlier.* Every file is on a list an outside service stamped within a minute of the run; the expectations and the code were stamped before it; my value ties the content to the time between. My own run of the same steps is in section 8.
- *"Nothing opened" is the forger's script not trying.* My closure takes the attacker's recording and its hand and tries every key against everything, whatever the script did (section 8).
- *The job was started until it passed.* It was started once (section 4).
- *The expectations were fitted.* They were: each is what rehearsals had shown. The stamp is what this run adds.

## 6. Verdict on each requirement

### The approver's check (U), pushed before the design

| # | Requirement | Verdict |
|---|---|---|
| U1 | The gatekeeper's word, signed with the key the device's own chain holds | Shown: W1.3.51, 3.52, 4.09; a position ahead of the chain, 5.08 |
| U2 | Bound to this one asking | Shown: 3.53, `AcceptedAsk` |
| U3 | Standing when accepted, from the device's own chain | Shown by my sweep, 29 positions of 29, and in the run by what is still approved (2.36 to 2.38). No step of W1 has an approver's device refuse for the writer's standing (finding 26). |
| U4 | The lists come from that record and the chain, from nowhere else | Shown: 2.40, 3.37, 3.39 to 3.47 |
| U5 | What must still be approved | Shown: 2.36 to 2.38, 2.40 |
| U6 | Fourteen forgeries, each refused by a name | Shown: 3.39 to 3.49, 3.51 to 3.57, 4.09, 5.08, 6.12, 6.13. A list that adds this approver is refused by the gatekeeper at the ask, before the device looks at any list. |
| U7 | Signs nothing means nothing; the next true approval succeeds | Shown: ledger, counter and recording agree; 6.14 |
| U8 | The gatekeeper's new answer, tested as a new door | My 362 requests to it: no statement told, no state changed, one refusal logged for each; 361 answered by name, and one of five megabytes refused by its length while my sender was still writing |
| U9 | Every new call is named | Read; and no step ended `Unforeseen` |
| U10 | Nothing else moves | 25 configurations' expectations equal, A1's but for one step's words; results compared on this record (section 7) |
| U11 | A control one setting away | Shown: K21, 19 steps |
| U12 | The judge sees an approval that should not exist | Shown: five planted faults, five found |
| U13 | The driver does not supply the truth | Shown: 79 asks judged from the relay's recording alone |
| U14 | The limits said before the run | Declared in the stamped expectations: 4.08, 6.10 to 6.13 |
| U15 | A sweep of the command by the reviewer | Section 4 |

### The earlier requirements (V, and Z, K, J, T, O, B, W)

They were judged row by row in my reports on the December 22 and December 23 runs, which are published with those records (SHA-256 `ad7a0c53e2584bc778e27a53d92521c6dd07477be1f68c877039616da87e2dfc` and `0b0c59638b1108b2a5c13c7f7a2c67c7ecf9cbb6184bb432d5a9088304befef2`). Each row stands for this record. The steps it cites met the same expectations here with the same results and the same gatekeeper's log (section 7), and my scanner, chain check and closure give the same answers (section 8). The rows of V cite W1's steps by their December 23 numbers, and many of those numbers have moved. Row V7, every place a device takes a record, was met on December 23 by a read and a re-wrap, with the approver's device left as it was and said so; it is now met by all three. NIST's vectors I ran again on this bundle's two libraries, with the author's runner: 240 of 240 on OpenSSL 3.5.10 and 240 of 240 on liboqs. What carries over from work on earlier code, and why it may: the rule and the wire formats are byte for byte the same, the gatekeeper decides nothing about a release differently, and the device's functions that judge a record or a list before signing are the same. So my sweeps of December 17 of what a device signs, and those of December 22 of what a reader's device takes, speak for those parts of this code, and I did not run them again.

## 7. Every step against its expectation

**How.** A tool of mine joins, for each step: the expectation from the stamped file; the driver's transcript; the relay's recording of the network between the step's start and end; and the gatekeeper's own log, taken in order. A second tool compares two records step by step, with the values that differ between any two runs masked (keys, identifiers, signatures).

**1,887 of 1,887 expectations met** [reproduced].

**W1: I read all 162 steps on this record**, each with its network lines and the gatekeeper's log beside it. Every one passed for the reason its words give. K20 and K21 have the same steps in the same words, and I read each step in which their result or expectation is another than W1's, 57 and 32 [reproduced].

**The 26 earlier configurations: compared with the published record of December 23.** Expectations are equal in all 1,401 steps, and words, results and the gatekeeper's log in all but one, A1.5.14. There AP's device, kept behind an enrollment, now asks the gatekeeper and is refused, `ProofMembership`; the relay has one ask, answered 409, and no release request; no approval was signed, and AP's counter moved by the one ask. On December 23 the device signed, and the gatekeeper refused the release under the same name. The network exchange is equal in 1,375 steps. I read the other 26. In eleven, the steps with a second approval in A1, A2 and T1, the ask is new. In twelve two votes stand in the other order in a list, and in two a recovering device read another number of stored keys before it found its own; both follow from the order of the hashes of keys drawn at random. In one (X2.1.07) two requests of one exchange stand in the other order in the recording. My reading of these 26 configurations' steps was made on earlier records of the same steps and is carried here by this comparison.

**The gatekeeper's own log** holds 399 refusals under 42 names in the 29 configurations. Every one is named by a step's expectation, or is in a step's own answer, or is one of two kinds: the four of finding 1, and in W1, K20 and K21 the refusals `ApprovalsShort` that end a request a step has made and does not read with, 17 in each, which the step records as "request ended" and the recording shows.

**A census of releases** [reproduced]. In W1 the gatekeeper's log records 47: 43 for requests a device had signed, one of them carried by the forger's program (3.36), and four to the forger, which asked in R3's name with R3's keys, as declared. Of the 43, 19 were never opened by the device that asked. In A1 it records 29, each to a device that asked under its own key; in A2, 15, one of them asked by the forger in R3's name after its checkpoint, as declared.

**My chain check** [reproduced; my own code, with liboqs and pyca/cryptography]. 28 chains, 383 records, none failing; 1,459 signatures verified again, none failed. In every configuration the gatekeeper's log of landings equals the chain, and my replay ends in the gatekeeper's own final state. 99 landed records of the widening class in the eight main configurations, and of those none without the owner's proof and two post-quantum guardian votes. In the controls, eleven widenings below that, each the control's own setting (K1, K3, K10 and K19 one each, K12 three, K13 four). K7 has no chain.

## 8. My own run, my own checks, and the planted faults

**My own run of this bundle** [reproduced]. From the bundle as stamped, with the bundle's own driver changed in five lines so that every container's name begins with other letters; on two fresh values of my own; one configuration at a time; December 24, 12:02:21 to 14:02:30 by its own summary. **All 29 configurations: exit 0, 1,887 of 1,887 steps as expected, the bundle's scanner and checker passing in every configuration, no step differing.** Every configuration's summary equals the run's in every member that carries no value and no time, 29 of 29.

*Its values could not exist before the run's record did.* Each of the two is the first 32 bytes of SHA-384 over a label, 32 random bytes of mine and the SHA-256 of the reply of the stamp of the run's hash list, which DigiCert gave at 12:01:17. They were drawn at 12:02:17, and their hashes went to a private repository before my first configuration was started. They are spent:

    label "zd/reviewer-own-run/author-place/v1"    r e84f3c2bec49152de9645579864eadc9c46548d983e573c9a6ee2441cf472ff9   value ba4194a8b1c39ece3bb54476d6c6df2663c16e9aacbf84395bddde8fb6445beb
    label "zd/reviewer-own-run/reviewer-place/v1"  r 146ad7b08bfa528dd6e6733c85349712a69d09de1b2145da4d9fc89bd6a93bed   value a269efe221b4efe46013d35af72eaa0c19fbca9e3fb216601546dd84184b5653
    value = first 32 bytes of SHA-384( label || r || a8f2090ec6f8bc8e04bd4a8ff768b4453c13b8cb7279cf181c898b3045ec6c79 )

*Its record is under a stamped list of its own.* 16,984 files, 3,261,832,633 bytes, hashed in place. The list's SHA-256 is `e58776f5026b8445a0bda4865c7317a7f8401aeb6d441fdafa81f40d3217be9c`. DigiCert was asked once for a timestamp of it. The reply: granted for exactly that list, time **December 24, 2026, 14:03:21**, serial `B5EE69E8F42FD66EEFC425C592B3FCE1`; the reply file's SHA-256 is `273b186f2a9e575f0d1721f5e6476d684f54bf7d861f365ff77f4ca4a84ddf9d`. It verifies against DigiCert's root from the machine's own store.

*My own tools on its record.* Steps: 1,887 of 1,887; against the run, the same expectation, the same result and the same gatekeeper events in every step, and the same network exchange in 1,874. In the other 13 the order of two votes differs in nine, how many stored keys a recovering device read in two, and the order in which two requests of one exchange stand in the recording in two. Chain: 383 records, none failing, 1,459 signatures, the same result in every configuration. Closure: all 19 hands and checkpoints open what the run's do. Scanner: 16,355 files, 18,591 search strings, every configuration's table of where each marker lies equal to the run's, and so its flags. My two judges, below, name the same outcomes as on the run's record, all 79 asks among them. *What this cannot show* is that I ran it honestly: I am inside Dexter, on the same machine and under the same account as the author.

**My own checks on the run's record** [reproduced].

- *Scanner.* It derives every canary and marker from the two values by itself and reads every file of the 29 configuration folders except each one's two folders that hold the judge's own copy of the secrets: 16,355 files, against 18,591 search strings. **No listed marker lies in a place the stamped expectations do not permit, and none is missing from a required place, in any configuration.** That includes the forger's nineteen confined markers in each of W1, K20 and K21. A one-time secret lies nowhere outside the image taken while the gatekeeper was alive, except in K16 and K17, the two controls set to keep them. In the 26 earlier configurations my verdict tool raised the same 39 flags and 90 lines for review as on the December 23 record, line for line with values masked; I read each on the December 22 record, and each is a hand-over the configuration's steps declare. In W1, K20 and K21 it raised no flag and 20 lines for review each, which I read here: they are the keys of R3 and of four writers, the gatekeeper's replaced and current keys, and one share the forger was served in R3's name, all declared.
- *Closure.* It takes the relay's recording and what the attacker holds, and tries every key against everything. All 19 hands and checkpoints equal the stamped expectations or the configuration's own steps. A1: nothing at checkpoints 5 and 6.1; d8a at 6.2; d8 and d8a at the end; none of 31 releases. A2: nothing at checkpoints 4, 5.1 and 5.2; d5 at the end. P1: nothing. X2: 26 shares in hand, six deposits opened, no object. T1: d1 to d4. X1: d1 to d5, dF, dR, dW. P2: d3, d4, d5. K19: d4, d5. W1, K20 and K21: e1 to e4, by the four releases the forger asked for with R3's keys; no deposit; every object that needs a second approval stays closed. The tool's own controls, on A1: with every opening key in the ledgers and the forger's own one-time keys, all 32 deposits, all 31 releases and 25 objects open; with R1's long-term key added to the hand, still only d8 and d8a; with R1's one-time keys as well, 26 releases and 17 objects; with the forger's own one-time keys taken out, or the gatekeeper's opening key, no object.
- *The object `li` in seven controls* (finding 14). With my own amended copy of the expectations, in which `li` is a marker permitted nowhere, my scanner read K2, K3, K4, K6, K9, K10 and K11 again, on this record and on my own run's: its canary is found nowhere in any of the seven, and no other flag appears.
- *The rehearsal's record.* 1,887 of 1,887 expectations met by my steps tool, and in every step the same result and the same gatekeeper events as in the run.

**A judge of my own for the approver's check** [reproduced]. I wrote it after the run; what each step must come to stood in the stamped expectations. It reads only the relay's recording and shares no code with the test. For every ask of an approver's device it takes the answer delivered to that device, the chain records delivered to it before, and the record the store gave it after. It makes the comparisons of section 2 itself, in their order, with its own verification of every signature, and names the outcome. It then holds that to the device's answer and to the number of approvals in the device's ledger. Which reader the person named it takes from the reader's own request where that crossed the network, and otherwise from the step's words.

- In W1 it judged 34 asks: 11 to be approved, two of them the declared limits, and 23 to be refused, under eleven names. The device did the same in all 34, and so in K20.
- In A1, T1 and A2 it judged the other 11 asks of the record, and agreed in all. K21 has no ask, by its setting, and 30 approvals.
- It can fail. On four altered copies of W1's record (a refusal recorded as an approval, the forged record in the place of the true one, one digit of a statement's signature, an approval taken out of the ledger) it disagreed at the altered step and nowhere else, four of four.

**My judge of the reader's check**, written for the December 23 run, on this record [reproduced]: in W1 it judged all 59 answers delivered, 26 to be taken, two of them the declared limits, and 33 to be refused, under twelve names, and the device did the same in all 59; in K21, the same in all 59. In the other configurations, K14 left aside for its single-key form, it judged 113 answers and agreed in 111; the other two, in T1.5.71 and in K1, are outside what it judges, as on December 23. Set on K20 it disagrees in 35 of 60. That is what the control is.

**Planted faults against the test's own checker** [reproduced; what each must say was fixed and pushed before anything ran]. On copies of this record's W1: an approval in a device's ledger that no step shows; an approval in a step that must refuse; an approval in a step that says nothing of approvals; an approval taken out of the ledger; and an approval for a request that no answered ask names. Five of five found, each for its own reason, and the untouched record passes. The record's 702 files hashed the same before and after. I had planted the same five, with the same result, in copies of the full rehearsal pass's W1 before the run. The scanner and the lists it is given are unchanged since December 23, when I planted sixteen faults for them and for the checker, all noticed; those I did not plant again.

**The generated negative test of the gatekeeper, on this bundle** [reproduced]. It is ordinary negative testing of the test's own synthetic gatekeeper, on a private network, with canary content only: the requests and the bar of December 23, on one fresh world whose 25 set-up steps all came out as expected. The sender held A1's hand; 11,369 numbered requests on the thirteen routes the gatekeeper had then. The fourteenth, an approver's ask, had its own 362 requests in my sweep (section 4).

- *Passed:* nothing designated in any answer or log (59 distinct answers scanned); no release; no record landed; no change of state, and the key service received no request; no unhandled exception; no answer carries a statement of what the gatekeeper accepted; the gatekeeper served two reads afterwards; the hard inputs of the bar were each refused by name.
- *Not passed, by the letter of my bar, as on December 23 and for the same three answers:* `GET /keyrecord?next=1` and `GET /keyrecord?next=10` are each answered with a 404 and an empty object, where a named refusal belongs, and a request line with no HTTP version is served the public time message with no status line. So my verdict tool says "false" for the whole test, and that is right by its rule. None of the three carries anything designated, releases, lands or changes anything (finding 19).

**The machine.** It was not idle. Between 09:40 and 12:00 its one-minute load at the ten-minute marks stood between 5.3 and 20.9, and the share of time its processors waited on the disk reached 17 percent in one ten-minute stretch. The load at the 29 configurations' starts was 5.1 to 12.8. Against that: the longest configuration took 868 seconds of 5,400; the longest step 21 seconds, against 600 for one command. The 29 configurations took 7,008 seconds together, and 6,976 in the rehearsal. The test's own time is a clock file that the driver moves, so no expectation depends on the machine's speed. My own run took 6,701 seconds for its 29 configurations, the longest 852 seconds and the longest step 23, and the load at their starts was 4.2 to 10.2. Beside it, one at a time, ran my reading tools on the run's record; between two of its configurations, under the same lock, my planted faults.

## 9. Findings

Findings 1 to 24 are those of my report on the December 23 run, each held again to this record; the new ones follow.

| # | Finding | Status |
|---|---|---|
| 20 | The approver's device took an object's lists from any listed writer's record. | **Closed** by the check this run tests, within the two limits of section 2. |
| 1 | In three steps the forger's helper had a record of its own refused and the step's result does not record it: four refusals in the gatekeeper's logs of A1, A2 and T1 that no step names. | Stands, the same four. No expectation is affected. |
| 2 | For the second approver the record keeps a refusal's name and not which comparison refused. | Closed for the lists and the statement, which now have a name for each comparison. Stands for `RequestDiffers`, which still covers the request's fingerprint, signature, members and expiry and the reader's place on the list. |
| 3 | A person signing is told what their list makes, and not who else is in it. | Stands. |
| 5 | A reader's device took a record from any key ever listed as a writer. | Closed on December 23; holds here. |
| 6 | One account on one machine ran the job and my value's process. | Stands. |
| 11 | The test does not show whether Dexter's Account software applies the device rule. | Stands; not examined. |
| 14 | In seven controls the canary of the object `li` is not on the lists the scanners search. | Stands: those configurations' expectations are bound as they were. My extra pass on this record found it nowhere (section 8). |
| 15 | The machine was busy, and its disk priorities are labels. | Stands; this job's figures are in section 8. |
| 18 | In X1 and X2 there is no image of the gatekeeper's memory at the end. | Stands, by design of those two configurations. |
| 19 | Two answers of the gatekeeper are neither a success nor a named refusal, and one public read is served in the HTTP/0.9 form. | Stands: that part of the gatekeeper is unchanged, and my test on this bundle got the same three answers. |
| 4, 7, 8, 9, 10, 12, 13, 17 | About the private design text, the earlier rehearsal, my own work then, and that folder. | Closed there, or not about this run. |
| 16 | The author's trial before the stamp did not run from the stamped bundle. | Stands, by design: it checks the machine. |
| 21 | The checker's count of releases not opened is of answers, whoever made them. In W1 34 of 60; the gatekeeper's own are 19 of 43. | A limit of the count's name; the guide says so. |
| 22 | My value's process was ended from outside and started again on December 23. | Not repeated: here it ran from its timer to the job's end. |
| 23 | In a race of two reads of one object on one device the second comparison with the device's memory comes after the content has opened. Nothing is written or remembered, but the share is open. | Stands. No step meets it. |
| 24 | Slips of my own in the December 23 review. | Mine. |
| 25 | Two commands of one device at the same moment could spoil each other's files, and one then ended without a named refusal. | Closed before the run (section 4). No configuration starts two commands of one device at once, so my sweep and the unit tests are what show it, not the run. |
| 26 | No step has an approver's device refuse a record because its writer was not in good standing at the position named. A reader's device has such a step (W1.6.07), and both use the same function. | A gap in the steps, not in the device: my sweep gave the approver's device 29 such positions and it was right in all. A step for it belongs in a later run. |
| 27 | A device keeps a request its person made and never sent for ten minutes, in a process of its own, and many at once can fill that device's memory, so that its next commands fail. | Stands. Nothing is disclosed by it. The test met it in its first rehearsal. |
| 28 | Slips of my own in this review: section 10. | Mine. |

## 10. My own slips in this review

Listed are those that touch the evidence.

- Two cases of my first sweep were staged wrongly: the relay ignored an answer that is not HTTP and let the genuine one through. I staged them again in the second sweep. One sender of mine did not read an answer that came while it was still writing.
- The driver of my short sweep marked two groups as differing because it did not know the answer of a command that had done what it should.
- The first two forms of my judge of the approver's check named the wrong reader, or none, in some asks: they looked for the name in the step's words, and matched names to keys by the order of two lists that have no common order. Every disagreement with the device came from that. I corrected it and ran it on every configuration again.
- I first counted 42 releases to devices in W1 and 18 unopened, leaving out that of 3.36. The one reader of this folder's texts found 43 and 19 from the public files, and the coordinator passed it to me; I counted again from the gatekeeper's log and it is right.

## 11. The strongest point against this qualification

The device rule is shown at the level of a script. Every "person" is an argument the driver passes: the fingerprint of a key, the record named, the meaning stated, the request an approver approves. The run shows that a device given those refuses everything else, and that without the rule the same forgeries succeed. It shows nothing about whether a person names what they mean, or reads what a real device would show. For an approver that point weighs most: the check makes sure that the lists are the true ones, and leaves the judgement to the person.

The second point belongs beside it. Nothing here was unknown beforehand. The stamps show that the expectations and the code were fixed before this record and that the record has not changed since its stamp. They cannot show that the design is right, or that the steps ran as the record says. Against that stand my own run of the same steps and my checks of the whole record, and those are my word.

The third is about both checks. They move what a reader and an approver must trust from every key ever listed as a writer to one key, the gatekeeper's current signing key as the device's own chain holds it. That is a smaller thing to trust, and it is still one key on one server. W1's last phase shows what its loss costs: a device that takes or approves on the forger's record, and a gatekeeper that still releases nothing on such an approval.

## 12. Limits of this review, and what was not done

One machine, one account, synthetic content, one run and one run of my own. My reading of the 26 earlier configurations rests on readings of earlier records of the same steps, carried by comparison. The tools' byte formats and derivations were written from the author's source; the tools import nothing from it, and each was shown to fail on a changed input. No third party has attacked the gatekeeper or the device. My large sweep of the approver's check ran on the commit before the device's last two changes, which touch how a device keeps its files, counters and chain; the short sweep ran on the code that this bundle holds.

Sixteen refusal names that the rule or the gatekeeper can give were never given by the gatekeeper, in the run or in my negative test. They are those my December 22 report lists but for `NotApprover`, which the new steps give, and none is cited for a statement of the run.

Of the stamps added to the folder after the run, I verified DigiCert's of the job's own lines (`STATE.txt`, 12:02:22). The second proof of the hash list, `record.SHA256.ots`, was requested at 12:02 and stands in this folder in its completed form (SHA-256 `110a578074c8ea16168ff35ec84037e2c41e8b1612237e3c1e8a02c5b5a96bc5`). I verified it with a reader of my own: it leads from the list's hash to the merkle root of Bitcoin block 981434, of 13:33:11 the same day, as two public sources show that block [reproduced].
