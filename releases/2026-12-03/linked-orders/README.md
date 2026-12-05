# A $1,000,000 supply chain backed with $1,300,000 where it took $2,050,000

The [December 1 record](../../2026-12-01/recursive-enterprise/README.md) ran a supply chain three levels deep and set aside the full amount of every order: 2,050,000 of lender money behind a 1,000,000 sale. On December 3, 2026 the compiled Account programs were given the same six orders both ways. Unlinked, they were refused with 2,049,999 in the lender's wallet and admitted with 2,050,000. Linked, they were admitted with 1,300,000, and refused with one unit less.

## The same chain, linked

A customer orders an outcome worth 1,000,000 from a prime contractor. The prime orders parts from supplier A (200,000) and supplier B (150,000) and a subsystem from an integrator (400,000). The integrator orders from supplier C (180,000) and supplier D (120,000).

With separate orders, each order's full amount is set aside: 1,000,000 for the prime, 750,000 for the prime's three purchases, 300,000 for the integrator's two. That is 2,050,000.

With separate orders that is what the programs require: the unlinked chain is refused one unit under it.

A linked order ties a business's purchases to the sale that pays for them. The prime agrees that what its own sale brings in stays in the lender's wallet for as long as its suppliers could still be owed, and the same wallet pays everyone.

1. The customer's order to the prime: 1,000,000 set aside, as before.
2. Supplier A, supplier B and the integrator: nothing more. Whatever the wallet pays them is kept back from the prime's 1,000,000, so no more than 1,000,000 can leave through the prime's part of the chain.
3. Supplier C and supplier D: 180,000 and 120,000 more. They can deliver and be paid even if the integrator delivers nothing and is never paid, so their 300,000 is set aside on top.
4. Total: 1,300,000. The saving is the prime's 750,000 of purchases.

In both models of the rule every supplier is paid in full on every path, including the one where the integrator delivers nothing. A supplier earns and collects with the same two steps as before, and its payment waits on no one else in the chain.

## What ran on the compiled programs

- Unlinked: the amount the wallet must keep rose with every order, 1,000,000, 1,200,000, 1,350,000, 1,750,000, 1,930,000 and 2,050,000. With 2,049,999 held the last order was refused (`FundingCashShortfall` 6033).
- Linked: the six orders were admitted in turn. The amount the wallet must keep after each one was 1,000,000; then unchanged after A, B and the integrator; then 1,180,000 after C and 1,300,000 after D.
- With one unit less in the wallet, C's order was refused at 1,179,999 and D's at 1,299,999: `FundingCashShortfall` 6033, ClaimsCore. With exactly 1,300,000 held, the lender's withdrawal of one unit was refused with the same error.
- With a 1% seller fee and interest on every order, the wallet still keeps 1,300,000 for sellers, plus 2,100 for Dexter's share. The saving against separate orders is 752,100.
- With two lenders, one wallet holds 1,000,000 for the linked chain and a second holds 300,000 for the integrator's suppliers under ordinary orders.
- After every step, each wallet amount and each order's figures equal the row an independent model of the rule records for that step.

The link is refused wherever it could be misused, each beside an accepted case:

- A purchase by anyone other than the business that owns the sale: `LinkBuyer` 7400.
- A purchase paid from a different wallet than the sale: `LinkOneWallet` 7399.
- A transaction that shows another order's link: `LinkMarkNotOpen` 7383. A second link on one order: `LinkMarkOrder` 7395.
- Purchases beyond the limit the business's owner set: `LinkOwnerLimit` 7386.
- A seventh level: `LinkTooDeep` 7385. Six levels are accepted.
- A supplier or lender that has not agreed to the linked form: `OwnerAuthority` 6001, `LinkFacility` 7397.
- A link on an order whose seller does not own the account the order pays into: `EarmarkPayee` 7323.

## The first payments through the chain

Two traces carry the chain past admission, one without a fee and one with a 1% seller fee.

