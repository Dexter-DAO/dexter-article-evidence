# December 22, 2026: critical information sealed against an attacker who holds every classical key

[Critical information sealed against an attacker who holds every classical key](sealed-information-every-classical-key-forged-ml-kem-1024/FIRST-SCREEN.md)

The run recorded here was made on December 22, 2026 (13:15 to 15:21 UTC), on one machine, off any blockchain, on synthetic content: 26 configurations, 1,401 scripted steps, each with its expected result fixed beforehand. All 1,401 came out as expected.

An outside service stamped the expectations, the code and the job at 11:15:55 UTC on December 22, 2026, before the first step. An outside service stamped the list of this record's hashes at 15:23:37 UTC, two minutes after the run ended.

## Check it

```sh
cd sealed-information-every-classical-key-forged-ml-kem-1024 && sha256sum -c --quiet SHA256SUMS && python3 compare.py && cd ..
```

It prints `1401 steps expected; 1401 came out as expected; 0 things wrong`. The record's [guide](sealed-information-every-classical-key-forged-ml-kem-1024/GUIDE.md) gives every other check.
