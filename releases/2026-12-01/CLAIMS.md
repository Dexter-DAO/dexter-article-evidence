# Claims and the records that test them

> This page is the record as of December 1, 2026. The current claims map is [December 5](../2026-12-05/CLAIMS.md), and the [December 3 release](../2026-12-03/README.md) holds the records on money that earns while committed, credit repaid from income, and the same chain backed with 1,300,000.

This page is for a reader who wants to challenge the architecture, not take it on trust. Each entry gives one claim in a form that can fail, the record that tests it, the conventional way to get the same result, and what would show the claim to be false. Every record names its source revision and carries the script that produced it, each signed transaction, the program's log and the account state before and after. The three-level record and the non-payment record can be run again with the [test harness](harness/README.md).

Environments are stated per record. "Local" means the compiled programs in a local Solana virtual machine with a synthetic token and transactions sent one after another. "Devnet" means Solana's public test network. "Mainnet" means Solana mainnet. The two mainnet records are the Vault program.

## 1. A commitment needs three things at once, and the program refuses it when any one is missing

- Claim: one transaction checks the owner's permission for the exact terms, the money behind the order, and the seller's acceptance. With one fact wrong, nothing is recorded and nothing is held.
- Record: [three-way commit](../2026-11-18/README.md), local, 1 acceptance and 23 refusals (8 permission, 5 money, 10 seller and terms); [devnet, November 19](../2026-11-19/devnet/README.md), 74 transactions, 62 accepted and 12 refused.
- Conventional alternative: a purchase order, a credit approval and an acceptance are three documents in three systems, reconciled afterwards. A card authorization checks the cardholder's limit at the issuer and records no terms.
- It would be false if: any of the 23 altered orders were accepted, or a refused order left a changed account. Each refusal in the trace is followed by a byte comparison of every account the transaction could write.

## 2. The seller's claim is funded and collects without anyone's cooperation

