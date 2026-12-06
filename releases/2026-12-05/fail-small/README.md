# Fail-small: a forged key takes 208 of 10,000 Test USD, and the owner keeps the Account

> The [December 6 record](../../2026-12-06/fail-small/README.md) runs this story over three hours of real time on the next build of the programs.

No single key, even a forged one, can take more than a capped amount. The rest waits where the owner's guardians can stop it. And the owner moves to a new key without moving a single coin.

This ran on Solana's devnet with a test token, Test USD, and a test share token. Every step below is a transaction on that network, the refusals included, and the checker in this folder reads each one back from a public RPC.

## What happened

An Account holds 10,000 Test USD with an instant allowance of 200 Test USD a day. Its owner has named three guardians: any one can lock the Account, two together can lock it beyond the owner's key and start a recovery, and two must approve anything over the allowance. Then a forged copy of the owner's passkey is in someone else's hands, and whoever holds it tries everything.

- It takes the 200 Test USD. That is all the allowance holds.
- Its withdrawal of the other 9,800 Test USD is refused. It files the 9,800 Test USD as a request instead; the request waits, and only the guardians can approve it.
- It asks to replace the owner's key and to raise the allowance to 10,000 Test USD. Each must wait out the owner's waiting period before it can take effect.
- Before the allowance has refilled it asks for 8.333334 Test USD and is refused. Once the refill is there it takes 8 Test USD.
- Two guardians lock the Account and start a recovery to a new key, in one transaction.
- The forged key then tries five things and each is refused: lifting the lock, cancelling the recovery, collecting its waiting 9,800 Test USD, withdrawing 1 Test USD, and removing the two guardians.
- The forged key's own request to replace the owner's key comes due before the recovery does. It tries to finish it and is refused.
- When the owner's waiting period has passed, a key with no role completes the recovery, and two guardians lift the lock.

The Account is at the same address, in use again under the new key. It holds 9,792 Test USD. The forged key took 208 Test USD and can do nothing more: the new key's first act is to cancel the dead 9,800 Test USD request, and the old passkey is refused.

## The compressed run, complete

In this run a minute stands for the hour of refill and two minutes for the owner's two-day wait; the allowance and the wait are set to those lengths in the Account's own settings, on chain. Account `DHvsRZdeDhZJKDDbuLXkn4UP2qu8EiCuxdutK94s7GE1`. An asset with no allowance of its own can leave this Account only with two guardians' approval. Thirteen setup transactions, then 18: 9 landed and 9 refused.

