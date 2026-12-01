# A three-level enterprise on the Account programs

Run on November 30, 2026 (ET), on a local Solana virtual machine, on the Account programs at Dexter Account `c1e1d15` (the build that runs on Solana devnet), with a synthetic token. Interest rates, limits and dates are synthetic parameters chosen for the test, not Dexter's pricing. 127 transactions in the base run, 177 in the stress run, 25 of them refused on purpose.

The arrangement composes on the programs as they stand. A customer bought an outcome from a prime contractor, the prime bought from two suppliers and an integrator, the integrator bought from two more suppliers, and three separate lenders backed the three levels. Every balance came out to the unit against a model in the script that reads nothing from the chain, and every misuse the script attempts was sent and refused. The run also shows seven limits of the programs as they stand, listed at the end.

Every transaction in order is in [TRACE.md](TRACE.md).

## Base run: everything delivered, everything reconciled

Orders were accepted on day 0. Suppliers C and D delivered on day 10, the integrator and suppliers A and B on day 20, the prime on day 30, and the customer paid on day 45. The customer paid 1,004,931: the price of 1,000,000 plus 15 days of interest. Neither coordinator ever held the money its own lender put up for its purchases: lender wallets paid sellers directly, and the transfers recorded in the transactions show no payment from any lender's wallet to the buyer at its level. All six orders, their holds and their records closed, and every book ended with nothing open.

Tokens held by each principal: before, change, after.

- Customer: 1,030,000, -1,004,931, 25,069
- Prime contractor: 0, +247,535, 247,535
- Integrator: 0, +99,015, 99,015
- Supplier A: 0, +200,000, 200,000
- Supplier B: 0, +150,000, 150,000
- Supplier C: 0, +180,000, 180,000
- Supplier D: 0, +120,000, 120,000
- Credit issuer 1: 0, +1,151, 1,151
- Credit issuer 2: 0, +577, 577
- Credit issuer 3: 0, +230, 230
- Lender 1: 1,000,000, +2,959, 1,002,959
- Lender 2: 750,000, +1,479, 751,479
- Lender 3: 300,000, +592, 300,592
- Protocol: 0, +1,393, 1,393

Interest each buyer paid its credit issuer, by order, before the protocol's 10%: outcome 4,931, part-a 657, part-b 493, subsystem 1,315, part-c 591, part-d 394.
Interest each issuer paid its lender, before the protocol's 10%: Lender 1 3,287, Lender 2 1,643, Lender 3 657.

## What it cost in capital

The three lenders put up 2,050,000 to carry a 1,000,000 sale built on 650,000 of supplier work, because every level is backed in full by cash held from day 0. A lender earns interest only from the day its wallet pays a seller. Counted in unit-days, 65% of the lenders' capital in the base run sat promised and unpaid, earning nothing, counted until each lender was repaid (48,000,000 unit-days against 25,500,000 lent out). Together the lenders earned 5,030.

## Stress run: a failed supplier, partial deliveries, agents replaced and revoked

Same cast and prices. Supplier D never delivered. The integrator delivered 270,000 of 400,000 and gave up the rest. The customer's order used the evidence order type: an inspector's signed report set the bill at 850,000 of 1,000,000 although the prime claimed all of it. The integrator replaced its agent's key on day 5 and the prime revoked its agent on day 15; every order those agents had placed stayed in force, the work delivered on them was collected and repaid, and the order and credit records were byte-identical across both changes. The customer paid 854,191. Supplier D was paid nothing, and the 120,000 held for it went back to lender 3 after the order expired on day 60.

Tokens held by each principal: before, change, after.

