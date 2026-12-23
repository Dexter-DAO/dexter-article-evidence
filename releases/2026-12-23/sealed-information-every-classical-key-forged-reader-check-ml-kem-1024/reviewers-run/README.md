# The reviewer's own run of this bundle: transcripts, summary, and its hash list

Run the commands from inside this folder.

## What this is

After the run, the reviewer ran all 28 configurations itself, on the same machine, from the same image bundle (SHA-256 `df0a04645a7a2c734680f1c0b3a2fa61f78cb0b43e91ced4f8a171d98db5a914`), one configuration at a time. Its first configuration started at 2026-12-23 07:10:25 UTC and its last finished at 2026-12-23 09:51:37 UTC, by `out/summary.json`. 1,645 of 1,645 steps were recorded, and every configuration ended with exit 0 and every step as expected.

Two things differ from the run:

- **The values.** Two fresh values of the reviewer's own stand where the author's value and the reviewer's value stood in the run. Each is the first 32 bytes of SHA-384 over a label, 32 random bytes and the SHA-256 of the reply of the timestamp of the run's hash list (`../record.SHA256.tsr`), so neither could exist before the run's record had been stamped at 07:08:40 UTC. `VALUES-DRAWN.txt` is the line the reviewer wrote when it drew them, at 2026-12-23 07:10:17 UTC, before its first step. That file is under no list and no stamp; a reader can check only that the hashes in it are those of the two values, which the reviewer's report gives with both random numbers.
- **Five lines of the bundle's driver**, changed so that each container's name begins with other letters than the run's.

## What is here

- `out/<configuration>/transcript.jsonl`: the 28 transcripts as the driver wrote them, not edited.
- `out/summary.json`: the driver's summary, not edited. Like the run's own it records the machine's free disk and load when each configuration began.
- `own-run.SHA256`: the SHA-256 of every file of this run's record, 15,475 lines, made in place when the run ended. 29 of those files are here; the other 15,446 are not published, and each stays bound by its line.
- `own-run.SHA256.tsq`, `own-run.SHA256.tsr`, `own-run.SHA256.tsr.certs.pem`: the request, the reply and the certificates of one outside timestamp of that list.

## What a reader can check

    sha256sum -c --ignore-missing own-run.SHA256 | grep -c ': OK'
    find out -type f | wc -l
    find out -type f | sort | while read f; do grep -q "  $f\$" own-run.SHA256 || echo "not in the list: $f"; done
    sha256sum own-run.SHA256
    openssl ts -verify -data own-run.SHA256 -in own-run.SHA256.tsr -CAfile ../digicert-trusted-root-g4.pem -untrusted own-run.SHA256.tsr.certs.pem
    openssl ts -reply -in own-run.SHA256.tsr -text | grep 'Time stamp'
    (cd .. && python3 compare.py reviewers-run/out)
    (cd .. && python3 derive.py e939231715655723b6a787ee2b1d14b35d9dee5c3a0cb440c56871e25102be6d reviewers-run/out)

- The first two print 29: every published file matches its line, and 29 files lie in `out/`.
- The third prints nothing: no file lies in `out/` that the list does not name.
- The fourth prints `010c75c0d2d8612b56aaeb26e41f932a051be683b33b2d8ae4c098deba6d4c94`.
- The next two print `Verification: OK` and `Time stamp: Dec 23 09:52:22 2026 GMT`.
- `compare.py` prints `1645 steps expected; 1645 came out as expected; 0 things wrong`.

`derive.py`, given the value that stood in the author's place here, prints:

    214 object identifiers in the transcripts; 214 are made from the two values
    164 reads that record the hash of what was read; 134 equal the content made from the two values, canary included; 82 objects
    8 more equal the content of a later version of the object, made the same way with that version's canary
    22 more equal content of the forger's making, made from the two values with one of the forger's markers; 22 steps are expected to take the forger's content; they are the same steps
    0 equal none of these

That shows the same steps, with the same words, on other values, and that this run was made after the run's record was stamped: the value in the first line of each transcript is computed over the reply of that stamp.

## What a reader cannot check

That the steps did what their words say. That needs the code, the recording of the network and the gatekeeper's logs, none of which is published at this size.

That the reviewer ran it honestly. The reviewer is inside Dexter, on the same machine and under the same account as the test's author. The stamps show when this record's list existed. They do not show who made it or how.
