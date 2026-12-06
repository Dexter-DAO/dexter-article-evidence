# December 5, 2026: fail-small on Solana devnet, a supply chain whose reserves earn, and the lender's remedy

Three records. The first ran on Solana's devnet with a test token, Test USD, every step a transaction on that network. The second and third ran the compiled Account programs locally.

**A forged key takes 208 of 10,000 Test USD, and the owner keeps the Account.** An Account holds 10,000 Test USD with an instant allowance of 200 a day. A forged copy of the owner's passkey takes the 200 and, after the allowance refills, 8 more. Its withdrawal of the other 9,800 is refused and waits as a request only the owner's guardians can approve. Two guardians lock the Account and start a recovery to a new key. The forged key tries to lift the lock, cancel the recovery, collect the 9,800, withdraw 1 and remove the guardians, and each attempt is refused on chain. Its own request to replace the owner's key comes due and is refused. The recovery completes, two guardians lift the lock, the Account is at the same address with 9,792, and the old passkey is refused. The same story ran with 1,000 shares of a test share token: 21 were taken and the Account kept 979. [Fail-small](fail-small/README.md)

No single key, even a forged one, can take more than a capped amount. The rest waits where the owner's guardians can stop it. And the owner moves to a new key without moving a single coin.

**Across a supply chain, the money held in reserve keeps earning while it waits.** Six orders across a three-level chain, $20,500 in all, were each backed in full by the buyer's own earning tokens. The 19,412.90 tokens locked behind them gained $970.65 while the orders waited; every seller was paid exactly its order in dollars; $909.50 of the gain was on tokens sold to pay the sellers, of which Dexter took $90.98, and the owners kept the rest. [Earning supply chain record](earning-supply-chain/README.md)

**A lender collects from a borrower that has the money and stops paying.** A borrower held 1,230,000, owed 903,287 on a credit line secured in full by its own wallet, and stopped paying. It could not withdraw one unit of the 903,287 held. One second after the 7 days of grace had run, the lender declared the default and collected all 903,287 with only its own key; the borrower kept the 326,713 above its debt. It is the borrower of the December 1 non-payment record, where no creditor could collect. [Lender's remedy record](lender-remedy/README.md)

## Check it

```sh
cd fail-small && sha256sum -c SHA256SUMS && python3 check_fail_small.py && cd ..
cd earning-supply-chain && sha256sum -c SHA256SUMS && python3 check_supply_chain.py . && cd ..
cd lender-remedy && sha256sum -c SHA256SUMS && python3 check_lender_remedy.py . && cd ..
```

All three checkers are plain Python with no dependencies. The first fetches every transaction from a public devnet RPC, confirms each landed or was refused with the named error, and recomputes the balances after every step from the transactions' own metadata. The second and third recompute every figure of their records from the account balances in the recorded transactions.

The [December 6 release](../2026-12-06/README.md) runs the fail-small story over three hours on the next build of the programs. The [claims map](CLAIMS.md) now has fifteen claims. The [December 3 release](../2026-12-03/README.md) holds the records on capital that earns while committed, credit repaid from income, and a supply chain backed with less capital.
