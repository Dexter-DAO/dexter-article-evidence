# Claims and the records that test them

This page is for a reader who wants to challenge the architecture, not take it on trust. Each entry gives one claim in a form that can fail, the record that tests it, the conventional way to get the same result, and what would show the claim to be false. Every record names its source revision and carries each signed transaction, the program's log and the account state before and after. The three-level record and the non-payment record can be run again with the [test harness](../2026-12-01/harness/README.md). Each December 3 record carries a checker that recomputes its figures from the recorded transactions, and the December 5 and December 6 fail-small records' checkers read their transactions back from Solana devnet.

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

- Claim: a customer buys an outcome from a prime contractor, which buys from suppliers and an integrator, which buys from further suppliers; every balance reconciles and every misuse tried is refused.
- Record: [three-level enterprise](../2026-12-01/recursive-enterprise/README.md), local: 127 transactions in the base run, 177 in the stress run with 25 refused, 1,655 recorded checks.
- Conventional alternative: a general contractor with subcontracts, each financed by its own bank line or by the contractor's balance sheet, with payment flowing down the chain as each level is paid.
- It would be false if: a coordinator could redirect a supplier's payment, count money promised to it as cash, or use one level's lender for another level's order.
- What the record also shows: with separate orders every level is backed in full, 2,050,000 for a 1,000,000 sale. Claim 12 is the same chain backed with 1,300,000; it also identifies the 1,000,000 bound-earning model.

## 9. The seller is paid when the buyer does not pay

- Claim: a seller's payment does not depend on the buyer repaying anyone. The lender carries the risk of non-payment, and cannot take back money promised to a seller even when its own debtor has stopped paying.
- Record: [non-payment](../2026-12-01/non-payment/README.md), local: 105 transactions, 11 refused. The seller collected its last 600,000 after both debtors stopped paying and the lender switched its facility off.
- Conventional alternative: trade credit, where the seller is the one left unpaid; or a bank guarantee the bank can dispute.
- It would be false if: the lender's withdrawal of promised money were accepted, or the seller's collection were refused after the debtors stopped paying.
- What the record also shows: on the November 19 build a creditor's own claim was paid by its debtor. Claim 11 is the build where a lender is repaid from the borrower's income without the borrower's cooperation.

## 10. Money committed to an order keeps earning for its owner

- Claim: money set aside for an order is held in an earning token in its owner's account. The gain while the order waits belongs to the owner, the seller is paid in full in dollars whether the token rose or fell, and Dexter takes 10% of the gain.
- Record: [productive backing](../2026-12-03/productive-backing/README.md), local: a $1,000 order with $600 in tokens bought at $1.10, paid at token values of $1.20, $1.15, $1.12, $1.113464 and $1.05. The seller received exactly $1,000 at every value; at $1.05 the owner's other dollars supplied $28.74. Eight traces, 2,176 transactions, 207 refused. Across a supply chain: [six orders, each backed in full by its buyer's earning tokens](earning-supply-chain/README.md), 19,412.90 tokens that gained $970.65 while the orders waited, every seller paid exactly its order. Yield from a live asset under an owner's passkey: [mainnet earning run, July 18, 2026](../2026-11-17/README.md).
- Conventional alternative: a reserve account or escrow that pays its holder little or nothing while it waits; or a bank that earns on the float itself.
- It would be false if: the seller received less than $1,000 at any value, the owner could move tokens locked for an order, or the gain went to anyone but the owner and Dexter's 10%.

## 11. A lender is repaid from the borrower's income as it arrives

