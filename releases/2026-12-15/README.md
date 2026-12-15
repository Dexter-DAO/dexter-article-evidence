# December 15, 2026: every classical key on an Account forged at once, on Solana devnet

One post-quantum compromise record, two attempts (Attempt 2 completed across seven hours with two-hour real waits).

**Every classical key on an Account forged at once (post-quantum devnet run, December 14-15, 2026).** On December 14 and 15, 2026, Dexter ran a seven-hour compromise experiment with two-hour real waits (`7,200` seconds) on public Solana devnet against fixed builds (`29b76ec9`). A scripted forger held classical signing capability across every classical key on each tested Account while defenders held `ML-DSA-87` owner keys and `SLH-DSA-SHA2-128s` guardian keys. Across 1,915 finalized devnet transactions (`1,633` succeeded, `282` refused), every outcome matched pre-run predictions (`62f171e2`, 38 pre-run addenda) hash-committed in the opening memo 221 seconds before launch, and every refusal matched its predicted program, error code, instruction index and source line. All 112 landed post-quantum approvals (`69` `ML-DSA-87` owner, `43` `SLH-DSA-SHA2-128s` guardian) verified off chain via `@noble/post-quantum 0.8.0` validated against NIST ACVP test vectors. Under the experiment's restricted attacker model (excluding upgrade and validator keys; pre-mainnet, unaudited devnet builds), all five protected Accounts retained `97.19%` to `97.93%` (`206.62` to `280.96` of `10,000` Test USD taken) and recovered at their fixed addresses, while both unprotected classical controls lost `100%`. [Every classical key forged, December 14-15](every-classical-key-forged/README.md)

One of 66 measured figures differed by one second against the filing block's reported timestamp (`7,199` seconds vs. `7,200` seconds); against the program's clock reading (parent block timestamp), all 83 waiting requests matured at exact `7,200` seconds. Scope boundaries, upgrade authorities and reviewer limitations are documented in the [run record](every-classical-key-forged/README.md) and post-run clarifications.

## Check it

```sh
cd every-classical-key-forged && python3 verify_post_quantum_run.py --rpc https://api.devnet.solana.com && cd ..
```

The verifier is plain Python 3 with no third-party packages. It recomputes the SHA-256 digests over all 42 pre-run files in `expectations/`, checks the hash-committed opening memo on devnet, checks every transaction count and program pin, and checks `SHA256SUMS`.
