# December 6, 2026: fail small, three hours on Solana devnet

One record.

**The stolen key takes 208 of 10,000 Test USD, and the owner keeps the Account.** On December 6 an Account held 10,000 Test USD with an instant allowance of 200 a day, three guardians and a two-hour wait on key changes. A stolen copy of the owner's passkey took the 200 and, an hour later, 8 of the refill. Its withdrawal of the other 9,800 was refused. Two guardians locked the Account and started a recovery to a new key, and the stolen key was then refused six times: lifting the lock, cancelling the recovery, collecting the 9,800, withdrawing 1, removing the guardians who voted, and finishing its own request to replace the owner's key. Two hours after the lock the recovery completed. The Account kept its address and 9,792 Test USD, and the old passkey is refused. 17 transactions, 9 of them refusals, each on Solana devnet and read back by the record's checker. [Fail small](fail-small/README.md)

The wait in this run was two hours: a one-hour refill, then a two-hour recovery wait. A run of the same story with a two-day wait started on the same programs on December 6 and is in progress.

The record states what a reader cannot check from the chain: one script held every key, the owner's passkey included; the three guardians are three keys of that script; Test USD is a token the run created and has no value; and one key can upgrade the four programs, whose hashes and deployment slots the record lists.

## Check it

```sh
cd fail-small && sha256sum -c SHA256SUMS && python3 check_fail_small.py two-hour-run && python3 check_fail_small.py quick-run && cd ..
```

The checker is plain Python with no dependencies. It reads every transaction and the four programs from a public devnet endpoint and exits with an error if anything differs from the record.

The [December 5 release](../2026-12-05/README.md) holds the first round of this story, in dollars and in shares, with the earning supply chain and the lender's remedy. The [claims map](../2026-12-05/CLAIMS.md) has fifteen claims; this record is under claim 14.
