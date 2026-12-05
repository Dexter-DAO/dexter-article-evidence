# Across a supply chain, the money held in reserve keeps earning while it waits

Six orders across a three-level supply chain, each backed in full by its buyer's earning tokens, are paid in full in dollars, and the tokens locked behind them earn while the orders wait.

On December 5, 2026 this ran on the compiled Account programs.

## The chain

It is the chain of the [December 1 record](../../2026-12-01/recursive-enterprise/README.md) at one hundredth of its size. A customer orders $10,000 from a prime contractor. The prime orders $2,000 and $1,500 from two suppliers and $4,000 from an integrator. The integrator orders $1,800 and $1,200 from two more suppliers. Six orders, $20,500 in all.

Each of the three buyers backs its own orders from its own earning tokens, every one of them bought at $1.10. Each order's whole reserve is held in the earning token, so all of it earns.

## What happened

- The six orders are accepted with the token's published value at $1.10. Behind them the three buyers lock 19,412.90 tokens, worth $21,354.19.
- While all six orders are open, each buyer tries to withdraw one hundredth of a token more than it has free, and is refused (`FundingCashShortfall` 6033); it then withdraws exactly what is free.
- The published value rises to $1.15. The locked tokens are now worth $970.65 more.
- The sellers deliver. For each order, anyone sends the sale that pays it: one trade through the Orca Whirlpool program, sized by the program. A collection sent before that sale is refused (`BackingTokenPart` 7370).
- Every seller is paid exactly its order in dollars: $10,000.00, $2,000.00, $1,500.00, $4,000.00, $1,800.00 and $1,200.00.

The prime is paid its $10,000 before it pays its own three sellers, and the integrator its $4,000 before it pays its two.

## Where the $970.65 went

- $909.50 is the gain on the 18,189.92 tokens the sales sold to pay the sellers. Dexter takes 79.11 tokens of it, worth $90.98: 10% of the gain, rounded up to a whole unit once per lock. The owners keep the other $818.52.
- $61.15 is the gain on the 1,222.98 tokens that were never needed and went back to their owners. The owners keep all of it.

The market paid $20,848.96 for the tokens sold, against a least of $20,500.08 the program would accept. Each seller received its order and each owner the rest.

## Order by order

Tokens locked, tokens sold, dollars paid to the seller, Dexter's share in tokens, tokens back to the owner:

- Customer to prime: 9,469.70 locked; 8,873.12 sold; $10,000.00 paid; 38.58 to Dexter; 596.58 back.
- Prime to supplier A: 1,893.94 locked; 1,774.63 sold; $2,000.00 paid; 7.72 to Dexter; 119.31 back.
- Prime to supplier B: 1,420.46 locked; 1,330.97 sold; $1,500.00 paid; 5.79 to Dexter; 89.49 back.
- Prime to integrator: 3,787.88 locked; 3,549.25 sold; $4,000.00 paid; 15.44 to Dexter; 238.63 back.
- Integrator to supplier C: 1,704.55 locked; 1,597.17 sold; $1,800.00 paid; 6.95 to Dexter; 107.38 back.
- Integrator to supplier D: 1,136.37 locked; 1,064.78 sold; $1,200.00 paid; 4.63 to Dexter; 71.59 back.

Dexter's share is taken from each owner's free tokens beside the sale.

## Counts

One trace: 206 transactions, 11 refused, 841 recorded checks, all passed. One of the three buyers is owned by a passkey. After every transaction from the first order to the last collection, each of the six token and dollar accounts' own balance check held. `case-index.json` names every transaction with its outcome.

## Environment and source

- Local execution in LiteSVM.
- The earning token and the dollar are test tokens, and the token's value is set by the test in an account in Chainlink's feed layout at a test address in the local ledger. The trace declares each of the three times it does so, and the checker confirms the value never changes without a declared write. The market is the Orca Whirlpool program at the recorded Orca configuration, holding test liquidity.
- Dexter Account commit `90bff44c`; the full hash and the program hashes are in `provenance.json`.
- The suite was run again from a clean copy at this commit and reproduced its trace.
- The productive-backing code in this build is the code of the [December 3 record](../../2026-12-03/productive-backing/README.md), which the independent reviewer read and rebuilt.

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_supply_chain.py .
```

`check_supply_chain.py` uses only Python's standard library. It recomputes every figure on this page from the account balances recorded before and after each transaction, confirms that nothing is lost in any order or across the chain, traces the $970.65 to the tokens sold and the tokens returned, confirms every setting of the token's value is declared, and exits with an error if any figure differs.
