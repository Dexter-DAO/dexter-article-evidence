# An Order and Two Running Bills on Dexter Account (December 29, 2026)

On Dexter Account, an agent's order is accepted only if one transaction binds three things to the same exact terms: the owner's permission, the money set aside, and the seller's acceptance. This record shows that on public Solana devnet, on the programs deployed the same day. It also shows what happens when the owner stops the agent while a bill is running.

174 transactions: 163 landed and 11 were refused on purpose, each by the rule the run's plan named. `verify_order_and_bills.py` reads all of them back from devnet.

## The Order

The buyer's owner gave an agent a permission: this seller, at most 100,000 units an order, inside a budget of 500,000. The money came from a lender's own wallet; an order paid from the buyer's own money has no lender. Amounts are in units of devnet USDC, one million to the dollar.

| Step | Result on devnet | Transaction |
| --- | --- | --- |
| The agent orders 100,000 when the lender's free money is 99,999 | refused, `FundingCashShortfall` | [`2BTR5viu`](https://solscan.io/tx/2BTR5viuyZtnkB7jMY9aNZiAU2qhmxZwF1SNXPmDhpCUSgASXganqkUmkL7bTbv14KGQGmcVqsZF71fvBJ3taiVN?cluster=devnet) |
| The agent orders 100,001, one unit over its limit | refused, `PerOperationLimit` | [`8rvZiP2Z`](https://solscan.io/tx/8rvZiP2Zn4jAUhhMKX4JSQAYGmnYejYAkpDv7tTBjV15VxyH8MuzEsPgEQzFtDRE4vqtqqjmLjREDqXrpkqJ6CG?cluster=devnet) |
| The order names a price of 2 when the seller agreed to 1 | refused, `FundingUsage` | [`4jqakaUH`](https://solscan.io/tx/4jqakaUHD3eEa5NmSwcijW6Qw3JxyoxKgR7wXiUJhsanugK8fscYTJRs5NKQRJxJZMMQeKbKLXBpCy4uk8u3qD9b?cluster=devnet) |
| The same order with all three right | landed | [`2s5KiV5t`](https://solscan.io/tx/2s5KiV5t78N2wndcYwuLRzthP5vQC6EgRNCtfbPh33nCtu89EhtzmNnUUHEd5N3xkZY9yocV5i1EXfCFiqq64Jnh?cluster=devnet) |
| Someone collects the seller's pay to their own address | refused, `FundingTokenRouting` | [`wDKEZwEm`](https://solscan.io/tx/wDKEZwEmugAWo9piWnma4MKW4iF4qYYM7S9gUNzuP9JLMmzzrW87KHob7CHcxdxAe9aZEBKvN8VdTBTsMTc5G9F?cluster=devnet) |
| Someone collects with an extra instruction attached | refused, `WalletEnvelope` | [`Qj3b6xWo`](https://solscan.io/tx/Qj3b6xWo6wZSA61VHiLpgFRbYWZECBjKncDFvizE1DnUuv7PySvYxcxQ5U7339tJccqwL2JBuV6WyvL7JBCJhM2?cluster=devnet) |
| A key with no part in the order collects the 60,000 the seller has earned | landed | [`2hNV1o3k`](https://solscan.io/tx/2hNV1o3kTjz4uJ2RZ4n2A8kDaBnVptRcn6T4NP6dfZTTFHuGfKidypmciQUAZRMuzfFD5HZEvQ2wwrpZke1pfXd1?cluster=devnet) |
| The lender withdraws one unit more than its free money | refused, `FundingCashShortfall` | [`4U2p19Np`](https://solscan.io/tx/4U2p19NpDnZpVVSC83ZQiSBDcGUCEfe6bEsReLwEstjYD8hDvozgo5AnAG6GoF5AxJzBDbUHC21zRYTAcAC1Y9Lh?cluster=devnet) |
| The seller gives back the 40,000 it will not use | landed | [`2YRg7wgF`](https://solscan.io/tx/2YRg7wgFYSUvAgRzjMvMc2XmUVxwvPHxsSrvb9H18dpb3CygD9AofZepvhDz3TEnCJaejp5JcxQtGPGjHEfYLmc7?cluster=devnet) |
| The buyer's first repayment, numbered 1, is sent a second time | refused, `NumberUsed` | [`2LNupx1S`](https://solscan.io/tx/2LNupx1SFtsZT1GknwmD6t23ETs5g5hKxjbHaB5ofwiazZZddLQTnc1rHSXh2pSf38DjCRSEHULtGwFYBK2gGZ3f?cluster=devnet) |
| The buyer repays the rest and the order closes | landed | [`owdcxXrW`](https://solscan.io/tx/owdcxXrWcnVukVAMNjTDMhKqdt3FcLTxbHdujXHSdbU9GDkFttE6f6B2Sg9y15ogy7RJA5WsvnWHQYz3fnVJoM5?cluster=devnet) |

The 60,000 left the lender's wallet as 59,400 to the seller and 600 to Dexter, its fee of one percent. The seller did not sign to be paid, and neither did the buyer, the agent or the lender.

## The Running Bill, and the Stop

A running bill lets a seller charge as it delivers. Before it opens, both sides agree on a small amount the seller may still bill after a stop, and on how long it has to do so. Here that is 50 units and 60 seconds.

| Step | Result on devnet | Transaction |
| --- | --- | --- |
| The agent opens a bill of up to 1,000, signing alone | landed | [`5qFzhg3W`](https://solscan.io/tx/5qFzhg3W9kjDvs3SQQXj2VEcG4yjVf1qbkiWZjxoGAnxNp11vA4tPz9kFgcXAen7Po2YZQsaUZU2nQMNXFTMZeye?cluster=devnet) |
| The seller bills 100 | landed | [`3pQZMHDU`](https://solscan.io/tx/3pQZMHDUDzwfM5VDQtSYzDbS1p7ckcKpyudJnonuJYDJPvAjj9CSkDj7ddE6kKLbDX8gKVsN4BS5CX7dZH9B5GfF?cluster=devnet) |
| The owner ends the agent's permission on this bill | landed | [`2LqP1Qdz`](https://solscan.io/tx/2LqP1QdzuU64nLJ4MJhRUeD2URgh68PgzXgqjXusrYop2A8JtCGsqeNvYMn4P3kFSN8NB3P4EzEaDLt6TKhFAHJd?cluster=devnet) |
| The seller, inside the 60 seconds, bills up to 150: the 100 plus the agreed 50 | landed | [`31YogJ3y`](https://solscan.io/tx/31YogJ3yapUMA1ucv3EqjQNPNp1kn4Xdosno1m8LtVShdMnW4bSHMqziH4CE2pEhfy4hUDJ2YY3SgRuaBQ3zUnkv?cluster=devnet) |
| The seller bills 151 | refused, `KeyOverTail` | [`4pDcDrfx`](https://solscan.io/tx/4pDcDrfxPuNm8n4JnwjZi3Kw1JPb2eqLdXs91svuvGwvv4FS18oRyZCoPQ3V4uDbYLFcF7CKu7BZ8yWkZuyAhV6Y?cluster=devnet) |
| The seller bills 151 after the 60 seconds | refused, `KeyPastGrace` | [`3Zr2Qepz`](https://solscan.io/tx/3Zr2QepzmiPFAc4NoWQGxwQyWBB3sGUm3LUmN4d2ypKPUM3TrQfLWRVxedc499MQtNhcfihuTCbVTaLftP2MYx84?cluster=devnet) |
| The 60 seconds are over, and the bill is ended without the seller or the owner signing | landed | [`5dAA2Bo7`](https://solscan.io/tx/5dAA2Bo7bAgZ82kWVAeBuhf9acDQfuhbXn9h1ZnTwtBA9ZrRGqHB1MppLUdTCFGovhHPDMjeRbTp5BwMw4vrp2tH?cluster=devnet) |
| The seller is paid for the 150 | landed | [`5ptYHDHu`](https://solscan.io/tx/5ptYHDHu2URAEjmgkTvyTFU7QauGtQb2fpK1fUiNdmy7Zh5gcENQ3JFcpxDHwoojYz351yfGyxKFhdnwwapBSYCD?cluster=devnet) |

One transaction from the owner stopped the agent. The seller can still bill what it had billed plus the small amount both sides agreed on, for a short time, and not one unit more.

## The Least a Seller Accepts

A seller can say how small that agreed amount may be. Here its offer names 500 and accepts no less than 100. An agent whose owner allows only 99 cannot open the bill, so neither side finds out after a stop that they had agreed on less.

| Step | Result on devnet | Transaction |
| --- | --- | --- |
| The seller posts an offer that accepts no less than 501 while offering 500 | refused, `OfferInvalid` | [`3kHRvou1`](https://solscan.io/tx/3kHRvou1aPjrN8q1h3VdkvdkvwJtMxLS8UVam9NvesNLTJymKhWj2X3yk1TG4CJJK9cXDHpn1vbpxaEWSwqPMGsQ?cluster=devnet) |
| The seller posts an offer of 500 that accepts no less than 100 | landed | [`4g4KVeW7`](https://solscan.io/tx/4g4KVeW75bC3D5RajwMYd18yQgasEUpnpwJAAEoLmf1UZVoz1NHoCFq6qFMVDL96dp7WGqcAWXdtZAVwqDXKCUp4?cluster=devnet) |
| The agent opens a bill under it while its owner allows 99 | refused, `OfferTailBelowMinimum` | [`3k6BM7Br`](https://solscan.io/tx/3k6BM7BrpHAiRgiKLitBSGCZM57ogANWmby4EzP5myF1yYDd5jergyoW8bvjVum6fwwvCf8a8J2RSvcuNC2e7PX6?cluster=devnet) |
| The owner allows 100 | landed | [`65eKn9rs`](https://solscan.io/tx/65eKn9rsYtoaaNDT8i4mZuT2Fc2N3nzKpiM6fSSkBfuhkXoivuGLjrK5QocPk75NJs36PjT2cZ1AB3debhyjQ3Gh?cluster=devnet) |
| The agent opens the same bill, signing alone | landed | [`4qgH8ePD`](https://solscan.io/tx/4qgH8ePDoy6har5wa1ripsmGhgZMkbsYAZQ4DjoBGe3pNZQ3AaLcsTLArYpyoLNfkEpPVrhuhDcx1iYN9pHfi4qy?cluster=devnet) |

## Check It Yourself

```bash
python3 verify_order_and_bills.py          # the files here
python3 verify_order_and_bills.py --rpc    # every transaction, read back from Solana devnet
```

Python's standard library is all it needs. With `--rpc` it compares each transaction's outcome, time, fee, signers and program log with this record, works out from devnet's own balances what the seller received, and compares the two programs' bytes with the fingerprints below. Give it a node of your own with `--rpc URL`. The public one is slow, so allow a few minutes. `--steps` prints every step with its signature.

These are version 1 transactions, a newer and larger kind that some sites and tools can't show yet. If a link comes up empty, the transaction's whole log is in `record/`, under its signature, and `--rpc` compares that log with devnet's.

| Program | Address | SHA-256 of its bytes on devnet |
| --- | --- | --- |
| PrincipalRegistry | `DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS` | `a3c5752fcaac380df1c8bc187fafa6d047d02ac81c525efff6661115433cdab9` |
| ClaimsCore | `DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu` | `1fe0537030c4e2c42a44c3bd65cd4f877f78ff65f7a438d0c513cd73326cd055` |

These programs can be upgraded. After an upgrade the checker says so, and the transactions stay as they are.

## Limits

- One script held every key: the buyer's, the seller's, the lender's, the agent's. The transactions show what the programs allow and refuse. They do not show independent companies dealing with each other.
- The expected result of every step is in the run's own plan (`expect` in the files). No outside service stamped that plan before the run.
- Dexter holds the key that can upgrade these programs on devnet. No outside firm has audited them.
- The files are the runs' own records with folder names of the test machine removed. `record/what-was-removed.json` lists each one and gives both fingerprints.
