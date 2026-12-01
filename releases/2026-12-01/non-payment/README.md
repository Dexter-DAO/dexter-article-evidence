# When a debtor stops paying

Run on December 1, 2026 (ET), on a local Solana virtual machine, on the Account programs at Dexter Account `c1e1d15` (the build that runs on Solana devnet), with a synthetic token. 105 transactions, 11 of them refused on purpose. Rates, limits and dates are synthetic parameters: buyers pay 12% a year, lenders are paid 8% a year, the protocol takes 10% of interest collected, the order runs 60 days.

A lender takes the risk that a borrower does not repay, and is paid interest for taking it. The seller takes none of that risk. This record tests both halves.

The seller was paid in full. Neither creditor could collect what it was owed once its debtor stopped paying. The only tools a creditor had were ones the debtor could switch off or ones that stop future lending.

One level of the cast of the [three-level record](../recursive-enterprise/README.md) is used: the customer orders 1,000,000 from the prime contractor, backed by lender 1 behind credit issuer 1.

## What happened

- Day 0. The order is accepted. Lender 1's wallet holds 1,000,000 for the prime.
- Day 10. The prime delivers in full. An outside key collects 400,000 of it from lender 1's wallet. The customer now owes credit issuer 1 1,000,000, and the issuer owes lender 1 400,000.
- Day 10. Each debtor gives its creditor a standing repayment permission on a repayment wallet it funds: the customer lets credit issuer 1 take up to 100,000 a payment and 300,000 in all; the issuer lets lender 1 take up to 30,000 a payment and 50,000 in all.
- Day 20. Each creditor takes one payment under its permission, and the debtor signs nothing: the issuer takes 100,000, the lender takes 30,000.
- Day 25. Both debtors revoke their permissions with their own key. No one else signs.
- Day 30. Neither debtor pays. Each creditor tries what it can (below).
- Day 40. An outside key collects the prime's remaining 600,000 from lender 1's wallet. Accepted, with the customer not paying, the issuer not paying and the facility switched off.

## What each creditor tried

The standing permission:

- Credit issuer 1 takes 100,001 when the permission allows 100,000 a payment. REFUSED, RepaymentPermission 6032 (principal_registry).
- An outside key, not the named creditor, takes 50,000 under the customer's permission. REFUSED, RepaymentPermission 6032.
- Credit issuer 1 takes 100,000 under the permission the customer revoked. REFUSED, RepaymentPermission 6032.
- Lender 1 takes 20,000 under the permission credit issuer 1 revoked. REFUSED, RepaymentPermission 6032.
- The customer's owner withdraws the 200,000 left in its repayment wallet while it owes 903,287. ACCEPTED. Nothing holds it.

Taking the money from the debtor's account:

- Credit issuer 1's owner signs a token transfer of 903,287 out of the customer's own token account, which holds 1,230,000. REFUSED, OwnerMismatch 4 (spl_token).
- Credit issuer 1's owner sends the repayment instruction itself, naming the customer's token account as the source. REFUSED, ConstraintTokenOwner 2015 (claims_core).
- Lender 1's owner withdraws the 99,672 in credit issuer 1's custody to itself. REFUSED, FundingOwner 6023 (claims_core).
- Lender 1's owner sends the facility repayment instruction itself, naming credit issuer 1 as the payer. REFUSED, ConstraintTokenOwner 2015 (claims_core).
- Lender 1's owner withdraws 39,914 when 39,913 is free; the extra unit is part of the 600,000 its wallet still holds for the prime. REFUSED, FundingCashShortfall 6033 (claims_core). A lender cannot take back what is promised to a seller, even when its own debtor has stopped paying.

Blocking the debtor's new orders:

- The customer's agent orders 10,000 more from the prime while the customer owes 903,287 and has revoked its permission. Credit issuer 1 signs and the line has room. ACCEPTED. No program marks the customer past due. (The prime then gives the order up.)
- The same order when credit issuer 1 does not sign. REFUSED, OwnerAuthority 6001 (claims_core). An issuer blocks a debtor by withholding its signature.
- Lender 1's owner switches its facility off for new orders. ACCEPTED. The same order, with the issuer's signature, is then REFUSED, FundingAdmission 6040 (claims_core). A lender blocks new lending by switching its facility off.

No past-due mark exists in this build. The script checks every record of PrincipalRegistry and ClaimsCore for a field named for a due date, past-due, default, delinquency or maturity and finds none.

## Where the money ended

Tokens held by each principal, change from before the order to the end. Every figure matched the script's own model to the unit, and the changes sum to zero.

- Prime contractor: +1,000,000. Paid in full.
- Customer: -100,000. It holds 1,230,000 and owes credit issuer 1 903,287 of principal.
- Credit issuer 1: +69,672. It received 99,672 from the customer and paid 30,000 from its repayment wallet. It owes lender 1 970,876 of principal.
- Lender 1: -970,087. Its wallet paid the prime 1,000,000 and received 29,913.
- Protocol: +415. That is 10% of the 3,287 of interest the customer paid and of the 876 the issuer paid.

Interest keeps accruing on both debts up to each agreed cap; the programs update it only when a payment is made, so the closing figures above are principal.

## Claim priority, as this run shows it

1. The seller. Its claim is on cash the lender's wallet has held since the order was accepted, and anyone can trigger the payment. Nothing the buyer, the issuer or the lender did later stopped it.
2. The lender, against the credit issuer. Recorded, with interest, and not collectible without the issuer's cooperation.
3. The credit issuer, against the buyer. Recorded, with interest, and not collectible without the buyer's cooperation.

The standing permission is automatic payment the debtor can switch off, and the money behind it is the debtor's to withdraw. It is not security.

## Scope

Local execution in LiteSVM with a synthetic token and the clock moved by the script. Owners in this run sign with Ed25519 keys. Wallets are on the retained Swig program build. Nothing was sent to devnet or mainnet. PrincipalRegistry, ClaimsCore and PoolIssuer were loaded; DeliveryRules was not. All fourteen principals of the three-level cast are registered; only the customer, the prime, credit issuer 1, lender 1 and the protocol take part.

## Pins and how to check

- Programs: Dexter Account `c1e1d156f449cb832647cfd2f1c76896616eb1ce`, the same three binaries as the three-level record. Program source: [../../2026-11-19/source/](../../2026-11-19/source/README.md).
- Script: [recursive_enterprise_nonpayment.py](recursive_enterprise_nonpayment.py), sha256 `56d8e0e9…50ac`. It imports [recursive_enterprise.py](../recursive-enterprise/recursive_enterprise.py) unchanged.
- A second execution produced the same trace file and case index byte for byte.
- To run it again, follow [../harness/README.md](../harness/README.md).
- Record: [non-payment-trace.json.xz](non-payment-trace.json.xz) holds every signed transaction with its logs and account states, [case-index.json](case-index.json) names all 105 transactions, and [record.json](record.json) holds the closing balances.
- [provenance.json](provenance.json) gives each file's hash before and after export. Absolute workspace paths were replaced in the trace (4 fields); nothing else changed. Check the folder with `sha256sum -c SHA256SUMS`.
