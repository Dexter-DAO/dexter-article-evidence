# December 23, 2026: critical information sealed against an attacker who holds every classical key, with readers' devices that take only the record the gatekeeper server accepted

The attacker was given every person's classical private keys, the whole storage server and every byte that crossed the network. With those, it opened nothing the design had sealed (A2). New in this run: beside every release the gatekeeper server signs which record it accepted for that object and version, and a reader's device takes that record and no other. Given readers' keys and four writers' signing keys as well, one of them current, but no key of the gatekeeper's, the attacker put content of its own before readers' devices in place of the true record, and was refused each time (W1). With that check switched off, devices took its content in 20 of the same 122 steps, two of them the declared limits below (K20). All 1,645 scripted steps across 28 configurations matched expectations stamped by DigiCert before the first step, the December 22 record's 26 configurations among them. An AI reviewer inside Dexter that wrote none of the test ran all 28 again on fresh values with the same result (1,645 of 1,645). (Limits: the expectations are not blind: every step had been run before, in rehearsals; one machine, off chain, synthetic content; the reviewer is an AI agent inside Dexter, not an outside audit; every case that opened was declared before the run and is in the record; whoever holds both a signing key a device takes as the gatekeeper's and any key ever listed as a writer can make that device take a forged record for an object or version it has not read, shown twice and declared before the run.) A second approver's device makes the same check since, and the [December 24 record](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-12-24/sealed-information-every-classical-key-forged-approver-check-ml-kem-1024) shows it.

[Critical information sealed against an attacker who holds every classical key, with readers' devices that take only the record the gatekeeper server accepted](sealed-information-every-classical-key-forged-reader-check-ml-kem-1024/FIRST-SCREEN.md)

The run recorded here was made on December 23, 2026 (04:09 to 07:07 UTC), on one machine, off any blockchain, on synthetic content: 28 configurations, 1,645 scripted steps, each with its expected result fixed beforehand. All 1,645 came out as expected. Of them, 1,401 steps in 26 configurations are the steps of [the record published on December 22, 2026](../2026-12-22/README.md), which stands as published. The other 244 are new: one configuration (W1) and one control (K20), 122 steps each.

An outside service stamped the expectations, the code and the job at 00:54:07 UTC on December 23, 2026, before the first step. An outside service stamped the list of this record's hashes at 07:08:40 UTC, one minute after the run ended.

## Check it

```sh
cd sealed-information-every-classical-key-forged-reader-check-ml-kem-1024 && sha256sum -c --quiet SHA256SUMS && python3 compare.py && cd ..
```

It prints `1645 steps expected; 1645 came out as expected; 0 things wrong`. The record's [guide](sealed-information-every-classical-key-forged-reader-check-ml-kem-1024/GUIDE.md) gives every other check.

The record's Bitcoin timestamp proof was completed at 09:10:10 UTC on December 23, 2026. It is in [a folder beside the record](sealed-information-every-classical-key-forged-reader-check-ml-kem-1024-bitcoin-proof/README.md): a second witness of another kind, not an earlier time.