- Supplier B gives up its 150,000 order. The wallet still keeps 1,300,000, and the lender's withdrawal of one unit is refused before and after anyone refreshes the figures.
- Supplier A delivers and is paid 200,000 from the wallet (198,000 after the fee).
- The prime repays 100,000 of what the wallet paid A. The lender still cannot withdraw it.
- The prime delivers and its 1,000,000 is collected. The wallet keeps 500,000 of it back for the prime's remaining purchases and pays the prime 500,000 (490,000 after the fee).
- The prime repays the rest of A's loan. Once anyone refreshes the figures, 100,000 of the money kept back is released to the prime, and a second release is refused (`LinkNothingToRelease` 7403).

## What a linked order refuses

Three steps that an ordinary order accepts are refused on a linked order, each beside the same step accepted on an ordinary one: selling the loan (`LinkSale` 7406), writing it off (`LinkWriteOff` 7416) and closing the order early (`LinkStillOpen` 7405).

Fourteen traces: 1,731 transactions, 63 refused, 1,626 recorded checks, all passed. Owners sign with keys and, in one trace, with passkeys.

## The rule, checked two ways

That 1,300,000 is enough on every path the orders can take, whatever is delivered, collected, repaid or left to lapse and in whatever sequence, is a property of the rule. It was checked by two models written separately.

- The first model explored 2,929,551 states and 17,050,983 transitions across fourteen chain shapes, and 25,200 random sequences of 1,302,561 events, and found no state in which a wallet was short. On this chain the most that can ever leave the wallet is 1,300,000 against 1,300,000 held: the figure is exact, with nothing to spare and nothing missing.
- The second model was written from the rule's written description alone, without the first model's code. Its worst-case search uses none of the rule's own quantities: it plays only the steps that move money and takes the most that can leave. It reached 1,300,000 on this chain in all three settings, and 1,000,000 plus 300,000 with two lenders.
- The second model also built four sentences of an earlier draft literally and found each left a wallet short. Those sentences were rewritten before the program was built.

Both models are in this folder and run in plain Python.

## What this record covers

On the compiled programs this record covers admission, the chain accepted at the lower reserve and refused under it, and the first payments above.

One lender's wallet backs a linked set, and that lender finances every linked order in it. Lenders at separate levels use the two-wallet form shown above.

## The next step, designed and model-checked

When a supplier's delivery also counts as earned on the order above it, the 300,000 for C and D is no longer needed on top, and the chain is backed at 1,000,000: the size of the sale itself. With fee and interest the figure is 1,000,600. Both models check this form.

## Environment and source

- Local execution in LiteSVM with a test token and a scripted clock.
- Dexter Account commit `fb1286b9db614497a0420f901055c16f9b9da8b3`. Program hashes are in `provenance.json`.
- The traces are this release's own run: the suite and every source file exported from this commit, with compiled programs that match the commit's build receipt, run twice from clean copies with the same fourteen traces byte for byte.
- The rule's design was reviewed independently twice before it was built, and the rule was checked against two separately written models. The on-chain admission, the walk up the chain, the withholding at collection and the release were read by the independent reviewer at the preceding commit; its three findings are the refusals this commit adds. Its word on this commit: on the compiled programs the six-order chain is admitted with 1,300,000 in the lender's wallet, and the same six orders with no link are refused at 2,049,999 and admitted at 2,050,000; the review found no step at this commit that leaves the wallet holding less than the worst case of what it backs. That every supplier is then paid in the worst case is the models' result, not yet run on chain. The reviewer also rebuilt the programs from this commit's source and got the hashes these traces record: ClaimsCore `356901be9b9330b7cfb46e624ea9fef6a6ab68df32528e3de9d60766551be2ee`, PrincipalRegistry `f45a7690156d59dddf8fa5e426f1e4b0ae8a477998de44cf1103bede71549bde`, PoolIssuer `c1f19e8bf1ed8894decaa36af8f7a323bfbd96cf0aa1feedd406c976ab879607`, DeliveryRules `a72e4fecc7bfdd03e8c33dfdcd6fcbc6712ba0877c28aad714f04b093045751d`.

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_linked_orders.py .
```

`check_linked_orders.py` uses only Python's standard library. It reads the wallet's and the orders' recorded account states and the token balances from the traces, recomputes every figure on this page, and exits with an error if any figure differs. The commands that run the two models are in `MODELS.md`.
