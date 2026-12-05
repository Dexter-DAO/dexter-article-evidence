# December 5, 2026: fail-small on Solana devnet, and a supply chain whose reserves earn

Two records. The first ran on Solana's devnet with a test dollar, every step a transaction on that network. The second ran the compiled Account programs locally.

**A forged key takes $208 of $10,000, and the owner keeps the Account.** An Account holds $10,000 with an instant allowance of $200 a day. A forged copy of the owner's passkey takes the $200 and, after the allowance refills, $8 more. Its withdrawal of the other $9,800 is refused and waits as a request only the owner's guardians can approve. Two guardians lock the Account and start a recovery to a new key. The forged key tries to lift the lock, cancel the recovery, collect the $9,800, withdraw $1 and remove the guardians, and each attempt is refused on chain. The recovery completes, the Account is at the same address with $9,792, and the old passkey is refused. [Fail-small](fail-small/README.md)

No single key, even a forged one, can take more than a capped amount. The rest waits where the owner's guardians can stop it. And the owner moves to a new key without moving a single coin.

**Across a supply chain, the money held in reserve keeps earning while it waits.** Six orders across a three-level chain, $20,500 in all, were each backed in full by the buyer's own earning tokens. The 19,412.90 tokens locked behind them gained $970.65 while the orders waited; every seller was paid exactly its order in dollars; $909.50 of the gain was on tokens sold to pay the sellers, of which Dexter took $90.98, and the owners kept the rest. [Earning supply chain record](earning-supply-chain/README.md)

## Check it

```sh
cd fail-small && sha256sum -c SHA256SUMS && python3 check_fail_small.py && cd ..
cd earning-supply-chain && sha256sum -c SHA256SUMS && python3 check_supply_chain.py . && cd ..
```

Both checkers are plain Python with no dependencies. The first fetches every transaction from a public devnet RPC, confirms each landed or was refused with the named error, and recomputes the balances after every step from the transactions' own metadata. The second recomputes every figure of the supply chain from the account balances in its recorded transactions.

The [claims map](CLAIMS.md) now has fourteen claims. The [December 3 release](../2026-12-03/README.md) holds the records on capital that earns while committed, credit repaid from income, and a supply chain backed with less capital.