- Claim: a borrower pledges or sells part of what an order will pay it. The program holds that share of each payment as it lands and anyone can move it to the lender. The borrower signs once and cannot withdraw the held share, cancel the pledge or release it.
- Record: [repayment from income](../2026-12-03/repayment-from-income/README.md), local: a worker's pay pledged 20% to a $200 purchase, repaid after two pay periods; $300 of pay sold for $285 today; a store's order pledged to a restock loan; a loan that defaults, is collected against and cured; a write-off. Eleven traces, 1,888 transactions, 111 refused.
- Conventional alternative: payroll deduction through an employer, invoice factoring through a factor that takes over the customer relationship, or a lockbox account at the lender's bank.
- It would be false if: the borrower could withdraw held income, a locked pledge could be cancelled by the borrower, or moving held income to the lender needed the borrower's signature.

## 12. A supply chain is backed with less capital than its orders add up to

- Claim: when a business's purchases are linked to the sale that pays for them, the lender's wallet sets aside 1,300,000 for the chain of claim 8, where the same orders unlinked need 2,050,000, and no seller's claim is weaker for it: in two separately written models of the rule every seller is paid in full on every path.
- Record: [linked orders](../2026-12-03/linked-orders/README.md), local: the six orders admitted on the compiled programs at 1,300,000 and refused one unit under it at both places it can fail; unlinked, refused at 2,049,999 and admitted at 2,050,000; the first payments through the chain; fourteen traces, 1,731 transactions, 63 refused. Two separately written models of the rule find the most that can leave the wallet is exactly 1,300,000.
- Conventional alternative: each level borrows against its own balance sheet, or one firm owns every level and finances the whole.
- It would be false if: the chain were admitted with less than 1,300,000 held, or either model found a sequence of deliveries and payments that leaves the wallet short.
- Scope of the record: admission and the first payments on the compiled programs; payment through to the end of a linked chain is covered by the models.
- Next step (model only): when a supplier's delivery also counts as earned on the order above it, the [bound-earning form](../2026-12-03/linked-orders/README.md#the-next-step-designed-and-model-checked) reduces the modeled reserve to 1,000,000, or 1,000,600 with fee and interest. The [model guide](../2026-12-03/linked-orders/MODELS.md) identifies the reproduction jobs. This is a narrower earning rule and is not a compiled-program result or a universal capital requirement.

## 13. An Account's owner can change to a different kind of key

- Claim: the owner replaces its key with another kind of key. The Account's address, money, open orders, credit and books stay in place, and the replaced key can no longer act.
- Record: [owner kinds](../2026-12-03/owner-kinds/README.md), local: a signing key to a P-256 key, a signing key to a passkey, and a passkey to a signing key; up to 106 other accounts byte for byte identical across a change, two open orders among them. Two traces, 240 transactions, 49 refused.
- Conventional alternative: a new wallet at a new address, with every balance moved and every agreement re-signed.
- It would be false if: the Account's address or identity changed, any balance or order changed across the change, or the replaced key could still act.

## 14. A key that is stolen or forged takes a capped amount, and the owner keeps the Account