- Claim: once an order is accepted, what the seller earns is paid from money already reserved for it, to the address fixed in the order, by a transaction anyone may send.
- Record: [commit record](../2026-11-18/README.md): a key with no role collected the seller's 60,000 and eight altered collections were refused. [Revocation](../2026-11-18/revocation/README.md): collection of 160,000 after the buyer revoked its agent.
- Conventional alternative: escrow (a third party holds the buyer's money), a letter of credit (a bank substitutes its own promise and examines documents), or trade credit (the seller carries the risk).
- It would be false if: collection needed a signature from the buyer, the agent, the lender or Dexter, or could be sent to another address or for another amount.
- Outside the programs: the claim is paid in a token, and a token whose issuer can freeze accounts can be frozen by that issuer. A program can be changed by whoever holds its upgrade authority; on Solana devnet that is the key that deployed these programs, which Dexter holds. No transaction in any record needed Dexter's signature.

## 3. A lender backs an order from its own account, and promised money cannot be promised twice

- Claim: the capital behind an order can come from a party other than the buyer, stay in that party's own wallet until the seller earns it, and be counted once.
- Record: [shared reserve](../2026-11-18/shared-reserve/README.md): two sellers backed from one lender wallet of 150,000; the order that would overdraw it was refused; the lender could withdraw unused backing only after the seller released it. [Devnet, November 18](../2026-11-18/devnet/README.md): a lender withdrawal one unit over its free cash refused on chain.
- Conventional alternative: the lender wires money to the buyer, who then controls it; or the lender issues a guarantee and manages its own exposure off the buyer's books.
- It would be false if: one unit of a lender's cash backed two open orders, or the lender withdrew cash promised to an open order.

## 4. Authority is bounded by the owner and shared limits hold across several agents

- Claim: an owner gives an agent a permission that names sellers, terms, a per-order limit and an expiry, and one budget binds all of the owner's agents together.
- Record: [permission rules](../2026-11-18/permission-rules/README.md): 17 orders inside one standing permission accepted; orders outside it refused. [Shared reserve](../2026-11-18/shared-reserve/README.md): two agents on one budget of 150,000. [Pinned terms](../2026-11-18/pinned-terms/README.md).
- Conventional alternative: a corporate card with a limit, a procurement policy enforced by review after the fact, or a power of attorney.
- It would be false if: an order outside the permission were accepted, or two agents together committed more than the shared budget.
- Limit of the record: the transactions were sent one after another. The programs write the shared count in the same transaction that accepts the order.

## 5. Accepted commitments outlast the agent, the operator and the owner's keys

- Claim: revoking or replacing an agent, or recovering the owner's keys, stops new orders by the old key and leaves accepted orders, the money behind them and the seller's claim unchanged.
- Record: [revocation](../2026-11-18/revocation/README.md); [both sides](../2026-11-18/both-sides/README.md): two orders byte-identical across an agent change and an owner-key change; [November 6 recovery and billing records](../2026-11-06/README.md).
- Conventional alternative: obligations follow the legal entity, and operational access follows the employee or the vendor; replacing a vendor that holds the payment credential usually means reissuing it.
- It would be false if: an order record changed when the agent or owner key changed, or a revoked key could place a new order.

## 6. One principal is buyer and seller at once

- Claim: a company's single book holds what it owes on one order and what it is owed on another, with different lenders behind each.
- Record: [both sides](../2026-11-18/both-sides/README.md), local, 74 transactions, 233 recorded assertions.
- Conventional alternative: payables and receivables in the company's ledger, financed by one bank line secured on everything.
- It would be false if: the two positions could not coexist in one book, or one lender's money paid the other order's seller.

## 7. What was earned is decided by a rule the order names

- Claim: an order names who or what signs for delivery; the seller's own claim does not set the bill on such an order.
- Record: [delivery rules](../2026-11-18/delivery-rules/README.md): carrier signs 900, bill 900; buyer objects, inspector decides 600; two of three carriers. [Early settlement](../2026-11-18/early-settlement/README.md).
- Conventional alternative: inspection certificates under a letter of credit; chargebacks and disputes on cards.
- It would be false if: a report signed by a key the order did not name were admitted, or the bill exceeded the signed amount.

## 8. Independent principals compose into a chain of enterprises

- Claim: a customer buys an outcome from a prime contractor, which buys from suppliers and an integrator, which buys from further suppliers, with a separate lender behind each level; every balance reconciles and every misuse tried is refused.
- Record: [three-level enterprise](recursive-enterprise/README.md), local: 127 transactions in the base run, 177 in the stress run with 25 refused, 1,655 recorded checks.
- Conventional alternative: a general contractor with subcontracts, each financed by its own bank line or by the contractor's balance sheet, with payment flowing down the chain as each level is paid.
- It would be false if: a coordinator could redirect a supplier's payment, count money promised to it as cash, or use one level's lender for another level's order.
- What the record also shows: every level is backed in full from acceptance, so capital stacks level on level; no order knows about another order; the record lists these in its own section.

## 9. The seller is paid when the buyer does not pay

- Claim: a seller's payment does not depend on the buyer repaying anyone. The lender carries the risk of non-payment, and cannot take back money promised to a seller even when its own debtor has stopped paying.
- Record: [non-payment](non-payment/README.md), local: 105 transactions, 11 refused. The seller collected its last 600,000 after both debtors stopped paying and the lender switched its facility off.
- Conventional alternative: trade credit, where the seller is the one left unpaid; or a bank guarantee the bank can dispute.
- It would be false if: the lender's withdrawal of promised money were accepted, or the seller's collection were refused after the debtors stopped paying.
- What the record also shows: a creditor's own claim is paid by its debtor. A creditor can take payments under a standing permission until the debtor revokes it, and can refuse the debtor's next order. Every attempt by a creditor to take the money directly was refused.

## 10. Capital stays productive in its owner's hands

- Claim: an owner's dollars can move into a yield-bearing token and back inside the owner's own wallet under the owner's signature.
- Record: [mainnet earning run, July 18, 2026](../2026-11-17/README.md), the earlier Vault program.
- Conventional alternative: a sweep account at a bank or broker that holds the money.
- It would be false if: the trades moved value out of the owner's wallet or ran without the owner's signature.
- Dexter Account has productive backing: capital encumbered for an order keeps earning for its owner.
