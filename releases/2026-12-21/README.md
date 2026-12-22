# December 21, 2026: every classical key on an Account forged at once, the ML-DSA-87 follow-up run

On Solana devnet, a forger holding every classical key of an Account set up for the post-quantum switch took nothing from it: 0.000000 of the 10,000 Test USD it started with. Two of its post-quantum guardians then moved it to an ML-DSA-87 owner at the same address. Other public tests, among them QoreChain's Q-Day Drill (November 18, 2026, ML-DSA-87), the Q-Day Challenge on QMS Testnet (ML-DSA-44) and the Mythos Challenge (Falcon), have given an attacker, or published, the one classical key of an account or vault that also needs a post-quantum signature. We found no other public record of an account whose only owner key was a classical key when an attacker held every classical key it had, that lost none of its assets, and that its post-quantum guardians then moved to a post-quantum owner at the same address (searched December 22, 2026; the other public tests we found are described under ["Other public tests"](every-classical-key-forged-ml-dsa-87/README.md#other-public-tests)).

[Every classical key on an Account forged at once: the ML-DSA-87 follow-up run (devnet, December 21, 2026)](every-classical-key-forged-ml-dsa-87/README.md)

On December 21, 2026, Dexter ran its post-quantum follow-up on public Solana devnet. A script held every classical key of each tested Account, except on Account 6, where it held only the owner's passkey. Every owner's and guardian's post-quantum key was an ML-DSA-87 key. The run sent 2,278 step transactions: 1,949 landed and 329 were refused, as the predictions committed before the run said. All 120 figures stated before the run were met, with none off and none left unread. Accounts 1, 4, 5, 6 and 7 lost between 2.06% and 2.81% of their custody. Accounts 2, 3 and 8, seller S2 and financier F2 were emptied, as their stated figures predicted.

An outside service stamped the predictions before the run's first step. DigiCert's RFC 3161 time-stamping service stamped the memo's line at 14:53:07 UTC and the list of every prediction file with its sha256 at 14:53:09 UTC. The memo that carries the predictions' hashes is in a devnet block whose time is 14:53:11 UTC, and the run's first refusal came 2 minutes 17 seconds after the later stamp.

## Check it

```sh
cd every-classical-key-forged-ml-dsa-87 && python3 verify_post_quantum_run.py && cd ..
```
