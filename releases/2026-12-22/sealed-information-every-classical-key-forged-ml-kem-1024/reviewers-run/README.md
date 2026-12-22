# The reviewer's own run of this bundle: transcripts, summary, and its stamped hash list

Run the commands from inside this folder.

## What this is

After the run, the reviewer ran all 26 configurations itself, on the same machine, from the same image bundle (SHA-256 `b660d719e756b49e0d7c835817a60d086a6cb1af57b05057b23777f3b78556e3`), one configuration at a time. Its first configuration started at 15:25:02 UTC and its last finished at 17:04:04 UTC on December 22, 2026, by `out/summary.json`. The reviewer's driver, which looks every twenty seconds, wrote its own last line at 17:04:24. All 26 configurations ended with exit 0 and 1,401 of 1,401 steps as expected.

Two things differ from the run:

- **The values.** Two fresh values of the reviewer's own stand where the author's value and the reviewer's value stood in the run. Each is the first 32 bytes of SHA-384 over a label, 32 random bytes and the SHA-256 of the reply of the timestamp of the run's hash list (`../record.SHA256.tsr`), so neither could exist before the run's record had been stamped at 15:23:37 UTC. `VALUES-DRAWN.txt` is the line the reviewer wrote when it drew them, at 15:24:26 UTC, before its first step. That file is under no list and no stamp: what dates it is a push to a private repository, which a reader cannot see. A reader can check only that the hashes in it are those of the two values, which the reviewer's report gives with both random numbers.
- **Five lines of the bundle's driver**, changed so that each container's name begins with other letters than the run's. Nothing else in the bundle was changed.

## What is here

- `out/A1/transcript.jsonl` to `out/X2/transcript.jsonl`: the 26 transcripts as the driver wrote them, not edited.
- `out/summary.json`: the driver's summary of the 26 configurations, not edited. Like the run's own summary it records the machine's free disk and load when each configuration began.
- `own-run.SHA256`: the SHA-256 of every file of this run's record, 14,194 lines, made in place when the run ended and before anything of it was dropped. 27 of those files are here; the other 14,167 are not published, and each stays bound by its line.
- `own-run.SHA256.tsq`, `own-run.SHA256.tsr`, `own-run.SHA256.tsr.certs.pem`: the request, the reply and the certificates of one outside timestamp of that list.

## What a reader can check

    sha256sum -c --ignore-missing own-run.SHA256 | grep -c ': OK'
    find out -type f | wc -l
    find out -type f | sort | while read f; do grep -q "  $f\$" own-run.SHA256 || echo "not in the list: $f"; done
    sha256sum own-run.SHA256
    openssl ts -verify -data own-run.SHA256 -in own-run.SHA256.tsr -CAfile ../digicert-trusted-root-g4.pem -untrusted own-run.SHA256.tsr.certs.pem
    openssl ts -reply -in own-run.SHA256.tsr -text | grep 'Time stamp'
    (cd .. && python3 compare.py reviewers-run/out)
    (cd .. && sed 's#record/#reviewers-run/out/#' derive.py | python3 - eb319a098df6f6ff1bde71a0bd523a6b1b8b7ab90de146a7f23211bc4ebe4214)

The first two print 27: every published file matches its line, and 27 files lie in `out/`. The third prints nothing: no file lies in `out/` that the list does not name. The fourth prints `f7194fdb3b66c988130ae3cfa7a1242fcf966983a1773c419f35a73726ffb599`. The fifth prints `Verification: OK` and the sixth `Dec 22 17:05:04 2026 GMT`, 60 seconds after the last configuration finished. The seventh prints `1401 steps expected; 1401 came out as expected; 0 things wrong`. The eighth runs the folder's `derive.py` on these transcripts with the value that stood in the author's place here, and prints `181 object identifiers in the transcripts; 181 are made from the two values` and `100 reads that record the hash of what was read; 100 equal the content made from the two values, canary included; 66 objects`. As for the run's own transcripts, that shows the transcripts' bodies agree with their first lines; it does not show that a step ran.

- **That these are the same steps.** Every transcript has the same steps, in the same order, with the same words as the run's transcript for that configuration. Identifiers, keys and times differ, because the values do.
- **That this run was made after the run's record was stamped.** The value in the first line of each transcript here is computed over the reply of that stamp; the report gives the line.

## What a reader cannot check

That the steps did what their words say. That needs the code, the recording of the network and the gatekeeper's logs, none of which is published at this size.

That the reviewer ran it honestly. The reviewer is inside Dexter, on the same machine and under the same account as the test's author. The stamps show when this record's list existed. They do not show who made it or how.