- Customer: 1,030,000, -854,191, 175,809
- Prime contractor: 0, +226,960, 226,960
- Integrator: 0, +89,409, 89,409
- Supplier A: 0, +200,000, 200,000
- Supplier B: 0, +151,000, 151,000
- Supplier C: 0, +180,000, 180,000
- Supplier D: 0, 0, 0
- Credit issuer 1: 0, +978, 978
- Credit issuer 2: 0, +477, 477
- Credit issuer 3: 0, +138, 138
- Lender 1: 1,000,000, +2,515, 1,002,515
- Lender 2: 800,000, +1,225, 801,225
- Lender 3: 300,000, +355, 300,355
- Protocol: 0, +1,134, 1,134

Interest each buyer paid its credit issuer, by order, before the protocol's 10%: outcome 4,191, part-a 657, part-b 493, subsystem 887, part-c 591, part-d 0, spare-part 3.
Interest each issuer paid its lender, before the protocol's 10%: Lender 1 2,794, Lender 2 1,361, Lender 3 394.

## Fourteen principals, four kinds of relationship

Production (seller to buyer, maximum): Prime contractor to Customer, 'outcome', 1,000,000; Supplier A to Prime contractor, 'part-a', 200,000; Supplier B to Prime contractor, 'part-b', 150,000; Integrator to Prime contractor, 'subsystem', 400,000; Supplier C to Integrator, 'part-c', 180,000; Supplier D to Integrator, 'part-d', 120,000.

Authority (what each owner allowed its agent): Customer: budget 1,020,000, agent up to 1,020,000 an order from Prime contractor until day 60; Prime contractor: budget 765,000, agent up to 408,000 an order from Integrator, Supplier A, Supplier B until day 60; Integrator: budget 306,000, agent up to 183,600 an order from Supplier C, Supplier D until day 60.

Financing (lender, issuer, buyer): Lender 1 backs Credit issuer 1 up to 1,000,000 at 8%, which gives Customer a credit line of 1,020,000 at 12%; Lender 2 backs Credit issuer 2 up to 750,000 at 8%, which gives Prime contractor a credit line of 765,000 at 12%; Lender 3 backs Credit issuer 3 up to 300,000 at 8%, which gives Integrator a credit line of 306,000 at 12%.

Settlement, base run (tokens that moved between principals): Customer to Credit issuer 1 1,004,438; Customer to Protocol 493; Integrator to Credit issuer 3 300,887; Integrator to Protocol 98; Credit issuer 1 to Lender 1 1,002,959; Credit issuer 1 to Protocol 328; Credit issuer 2 to Lender 2 751,479; Credit issuer 2 to Protocol 164; Credit issuer 3 to Lender 3 300,592; Credit issuer 3 to Protocol 65; Lender 1 to Prime contractor 1,000,000; Lender 2 to Integrator 400,000; Lender 2 to Supplier A 200,000; Lender 2 to Supplier B 150,000; Lender 3 to Supplier C 180,000; Lender 3 to Supplier D 120,000; Prime contractor to Credit issuer 2 752,220; Prime contractor to Protocol 245.

Settlement, stress run (tokens that moved between principals): Customer to Credit issuer 1 853,772; Customer to Protocol 419; Integrator to Credit issuer 3 180,532; Integrator to Protocol 59; Credit issuer 1 to Lender 1 852,515; Credit issuer 1 to Protocol 279; Credit issuer 2 to Lender 2 622,225; Credit issuer 2 to Protocol 136; Credit issuer 3 to Lender 3 180,355; Credit issuer 3 to Protocol 39; Lender 1 to Prime contractor 850,000; Lender 2 to Integrator 270,000; Lender 2 to Supplier A 200,000; Lender 2 to Supplier B 151,000; Lender 3 to Supplier C 180,000; Prime contractor to Credit issuer 2 622,838; Prime contractor to Protocol 202.

## What was tried and refused

