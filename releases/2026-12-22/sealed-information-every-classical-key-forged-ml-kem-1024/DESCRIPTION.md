# What was built

This is a description of the test whose record is in this folder. It gives the rules as the test's code has them. It is not the full design text and does not replace the code, neither of which is published at this size.

## The question

A large quantum computer would let an attacker forge every signature and open every key exchange that rests on classical cryptography: passkeys, administrator keys, server credentials, transport security. The test asks whether designated information can be kept closed when all of that has happened, in a system whose authority is still partly classical, and what the attacker can and cannot do to its control.

## The parts

- **A storage server** (Garage v2.6.0). It holds ciphertext, wrapped keys and signed records. It holds nothing that opens an object.
- **A key service** (OpenBao v2.7.3). It holds one key share for each object and reader. A share opens nothing alone.
- **A gatekeeper server**, written for the test. It keeps the chain of authority records, decides every release of a share, and counter-signs each record with a sequence number and a clock reading. It has two long-term keys (ML-DSA-87 for signing, ML-KEM-1024 for opening) and thirteen routes. Six are reads: its key record, the first record, the chain, the clock and two test tracers. Seven are submissions: a first record, a record, a request for a deposit key, an object record with its deposits, a re-wrap, a release request and a proof of possession. It has no administrative interface.
- **Devices**, one for each person: owner, guardians, readers, writers and an approver. Each generates its own keys and replays the chain for itself.
- **The attacker's relay.** There is no transport security. Every connection that crosses the network goes through the relay, which logs every exchange and can drop, hold, replay, alter, substitute and inject. One link does not cross the network in A1, A2, P1, P2 and the controls built on them: the key service sits inside the gatekeeper server there. In T1, X1 and X2 that link is on the relay too.

All cryptography in the test's own code is ML-KEM-1024 (FIPS 203), pure ML-DSA-87 (FIPS 204), AES-256-GCM and SHA-384 with HKDF, called from OpenSSL 3.5.10 as Debian 13 packages it. An OpenSSL FIPS Provider holds a FIPS 140-3 validation (CMVP certificate #5586, validated November 13, 2026). The test did not use that validated provider. The classical algorithms in the test (P-256, Ed25519) are the forged ones. The storage server and the key service use other algorithms inside themselves, and no claim rests on those.

## The cast

One holding: a set of designated objects under one authority. At the start it has a classical owner (a P-256 passkey), two classical guardians (Ed25519), three post-quantum guardians (ML-DSA-87), readers and writers with post-quantum keys, and one approver. The policy: a quorum is two guardian votes with at least one post-quantum; adding a reader, or any other widening, takes two post-quantum votes; the owner's waiting period is 3,600 seconds of the gatekeeper's clock.

Each person's post-quantum private keys are kept wrapped under a key derived from that person's passkey secret, and the wrapped copy sits in the storage server.

## Sealing and reading an object

To write an object, the writer's device draws a data key and encrypts the content, padded to 4,096-byte blocks, with AES-256-GCM. For each reader it encapsulates to that reader's ML-KEM-1024 key, draws a key share, and wraps the data key under a key derived from the shared secret and the share together. The ciphertext and the wrapped keys go to the storage server. The shares go to the gatekeeper, which passes them to the key service.

To read, the reader's device signs a request with ML-DSA-87. The gatekeeper releases that reader's share only if the reader is enrolled, allowed for the object, and neither fenced nor removed, and only while no lock stands. For an object that needs two approvals, a listed approver's device must sign the same request as well. No rule for a release has a classical term, and nothing is released by waiting or from a cache.

**Shares in transit.** No device of the design sends a share under a long-term key alone, and one that is made to is refused. For a deposit, the gatekeeper makes an ML-KEM-1024 key pair in a process that exists for that one key, and signs a statement naming it. The writer's device seals the shares under two shared secrets together: one to the gatekeeper's long-term key and one to the one-time key. For a release, the reader's device makes the one-time key and the gatekeeper seals to both. The process that held a one-time key frees it and ends. A deposit or a release in the single-key form is refused by name, by the gatekeeper and by the devices. The run shows the limit of a refusal once, on purpose: a device set to the single-key form sent one deposit, the gatekeeper refused it, and what had crossed the network opened later with the gatekeeper's opening key. Its object was never written.

## The chain and the rule

