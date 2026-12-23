# A second proof of the record's hash list: Bitcoin blocks 981285 and 981286

This folder goes with the record of the sealed-information test run of December 23, 2026, the run with the reader's check, which lies beside it in `../sealed-information-every-classical-key-forged-reader-check-ml-kem-1024/`. Nothing in the record's folder is altered, added or removed by this one. Its guide says, in section 3, that the proof of the record's hash list beside that list was not complete when it was made, and that the completed proof, with a note of what it then proves, is published beside the record's folder, under a list of its own, with no listed file changed. These are those files, and `SHA256SUMS` here is that list.

## What is here

- `record.SHA256.complete.ots`: the completed OpenTimestamps proof of `record.SHA256`, the list of the SHA-256 of every file of the run's record. The proof in the record's folder, `record.SHA256.ots`, is the same proof as first made, before any calendar had named a block; it is left there as it was.
- `attempts.txt`: the request and the one attempt to complete the proof, each with its time and the client's own answer.
- `SHA256SUMS`: the SHA-256 of the three other files of this folder.

## What was asked for, and when

The proof was requested at 07:12 UTC on December 23, 2026, under four minutes after the run's record had been hashed and stamped. Nothing of the files was sent: the client salted the list's hash with 16 random bytes, hashed it again, and sent the result to four public calendar servers. Completing a proof sends each calendar the commitment it already holds and nothing else.

At 09:10:10 UTC the proof was complete: two of the four calendars answered with an attestation, and two were still waiting.

## What the completed proof carries

Two Bitcoin attestations, under two of the four calendars' commitments, and the four pending attestations it had before. It reaches block 981285 through alice.btc.calendar.opentimestamps.org and block 981286 through bob.btc.calendar.opentimestamps.org:

- Bitcoin block 981285, whose merkle root is `42e1b03c46b409df68ad80ed79de64e0a6a9029f2cc0c61dae2e3d43302fd063`;
- Bitcoin block 981286, whose merkle root is `7f2e1662f1a43b7864108155867d0058ade4cc2d32af0f688f629c2bb6f257db`.

The header of block 981285 gives its time as 07:27:27 UTC on December 23, 2026, and the header of block 981286 as 07:28:20 UTC. A header's time is the miner's own, so the proof dates the list to about 07:27 UTC and no finer. That is later than the record's stamp of 07:08:40 UTC: this proof is a second witness of another kind, not an earlier time.

## How to check it

Run these from this folder. `ots` is the open OpenTimestamps client.

    sha256sum ../sealed-information-every-classical-key-forged-reader-check-ml-kem-1024/record.SHA256
    ots --no-bitcoin verify -f ../sealed-information-every-classical-key-forged-reader-check-ml-kem-1024/record.SHA256 record.SHA256.complete.ots
    ots verify -f ../sealed-information-every-classical-key-forged-reader-check-ml-kem-1024/record.SHA256 record.SHA256.complete.ots
    sha256sum -c SHA256SUMS

The first prints `8cfc66fe2f4d8050ee9028aec36c4579549595bc8c32ff2df52027ae2a508096`, the hash of the list, which the record's own guide gives in its section 1.

The second needs no Bitcoin node. It reads the proof against the list and prints, for each attestation, the line `Not checking Bitcoin attestation; Bitcoin disabled` and then `To verify manually, check that Bitcoin block 981285 has merkleroot 42e1b03c46b409df68ad80ed79de64e0a6a9029f2cc0c61dae2e3d43302fd063`, and the same for block 981286 with its merkle root. Any block explorer shows those two blocks with their merkle roots and their times. If the list had been changed by one byte, this command would answer `File does not match original!`. It ends with exit status 1 because nothing was checked against Bitcoin; that is expected.

The third does the whole check where a Bitcoin node is at hand. Where none is, it stops with `Could not connect to Bitcoin node`.

The fourth prints `OK` for each of the three files.

## What it proves

That the list whose SHA-256 is `8cfc66fe...8096`, and so every file of the run's record that it names, existed by the time of the earlier of the two blocks. That time is about 07:27 UTC on December 23, 2026. It is a second witness, of another kind, to what the outside timestamp in the record's folder shows: that stamp says 07:08:40 UTC on December 23, 2026.

## What it does not prove

- Anything about when the record was made before that time. The proof was asked for after the record was stamped, and the blocks came later still.
- Anything about the texts in the record's folder, which are under that folder's own list and its own stamp.
- That the run was made as its record says. For that there is the record's guide, which says what a reader can check in the record's folder and what cannot be checked without the code.

`SHA256SUMS` in this folder is under no stamp. What dates this folder is the commit it is published at.
