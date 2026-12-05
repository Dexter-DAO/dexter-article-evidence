# December 3, 2026: capital that earns, credit repaid from income, and a chain backed with less

Published December 5, 2026. The records ran on December 3.

This release adds four records. Each one runs the compiled Account programs, states its result in dollars, and carries a checker that recomputes the figures from the recorded transactions.

## What the records show

**Money committed to an order keeps earning, and the seller is still paid in full.** A $1,000 order is backed with $400 in dollars and $600 in an earning token the owner bought at $1.10. While the order waits, the token's gain is the owner's. The order was run to payment with the token at $1.20, $1.15, $1.12, $1.113464 and $1.05. The seller received exactly $1,000 every time. At $1.20 the owner got back 33.27 tokens and $10.24 and Dexter took $5.10, 10% of the gain. At $1.05, below what the tokens cost, the program sold the whole lock for $571.26 and took the other $28.74 from the owner's other dollars. [Productive backing](productive-backing/README.md)

**A lender is repaid from the borrower's income as it arrives.** A worker buys something for $200 on credit and pledges 20% of its pay: $100 of each $500 pay period is held and moved to the lender, the debt is gone after two periods, and the third arrives whole. Another worker sells $300 of coming pay for $285 today; the financier collects $298.50 and Dexter $1.50. A store pledges half of a customer's order to a restock loan. A loan that goes past due is declared in default, collected against and cured. The borrower signs once, to make the pledge, and after that it cannot withdraw the held money or cancel the pledge. Anyone can send the transaction that pays the lender. [Repayment from income](repayment-from-income/README.md)

**A $1,000,000 supply chain is backed with $1,300,000 where it took $2,050,000.** The December 1 chain, a customer, a prime contractor, an integrator and four suppliers, set aside the full amount of all six orders. With the prime's and the integrator's purchases linked to the sales that pay for them, the same six orders were admitted with 1,300,000 set aside, and refused with one unit less. Unlinked, they were refused at 2,049,999. Two separately written models of the rule find that 1,300,000 is exactly the most that can ever leave the wallet. The next step, designed and checked by both models, backs the chain at 1,000,000: the size of the sale. [Linked orders](linked-orders/README.md)

**An Account's owner changes to a different kind of key.** A signing key was replaced by a P-256 key, a signing key by a passkey, and a passkey by a signing key. The Account's address did not change. Its balances, open orders, credit line and books were byte for byte identical across the change, and the replaced key was refused afterwards. [Owner kinds](owner-kinds/README.md)

## How these answer the December 1 record

The [December 1 release](../2026-12-01/README.md) stated what its arrangement cost on the November 19 build. This release is the work on each point.

- December 1: money set aside earned nothing until it paid a seller. Now it is held in an earning token and the gain is the owner's.
- December 1: 2,050,000 of lender money stood behind a 1,000,000 sale. Now 1,300,000 does, with 1,000,000 designed and model-checked.
- December 1: a creditor was paid by its debtor, under a permission the debtor could revoke. Now a pledge of income cannot be revoked by the debtor, the held money cannot be withdrawn, and a default is declared, collected against and cured on chain.

The seller's position is the same in every record: its payment is set aside before it delivers and reaches it without anyone's cooperation.

## Where each record ran

All four are local executions of the compiled programs in LiteSVM, with test tokens and a scripted clock. Each page names its Dexter Account commit, and each `provenance.json` gives the program hashes.

- Productive backing: commit `d52f8110`. The worked case was run again from a clean copy and reproduced its trace.
- Repayment from income: commit `61b7ec1e`. The programs were rebuilt from source for this record and matched.
- Linked orders: commit `fb1286b9`. The suite was run twice from clean copies and produced the same traces.
- Owner kinds: commit `5d479733`.

In progress: a loss sale that takes more than one piece is being extended to three further cases (the value falling again between pieces; tokens paid in kind or unused ceiling released during the sale; the market sitting between 98% and 98.59% of the published value). In each, the seller's claim stays recorded against the owner's later money.

In progress: opening the sale and write-off of a chain's top order (refused at this commit on every linked order); the mark checking the paying wallet's setting; a cancelled mark returning its order to ordinary size.

These commits are on branches of the Account repository that have not yet been joined into one build. The programs on Solana devnet are still the November 19 build, whose [source](../2026-11-19/source/README.md) is public.

## Check them

Each record folder has `SHA256SUMS` and a checker written in plain Python with no dependencies:

```sh
cd productive-backing     && sha256sum -c SHA256SUMS && python3 check_worked_case.py .   && cd ..
cd repayment-from-income  && sha256sum -c SHA256SUMS && python3 check_repayment.py .     && cd ..
cd linked-orders          && sha256sum -c SHA256SUMS && python3 check_linked_orders.py . && cd ..
cd owner-kinds            && sha256sum -c SHA256SUMS && python3 check_owner_kinds.py .   && cd ..
```

A checker reads the token balances and account records inside the traces, recomputes the figures stated on the record's page, and exits with an error if one differs. The two models behind the linked-orders rule are in that folder and run the same way.

The [claims map](CLAIMS.md) sets each claim beside its record, the conventional way to get the same result, and what would show the claim to be false. It now has thirteen claims.
