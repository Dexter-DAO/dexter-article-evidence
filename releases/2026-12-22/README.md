# December 22, 2026: critical information sealed against an attacker who holds every classical key

Under an off-chain post-quantum sealing design (ML-KEM-1024, ML-DSA-87, AES-256-GCM), an attacker given every classical private key a person holds, the storage server with its disk, the key service's unseal shares and revoked root token, and a relay on every connection that crosses the network, where it reads, drops, replays, alters and injects, opened none of the protected information (configuration A2). In separate wider configurations, adding the key service's token, every key share, and the gatekeeper server's two private keys, table of objects and request counters (X2) opened none; adding the keys of a removed reader and of a fenced reader and a copy of a current reader's key (A1) opened none; and adding one stolen post-quantum guardian key and then the new owner's key (P1) opened none and added no reader. All 1,401 scripted steps across 26 configurations matched expectations stamped by DigiCert before the first step, and an AI reviewer inside Dexter that wrote none of the test ran all 26 configurations again on fresh values with the same result (1,401 of 1,401). (Limits: the expectations are not blind: every step had been run before, in rehearsals and in two earlier full runs; one machine, off chain, synthetic content; the reviewer is an AI agent inside Dexter, not an outside audit; every case that opened was declared before the run and is in the record; the test does not claim that what a reader reads is what the gatekeeper accepted, nothing is disclosed by that, and a further run is being prepared.)

[Critical information sealed against an attacker who holds every classical key](sealed-information-every-classical-key-forged-ml-kem-1024/FIRST-SCREEN.md)

The run recorded here was made on December 22, 2026 (13:15 to 15:21 UTC), on one machine, off any blockchain, on synthetic content: 26 configurations, 1,401 scripted steps, each with its expected result fixed beforehand. All 1,401 came out as expected.

An outside service stamped the expectations, the code and the job at 11:15:55 UTC on December 22, 2026, before the first step. An outside service stamped the list of this record's hashes at 15:23:37 UTC, two minutes after the run ended.

## Check it

```sh
cd sealed-information-every-classical-key-forged-ml-kem-1024 && sha256sum -c --quiet SHA256SUMS && python3 compare.py && cd ..
```

It prints `1401 steps expected; 1401 came out as expected; 0 things wrong`. The record's [guide](sealed-information-every-classical-key-forged-ml-kem-1024/GUIDE.md) gives every other check.

The record's Bitcoin timestamp proof was completed at 18:55:25 UTC on December 22, 2026, after the record's folder had been listed and stamped. It is in [a folder beside the record](sealed-information-every-classical-key-forged-ml-kem-1024-bitcoin-proof/README.md); the record's own folder is unchanged.