Each refusal below is a signed transaction the programs rejected. For each one the run checked the error, the program that raised it, and that every account the transaction could write, except the fee payer's, was byte-identical afterwards. Where a refusal has an accepted neighbour, the neighbour is listed after it. Pledging a claim is not something the programs refuse, because it cannot be expressed: no instruction accepts a claim as backing. The two attempts under that heading name another level's wallet and count cash that is not held. After every accepted transaction in both runs (363 checks: one for each lender on each accepted transaction once that lender's wallet exists; the script counts them and keeps no row per check) the script confirmed that each lender's tokens covered its promises and that its promises equalled its open orders, counted one by one.

- [authority] authority refused: the prime's agent orders 'subsystem' at 400,001; with its interest room that is one unit above the agent's per-order limit of 408,000. REFUSED, PerOperationLimit 6011 (principal_registry)
- [authority] authority refused: the integrator's agent signs the prime's 'subsystem' order in the prime agent's place. REFUSED, CredentialKey 6005 (principal_registry)
- [authority] authority refused: the prime's agent orders 10,000 from supplier C, a registered seller its permission does not name; supplier C signs. REFUSED, IntentMismatch 6010 (principal_registry)
- [authority] authority refused: the prime's agent orders 'subsystem' (400,000 plus 8,000 interest room) when the owner's budget has 407,999 left. REFUSED, BudgetExhausted 6012 (principal_registry)
- [redirect] redirect refused: the prime's agent names lender 1's facility and wallet, which back the customer's order, as the backing for its own 'subsystem' purchase; the prime has no credit line on that facility. REFUSED, FundingFacility 6025 (claims_core)
- [double pledge] double pledge refused: the integrator's agent orders 'part-d' at 120,001 when lender 3's wallet has 120,000 not already promised. REFUSED, FundingCashShortfall 6033 (claims_core)
- [rehypothecation] rehypothecation refused: the integrator's agent names lender 2's wallet, where 400,000 is promised to the integrator, as the cash behind its own 'part-d' order on lender 3's facility; an order can name only the wallet its facility is bound to. REFUSED, FundingFacility 6025 (claims_core)
- [double pledge] double pledge refused: the integrator's agent orders 5,000 from supplier C on lender 3's second facility; the facility has room, the wallet behind it is already fully promised. REFUSED, FundingCashShortfall 6033 (claims_core)
- [rehypothecation] rehypothecation refused: the integrator's owner opens a lending custody and counts the 400,000 the prime's order may pay it as cash; the custody's token account is empty. REFUSED, FundingCashShortfall 6033 (claims_core)
- [rehypothecation] ACCEPTED: the same custody opened with the cash it actually holds, 0. ACCEPTED
- [redirect] redirect refused: collection of supplier C's 180,000 with the payee swapped to the integrator's own token account. REFUSED, FundingTokenRouting 6035 (claims_core)
- [redirect] redirect refused: collection of 180,001 when supplier C earned 180,000. REFUSED, FundingTerms 6031 (claims_core)
- [redirect] redirect refused: collection of 1 unit against supplier D's order using supplier C's delivery record; supplier D has delivered nothing. REFUSED, FundingRun 6028 (claims_core)
- [failed delivery] failed delivery, before expiry refused: an outside key releases the 120,000 held for supplier D's order, which supplier D has not delivered and has not given up. REFUSED, FundingReleaseAuthority 6043 (claims_core)
- [failed delivery] failed delivery, before expiry refused: the integrator's owner, the buyer, signs the release of supplier D's 120,000 in the seller's place. REFUSED, FundingReleaseAuthority 6043 (claims_core)
- [authority] authority refused: the prime's revoked agent orders a 1,000 spare part from supplier B under its old permission. REFUSED, CredentialInactive 6004 (principal_registry)
- [authority] day 15 ACCEPTED: the prime's second agent orders 'spare-part' from supplier B, maximum 1,000, backed by lender 2. ACCEPTED
- [redirect] redirect refused: collection of supplier A's 200,000 with the payee swapped to the prime's own token account. REFUSED, FundingTokenRouting 6035 (claims_core)
- [redirect] redirect refused: lender 2's wallet is asked to sign supplier A's collection plus a second transfer of 1 unit to the prime. REFUSED, FundingAction 6030 (principal_registry)
- [redirect] redirect refused: lender 2's owner asks its wallet directly to send it the 270,000 the integrator has earned, without the Registry's authorization. REFUSED, PermissionDeniedProgramExecInvalidInstruction 3033 (swig)
- [redirect] redirect refused: collection of supplier A's 200,000 naming lender 1's cash record and token account, which back the customer's order, as the source. REFUSED, FundingTerms 6031 (claims_core)
- [residual] residual refused: lender 2's owner withdraws 49,001 when 49,000 is free and 751,000 is promised. REFUSED, FundingCashShortfall 6033 (claims_core)
- [residual] day 20 ACCEPTED: lender 2's owner withdraws exactly its free 49,000. ACCEPTED
- [partial delivery] partial delivery refused: lender 2's owner withdraws 1 unit of the 130,000 still held for the undelivered part of 'subsystem'. REFUSED, FundingCashShortfall 6033 (claims_core)
- [partial delivery] day 20 ACCEPTED: the integrator gives up the 130,000 of 'subsystem' it will not deliver. ACCEPTED
- [residual] residual refused: lender 2's owner withdraws 130,001 when the released 130,000 is free. REFUSED, FundingCashShortfall 6033 (claims_core)
- [residual] day 20 ACCEPTED: lender 2's owner withdraws the released 130,000 the same day. ACCEPTED
- [failed delivery] failed delivery refused: lender 3's owner withdraws 1 unit of the 120,000 still held for supplier D's order. REFUSED, FundingCashShortfall 6033 (claims_core)
- [partial delivery] partial delivery refused: the prime signs its own report of 1,000,000 delivered in the inspector's place. REFUSED, BillingSignature 6063 (claims_core)
- [partial delivery] partial delivery refused: collection of 850,001 for the prime when the bill is 850,000. REFUSED, FundingTerms 6031 (claims_core)
- [limit shown] limit shown, ACCEPTED: the prime's owner sends 100,000 of the 850,000 it just collected to an unrelated account while it owes credit issuer 2 621,000 plus interest; no program holds a coordinator's receipts for its creditors. ACCEPTED
- [residual] day 30 ACCEPTED: lender 1's owner withdraws the released 150,000 the same day. ACCEPTED
- [failed delivery] day 61 ACCEPTED: an outside key releases the 120,000 held for supplier D's expired order and closes it; supplier D signs nothing and is paid nothing. ACCEPTED
- [residual] day 61 ACCEPTED: lender 3's owner withdraws the 120,000 that was held for supplier D. ACCEPTED

## What the programs do not do

1. Capital stacks, level on level. Every order is backed in full by cash from the moment it is accepted, and a promise from one level cannot back the next: no instruction accepts a claim as backing. So a three-level sale of 1,000,000 held 2,050,000 of lender money. The pinned programs have no partly backed order and pay a lender nothing for holding: facility interest starts when the wallet pays a seller (funding_collection.rs:108-111). Lender 1 earned 2,959 on 1,000,000 committed for 45 days, which is 2.4% a year on an 8% facility; lender 2 earned the same rate over 30 days and lender 3 3.6% over 20. The shared contracts define a policy for backing that earns while it is held (ProductiveBackingPolicy, commercial.rs:329), marked "policy contract only"; no program uses it.
2. A coordinator's receipts are not held for its creditors. In the stress run the prime sent 100,000 of what it had just collected to an unrelated account while it owed 621,000, and the transfer was accepted. (The unrelated account then sent it back, so the reconciliation is unaffected.) No creditor in either run collected a debt without the debtor's cooperation: every buyer-to-issuer and issuer-to-lender payment was made with the debtor's owner key, and neither of these two runs includes a debtor that stops paying. The [non-payment record](../non-payment/README.md) runs that case. Each issuer, which started with no tokens, moved its buyer's whole repayment to its own key before paying its lender, and that was accepted too. Only a seller's claim on a lender's wallet was collected without anyone else's signature. Lender 2's claim is on credit issuer 2 and the issuer's claim is on the prime; neither reaches the customer's payment. None of the 94 instruction names in the three programs' interfaces contains default, seize, liquidate, lien, pledge, collateral or guarantee. The interface has a standing repayment permission the owner can revoke (grant_repayment_permission); this run repaid with owner keys.
3. No order knows about another order. Nothing on chain records that 'subsystem' feeds 'outcome'. Each order settles on its own terms: the prime owed suppliers A and B in full while its customer's bill came in at 850,000. The coordinator carries that gap. An order's terms carry one hash of an outside contract (external_contract_hash), which is the only place such a link could be committed to today.
4. A failed seller's hold lasts until the order expires. Supplier D's 120,000 stayed in lender 3's wallet until an outside key released it on day 61, the day after the order expired. The buyer's release and an outsider's release were both refused before expiry (FundingReleaseAuthority 6043); the release instruction's only authority signer is the seller (its other signer is the fee payer).
5. In the plain order type the seller's own report bills the order. Every order but the stress run's 'outcome' settled on the seller's signed word. The evidence order type, used for that one order, names a key whose signed report caps the bill; the prime's own report was refused (BillingSignature 6063).
6. A credit issuer stands between every lender and buyer. A buyer cannot be its own issuer (funding.rs:476) and a lender can be its own issuer only at zero interest (funding.rs:445-447). A capital provider that charges interest is therefore two principals: the lender holds the money and the issuer carries the buyer's debt. The three issuers earned the spread, 1,958 in the base run, starting with no tokens.
7. One permission names at most four sellers and one lender facility (principal-registry state.rs:126). A coordinator with more suppliers or lenders needs more permissions, as the integrator's permission for lender 3's second facility does in the stress run.

## Scope of this run

Local execution in LiteSVM with a synthetic token and the clock moved by the script. Owners in this run sign with Ed25519 keys. Lender wallets are on the retained Swig program build. Nothing was sent to devnet or mainnet. PrincipalRegistry, ClaimsCore and PoolIssuer were loaded; DeliveryRules was not.

## Pins and how to check

- Programs: Dexter Account `c1e1d156f449cb832647cfd2f1c76896616eb1ce`. Its complete program source is in [../../2026-11-19/source/](../../2026-11-19/source/README.md). The three binaries loaded are byte for byte the ones on Solana devnet at the DEX addresses: ClaimsCore `6144105b…8e0a`, PrincipalRegistry `64bbaea1…505e`, PoolIssuer `97d95b58…3119`. The devnet programs were read again on December 1, 2026 and still carry the November 19 deploy slots and these hashes. Full hashes are in [record.json](record.json).
- Script: [recursive_enterprise.py](recursive_enterprise.py), sha256 `e44bf7ba…26b1`, written against the test harness of that commit. It changes no program, interface or shared helper.
- A second execution on December 1 produced both trace files and the case index byte for byte, and so did a run from the published files alone. [../harness/README.md](../harness/README.md) has the command.
- Record: the two traces hold every signed transaction, its program logs and the account states before and after. [case-index.json](case-index.json) names every transaction. [record.json](record.json) holds the reconciliation, transfers, timeline and structure this page is drawn from; its `closed_orders` lists only the five stress-run closes sent together with a settling repayment, and the closes of 'outcome' and 'part-d' are rows in the case index. [build-receipt.json](build-receipt.json) and [idl-receipt.json](idl-receipt.json) are the build's own receipts.
- 1,655 recorded checks passed across the two runs (777 and 878), recounted independently from the traces.
- [provenance.json](provenance.json) gives each file's hash before and after export. Absolute workspace paths were replaced in the two traces (4 fields each) and the two receipts (20 fields each); nothing else changed. The trace hashes inside record.json are those of the traces before that replacement. Check the folder with `sha256sum -c SHA256SUMS`.
