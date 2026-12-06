# A lender collects what it is owed from a borrower that has the money and stops paying

A borrower holds 1,230,000, owes 903,287 and stops paying. The lender declares the default and collects all 903,287 from the borrower's own wallet with only its own key. The borrower keeps the 326,713 above its debt.

On December 5, 2026 this ran on the compiled Account programs. It is the borrower of the [December 1 non-payment record](../../2026-12-01/non-payment/README.md), with the same 1,230,000 and the same 903,287, on a credit line the borrower secured with its own Dexter wallet.

## What happened

- The borrower and the lender agree a credit line secured in full by the borrower's own wallet. Both sign it.
- The borrower places an order for 1,000,000 on that line. When the loan is made, the program holds 1,003,287 in the borrower's wallet: the 1,000,000 and the most interest it can cost. The money stays in the borrower's own wallet. The seller is paid its 1,000,000 in full on the first day.
- On day 20 the borrower pays 100,000. It now owes 903,287, the wallet holds 903,287 for the loan, and 326,713 of its 1,230,000 is free.
- The borrower stops paying. It tries to withdraw 326,714, one unit more than is free, and is refused (`FundingCashShortfall` 6033). It withdraws 26,713.
- The bill falls due 30 days after the order closes. The line gives 7 days of grace. One second after the grace has run, the lender declares the default.
- The lender collects. The transaction carries one signature, the lender's. 903,287 leaves the borrower's wallet and the lender's account gains 903,287. Nothing is still owed.
- The borrower withdraws its remaining 300,000. It kept 326,713 in all: 1,230,000 less the 903,287 it owed.

A second trace runs the same story with the borrower's owner on a passkey.

## Before the default

The lender cannot reach the borrower's money by any other route, and cannot declare early. Each of these was sent and refused:

- The lender's owner signs a token transfer out of the borrower's account: `OwnerMismatch` 4, SPL Token.
- The lender sends the repayment itself, naming the borrower's account as the source: `ConstraintTokenOwner` 2015, ClaimsCore.
- The lender's owner asks the borrower's wallet to pay it: `OwnerAuthority` 6001, PrincipalRegistry.
- A declaration on day 20, and one in the last second of the grace: `NotYetDeclarable` 6903.
- A declaration by the borrower: `DefaultCreditor` 6905.

## A line secured at half

On a line secured at 50%, the program holds 501,644 when the loan is made. After the borrower's 100,000 payment it holds 451,644. The borrower's withdrawal of 778,357 is refused and 778,356 is accepted. After the default the lender collects 451,644 with only its own key; 451,643 is still owed and the default stays open.

## An unsecured line

On a line with no security the lender declares the same default, and its collection takes nothing: the borrower withdraws all 1,230,000 while owing 903,287, as in the December 1 record.

## Beside the December 1 record

Same borrower, holding 1,230,000 and owing 903,287.

- Taking money from the borrower's account directly: refused then, refused now.
- A past-due mark: none existed then. Now the lender declares a default one second after the grace, and one second earlier is refused.
- Collecting after the borrower stops paying: not possible then without the borrower. Now the lender collects all 903,287 on a line secured in full, and 451,644 on a line secured at half.
- The borrower's money: then it withdrew everything while owing. Now it cannot withdraw one unit of what is held, and keeps everything above it.
- The seller: paid in full, both times.

## Counts

Four traces of this record: 82, 87, 80 and 77 transactions, 326 in all, with 17 refused and 603 recorded checks, all passed. The early and wrong-party declarations are in a fifth trace, from the default suite at the same source. `case-index.json` names every transaction with its outcome.

## Environment and source

- Local execution in LiteSVM with a test token and a scripted clock.
- Dexter Account commit `8c7f8dad`; the full hash and the program hashes are in `provenance.json`.
- The suite was run again from a clean copy at this commit and reproduced every trace.
- Independent review: on the compiled programs, a borrower that secured its credit line in full with its own Dexter wallet held 1,230,000, owed 903,287 and stopped paying; it could not withdraw one unit of the 903,287 held; one second after the line's 30 days to pay and 7 days of grace had run, the lender declared the default and collected all 903,287 from that wallet in a transaction signed by the lender alone, and the borrower kept the 326,713 above its debt. On an unsecured line the same collection took nothing. The reviewer tried every route by which the borrower might get the held money out first and found none, and rebuilt the programs from this commit's source with the same hashes: ClaimsCore `67b312ecc276e8eabc057edbc2c1cd3379bd009b070453a0ececd2fe820158aa`, PrincipalRegistry `fe145b69127434dbf4fbfede5f9ee950f4251f80c985a454cb7f187732f6e802`.

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_lender_remedy.py .
```

`check_lender_remedy.py` uses only Python's standard library. It recomputes every figure on this page from the account balances recorded before and after each transaction, confirms nothing is lost, prints who signed the declaration and the collection, confirms each refused transaction changed nothing, reads the timeline from the trace's clock, and exits with an error if any figure differs.