1. The forged key takes 200 Test USD, the whole instant allowance. Landed. [transaction](https://solscan.io/tx/3o4h4VJjQsxbacudkNjVQdQUajiX2A9JXmYzRgtrzAr9uFZgzpmyHzuukrrSNHNh5MkxdBiEXQpAKTyW1TpNwv5D?cluster=devnet)
2. Its 9,800 Test USD withdrawal is refused. Refused: `ProtectorOverLimit` 6806. [transaction](https://solscan.io/tx/2i3c58v5oeY9eHksPhF48we2yef575RqKrYwhgEaeFv8aQXRq8RN84hQaQKLS7QQU9Y9GWNedfRe5vnjc9dGLxBb?cluster=devnet)
3. It files the 9,800 Test USD as a request: the request waits, and only the guardians can approve it. Landed. [transaction](https://solscan.io/tx/2XZDpUoMmhmG1iRu6BuAdfmAvtCEi1q41qYaw3DM8tSecAmbm5h4DLaHACPfZnQLo7hsUSjWTzeyTcw21Tr6dc1F?cluster=devnet)
4. It asks to replace the owner's key: that must wait two minutes. Landed. [transaction](https://solscan.io/tx/664TVZyMSRUnrgyvT9VTSgsBDV4mkyzg9hrHgBX5DJX8SAPWMx8vrvf4Yu8fHf5UxSqqU2ZHHf1nqwxpgo6TTWEq?cluster=devnet)
5. It asks to raise the allowance to 10,000 Test USD: that must wait two minutes. Landed. [transaction](https://solscan.io/tx/kHjcthKSF4YuTmk17VeMdbiyCLHLeo8ncm2u8BYVm7FnjMhE4dr5JnXFVtGa3JupL7BeH6SwCRZQQLTcbyt72tr?cluster=devnet)
6. Before the allowance has refilled for a minute it asks for 8.333334 Test USD, one unit more than that refill, and is refused. Refused: `ProtectorOverLimit` 6806. [transaction](https://solscan.io/tx/5Sp9u2H77nSzQ5CxGwKXJFmUuuGBJwjYEbYQC2e4YzYJ2kDPR5aCGKApucWPaKQkZSiGh6ynNhwKEXsaQ7dgHRPu?cluster=devnet)
7. A minute after the first take the allowance has refilled 8.33 Test USD and it takes 8 Test USD. Landed. [transaction](https://solscan.io/tx/3oeEhYj8JmA9Fa66ptfG9pWSwUSM9jYRaPUHCHiKHkmkFirJU2z75SZWB6A7LdgoBGf6AKg69qcUZRNTff35dNib?cluster=devnet)
8. Two guardians lock the Account and start a recovery to a new key, in one transaction. Landed. [transaction](https://solscan.io/tx/bnPAz6vWMk6x9izpFFFP8U4we4HSBuacReu7u97TxKGGCS5NaoJx3DtYNhygFVPEZP7Yw24Vdb7SPSmaVGVFjFk?cluster=devnet)
9. The forged key cannot lift the lock. Refused: `ProtectorQuorumLock` 6822. [transaction](https://solscan.io/tx/CAoXchRqc6YBGFo7StjD47UyV4xzXf7ZPKgviyDTEQc5LiBzuyvt8bfgiMcqKVuNVK7UYdu9Psuw4bkTLiGsxvh?cluster=devnet)
10. The forged key cannot cancel the recovery. Refused: `RecoveryBound` 6821. [transaction](https://solscan.io/tx/3p5Dn2KwrvY4DGeRPhW3WjTtcnazwVcJVQRvj899i1k3joGUEypDbd2mh2fFRbafcXJWX5UxXp1YK7uhGaf4E1i1?cluster=devnet)
11. The forged key cannot collect its waiting 9,800 Test USD. Refused: `ProtectorLocked` 6801. [transaction](https://solscan.io/tx/5jsZ5HRGkJfGG1H6cQwCN1UoKrqeTXN7MzBgEL6mJzyB1hwXTQYkdGJxVZSzPiQn7JBfCeiuqnM3DvXcKTs2cnwi?cluster=devnet)
12. The forged key's next withdrawal, 1 Test USD, is refused. Refused: `ProtectorLocked` 6801. [transaction](https://solscan.io/tx/4oaeZM3X265VJ41nY32iqwJ73RofB2GGcz246xNg9T9o7kbDgwzStWStioQhRejt2GsbwArFHBjVHGXNy5XNUdCn?cluster=devnet)
13. The forged key cannot remove the two guardians who voted. Refused: `RecoveryBound` 6821. [transaction](https://solscan.io/tx/41CZ7z4ppoSUcp7ZTRivini61jNfe7z4xB49effM3DXibXBx3FtbAKu1MMJTFygG4k82V5i2YRrkM3YPDPgdb2GG?cluster=devnet)
14. Two minutes after it asked, the forged key's own request to replace the owner's key comes due; it tries to finish it and is refused. Refused: `ProtectorLocked` 6801. [transaction](https://solscan.io/tx/2cL9Ru6nnvg5x4WLJUvmNqEVPm5por81jkiNsojkmkpFyaC9nrtD6tha68N9X4NaaePQPjiP92ygiZhoJaHihGBK?cluster=devnet)
15. Two minutes after the lock, a key with no role completes the recovery. Landed. [transaction](https://solscan.io/tx/5uq7phoYrwh55N912KhQ6zADUN4siG6HP5186VpxiN1rGLJNGXkpjyixpLUXT1W834DR7MxBkDjFjkFL2vEdJQTa?cluster=devnet)
16. Two guardians lift the lock: the Account is in use again under the new key. Landed. [transaction](https://solscan.io/tx/5rbzP92WwmtcXB4eMEM6XxCrTgbKMk698Fdc99bJm1AEsVke25KQoNX8mGDP5KSCyLSe7uPojhfuxph6NYShGEVf?cluster=devnet)
17. The new key acts as owner: it cancels the dead 9,800 Test USD request. Landed. [transaction](https://solscan.io/tx/4WPn2HnQoUzU1o3pHaDo9TR59cRgEyGsBNVJiuSPHUR3bDmUiRYD4H8EnrbrZBEpiWYgk5SKpZMLvGdyvgFDGX4E?cluster=devnet)
18. The old passkey is refused: it no longer owns the Account. Refused: `PasskeyGeneration` 6047. [transaction](https://solscan.io/tx/NsGLyTpo7sopeqLzw2y681DhHvcQhwRH44BujurPwQJehxsxx49nm1x7JoyoSz4QvWKRjddsU83NBMkE51FRuRh?cluster=devnet)

Measured from the transactions' own block times: 62 seconds between the first take and the take after the refill; 122 seconds between the forged key's request to replace the owner's key and its refused attempt to finish it; 120 seconds between the guardians' lock and the completed recovery. Read from the chain now, the Account's wallet holds 9,792.000000 Test USD, and the Account's record names the new key and no longer the old one.

## The same story with shares

An Account holds 1,000 shares of a test share token with an instant allowance of 20 shares a day, in the same compressed timing. Account `6XNsjM7DkMARzCLSGqFJ2fbWcMAAm6r8hACYupdwxEEm`. The forged key takes 20 shares; its withdrawal of the other 980 is refused and waits; it takes 1 more share once one has refilled; two guardians lock and recover. The Account ends at the same address, under the new key, with 979 shares. 21 were taken. 18 transactions: 9 landed and 9 refused.

1. The forged key takes 20 shares, the whole instant allowance. Landed. [transaction](https://solscan.io/tx/2ir5YYhwMZs1tWaS1EoWxu6mQj7ZoVZSrQcLG1w1aAj88HMJHzDVh9N26aTrscAxYbL179bpKXuFz2e7pPow6qFn?cluster=devnet)
2. Its withdrawal of the other 980 shares is refused. Refused: `ProtectorOverLimit` 6806. [transaction](https://solscan.io/tx/2aE2t8a7bPCewRvFmonVsSAJwFicfvKK5gnPqiJnddwphmgk33Nm7HKAUcoC9omJJXXAcm2bpF8Qz7SjJUbkMJnh?cluster=devnet)
3. It files the 980 shares as a request: the request waits, and only the guardians can approve it. Landed. [transaction](https://solscan.io/tx/4nG44rWgiKFUXqZREVMBigzsp25t5c1jymRvWvzGEyEbUXJHYi9qs4jibphc2kaDdfpmmVH5BADzeuFWwVVgmyBJ?cluster=devnet)
4. It asks to replace the owner's key: that must wait two minutes. Landed. [transaction](https://solscan.io/tx/2GCWWe6m7HGr7cW4dNQ61oaCp5tadV3S27uYPPaqEhKR3NSaywMPgxgfRqJZrqe6kpSbY21EgFPG5mqAdGb5Y1Xj?cluster=devnet)
5. It asks to raise the allowance to 1,000 shares: that must wait two minutes. Landed. [transaction](https://solscan.io/tx/2k15Xnc6ouYV3snGnvBmWy9WcTLQ2CJNgtSTTyqVyxpaLQVMGWSMTuysgeyZ8hhmzN5WjkT7sT6nbfBEJW35b3UD?cluster=devnet)
6. Before a whole share has refilled it asks for 2 shares and is refused. Refused: `ProtectorOverLimit` 6806. [transaction](https://solscan.io/tx/4n3PG6ucPnjXEvCntj3USSKe1r5JETRnj137D7JKDv4rZt9GTF7rc91PDJ14bBNM8KnbW2zR1vEEqKC5Q6jgoAEn?cluster=devnet)
7. 74 seconds after the allowance was set, and 67 after the first take, one share has refilled and it takes 1 share. Landed. [transaction](https://solscan.io/tx/2DsmhUZ3FDJmCidekckH52T6apSaXabonCGoqvYyva4jtsY1u5iztf1eSv1WSXMxyFD6AjPGwt44YRSB7359NiGN?cluster=devnet)
8. Two guardians lock the Account and start a recovery to a new key, in one transaction. Landed. [transaction](https://solscan.io/tx/21j56vtew1NT9MGSnYeZGMLUvYZF96vKyKpP9rqmbykSb8VuXKwPDJsPvjYJ18zrVt9pxjBUkJkui1NiTh7yE1He?cluster=devnet)
9. The forged key cannot lift the lock. Refused: `ProtectorQuorumLock` 6822. [transaction](https://solscan.io/tx/HX51ypmA1JGsEo7wAjSHytTZGB4X8LWHQZfUJs7mGgRnRnaMZB2pZ7udZfZ34YJoKbxE8Q3BcM4J6ad5PN2Qdp7?cluster=devnet)
10. The forged key cannot cancel the recovery. Refused: `RecoveryBound` 6821. [transaction](https://solscan.io/tx/3BuFbvR3dDpBQSF3JywoArq6u9tC7Kf5DXSHHxG3QvxBzf2p9nwKGg6nPsMwHkk6whRy8tJKUHH4GBQNLzV2Ax3g?cluster=devnet)
11. The forged key cannot collect its waiting 980 shares. Refused: `ProtectorLocked` 6801. [transaction](https://solscan.io/tx/5Ta9vjqvoZt2B8MLAFMM9poMLYEzXA9zLHP7YAus6HjKBcwGFucRyJEFGFDs6G8s7ccbvpNdfpKQ2YFQCrbkTSk5?cluster=devnet)
12. The forged key's next withdrawal, 1 share, is refused. Refused: `ProtectorLocked` 6801. [transaction](https://solscan.io/tx/tWhQeDMJoYMQ8b53UvSpPAPBt7LGiZwGigHDUNdNHQHnEFx6UKTM5Tyj4mbzc2QNG76p3brKNpBx9XiJVceH5B2?cluster=devnet)
13. The forged key cannot remove the two guardians who voted. Refused: `RecoveryBound` 6821. [transaction](https://solscan.io/tx/3JJYLqYR8EyNRqu4mmYUnfGj3Js5kEuX9qKEpv9UvWjw11ae87r66iJHvkU5MEiBHcSdZkAzk9dDQPebcs9eNb8Q?cluster=devnet)
14. Two minutes after it asked, the forged key's own request to replace the owner's key comes due; it tries to finish it and is refused. Refused: `ProtectorLocked` 6801. [transaction](https://solscan.io/tx/2Fd88DwoqkKoQcFHjHVy5SHVnLhQGgTmbusDVezMmsxqX3duUVyKF5SJm8KQ7xaMNnYDeeh1rNJkzsVsFCBiraF2?cluster=devnet)
15. Two minutes after the lock, a key with no role completes the recovery. Landed. [transaction](https://solscan.io/tx/65cS3BfYkSdX8L7X1SWGifnf2CAu9KnDZXEVeCyoZPfYXTR2co2uTJo8zpx4kcf2zf3MEGC51EubLPSCyroT9VhZ?cluster=devnet)
16. Two guardians lift the lock: the Account is in use again under the new key. Landed. [transaction](https://solscan.io/tx/64JegNoBk8Wr171QBCHW42ng3DsGPRRpq1av9A5Xm3vcvjykX9f2RhPQNRY2fdjoEdsuNd6YebqAJkh79pm3eeMb?cluster=devnet)
17. The new key acts as owner: it cancels the dead request for 980 shares. Landed. [transaction](https://solscan.io/tx/WX7JHwezbvt8BbxLQ7BXZvVNmz3kUb3NnbMg3uQYm2r7spJLzZnqn6ufcP494FqHeAB5tcV2Zh87Fv5XgWTxpwX?cluster=devnet)
18. The old passkey is refused: it no longer owns the Account. Refused: `PasskeyGeneration` 6047. [transaction](https://solscan.io/tx/4ncxKTiTCqvDmhFEw21ZjxSagS1WwEucsHLdC8rE6nMww4a5U4kZAJHbw6g3W2jMHaNANiTsfP2ieNhUEaoboHgV?cluster=devnet)

A whole share refills in 72 seconds of this run's compressed day. The share was taken 74 seconds after the allowance was set and 67 seconds after the first take.

## The real-time runs

The same story with the allowance refilling over a real hour and a real two-day wait.

**First run.** Account `F3eBvn7feRyuWuaKhABztVsxBTuTTHBQj6yutCQy1fNp`. Its setup is as it landed: protection on, a 200-Test-USD-a-day allowance, three guardians of whom two can lock the Account and recover it, and a two-day wait. As this page is cut, its first 13 steps are on chain. The forged key's own request to replace the owner's key comes due on Monday, December 7 at 6:13:22 PM ET, and the recovery can be completed from 7:13:20 PM ET the same day.

1. The forged key takes 200 Test USD, the whole instant allowance. Landed. Dec 5, 6:13:15 PM ET. [transaction](https://solscan.io/tx/66RJWn6aePqrsraGPZqbc2Sx9MoM6CAAjHHNLPcca3JCVrMbUt7U8WqPmvPAmzU1Lv11k8shqA6znLP78L6Ew3YS?cluster=devnet)
2. Its 9,800 Test USD withdrawal is refused. Refused: `ProtectorOverLimit` 6806. Dec 5, 6:13:18 PM ET. [transaction](https://solscan.io/tx/kCRMM5qMYMEcwBD1SrGLDSwUBXv7e7CEVsDJY6mg7vH3mdEvc9G7zb4bJgsVX3CZVmczca8Bi1sngH1HK18Rum9?cluster=devnet)
3. It files the 9,800 Test USD as a request: the request waits, and only the guardians can approve it. Landed. Dec 5, 6:13:20 PM ET. [transaction](https://solscan.io/tx/4t1CJLhrou8KQiQkYbHVPXRfNZjqEHW9w1rgCtcotx1gKicvXkKpUXKXppRHKTejxFWxC8LwQQpLyynk8shm177E?cluster=devnet)
4. It asks to replace the owner's key: that must wait two days. Landed. Dec 5, 6:13:23 PM ET. [transaction](https://solscan.io/tx/2w4MnzdPw2vB37LvTcLHRp3czv86FoeE3wWCNC5F6DiwLU9vjbwrepexHKEth62mBhEUE6DUcyqc7xaJTUqJdkCB?cluster=devnet)
5. It asks to raise the allowance to 10,000 Test USD: that must wait two days. Landed. Dec 5, 6:13:25 PM ET. [transaction](https://solscan.io/tx/3A4rnuERLbQL9vwgcxyVixUFd4MLyTA1B1H8vwKeUgsLzLCNTebBig9vnW8gp7ps1GpFMpygDA1o9DST2ihD9R4v?cluster=devnet)
6. Before the allowance has refilled for an hour it asks for 8.333334 Test USD, one unit more than that refill, and is refused. Refused: `ProtectorOverLimit` 6806. Dec 5, 7:12:58 PM ET. [transaction](https://solscan.io/tx/5ZhvqFs3vbiFnTH5ejbFofELL9DpCKakHdyJd7zKKPN1E2gYoRXw1vevLWx3T4wsnjduec34sLnEpNLD4h9gGBQg?cluster=devnet)
7. An hour after the first take the allowance has refilled 8.33 Test USD and it takes 8 Test USD. Landed. Dec 5, 7:13:17 PM ET. [transaction](https://solscan.io/tx/PNNZ9LUjqxo1k2SuiqSqJ34ngTreiRihp28sGhLbPYY7oACyHQWquyFod8ECs4D98DPbibAH98MTLvCS5f95WM8?cluster=devnet)
8. Two guardians lock the Account and start a recovery to a new key, in one transaction. Landed. Dec 5, 7:13:20 PM ET. [transaction](https://solscan.io/tx/2eMz79WwLCePRQ9yJZDrXcWyMUPHGAk7DKPzhzuf29L8A74epskVH4Sp3Xyyr16LgYzLBy3KFcLsSLxLywsr9MAS?cluster=devnet)
9. The forged key cannot lift the lock. Refused: `ProtectorQuorumLock` 6822. Dec 5, 7:13:23 PM ET. [transaction](https://solscan.io/tx/3DVF9BXtSJ7Zzc4UBsEEPdE9jr8mqfnfSskhkdponArTcbQWXpeBsETH7FXkuuTaXuo5x716dPNfJyBCNb98sx1C?cluster=devnet)
10. The forged key cannot cancel the recovery. Refused: `RecoveryBound` 6821. Dec 5, 7:13:26 PM ET. [transaction](https://solscan.io/tx/2Jhg8MQFa3TV93hbxoZxUGvnNy2DjCays5gn63KNS7QXkyb3rQnuArjSxxe3DtxZwVzmQfq4nn6fdAxfYJcVXR87?cluster=devnet)
11. The forged key cannot collect its waiting 9,800 Test USD. Refused: `ProtectorLocked` 6801. Dec 5, 7:13:29 PM ET. [transaction](https://solscan.io/tx/4bJgMgrAThM6YUf8U7pjvwc2vamu2kjgWZRnUd5hDk9vDwsCAGA8E2ziNoRSY6FNjnNAR9RUdyUXvKVVu1GQAaYX?cluster=devnet)
12. The forged key's next withdrawal, 1 Test USD, is refused. Refused: `ProtectorLocked` 6801. Dec 5, 7:13:33 PM ET. [transaction](https://solscan.io/tx/3rCkz7gH8n9Y2wtKJKtp153zJwR7vwc6xajyVENGvqS14MSL3vNY6hiidkNcTbLNdW56mdqdz1okZfJBLmgSw1rC?cluster=devnet)
13. The forged key cannot remove the two guardians who voted. Refused: `RecoveryBound` 6821. Dec 5, 7:13:36 PM ET. [transaction](https://solscan.io/tx/AfVpeNSQUoXVzvy5yyeWVo4t1MtNWhRHZBAot18Wv9hGzDLGbgJaEXVRBGJBwUuKdCQJEs3cxpUygbsNt6qDQxU?cluster=devnet)

**Second run.** Account `5cHdFcXDg9kwHGJKsJYwHffymdWtYwmb1EF6iw6cjUpt`, with the settings of the compressed run above at full length. As this page is cut, its first 5 steps are on chain.

1. The forged key takes 200 Test USD, the whole instant allowance. Landed. Dec 5, 7:07:29 PM ET. [transaction](https://solscan.io/tx/5Mc14K7wwtcBxt8dfYu498W4ytCUxZKaXT9Ku45StAs9fZnxR88q7mXcsbrnQfD93qKQv6xgoQD2XXSFsCFE6BGd?cluster=devnet)
2. Its 9,800 Test USD withdrawal is refused. Refused: `ProtectorOverLimit` 6806. Dec 5, 7:07:32 PM ET. [transaction](https://solscan.io/tx/21Lh1PgxUKGvDYi5XYFvrj2WY1JQYA9X1yibtGnvmw72sRR2npvZecnQE9QY2N17EwNyrbU9eQM3FSfEJ6amTsuE?cluster=devnet)
3. It files the 9,800 Test USD as a request: the request waits, and only the guardians can approve it. Landed. Dec 5, 7:07:35 PM ET. [transaction](https://solscan.io/tx/3BEF8657WmQmXBDDwtFYAFFCBUXBAWdWqG1yVYQc38K2PSupcjxYq3bL8meb1fh4NkB91tudRC8g8TqGLZVHriRn?cluster=devnet)
4. It asks to replace the owner's key: that must wait two days. Landed. Dec 5, 7:07:37 PM ET. [transaction](https://solscan.io/tx/3yQop2MnudfDjZp3ZG2czhxkjEtxykBdQiaPVinDnBccPZ9KsdoAwNzXshdNiWSAbU9fxhUAAhhEuSLv7mdLQKPv?cluster=devnet)
5. It asks to raise the allowance to 10,000 Test USD: that must wait two days. Landed. Dec 5, 7:07:39 PM ET. [transaction](https://solscan.io/tx/HwABEXWF3m4QdSWnB3j2weaRmvnMBpL6SfFRNzTrV4kiBi88goZ28mbdVqcEdiY5grFtP7SXZZfcaWiqndhJGJh?cluster=devnet)

## A second compressed run

Account `DF2KzDaqKQY5Vpm4An26tpZs1UNn3dmUtZ4Ube7xJcJ` ran the story before the two later steps were added: 16 transactions, 8 landed and 8 refused, ending at the same address under a new key with 9,792.000000 Test USD. Its transactions are in `steps.json` and the checker verifies them with the rest.

## The refusals

Every refusal is raised by PrincipalRegistry and named in the program's own log: `ProtectorOverLimit` 6806 for the withdrawal above the allowance and for the try before the refill; `ProtectorQuorumLock` 6822 for lifting the lock; `RecoveryBound` 6821 for cancelling the recovery and for removing the guardians; `ProtectorLocked` 6801 for collecting the waiting request, for the next withdrawal and for finishing the forged key's own key change; `PasskeyGeneration` 6047 for the old passkey.

## Check it

```sh
python3 check_fail_small.py
```

`check_fail_small.py` uses only Python's standard library and a public devnet RPC. It fetches every transaction listed in `steps.json`, confirms each landed or was refused with the named error, reads the token balances before and after from each transaction's own metadata, confirms they continue from step to step and that a refused step moved nothing, measures the waits from block times, and reads each completed Account's record and balance as they are now. It exits with an error if anything differs. Add `--run compressed`, `--run shares`, `--run real-time`, `--run real-time-2` or `--run compressed-first` for one run, and `--calls` to print, for every step, the one-line request that returns that transaction from the RPC.

These are version 1 transactions. A request for one must allow version 1:

```sh
curl -s https://api.devnet.solana.com -H 'Content-Type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"getTransaction","params":["3o4h4VJjQsxbacudkNjVQdQUajiX2A9JXmYzRgtrzAr9uFZgzpmyHzuukrrSNHNh5MkxdBiEXQpAKTyW1TpNwv5D",{"encoding":"json","maxSupportedTransactionVersion":1}]}'
```

## Programs and source

- PrincipalRegistry `H5QhmcaTTLxRuFnAtkoP48UhBB7NaDELC45dJDyeVfTn`, ClaimsCore `AkHWXL2MSE9uyCJi159xKHxkopdoQ98WtiDDJQJ3VD5U`, PoolIssuer `CVwa5K5SuEsgUD5Qc52tmWx5A6vX9Hb1DCUJqKpsCBrK`, on Solana devnet. Every run here used these programs.
- The bytes on chain equal the build of Dexter Account commit `9b7ba14853d8c73c6c954823e1cb21ffa4b55ca5`: PrincipalRegistry sha256 `c0c2ba32…d5eb`, ClaimsCore `fc82a57b…26db`, PoolIssuer `f4963783…2ee4`. Full hashes are in `provenance.json`.
- The same story passes on a local ledger with the full one-hour refill and two-day wait.
- The transactions also call the Swig program, [`swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`](https://solscan.io/account/swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB?cluster=devnet): the Account's wallet is a Swig smart wallet. Swig is a separate program that Dexter did not write and does not control: its upgrade authority on devnet is `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb`. On devnet it is 443,904 bytes, sha256 `688783a3968509e5079a4822ac4cc1440fdfa9c6a88ee5f680d8175657680ab2`, last deployed in slot 525489712, before these runs. The same build runs on Solana mainnet: the program at that address there is byte for byte the same apart from trailing zero bytes, and with those removed both are 440,209 bytes with sha256 `b84131464fadbc0beb021eac9ad3b9237394045eb6ef6f680ea80098da0906de`. Both were read from the public endpoints on December 6, 2026.
