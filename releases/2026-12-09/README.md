# December 9, 2026: every passkey forged at once, on Solana devnet

One record, two runs.

**With every passkey forged at once, the forger could take only 2.08 percent and the guardians recovered the Account.** On December 9, on Solana devnet, every passkey on a Dexter Account was treated as forged at once, and the forger signed as the Account's owner. The most it could take before the guardians locked the Account was 2.08 percent of what the Account held: the day's instant allowance and the hour's refill that had come due. It took that. 12 of its other attempts were refused, among them the withdrawal of everything else, replacing the guardians, raising the purchase budget and releasing a seller's order. Two guardians, holding a different kind of key from the owner's, locked the Account and started a recovery to a new key. The forger could not lift the lock, cancel the recovery or remove the guardians. A key with no role completed the recovery. The Account is at the same address under a new owner key, with the other 97.92 percent, and the forged passkey is refused. [Every passkey forged](every-passkey-forged/README.md)

Guardians hold a different kind of key from the owner's for a reason the run also shows: a second Account, set up as the control with its guardians on passkeys like its owner, was taken whole.

The record holds a run with a real day and a two-hour wait, and a first run of the same story in 24 minutes. It runs on the programs of the [December 6 fail-small record](../2026-12-06/fail-small/README.md).

## Check it

```sh
cd every-passkey-forged && sha256sum -c SHA256SUMS && python3 check_every_passkey_forged.py two-hour-run && python3 check_every_passkey_forged.py short-run && cd ..
```

The checker is plain Python with no dependencies. It reads every transaction of both runs and the programs from a public devnet endpoint and exits with an error if anything differs from the record.
