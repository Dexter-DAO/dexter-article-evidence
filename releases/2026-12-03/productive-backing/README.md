# Money committed to an order keeps earning, and the seller is paid in full

Money set aside for an order does not have to sit idle. On the Account programs it is held in an earning token in its owner's own account. While the order waits, the token's gain belongs to the owner. When the seller is owed, the program sells exactly what is needed and the seller is paid in dollars, in full, whether the token has risen or fallen. Dexter takes 10% of the gain and nothing when there is none.

On December 3, 2026 this ran on the compiled Account programs. Every sale is a trade through the Orca Whirlpool program.

## The worked case

An owner holds earning tokens, every one of them bought at $1.10. It commits to a $1,000 order: $400 in dollars and $600 in tokens, with a 4% cushion. The tokens are locked for the order when their published value is $1.15: 545.841210 tokens, worth $627.717391. The same order is then run to payment at five token values. Every amount below is in the tokens' own six decimals and is read from account balances before and after each transaction.

**At $1.20.** The locked tokens are now worth $655.009452. The program sells 510.204082 of them for $610.238143. The seller is paid $1,000. Dexter takes 4.251701 tokens, worth $5.102041, which is 10% of the gain. The owner gets back 33.274179 tokens and $10.238143.

**At $1.15.** 532.386868 tokens are sold for $610.234487. The seller is paid $1,000. Dexter takes 2.314726 tokens, worth $2.661934. The owner gets back 11.139616 tokens and $10.234487.

**At $1.12.** All 543.478261 tokens behind the $600 are sold for $606.696065. The seller is paid $1,000. Dexter takes 0.970497 of a token, worth $1.086956. The owner gets back 1.392452 tokens and $6.696065.

**At $1.113464, where the cushion is nearly used.** The order carries the value at which its tokens are sold to protect the seller before the cushion runs out. At that value anyone can send the sale; one millionth above it the sale is refused (`BackingConvertNotDue` 7360). The published value was $1.113464 and the market stood at $1.113466, the two figures the program compared. 543.478261 tokens are sold for $603.156782, the order becomes a plain dollar order, and the seller is paid $1,000. Dexter takes 0.657174 of a token, worth $0.731739. The owner gets back 1.705775 tokens and $3.156782.

**At $1.05, below what the tokens cost.** The whole lock, 545.841210 tokens, is sold for $571.256817. The program takes the missing $28.743183 from the owner's other dollars. The seller is paid $1,000. Dexter takes nothing.

The seller is paid in full at every value: five cases worked in full, and the seller's account rises by exactly $1,000.000000 in each. After a fall through the cushion the program takes the difference from the owner's other dollars in the same Account, before the owner can withdraw them.

**Nothing is lost.** In every case the tokens that left the owner equal Dexter's share plus what the market took in, and the dollars the seller received equal what left the owner's dollar account plus what the market paid out. The checker confirms both to the unit and fails if one unit is unaccounted for.

## Earning while it waits

The order paid at $1.20 and the order paid at $1.15 are the same order, committed at the same value. The one whose tokens rose while it waited returned 31.385427 tokens to its owner after Dexter's share; the other returned 11.139616. The 20.245811 tokens of difference are what the committed money earned for its owner while it stood behind the order. The seller received the same $1,000 both times.

## Who decides, and who can send what

- The owner chooses to back an order with tokens, and the seller agrees to it when it accepts the order. A seller that has not agreed is given a dollar order: the token-backed commit is refused without the seller's owner (`OwnerAuthority` 6001) and without the seller's signed backing terms (`BackingTerms` 7116).
- Anyone can send the sale that pays a seller. The program chooses how many tokens to sell and the least it will accept for them; the sender chooses nothing.
- While tokens are locked for an order the owner cannot withdraw, send or sell them (`FundingCashShortfall` 6033).
- The seller can take its part in tokens at the published value instead of dollars, if it asks.
- When a sale brings less than the seller is owed, the program follows a fixed order: the whole lock, then the owner's other dollars, then the owner's other tokens. Dexter's share stands behind the seller.
- A lender backing an order with its own tokens sets the least dollar share and cushion it accepts, and a commit outside them is refused (`BackingLenderShare` 7363, `BackingLenderCushion` 7364).

## The other traces

- `backing-loss-pieces`: a $2,000 order whose tokens are sold below cost in two pieces. At the first piece the program takes $102.76 of the owner's other dollars for the seller; the owner's withdrawal of all $300 it held is then refused and $197.24 is accepted. The seller is paid $2,000.
- `backing-carry`: the same mechanism across 758 transactions, including a seller paid in tokens, an owner with nothing free, and every refusal above.
- `backing-trigger`: how the protective value is set from the token's measured behaviour and its market's cost, and a large order sold in pieces.
- `backing-paths`: token-backed orders placed by an agent under its limits, with a passkey seller, and with delivery decided by a signed report.
- `backing-repayment` and `backing-free-under-share`: a seller that takes its part in tokens below cost and is paid the rest later; and an owner whose free tokens are fewer than Dexter's share, where the seller is still paid in full.

- `carry`: an owner's idle dollars moved into the earning token and back under the owner's standing terms, by a transaction anyone can send. $2,500.00 went in for 2,486.30 tokens and 2,475.25 tokens came back out as $2,491.24 once the value had risen 1%, with nothing lost on either side. 482 transactions, 115 refused.

Eight traces in all: 2,176 transactions, 207 refused, 5,653 recorded checks, all passed. `case-index.json` names every transaction with its outcome.

## Environment and source

- Local execution in LiteSVM.
- The earning token and the dollar are test tokens, and the token's value is set by the test in an account in Chainlink's feed layout at a test address in the local ledger. The trace declares each of the 21 times it does so, and the checker confirms the value never changes without a declared write. The market is the Orca Whirlpool program at the recorded Orca configuration, holding test liquidity. Yield from a live asset under an owner's passkey is the [July 18 mainnet record](../../2026-11-17/README.md).
- Dexter Account commit `d52f8110febf20d282a48e13f8d0d32e7e7e0601`. Program hashes are in `provenance.json`; every trace records them.
- The worked case was run again from a clean copy at this commit and reproduced its trace byte for byte.
- Independent review: at this commit every published figure of the worked case reproduces to the last unit from the order's numbers and the market's state, and in all five cases the seller's own account gains exactly 1,000.000000 with nothing lost between the accounts; the review found nothing at this commit that makes a published figure wrong. The reviewer also rebuilt the programs from this commit's source and got the same ClaimsCore, sha256 `62d11c2064b1760f74e46c95be7e2523d40222799a5768e8413f109874aa12e1`, the hash every trace here records.

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_worked_case.py .
```

`check_worked_case.py` uses only Python's standard library. It recomputes each case from the token balances recorded before and after every transaction, with the program's own sale events printed as a separate cross-check; works in whole base units of the six-decimal tokens; confirms that nothing is lost in any case; confirms every setting of the token's value is declared; confirms the owner's tokens came in at exactly $1.10; recomputes a move of idle dollars into the token and back; and exits with an error if any figure differs.
