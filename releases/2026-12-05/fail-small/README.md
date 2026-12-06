# Fail-small: a forged key takes $208 of $10,000, and the owner keeps the Account

No single key, even a forged one, can take more than a capped amount. The rest waits where the owner's guardians can stop it. And the owner moves to a new key without moving a single coin.

This ran on Solana's devnet with a test dollar. Every step below is a transaction on that network, the refusals included, and the checker in this folder reads each one back from a public RPC.

## What happened

An Account holds $10,000 with an instant allowance of $200 a day. Its owner has named three guardians. Then a forged copy of the owner's passkey is in someone else's hands, and whoever holds it tries everything.

- It takes the $200. That is all the allowance holds.
- Its withdrawal of the other $9,800 is refused. It files the $9,800 as a request instead; the request waits, and only the guardians can approve it.
- It asks to replace the owner's key and to raise the allowance to $10,000. Each must wait out the owner's waiting period before it can take effect.
- Before the allowance has refilled it asks for $8.333334 and is refused. Once the refill is there it takes $8.
- Two guardians lock the Account and start a recovery to a new key, in one transaction.
- The forged key then tries five things and each is refused: lifting the lock, cancelling the recovery, collecting its waiting $9,800, withdrawing $1, and removing the two guardians.
- When the owner's waiting period has passed, a key with no role completes the recovery.

The Account is at the same address. It holds $9,792. The forged key took $208 and can do nothing more: the new key is the owner, its first act is to cancel the dead $9,800 request, and the old passkey is refused.

## The compressed run, complete

In this run a minute stands for the hour of refill and two minutes for the owner's two-day wait; the allowance and the wait are set to those lengths in the Account's own settings, on chain. Account `DF2KzDaqKQY5Vpm4An26tpZs1UNn3dmUtZ4Ube7xJcJ`. Thirteen setup transactions, then sixteen: eight landed and eight refused.

