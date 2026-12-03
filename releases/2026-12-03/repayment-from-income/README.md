# A lender is repaid from the borrower's income as it arrives

A borrower pledges part of what an order will pay it, or sells that part outright for cash today. From then on the program holds that share of each payment the moment it lands, and anyone can send the transaction that moves it to the lender. The borrower signs once, when it makes the pledge. It signs nothing when the money arrives, and it cannot withdraw the held share, cancel the pledge or release it.

On December 3, 2026 this ran on the compiled Account programs in five cases, with every figure below read back from token balances.

## The five cases

**A worker's pay, pledged to a $200 purchase.** A worker buys something for $200 on credit and pledges 20% of its pay. Each $500 pay period lands, $100 of it is held, and the worker's attempt to withdraw $400.01 is refused; $400 is accepted. An outside key moves each $100 to the lender. After two periods the lender has its $200 and the debt is zero. The third $500 arrives whole. The worker withdrew $1,300 of $1,500 and the lender received $200.

**Cash against pay.** A worker offers $300 of its coming pay for $285 today. A financier buys it: $285 leaves the financier's own account and the worker withdraws it at once. When the pay arrives, the first $200 bill is held in full and paid to the financier, then $100 of the next $150 bill. The financier received $298.50 and Dexter $1.50, which is 10% of the financier's $15 gain. The worker received $285 up front and the $50 that lay outside what it sold.

**A store's order, pledged to a restock loan.** A store borrows $1,000 to restock and pledges half of the first $1,200 a customer's $1,500 order will pay, up to $600. A $500 bill lands: $250 is held, $250.01 cannot be withdrawn, and the lender is paid $250. A $900 bill lands: $350 is held and paid. The pledge has paid its $600 and closes. The store kept $800 as it came in. The $400 of the loan above the pledge is owed by the store in the ordinary way.

**A pledged loan that goes into default and is cured.** A store's secured loan of $1,000 passes its due date and grace period. The lender declares the default; declaring one second early is refused. An outside key then collects $510 held in the store's own wallet for this loan, the store's pledged order pays in $396, and a second collection takes the last $57 held: $963.00 moved to the loan without the store signing anything. The store pays the final $49.33 itself and the default is cured in the same transaction. The loan was paid $1,012.33, its $1,000 and $12.33 of interest; the lender received $1,011.10 and Dexter $1.23. A second loan on the same wallet was untouched throughout, then repaid from its own pledged order.

**A write-off.** A lender writes off one $600 delivery of a $1,000 loan: $600 of principal, $7.50 of interest and $4.50 of unused interest allowance, $612 in all. The amount held against the store's income falls by exactly $612, from $1,020 to $408, and the store withdraws the $612 that freed. The store's own attempt to write off its debt is refused. The remaining delivery is then repaid $405.13 from pledged income.

## Who signs

- Making a pledge or offering income for sale: the borrower's owner, once.
- Buying offered income: the financier's owner. The price comes from the financier's own account.
- Moving held income to the lender or the financier, collecting after a declared default, curing a default once nothing is owed, closing a finished pledge: anyone. In every case these were sent by an outside key that pays only the network fee.
- Declaring a default and writing off: the lender's owner.

## What the borrower cannot do

Each of these was sent and refused by ClaimsCore, and the accounts recorded around the transaction were unchanged afterwards.

- Withdraw one unit of the held share: `EarmarkHold` 7333.
- Withdraw one cent of the cash held in its wallet for a secured loan: `FundingCashShortfall` 6033.
- Cancel a pledge once it is locked to the loan: `EarmarkState` 7330.
- Release a pledge as the debtor: `EarmarkHolder` 7344. Only the holder releases.
- Lower the pledged order's bill by a correction without the holder's consent: `EarmarkConsent` 7345.
- Write off its own debt: `DefaultCreditor` 6905.

And on the lender's side: declaring a default before the grace period ends is refused (`NotYetDeclarable` 6903), collecting after a cure is refused (`DefaultNotOpen` 6901), and curing while money is owed is refused (`StillOwed` 6904).

## What this changes from the December 1 record

The [December 1 non-payment record](../../2026-12-01/non-payment/README.md) ran the November 19 build, where a creditor could take payments only under a permission the debtor could revoke, the debtor could withdraw the money behind it, and no record marked a debtor as late. On this build:

- A locked pledge cannot be revoked by the debtor.
- Held income and held wallet cash cannot be withdrawn by the debtor.
- Anyone can move the held money to the creditor.
- A default is declared on chain after the due date and grace, collected against, cured or written off.

The lender still decides how much to lend against how much pledged income. In the store case it lent $1,000 against a $600 pledge and holds an ordinary claim for the rest.

## Counts

Eleven traces from three suites: 1,888 transactions, 111 refused, 6,567 recorded checks, all passed. `case-index.json` names every transaction with its outcome.

## Environment and source

- Local execution in LiteSVM with a test token and a scripted clock. Interest in the first three cases rounds to zero because each case lasts seconds.
- Dexter Account commit `61b7ec1e1f5a5c03ef250c3f9cb81bf819fd8b1c`. Program hashes: ClaimsCore `07a4624e…af3d`, PrincipalRegistry `8972490e…bcdb`, PoolIssuer `c1f19e8b…9607`, DeliveryRules `a72e4fec…751d`; full hashes are in `provenance.json`.
- The programs were rebuilt from that commit's source for this record and all four hashes equal the builder's. The suites were then run again from a clean copy and reproduced the traces of all five cases.
- An independent review rebuilt the programs at this same commit, matched all four hashes, and confirmed the repayment arithmetic and the write-off.

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_repayment.py .
```

`check_repayment.py` uses only Python's standard library. It recomputes every figure on this page from the token balances recorded in the traces, prints the signers of each transaction that moved money to a lender, and exits with an error if any figure differs.
