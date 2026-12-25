# Outside Stamps for the December 24 Long Quantum Run

The run created three DigiCert RFC 3161 timestamp replies and OpenTimestamps proofs itself (`stamps/`), and the launcher created two earlier replies over the same pre-run files before funding `D1` (`launch-stamps/`). Only SHA-256 hashes went to the stamping services. Every file in `stamps/` and `launch-stamps/` is copied byte for byte from the run, except this README and the bundled DigiCert root `digicert-trusted-root-g4.pem`.

## Launch Stamps (Before Funding D1)

1. `../launch-stamps/memo-line.txt`: the exact 241-byte memo payload with no trailing newline.
   - SHA-256: `2e7f512537d1d82a6c0afa19a77a5a5f590baf482f9a75fe084897465276b1f0`
   - DigiCert RFC 3161: granted `2026-12-24T17:44:45Z`, serial `0x44F4BC3C4D3B0A355EAA1D8391DE438E`.
2. `../launch-stamps/expectations-manifest.txt`: sorted SHA-256 list of all 19 bound prediction files.
   - SHA-256: `afc2c890571e3ed5e53d6237cd75d2a3d5f6ed429281752d956121cd604a948e`
   - DigiCert RFC 3161: granted `2026-12-24T17:44:47Z`, serial `0x635479C46E032EE487E2AF39356745D0`.

The D1 funding transaction (`3QNnDADrfkVPttvahgtFab7ZzKhyE8YxvgtEzDF89HvnnGa3YSS6QjpV6Ke9JWkW4dN7ABf3ymejPhMU48uxwen8`) landed at slot `536,664,148` (`2026-12-24T17:44:54Z`).

## Run Stamps (Before the On-Chain Memo)

3. `memo-line.txt`: identical 241-byte memo payload.
   - SHA-256: `2e7f512537d1d82a6c0afa19a77a5a5f590baf482f9a75fe084897465276b1f0`
   - DigiCert RFC 3161: granted `2026-12-24T17:45:05Z`, serial `0xB8027FC6B44D3BFB94350C33AFEAA5CF`.
4. `expectations-manifest.txt`: identical sorted SHA-256 list of all 19 prediction files.
   - SHA-256: `afc2c890571e3ed5e53d6237cd75d2a3d5f6ed429281752d956121cd604a948e`
   - DigiCert RFC 3161: granted `2026-12-24T17:45:07Z`, serial `0xF06CCD622392D3B13D219E1734FEA64A`.

The on-chain memo (`5EEL2M4YddFBKxwBm6f1nSahJNGdMmgXuvrA3P1BjGxWZEFRKkSWfPzZjfsqrsom2Qfb6jxMafuAKJj6gq9smQnM`) landed at slot `536,664,212` (`2026-12-24T17:45:10Z`), and the first non-memo transaction landed at slot `536,664,223` (`2026-12-24T17:45:13Z`).

## End Stamp (After the Final Step)

5. `record-manifest.txt`: sorted SHA-256 list of all 65 files in `../record/`.
   - SHA-256: `7b02186a882c751b3f4c4bb40adcd50217c851119e0fd1b55be0ebe101e7919b`
   - DigiCert RFC 3161: granted `2026-12-25T03:23:25Z`, serial `0x28775A194294231DFD761BF2DBB0B220`.
   - OpenTimestamps: the `.ots` files stored here are the original calendar-submitted receipts as written by the run. An in-memory upgrade check during review confirmed Bitcoin block `981,511` (`2026-12-25T04:12:59Z`, Merkle root `87a77b2867475e088ccc9a54039bf9d7f3cc2c96d1ea9e1cebeeb95311427c6f`) for `record-manifest.txt.ots`, block `981,474` for the launch pair, block `981,479` for the run memo, and block `981,465` for the run expectations manifest.

## Verification Commands

`python3 verify_long_quantum_run.py` verifies all five DigiCert replies with `openssl ts -verify` against both `-data` and `-queryfile`, checks the timestamp ordering against the memo block time, and checks every OpenTimestamps file digest against its target file.

To verify one reply directly with OpenSSL:

```sh
openssl ts -verify -in stamps/record-manifest.txt.tsr -data stamps/record-manifest.txt -CAfile stamps/digicert-trusted-root-g4.pem -untrusted stamps/record-manifest.txt.certs.pem
openssl ts -verify -in stamps/record-manifest.txt.tsr -queryfile stamps/record-manifest.txt.tsq -CAfile stamps/digicert-trusted-root-g4.pem -untrusted stamps/record-manifest.txt.certs.pem
```

Check `digicert-trusted-root-g4.pem` (SHA-256 fingerprint `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`) against your own trust store rather than trusting the bundled copy alone.
