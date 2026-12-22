# A second proof of the record's hash list: Bitcoin blocks 981196 and 981200

This folder follows the record of the sealed-information test run of December 22, 2026, which lies beside it in `../sealed-information-every-classical-key-forged-ml-kem-1024/`. That record was published by the merge `9f85aed516b2de5782d790628e194bfe1b222e69` into the public repository's main branch at 18:57:01 UTC on December 22, 2026. Its folder is unchanged: nothing in it is altered, added or removed by this one. Its guide says, in section 3, that an OpenTimestamps proof of the record's hash list "is not complete as of 17:52 UTC" on December 22, 2026, and that if the proof is completed, the completed proof and a note of what it then proves are added as new files, under a new list, with no listed file changed. These are those files, and `SHA256SUMS` here is that list. The order was this: the record's folder was listed and stamped at 18:30:54 UTC, the proof completed at 18:55:25 UTC, and the folder was published as stamped at 18:57:01 UTC.

## What is here

- `record.SHA256.complete.ots`: the completed OpenTimestamps proof of `record.SHA256`, the list of the SHA-256 of every file of the run's record. The proof in the record's folder, `record.SHA256.ots`, is the same proof as first made, before any calendar had named a block; it is left there as it was.
- `attempts.txt`: the three attempts to complete the proof, each with its time and the client's own answer.
- `SHA256SUMS`: the SHA-256 of the three other files of this folder.

## What was asked for, and when

The proof was requested at 15:47 UTC on December 22, 2026, 24 minutes after the run's record had been hashed and stamped. Nothing of the files was sent: the client salted the list's hash with 16 random bytes, hashed it again, and sent the result to four public calendar servers. The record's guide says in its section 3 that only the list's hash was sent; it is to be read as this says: what each calendar received was made from the list's hash and was not the hash itself, which shows a calendar less than the guide's sentence does. Completing a proof sends each calendar the commitment it already holds and nothing else.

- 16:50:02 UTC: not complete. All four calendars answered that they were waiting.
- 17:52:27 UTC: not complete. Three calendars named a transaction that was waiting for confirmations.
- 18:55:25 UTC: complete. All four calendars answered with an attestation.

## What the completed proof carries

The client reported an answer from each of the four; the proof as written carries two Bitcoin attestations, under two of the four calendars' commitments, and the four pending attestations it had before. It reaches block 981196 through bob.btc.calendar.opentimestamps.org and block 981200 through btc.calendar.catallaxy.com, and carries no path to a block through the other two. The two:

- Bitcoin block 981196, whose merkle root is `4bc84f6ae7f1bc3e7e8a5fdecc4cd00fe9d82fe6c100a741dc8ab6ad5b4d462e`;
- Bitcoin block 981200, whose merkle root is `b82a2218d246dd50287198ae9d3663458bbca426abe8ea0560c5b78b895711aa`.

The header of block 981196 gives its time as 17:27:13 UTC on December 22, 2026, and the header of block 981200 as 17:59:54 UTC on the same day. A header's time is the miner's own, so the proof dates the list to about 17:27 UTC and no finer. That is later than the record's stamp of 15:23:37 UTC: this proof is a second witness of another kind, not an earlier time.

## How to check it

Run these from this folder. `ots` is the open OpenTimestamps client.

    sha256sum ../sealed-information-every-classical-key-forged-ml-kem-1024/record.SHA256
    ots --no-bitcoin verify -f ../sealed-information-every-classical-key-forged-ml-kem-1024/record.SHA256 record.SHA256.complete.ots
    ots verify -f ../sealed-information-every-classical-key-forged-ml-kem-1024/record.SHA256 record.SHA256.complete.ots
    sha256sum -c SHA256SUMS

The first prints `b16b12e3cd08545185045484ea2ea59c914b65aebd6b155d089d3e5a4cd83f4f`, the hash of the list, which the record's own guide gives in its section 1.

The second needs no Bitcoin node. It reads the proof against the list and prints, for each attestation, the line `Not checking Bitcoin attestation; Bitcoin disabled` and then `To verify manually, check that Bitcoin block 981196 has merkleroot 4bc84f6ae7f1bc3e7e8a5fdecc4cd00fe9d82fe6c100a741dc8ab6ad5b4d462e`, and the same for block 981200 with its merkle root. Any block explorer shows those two blocks with their merkle roots and their times. If the list had been changed by one byte, this command would refuse the proof. It ends with exit status 1 because nothing was checked against Bitcoin; that is expected.

The third does the whole check where a Bitcoin node is at hand. Where none is, it stops with `Could not connect to Bitcoin node`.

The fourth prints `OK` for each of the three files.

## What it proves

That the list whose SHA-256 is `b16b12e3...3f4f`, and so every file of the run's record that it names, existed by the time of the earlier of the two blocks. That time is about 17:27 UTC on December 22, 2026. It is a second witness, of another kind, to what the outside timestamp in the record's folder shows: that stamp says 15:23:37 UTC on December 22, 2026.

## What it does not prove

- Anything about when the record was made before that time. The proof was asked for after the record was stamped, and the blocks came later still.
- Anything about the texts in the record's folder, which are under that folder's own list and its own stamp.
- That the run was made as its record says. For that there is the record's guide, which says what a reader can check in the record's folder and what cannot be checked without the code.

`SHA256SUMS` in this folder is under no stamp. What dates this folder is the commit it is published at.