- Claim: no single key, even a forged one, can take more than a capped amount; the rest waits where the owner's guardians can stop it; and the owner moves to a new key without moving a single coin.
- Record: [fail-small](fail-small/README.md), Solana devnet: an Account holding 10,000 Test USD with a 200-a-day instant allowance. The forged key took 200 and, after the refill, 8. Its 9,800 withdrawal was refused; two guardians locked the Account and started a recovery; six further attempts by the forged key were refused, the last its own request to replace the owner's key; the recovery completed to a new key and two guardians lifted the lock. The Account kept its address and 9,792. Eighteen transactions, nine of them refusals, each on chain. The same story with 1,000 shares of a test share token: 21 taken, 979 kept.
- Record, December 21: [Every classical key on an Account forged at once: the ML-DSA-87 follow-up run (devnet, December 21, 2026)](../2026-12-21/every-classical-key-forged-ml-dsa-87/README.md). On public Solana devnet a scripted forger held every classical key of each tested Account, or on Account 6 the owner's passkey alone, and no post-quantum key of any Account; every owner and guardian post-quantum key was ML-DSA-87. The Account prepared for the post-quantum switch lost 0 of 10,000 Test USD, and two of its ML-DSA-87 guardians recovered it to a new ML-DSA-87 owner at the same address. On Accounts 1, 4, 5, 6 and 7 what the forger drew stayed within the bound the record computes for it: 2.06% to 2.81% of each Account's 10,000 Test USD. All 2,278 step transactions came out as the predictions said, 1,949 landing and 329 refused, and all 120 figures stated before the run were met. DigiCert stamped those predictions before the run's first step, and a Python script in the record re-checks it offline.
- Record, December 14-15: [every classical key on an Account forged at once](../2026-12-15/every-classical-key-forged/README.md), seven-hour post-quantum Solana devnet run with two-hour real waits (1,915 transactions, 1,633 succeeded, 282 refused; 112 landed post-quantum approvals verified off chain against NIST ACVP vectors; all five protected Accounts kept 97.19% to 97.93% and recovered at fixed addresses while both unprotected controls lost 100%, under the restricted attacker model excluding upgrade and validator keys).
- Record, December 9: [every passkey forged at once](../2026-12-09/every-passkey-forged/README.md), two runs on Solana devnet: every passkey on a Dexter Account was treated as forged at once, and the forger signed as the Account's owner. It took 2.08 percent, the day's instant allowance and the hour's refill that had come due, and 12 of its other attempts were refused, among them the withdrawal of everything else, replacing the guardians, raising the purchase budget and releasing a seller's order. Two guardians holding a different kind of key from the owner's locked the Account and started a recovery; the forger could not lift the lock, cancel the recovery or remove the guardians, and a key with no role completed the recovery, leaving the Account at the same address with the other 97.92 percent. A second Account, set up as the control with its guardians on passkeys like its owner, was taken whole. The seller was owed 20,000 Test USD across the two Accounts and was paid all 20,000, on the Account the forger took as on the one the guardians recovered, from the issuer's escrow that backed the orders. A 24-minute run with two-minute waits gave the same result.
- Record, December 6: [fail small, three hours on Solana devnet](../2026-12-06/fail-small/README.md), on the next build of the programs with a two-hour wait: the stolen key took 200 Test USD of 10,000 and, an hour later, 8 of the refill. Its 9,800 withdrawal was refused; two guardians locked the Account and started a recovery; the stolen key was refused when it tried to lift the lock, cancel the recovery, collect the 9,800, withdraw 1, remove the guardians who voted and finish replacing the owner's key; the recovery completed two hours after the lock. The Account kept its address and 9,792 Test USD. Seventeen transactions, nine of them refusals, each on chain.
- Conventional alternative: a key that controls everything it touches until it is rotated, with the money moved to a new wallet afterwards if there is still money to move.
- It would be false if: the forged key took more than the allowance and its refill, lifted the guardians' lock, stopped the recovery, or still acted after it; or the Account's address or balance changed in the recovery.

## 15. A lender collects what it is owed from a borrower that has the money and stops paying

- Claim: a lender collects what it is owed from a borrower that has the money and stops paying, with only its own key, and the borrower keeps everything above its debt.
- Record: [lender's remedy](lender-remedy/README.md), local: a borrower holding 1,230,000 and owing 903,287 on a line secured in full by its own wallet, the security posted when the loan is made. It could not withdraw one unit of the 903,287 held; after 30 days to pay and 7 days of grace the lender declared the default and collected all 903,287 alone; the borrower kept 326,713. On a line secured at half the lender collected 451,644. Four traces, 326 transactions, 17 refused. The same borrower on the November 19 build: [non-payment](../2026-12-01/non-payment/README.md).
- Conventional alternative: a lien on a bank account that the bank controls, a court judgment and a levy, or collateral moved into the lender's custody.
- It would be false if: the borrower withdrew any of the held money, the lender could declare before the grace had run or take more than is owed, or the collection needed the borrower's signature.
- Scope of the record: the lender collects what the line's security holds. On an unsecured line the collection takes nothing.

