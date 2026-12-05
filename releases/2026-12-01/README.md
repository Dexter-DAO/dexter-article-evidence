# December 1, 2026: independent principals composed into an enterprise

> This page is the record as of December 1, 2026. The current claims map is [December 5](../2026-12-05/CLAIMS.md), and the [December 3 release](../2026-12-03/README.md) holds the records on money that earns while committed, credit repaid from income, and the same chain backed with 1,300,000.

This release adds two records, a reader's guide, a claim map and the test harness that lets anyone run the records again. The first record runs the Account programs that are already public and on Solana devnet, the build of November 19, in an arrangement the earlier records did not show: a chain of independently owned principals, three levels deep, each with its own authority, its own lender and its own settlement. The second record runs one level of that chain with debtors that stop paying.

## Why this arrangement matters

A company that sells an outcome usually cannot produce all of it. It buys parts and services from others, who buy from others. Today that chain is held together in one of two ways. Either one firm owns the levels below it, or each level is financed on its own balance sheet and pays the level below when it is paid itself, so every supplier carries the risk of everyone above it.

The earlier records in this repository showed the parts one at a time: an order that commits only with the owner's permission, the money and the seller's acceptance all present; a lender backing an order from its own wallet; a seller paid by a key with no role; one company buying and selling at once; orders that survive a change of agent. This release puts them together. The questions a reader should ask are whether the parts still hold when they are composed, and what the composition costs.

## The end-to-end example

Read [recursive-enterprise/](recursive-enterprise/README.md) with these steps in mind.

1. A customer orders an outcome worth 1,000,000 from a prime contractor. The customer's owner gave its agent a permission for that seller and that amount. Lender 1 backs the order: 1,000,000 is set aside in lender 1's own wallet and stays there.
2. The prime contractor orders two parts and a subsystem from three suppliers, 750,000 in all, under its own owner's permission and budget. Lender 2 backs those orders. The prime contractor never holds the money lender 2 puts up.
3. The integrator that builds the subsystem orders from two more suppliers, backed by lender 3.
4. Suppliers deliver. Each one is paid from the wallet of the lender behind its order, by a transaction a key with no role in the order sends. No payment waits for the level above to be paid.
5. The customer pays what it owes. Each level repays its own credit, and every lender's money returns to it with interest.

In the base run every balance reconciles to the unit against a model that reads nothing from the chain: 127 transactions, none refused. The stress run changes the facts: one supplier never delivers, the integrator delivers part of its work, an inspector's report sets the customer's bill at 850,000, one agent's key is replaced and another agent is revoked. It has 177 transactions and the programs refuse 25 of them, each an attempt to do something the arrangement forbids: order above a limit, sign for another principal, use one level's lender for another level's order, count money that is promised but not held, redirect a supplier's payment, withdraw money promised to a seller. The orders the replaced and revoked agents had placed stay in force byte for byte.

Then read [non-payment/](non-payment/README.md). A buyer stops repaying and so does the credit issuer above it. The seller is still paid in full, because its money was set aside before it delivered. The lender carries the risk of non-payment, as a lender does, and what each creditor can and cannot do next is sent as real transactions: 105 in all, 11 refused.

## What the records establish

- Independently owned principals compose into a chain of buyers and sellers without one of them owning or holding the others' money.
- At every level the seller's payment is set aside in a lender's own wallet before delivery and reaches the seller without the cooperation of the buyer, the buyer's agent, the lender or Dexter.
- A coordinator cannot redirect a supplier's payment, count a payment it is owed as cash, or draw on a lender that backs another level.
- A lender cannot take back money promised to a seller, even when its own debtor has stopped paying.
- Accepted orders are unchanged when an agent's key is replaced or an agent is revoked.

## What the composition costs, and what the programs leave to the parties

These are properties of the build the record ran, stated in the record itself with the transactions that show them.

- Every order is backed in full from the moment it is accepted, and a promise from one level cannot back the next. The three-level sale of 1,000,000 kept 2,050,000 of lender money set aside. Money set aside earns nothing until it pays a seller.
- No order refers to another order. A coordinator that owes its suppliers in full while its own customer's bill comes in lower carries the difference.
- The programs enforce the seller's claim on the lender's wallet. A lender's claim on a credit issuer, and an issuer's claim on a buyer, are recorded with interest; this build does not collect them. The debtor pays, or the creditor takes payments under a standing permission until the debtor revokes it. A creditor can also refuse the debtor's next order.
- A failed seller's set-aside money returns to the lender when the order expires or the seller gives it up.
- Two things sit outside the programs. The seller is paid in a token, and a token whose issuer can freeze accounts can be frozen by that issuer. A program can be changed by whoever holds its upgrade authority; on Solana devnet that is the key that deployed these programs, which Dexter holds. No transaction in the record needed Dexter's signature.

## How this compares with conventional arrangements

- An integrated firm gets the same coordination by owning each level. Flexibility then comes with ownership, and the capital is the firm's.
- A general contractor with subcontracts pays down the chain as it is paid. Suppliers carry the contractor's credit risk and the customer's.
- Letters of credit give each supplier a bank's promise. The bank examines documents, controls the line and takes the customer relationship.
- In these records each supplier's certainty comes from money set aside in a lender's own wallet under terms no one outside the order can change. The cost is that the money is set aside in full at every level.

A reader who believes one of the claims is wrong should start from [CLAIMS.md](CLAIMS.md), which states for each claim the record that tests it and what result would show it to be false.

## Environment

The record is a local execution: the compiled programs of Dexter Account `c1e1d15` in a local Solana virtual machine (LiteSVM), a synthetic token, the clock moved by the script, transactions sent one after another. Interest rates, limits and dates are synthetic parameters. Owners sign with Ed25519 keys. DeliveryRules was not loaded. Nothing was sent to a public network. The three program binaries are byte for byte the ones on Solana devnet at the DEX addresses; they were read back from devnet on December 1, 2026.

## Files

- [recursive-enterprise/](recursive-enterprise/README.md): the three-level record. Two traces, the case index, the reconciliation record, the script, the transaction list.
- [non-payment/](non-payment/README.md): the non-payment record. One trace, the case index, the closing balances, the script.
- [harness/](harness/README.md): the test harness for the November 19 build, with the commands that run both records again and reproduce their hashes.
- [CLAIMS.md](CLAIMS.md): claims, records, conventional alternatives and what would falsify each claim, across this release and the earlier ones.

Each folder has its own `SHA256SUMS`. To check them from this folder:

```sh
for d in recursive-enterprise non-payment harness; do (cd "$d" && sha256sum -c SHA256SUMS); done
```

To run the records again, follow [harness/README.md](harness/README.md).

The program source these records ran is in [../2026-11-19/source/](../2026-11-19/source/README.md).