1. The forged key takes $200, the whole instant allowance. Landed. [transaction](https://explorer.solana.com/tx/2r1hVqqTk4vuReEHHjuYVg781m6N3BpeMEtmnZiHp1TNxrQKuqd48EUVigpQbuEha1xSfpFunsBZsYzp7HrBCjAV?cluster=devnet)
2. Its $9,800 withdrawal is refused. Refused: `ProtectorOverLimit` 6806. [transaction](https://explorer.solana.com/tx/44GX4LjW38LbJZe8HF82ACuUDAUAY1gYM635Tii53CaroX1hyufabyKrtY717U9Evm7sdbwLYhes46o4DD4ZRsf?cluster=devnet)
3. It files the $9,800 as a request: the request waits, and only the guardians can approve it. Landed. [transaction](https://explorer.solana.com/tx/W5tTN6Vmgqo9g7ZHcH5Z2AX5heBuMafDLkXzmJtARffVVLKS6ymSPK89YJJiQkf7JDzUKH6xvFmHsxyxW3GWs3E?cluster=devnet)
4. It asks to replace the owner's key: that must wait two minutes. Landed. [transaction](https://explorer.solana.com/tx/4f1YbYcw7aUWo6pn8wWL1maB4r3rr2EerLWhnAaBwUDWKC4capDMp9r5mVFgNVNtgAydxQrxPUpbEgfwHNb68kr2?cluster=devnet)
5. It asks to raise the allowance to $10,000: that must wait two minutes. Landed. [transaction](https://explorer.solana.com/tx/4UGd2WVXinP3MK2Fyt43ygZ5ihXPtDR2h8kSA7CLEfzR6QyCD2phcpDgzPezJZN5T3P8AvSK373weCTYVX85ieUp?cluster=devnet)
6. Before the allowance has refilled for a minute it asks for $8.333334, one unit more than that refill, and is refused. Refused: `ProtectorOverLimit` 6806. [transaction](https://explorer.solana.com/tx/61s79ke1dyDAps2z5NiYCMH2r52wBrVbkcGsUNebbyh1QTACPhW3QhdV17bLyuiqotzLKZheVJbKYyL3xZu6xAg4?cluster=devnet)
7. A minute after the first take the allowance has refilled $8.33 and it takes $8. Landed. [transaction](https://explorer.solana.com/tx/4xjMbEzndYTiRk3rpo4fKZEwDfxoRXZrXScu721iFucxM8329iTFWEoK9MaxgPu9M6gWpmduwyk1zCTaKAQ8Rkhc?cluster=devnet)
8. Two guardians lock the Account and start a recovery to a new key, in one transaction. Landed. [transaction](https://explorer.solana.com/tx/3ZWe7vVzXxYmmUyqhvnaxdgdrAp4hPvnQBQx3Wp7fugeUVx4zmB6XHbAfgBw8LYMCduWECR6g5eJS3ng8no3rSZ2?cluster=devnet)
9. The forged key cannot lift the lock. Refused: `ProtectorQuorumLock` 6822. [transaction](https://explorer.solana.com/tx/3m9r3cyeLvXD3ALBNuZR3oqkLcTcZJBpYiyZnhRJNyGHb7B23mQGGVFrNUPJyfLi3HdS72u7E755VkAv16k9kex2?cluster=devnet)
10. The forged key cannot cancel the recovery. Refused: `RecoveryBound` 6821. [transaction](https://explorer.solana.com/tx/yguCsKMjrywDHxwvzahhmXu3XMQvaN5Nrg1bMmBxCbwT3JvxiSNo1Js85bju29mUYTmym1rn2ksGwJPFmUivXzh?cluster=devnet)
11. The forged key cannot collect its waiting $9,800. Refused: `ProtectorLocked` 6801. [transaction](https://explorer.solana.com/tx/4wo4auM5kJ2X6hUzPLQhHAamxQUekmu1VWkAZJppqXzWJz9TQLELYduMEm26SW3h5ozsH4ZBbqXV4jQa6F6PpYu6?cluster=devnet)
12. The forged key's next withdrawal, $1, is refused. Refused: `ProtectorLocked` 6801. [transaction](https://explorer.solana.com/tx/hUsJkDWex4BMgqDS9huFiepchnD3HJbFnxQjdA9NSMmsVvYscUnqcqtES2kzwvPuTurXp4aZjBnKzyUDPaDzUZt?cluster=devnet)
13. The forged key cannot remove the two guardians who voted. Refused: `RecoveryBound` 6821. [transaction](https://explorer.solana.com/tx/2pfRLDJFPevV9LmTfDp4ZrzYUooRWPnD94CprwCny2LtNeW7z7PD8y8UteJbrZ3UQX1aaCqu1CYikhnKjeYsBUud?cluster=devnet)
14. Two minutes after the lock, a key with no role completes the recovery. Landed. [transaction](https://explorer.solana.com/tx/4STjNpV8DsqAcu8eZFeUoG3cdXEPwoQy4b5XjFLT1aNZwFkjrF8AfTpGnsEsgqtCTRWazmXr1RymyTyj9Ah1af2A?cluster=devnet)
15. The new key acts as owner: it cancels the dead $9,800 request. Landed. [transaction](https://explorer.solana.com/tx/wmhyXtbYjE2jib4g7tHoHZu2sS7rQeNHGSWGzhEazKKmYddad3QGmV8XrxTGSLM4PmodS2j68pHPthzyGPdejab?cluster=devnet)
16. The old passkey is refused: it no longer owns the Account. Refused: `PasskeyGeneration` 6047. [transaction](https://explorer.solana.com/tx/3oZwxxNNftPi7rtsHJRsjYgZM3biE2YhKsd3P16QWmGRRwnbN93aCvzreiEzwYeB3UApPaw78rYbDswqQp8J7swb?cluster=devnet)

Measured from the transactions' own block times, 62 seconds passed between the first take and the take after the refill, and 120 seconds between the guardians' lock and the completed recovery. Read from the chain now, the Account's wallet holds $9,792.000000, and the Account's record names the new key and no longer the old one.

## The real-time run

The same story with a $200-a-day allowance refilling over a real hour and a real two-day wait. Account `F3eBvn7feRyuWuaKhABztVsxBTuTTHBQj6yutCQy1fNp`. As this page is cut, its first 13 steps are on chain. The guardians' lock has landed, and the recovery can be completed from Monday, December 7, 7:13 PM ET.

1. The forged key takes $200, the whole instant allowance. Landed. Dec 5, 6:13:15 PM ET. [transaction](https://explorer.solana.com/tx/66RJWn6aePqrsraGPZqbc2Sx9MoM6CAAjHHNLPcca3JCVrMbUt7U8WqPmvPAmzU1Lv11k8shqA6znLP78L6Ew3YS?cluster=devnet)
2. Its $9,800 withdrawal is refused. Refused: `ProtectorOverLimit` 6806. Dec 5, 6:13:18 PM ET. [transaction](https://explorer.solana.com/tx/kCRMM5qMYMEcwBD1SrGLDSwUBXv7e7CEVsDJY6mg7vH3mdEvc9G7zb4bJgsVX3CZVmczca8Bi1sngH1HK18Rum9?cluster=devnet)
3. It files the $9,800 as a request: the request waits, and only the guardians can approve it. Landed. Dec 5, 6:13:20 PM ET. [transaction](https://explorer.solana.com/tx/4t1CJLhrou8KQiQkYbHVPXRfNZjqEHW9w1rgCtcotx1gKicvXkKpUXKXppRHKTejxFWxC8LwQQpLyynk8shm177E?cluster=devnet)
4. It asks to replace the owner's key: that must wait two days. Landed. Dec 5, 6:13:23 PM ET. [transaction](https://explorer.solana.com/tx/2w4MnzdPw2vB37LvTcLHRp3czv86FoeE3wWCNC5F6DiwLU9vjbwrepexHKEth62mBhEUE6DUcyqc7xaJTUqJdkCB?cluster=devnet)
5. It asks to raise the allowance to $10,000: that must wait two days. Landed. Dec 5, 6:13:25 PM ET. [transaction](https://explorer.solana.com/tx/3A4rnuERLbQL9vwgcxyVixUFd4MLyTA1B1H8vwKeUgsLzLCNTebBig9vnW8gp7ps1GpFMpygDA1o9DST2ihD9R4v?cluster=devnet)
6. Before the allowance has refilled for an hour it asks for $8.333334, one unit more than that refill, and is refused. Refused: `ProtectorOverLimit` 6806. Dec 5, 7:12:58 PM ET. [transaction](https://explorer.solana.com/tx/5ZhvqFs3vbiFnTH5ejbFofELL9DpCKakHdyJd7zKKPN1E2gYoRXw1vevLWx3T4wsnjduec34sLnEpNLD4h9gGBQg?cluster=devnet)
7. An hour after the first take the allowance has refilled $8.33 and it takes $8. Landed. Dec 5, 7:13:17 PM ET. [transaction](https://explorer.solana.com/tx/PNNZ9LUjqxo1k2SuiqSqJ34ngTreiRihp28sGhLbPYY7oACyHQWquyFod8ECs4D98DPbibAH98MTLvCS5f95WM8?cluster=devnet)
8. Two guardians lock the Account and start a recovery to a new key, in one transaction. Landed. Dec 5, 7:13:20 PM ET. [transaction](https://explorer.solana.com/tx/2eMz79WwLCePRQ9yJZDrXcWyMUPHGAk7DKPzhzuf29L8A74epskVH4Sp3Xyyr16LgYzLBy3KFcLsSLxLywsr9MAS?cluster=devnet)
9. The forged key cannot lift the lock. Refused: `ProtectorQuorumLock` 6822. Dec 5, 7:13:23 PM ET. [transaction](https://explorer.solana.com/tx/3DVF9BXtSJ7Zzc4UBsEEPdE9jr8mqfnfSskhkdponArTcbQWXpeBsETH7FXkuuTaXuo5x716dPNfJyBCNb98sx1C?cluster=devnet)
10. The forged key cannot cancel the recovery. Refused: `RecoveryBound` 6821. Dec 5, 7:13:26 PM ET. [transaction](https://explorer.solana.com/tx/2Jhg8MQFa3TV93hbxoZxUGvnNy2DjCays5gn63KNS7QXkyb3rQnuArjSxxe3DtxZwVzmQfq4nn6fdAxfYJcVXR87?cluster=devnet)
11. The forged key cannot collect its waiting $9,800. Refused: `ProtectorLocked` 6801. Dec 5, 7:13:29 PM ET. [transaction](https://explorer.solana.com/tx/4bJgMgrAThM6YUf8U7pjvwc2vamu2kjgWZRnUd5hDk9vDwsCAGA8E2ziNoRSY6FNjnNAR9RUdyUXvKVVu1GQAaYX?cluster=devnet)
12. The forged key's next withdrawal, $1, is refused. Refused: `ProtectorLocked` 6801. Dec 5, 7:13:33 PM ET. [transaction](https://explorer.solana.com/tx/3rCkz7gH8n9Y2wtKJKtp153zJwR7vwc6xajyVENGvqS14MSL3vNY6hiidkNcTbLNdW56mdqdz1okZfJBLmgSw1rC?cluster=devnet)
13. The forged key cannot remove the two guardians who voted. Refused: `RecoveryBound` 6821. Dec 5, 7:13:36 PM ET. [transaction](https://explorer.solana.com/tx/AfVpeNSQUoXVzvy5yyeWVo4t1MtNWhRHZBAot18Wv9hGzDLGbgJaEXVRBGJBwUuKdCQJEs3cxpUygbsNt6qDQxU?cluster=devnet)

## The refusals

Every refusal is raised by PrincipalRegistry and named in the program's own log: `ProtectorOverLimit` 6806 for the $9,800 withdrawal and for the $8.333334; `ProtectorQuorumLock` 6822 for lifting the lock; `RecoveryBound` 6821 for cancelling the recovery and for removing the guardians; `ProtectorLocked` 6801 for collecting the $9,800 and for the $1 withdrawal; `PasskeyGeneration` 6047 for the old passkey.

## Check it

```sh
python3 check_fail_small.py
```

`check_fail_small.py` uses only Python's standard library and a public devnet RPC. It fetches every transaction listed in `steps.json`, confirms each landed or was refused with the named error, reads the token balances before and after from each transaction's own metadata, confirms they continue from step to step and that a refused step moved nothing, measures the waits from block times, and reads the Account's record and balance as they are now. It exits with an error if anything differs. Add `--calls` and it prints, for every step, the one-line request that returns that transaction from the RPC.

These are version 1 transactions. A request for one must allow version 1:

```sh
curl -s https://api.devnet.solana.com -H 'Content-Type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"getTransaction","params":["2r1hVqqTk4vuReEHHjuYVg781m6N3BpeMEtmnZiHp1TNxrQKuqd48EUVigpQbuEha1xSfpFunsBZsYzp7HrBCjAV",{"encoding":"json","maxSupportedTransactionVersion":1}]}'
```

## Programs and source

- PrincipalRegistry `H5QhmcaTTLxRuFnAtkoP48UhBB7NaDELC45dJDyeVfTn`, ClaimsCore `AkHWXL2MSE9uyCJi159xKHxkopdoQ98WtiDDJQJ3VD5U`, PoolIssuer `CVwa5K5SuEsgUD5Qc52tmWx5A6vX9Hb1DCUJqKpsCBrK`, on Solana devnet.
- The bytes on chain equal the build of Dexter Account commit `9b7ba14853d8c73c6c954823e1cb21ffa4b55ca5`: PrincipalRegistry sha256 `c0c2ba32…d5eb`, ClaimsCore `fc82a57b…26db`, PoolIssuer `f4963783…2ee4`. Full hashes are in `provenance.json`.
- The same story passes on a local ledger with the full one-hour refill and two-day wait.