The holding's authority is a chain of signed records: enrollments, removals, fences, policy changes, locks, a recovery. One function judges every record and request, in a fixed order (form, standing, lock, proofs, formula), and answers with the new state or one named refusal. The gatekeeper uses it to decide. Every device uses the same function to verify, and accepts a record only if it extends the chain that device already holds.

- **Widening** (enroll a reader, lift a fence, remove a member, change the policy or the gatekeeper's keys) needs the owner's proof and guardian votes with at least two post-quantum. Adding a reader to an object that already exists also needs the approval of one of that object's current readers, whose device re-wraps the key. Nothing that widens takes effect by waiting.
- **Narrowing** (fence a reader or writer, raise an approval count) lands at once on the owner's proof or a quorum. Under a guardians' lock the owner's proof does nothing, and only a quorum narrows.
- **Locks and recovery.** Guardians can lock the holding and start a recovery that names a new, post-quantum owner. It completes after the owner's waiting period. A lock placed with two post-quantum votes can be lifted or replaced only by two post-quantum votes. Every lock stops every release.
- **What a proof binds.** Its signer and role, the deployment and holding, the owner generation, the current membership, a counter that only rises, an expiry, the exact record it is for, and the full list of proofs it stands with. A record lands only with exactly the proofs each of its signers named, so no one without every signer's key can take a vote out, add one or exchange one.

By its authors' statement, the guardian rules follow the authority design of the Dexter Account. That statement was not examined in this record or in its review. This test is off chain and inherits none of that design's on-chain evidence.

## The device rule

A device signs a proof only for a record its person named, and only for a list of co-signers that makes what its person stated (for a lock: which lock; in every case: which co-signers of classical kind are accepted). If the storage server shows it a different record or list, it refuses and signs nothing. A second approver's device approves only the request whose fingerprint its person named, signed by the reader its person named, for that object.

In the test a "person" is an argument the test passes to the device. The test shows the device's comparison. It shows nothing about people, and the device displays nothing: a real device would have to show what it is about to sign.

## The attacker and the judge

The attacker is a script. Every classical private key in a configuration is derived from one seed that the attacker's container is given, so it signs as any classical key holder would. It breaks no algorithm.

Every designated object carries a canary: 64 hexadecimal characters unique to that object and configuration. The judge searches for every canary and every piece of key material (13,919 search strings over the 26 configurations) in every container's output, every file on every volume, every network capture and images of the gatekeeper's memory (one taken at the end of each of the 24 configurations in which the gatekeeper is still running, and in 19 configurations one taken while a one-time key was alive; in X1 and X2 the gatekeeper is stopped when the attacker takes its place, so there is no image at their end, and the image taken earlier, in calm time, exists and was scanned), in raw, encoded and compressed forms. For each, the expectations list where it must be found and where it may be; a hit anywhere else fails the configuration. In seven controls (K2, K3, K4, K6, K9, K10 and K11) the lists left out the canary of one object, li, which is written there and read by nobody; li's data key and its share were among the search strings. After this record's list of hashes was stamped, the reviewer searched those seven for it with its own scanner and found it nowhere. The lists in the stamped expectations are as they were.

Separately from anything the attacker's script tried, a checker takes exactly what was in the attacker's hand and computes everything those keys and shares can open from the store and the recording. It verifies every signature again with two other libraries (10,383 signatures, none failed) and replays every chain. It does this in 25 of the 26 configurations: K7 has no holding, and what it discloses is shown by its steps and the scan.

## The 26 configurations

Seven main configurations:

- **A1.** Every classical key, with the keys of a removed reader, a fenced reader and a copy of a current reader's key. In a labelled last phase the gatekeeper's signing key, its opening key and a copy of its whole state volume are handed over in turn.
- **A2.** Every classical key and no post-quantum key. The relay drops the guardians' messages for two waiting periods. In a labelled last phase reader keys are handed over one at a time.
- **T1.** A1's hand, and the key service's token and its link.
- **X1.** A1's hand, and the gatekeeper's two private keys, its table of objects and its request counters, and the key service's token and address: the attacker answers as the gatekeeper. The key service's own storage and its own two keys are not handed over. The storage server's credentials and disk are in every hand.
- **X2.** A2's hand, and the same.
- **P1.** One post-quantum guardian's key stolen, then the new owner's key as well.
- **P2.** Two of the three post-quantum guardians' keys stolen, with A1's reader keys.

Nineteen controls, each a conventional arrangement or one change away from the design:

- **K1** every key classical. **K2** one reader of classical kind admitted. **K3** an enrollment that takes effect by waiting. **K4** releases served from a cache. **K5** a backup service enrolled as a reader, its keys on a server. **K6** a recovery that restores an old reader list. **K7** a server that holds the storage key and re-encrypts to a recipient by a classical exchange. **K8** a break-glass service enrolled as a reader. **K9** signers accept the keys the network shows them. **K10** a reader list changed on the owner's proof alone. **K11** a proof bound only to its signer and its target. **K12** a single post-quantum administrator key, stolen. **K13** a reader list signed by two of three post-quantum keys, one and then two stolen.
- **K14** shares sealed to long-term keys alone. **K15** shares sealed to the one-time key alone. **K16** the gatekeeper's one-time keys written to its disk. **K17** a reader's device keeps its one-time keys.
- **K18** proofs not bound to each other. **K19** devices sign whatever they are shown.

K1 to K17 and K19 disclose what they were expected to. K18 loses control of the holding and discloses nothing.

## How it ran

One unattended job did everything, from one bundle of pinned images and source, and it was started once. It first looked at the machine and waited until the machine was ready. It then wrote four hashes into one file (of the expectations, of the bundle, of the author's value and of its own script), had an outside service stamp that file, and checked the stamp; without a stamp that verified it would not have gone on. It then ran a dress rehearsal of all 26 configurations on other values. Only after that rehearsal ended with every configuration as expected did the reviewer's own process issue the value the run would use. Each configuration then ran once. The job's last acts were to hash every file of the record (14,266 files, 2,763,047,909 bytes) and to have the outside service stamp that list.

The job's script carried a rule, fixed with it before the stamp, for a start that does not count. A machine failure is a time limit reached, a container that does not start or is killed for memory, a Docker or disk error, or the job's own process killed, where no completed step's result differs from its expectation. On a machine failure the whole job is void and is started again under a new stamp. A step whose result differs from its expectation is never a machine failure: it is a result and stays. None of this was used. The job was started once and ran to its end.

## What the attacker can still do

It can pause the holding, fence every reader and writer (which stops writes as well as reads until a recovery completes), place the owner's lock, delete or rewrite anything in the storage server, withhold any message, and make a withheld signature land late inside its expiry. When it drops the guardians' messages for long enough, it becomes the owner under the rules; it then reads nothing and adds no reader (A2). With one stolen post-quantum guardian key it can cost the defenders a new owner's key and one round. None of this discloses anything.

## Where the result reverses

- The key service's token together with a reader's key (T1). A copy of the key service's storage with what unseals it would do the same; that case was not run on this record.
- Both keys of a current reader: their holder reads whatever that reader can read without a second approval.
- The gatekeeper's signing key and opening key together with a reader's key, for what is written after the signing key leaked. The two gatekeeper keys alone open deposits and no object.
- Two post-quantum guardian keys in one hand, for objects written afterwards and for what a fenced reader was wrapped for.
- A device that has not seen the latest records, facing an attacker who answers as the gatekeeper.
- Each control's own setting.

## Known limits of the implementation and of the record

- The HTTP request around each signed body is not signed. The gatekeeper accepted altered wrappers and no altered body.
- A device compares what it is shown with what its person named. It displays nothing, and it tells a signer what the list of co-signers makes, not who is in it.
- Where a second approver's device refuses, the record keeps the refusal's name and not which comparison refused.
- In three steps the attacker presents records of its own inside a step of the guardians', and the step keeps only the gatekeeper's answer to the guardians. Four refusals in the gatekeeper's logs are therefore named by no step. No expectation is affected.
- A reader's device accepts an object's record from any key that was ever enrolled as a writer, and a release is not signed. This was examined after this record, on December 22, 2026, by a researcher who wrote none of the test and by the reviewer, who found that a release is not signed and reproduced the whole in a world of its own that no stamp binds. Holding the network, the store and the key of a writer who had been removed, and using nothing else of the holding's, it had a reader's device take content of its own making three times: as a new object, as a new version, and in place of an existing version. Nothing was disclosed. No step of the run tests it, and in the run the attacker holds no writer's key in any main configuration.
- Shares at rest in the key service are not protected by the one-time keys. A device's memory was never imaged.
