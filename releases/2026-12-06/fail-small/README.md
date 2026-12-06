# Fail small on Solana devnet: the stolen key takes 208 of 10,000 Test USD, and the owner keeps the Account

On December 6, 2026 an Account on Solana devnet held 10,000 Test USD under an instant allowance of 200 Test USD a day, three guardians, and a wait of two hours on key changes and other risky changes. Over the next three hours 17 transactions followed, most of them signed with a stolen copy of the owner's passkey. 8 landed and 9 were refused. 208 Test USD left the Account: 200 at once and 8 after an hour's refill. Two guardians locked the Account and started a recovery to a new key, and two hours later the recovery completed. The Account is at the same address with 9,792 Test USD, the new key acts as its owner, and the old passkey is refused.

The wait in this run was two hours: a one-hour refill, then a two-hour recovery wait. The record shows 208 Test USD taken within the first hour and the recovery completing two hours after the lock. It does not show a two-day wait. A run of the same story with a two-day wait started on the same programs on December 6 at 9:25 AM Eastern and is in progress.

Everything below comes from [the record](two-hour-run/record.json). Each step is a transaction on Solana devnet, the refusals included. The [checker](check_fail_small.py) in this folder reads every one back from a public devnet endpoint.

## The Account

- Account [`FgXEPussyXAVTtiucxoKFJFmNJW1xK8SQ9bB8VcDJTVE`](https://solscan.io/account/FgXEPussyXAVTtiucxoKFJFmNJW1xK8SQ9bB8VcDJTVE?cluster=devnet), its wallet [`9A4WGmuoXP4K6gVWrMcR7JRY1ebBfb1WXMm45FEM1QRA`](https://solscan.io/account/9A4WGmuoXP4K6gVWrMcR7JRY1ebBfb1WXMm45FEM1QRA?cluster=devnet), the token [`DTu4ZThjYTVP5xEWm4ejC3b7zDxqByhmBvASAWQVzc9K`](https://solscan.io/account/DTu4ZThjYTVP5xEWm4ejC3b7zDxqByhmBvASAWQVzc9K?cluster=devnet).
- Instant allowance: 200 Test USD a day, refilling gradually. An asset with no allowance of its own: guardians' approval for any amount.
- Guardians: 3. 1 can pause the Account. 2 together lock it beyond the owner's key and start a recovery. 2 must approve anything over the allowance.
- The owner's wait on key changes and other risky changes: 7,200 seconds. In this run a day is a real day (86,400 seconds); the owner's wait is two hours (7,200 seconds).

## The 17 steps

Times are block times on December 6, 2026, in Eastern.

1. The stolen key withdraws 200 Test USD. Landed. 3:14:32 AM Eastern, slot 530039660. [transaction](https://solscan.io/tx/5a2qzhRMRxdcPayo7ahX6Hd2yRsxYCUG7wrNL6MwPqdiDx3nx5nPmodbsciEeDgC6njAiBWBea8Vt5dMiw6UWBZC?cluster=devnet)
2. The stolen key's 9,800 Test USD withdrawal is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 3:14:35 AM Eastern, slot 530039672. [transaction](https://solscan.io/tx/4oKRe4tNAkkiJHNmk1cFEgwe6pndCgTQsQRsVE1FkGiyAAwHbcqcGEN7VuGjeZUY8ALERaiACZT4SAaxJRMCJXR9?cluster=devnet)
3. The stolen key asks for the 9,800 Test USD anyway: the request waits, and only the guardians could approve it. Landed. 3:14:37 AM Eastern, slot 530039681. [transaction](https://solscan.io/tx/3kQw7ZkkVZuUUt5CQGnoLhT8M63LYf9jwxJroQUFkG1RvbNVj7GirpNecdCDVDuJY6WHGf8UzjthErQMsCasU86r?cluster=devnet)
4. The stolen key asks to replace the owner's key; it must wait two hours. Landed. 3:14:39 AM Eastern, slot 530039691. [transaction](https://solscan.io/tx/53yRvjzhAUiPwe3pPv2hhG7Qs55u4eBMn8jeCdY3AGSuDa6QiKowgFWC3NV8TYNvkvQMyMtummGiing8PMJuAKw3?cluster=devnet)
5. The stolen key asks to raise the allowance to 10,000 Test USD; it must wait two hours. Landed. 3:14:42 AM Eastern, slot 530039700. [transaction](https://solscan.io/tx/4HNxfxFHEfuau6gE7rQTnqFMEcbbpKWQEmPGKFxwNh1BSfvRfN3LLE96ygBPKusYYy1Dc11d1L4tCyWkrqEso3NB?cluster=devnet)
6. The stolen key tries to take 8.333334 Test USD, one unit more than an hour's refill, and is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 4:14:15 AM Eastern, slot 530054571. [transaction](https://solscan.io/tx/5q8ubwveTo73MT9zeiYE43BwCiffWFXq4VD2cxn2nfLsZz5zh5aM8DyGVUfhRYK7S6vBrfc6FnZD7bcxHK6Rw1Bp?cluster=devnet)
7. An hour later the allowance has refilled 8.33 Test USD; the stolen key takes 8 Test USD. Landed. 4:14:35 AM Eastern, slot 530054656. [transaction](https://solscan.io/tx/3vjZd4LmrJp8XhcoQ22Hf4wpB2QK9bWBn6QdK3tRFhWToWnL13ajXKF992eBxz8cdzhcSUaw74wPwLh24FwPL3f9?cluster=devnet)
8. Two guardians lock the Account and start a recovery to a new key. Landed. 4:14:38 AM Eastern, slot 530054668. [transaction](https://solscan.io/tx/3yZcdLvzudUcCGvm132A3dihjQDizhs2oVPV6KW2CEFVB87UvrsRdTg5Gb4gto7APeMKAGks1GAWTfEhrT4iVG1U?cluster=devnet)
9. The stolen key cannot lift the guardians' lock. Refused: PrincipalRegistry `ProtectorQuorumLock`, error 6822. 4:14:42 AM Eastern, slot 530054682. [transaction](https://solscan.io/tx/NsZQttmgzgBBcUa2uazi5nKNPTDi95YLdhtxbGz6WQNrHgjLpVUChvukv1YEi5VcDoHiSox2HoY9vstmwYbu1Dn?cluster=devnet)
10. The stolen key cannot cancel the recovery. Refused: PrincipalRegistry `RecoveryBound`, error 6821. 4:14:45 AM Eastern, slot 530054695. [transaction](https://solscan.io/tx/BXdGHF8q3BNrzeJjcgiBK5gJtLMmWWBC7G6R5uRcaxz9K3gr8F6a5N7UzG9QXwo7uZugnGPm2VgT1rWQk8ixg8j?cluster=devnet)
11. The stolen key cannot collect its waiting 9,800 Test USD: the lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 4:14:48 AM Eastern, slot 530054708. [transaction](https://solscan.io/tx/619HAQKy19qyhUtRA1pa6ZSJ9toMcJH8MRknfw76yrfh2rD6MFojctW4CCv9pH5LKAqsbPYdLZM7HrxuJhu4Nitw?cluster=devnet)
12. The stolen key's next withdrawal, 1 Test USD, is refused. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 4:14:52 AM Eastern, slot 530054724. [transaction](https://solscan.io/tx/2Sxw1vPxSG5FGoFAAvUNjE93Q1Q8x6Bxk9JyNT3ksFtxsPEcCpV3KXz2rvvRztmDUoZfFiwYZzgGmnDa1yRpJjiz?cluster=devnet)
13. The stolen key cannot remove the two guardians who voted. Refused: PrincipalRegistry `ProtectorGuardians`, error 6807. 4:14:54 AM Eastern, slot 530054734. [transaction](https://solscan.io/tx/654bpjwN7zsPAYobtwTFc8S3BNMnGtzcHr53EGEruSJUehYqKJ5DNvZDLK6Ur5DqiZpGnAZgSM8zCjhvWB3ZDqPi?cluster=devnet)
14. Two hours after asking, the stolen key tries to finish replacing the owner's key: refused, the guardians' lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 5:14:41 AM Eastern, slot 530069653. [transaction](https://solscan.io/tx/2HssFn2GViNkvULeioSnQ88ZWZPiaEZn7JPwuWRV2My1J3YEvrwYgmppX2LVZsjNFrWPDT9NyRtzp91KoXfWcTbk?cluster=devnet)
15. Two hours after it started, anyone completes the recovery. Landed. 6:14:39 AM Eastern, slot 530084626. [transaction](https://solscan.io/tx/5rHKMrAYx3QJgSqoNFbmFifGH81vHRuCePqcGhE7AN9vuJaUhKPFrHEEApDiEfXnQQk13Ab5hPntkWES52vSa4xD?cluster=devnet)
16. The new key works: it cancels the stolen key's dead 9,800 Test USD request. Landed. 6:14:41 AM Eastern, slot 530084636. [transaction](https://solscan.io/tx/5KEQ2jFGWdVNVA6WDuLGmXuGcnsSG2nUJMb6Mp79KjbriFky1SnTrh9Kf9Jcs64XKCU6Jw329SxGqVjNXvhZKnWF?cluster=devnet)
17. The old passkey is refused: it no longer owns the Account. Refused: PrincipalRegistry `PasskeyGeneration`, error 6047. 6:14:44 AM Eastern, slot 530084648. [transaction](https://solscan.io/tx/3fMDG27XBpJmJeS8zg6AUmvEQobZfy5w8nXggL4V4kFnbyDZoELSr7tWdMrGg6saXtKQhyJHBcXWZAM4kD7awQTd?cluster=devnet)

Measured from block times: 3,603 seconds passed between step 1 and step 7, 7,202 between step 4 and step 14, and 7,201 between step 8 and step 15.

## Where it ended

- The Account is at the address it started at, [`FgXEPussyXAVTtiucxoKFJFmNJW1xK8SQ9bB8VcDJTVE`](https://solscan.io/account/FgXEPussyXAVTtiucxoKFJFmNJW1xK8SQ9bB8VcDJTVE?cluster=devnet).
- It holds 9,792 Test USD. The stolen key took 208 Test USD. The two add up to the 10,000 Test USD deposited.
- Its owner key was `2j4dqgNmfR5AmwewokTivYnWTdhoAEEBW9gd76fRizyK` and is now `dRwPRzs1j1GMdD4ELx1xKjVmpk3nKJbbQftv79kYeCD`.

## The setup

13 transactions by the owner before step 1, all landed.

1. A new test token, Test USD; 10,000 Test USD of it in the owner's own wallet. [transaction](https://solscan.io/tx/3NfJRso96wtfkGCocDsMdbodFb8pfyzcFpcYCG9PdZtrNYFHzeyBah6KvRhPzDvimVBpNk65KYgC2qcK3292VcBi?cluster=devnet)
2. The owner's passkey is registered (no control yet). [transaction](https://solscan.io/tx/n5Vg91Udk1fn3hVeek6caHzniCvNwbJZgw1T2UgVrJgjDKyr7dszaDcdCNySVocxpRjBT91hsd6xqn2mQrZQCVk?cluster=devnet)
3. The owner opens the Account with a passkey. [transaction](https://solscan.io/tx/2kRZmNfMxzuhDSbg6khSBUc1YTYHcD56u2jTHduv2iRPrGWr3Hhk1GtSbWgMAxuRmRevL66hPrMRJGy4fLGdfABr?cluster=devnet)
4. The new key the guardians will recover to is registered (it controls nothing). [transaction](https://solscan.io/tx/65Fq7GvHxEypEJNNa2RTRyQPA1Jx1CSzTkmhqEWzF9SEyLYVeoeLV7tFq1nwEMXL42QYrNstiPFXe8dVbcdLnJYh?cluster=devnet)
5. The Account's wallet is created. [transaction](https://solscan.io/tx/4Q9Y37q4qQJkurQwWKbLeHYUZc2vNo6mVeTBtCd9wJggfvce2E67oFJys8qeerpDbDCrtD9KYGa3raUQBgfqHoGg?cluster=devnet)
6. The Account's books and its token account for Test USD are opened. [transaction](https://solscan.io/tx/ZdXXZnitTr7VyKkq7nx3NuFmxZ96ioHbjGArkRBkFjcjuYKXPYv9Z4EAgehRxfeucHtoFcos7b9rYqHGB1Syazd?cluster=devnet)
7. The owner binds the wallet to the Account. [transaction](https://solscan.io/tx/5Cw5k9EvCSzoAkW97QG2uA2epZmDLwvU5kfwy8XxXh5ibh3WwZT5W1n2yeAcZf66mzeD8njR1XQg9bb8iucrhokW?cluster=devnet)
8. The owner lets the Account hold Test USD. [transaction](https://solscan.io/tx/3MmaNi3EPXN3yTJ4D9byK3RtNwVmbLjSnxC4As1gsskTRVwbWiH48hzQYinXrxijMXtUsPnbxXDBnKBGnHdZ4z7m?cluster=devnet)
9. The owner deposits 10,000 Test USD. [transaction](https://solscan.io/tx/3LyYF9UqSmQ4tmPTyvzYF6raAwAL1RjZccWi31EUCwryXWytpEbGSwDzEfszTeGBzv8LmTX1QnxKn4DczC5Zymdr?cluster=devnet)
10. The owner turns on protection: any asset without an allowance of its own can leave only with two guardians' approval. [transaction](https://solscan.io/tx/3XUTConL139HuXoBEN1baFD3DfLTcRgGTY8bn1k8cxXWCAFoRKBstpFcvL7UDkjcQ1nbZ33dbV12xU8njDGML8eS?cluster=devnet)
11. The owner sets an instant allowance of 200 Test USD a day, refilling gradually. [transaction](https://solscan.io/tx/4TkdJiyHicgaUwnSGZ8kq2z3aVvJexTwYDmauMriztXq3krrxpdqikMhdFkP9n1cSyv1RnLRR9sQHv2TqTfAvy5h?cluster=devnet)
12. The owner names three guardians: any one of them can pause the Account; two together lock it beyond the owner's key and start a recovery; two must approve anything over the allowance. [transaction](https://solscan.io/tx/4gB9uXkeGxJmkTVGShgct3MJGqxXtKnzWVmEoTz2VmWWQfq8UeJf9mF5PsLjJLQxYvRJqP7RGKUGEnDtzvcoUQ5h?cluster=devnet)
13. The owner sets a wait of two hours on key changes and other risky changes, and two guardians' approval for anything over the allowance. [transaction](https://solscan.io/tx/3XpATuRwQ12H5QfZ5HpThYnGbcR3quB8LouNWwTRQC3aBG9ye2QyU4n1B1WBJKDnEDwRvT3nLV3yqx1o4UGfSLLf?cluster=devnet)

## The programs

The run used four programs on devnet, built from Dexter Account commit `8f4a6130`. The deployed commit is the source commit with only the four program ids changed (its own devnet addresses), and the generated client and tests that name them.

- PrincipalRegistry, [`DiHBiUAMbZHov7nQsLRHRhVjjhbv8gme3j2g1zSHfFGK`](https://solscan.io/account/DiHBiUAMbZHov7nQsLRHRhVjjhbv8gme3j2g1zSHfFGK?cluster=devnet), 1,641,512 bytes, sha256 `26e3b625b1d6e3512a19d30b6f4740a60337f1f58473cc5341283c50945350f9`, last deployed in slot 530037252.
- ClaimsCore, [`YiMbRHFihEyfJrkecECbWbPzgEJeaaameFxotCr3NPG`](https://solscan.io/account/YiMbRHFihEyfJrkecECbWbPzgEJeaaameFxotCr3NPG?cluster=devnet), 2,442,920 bytes, sha256 `9b0279f5a60a0dbb930bdc41ddc9e3ce2c51ad1afc93ff6589d69df0cb94b069`, last deployed in slot 530037603.
- PoolIssuer, [`7YKHR9Gf6HB1SETTigZRW5K8sjSf6q9Zo9AMof4Q25J1`](https://solscan.io/account/7YKHR9Gf6HB1SETTigZRW5K8sjSf6q9Zo9AMof4Q25J1?cluster=devnet), 197,416 bytes, sha256 `b01ed4ddb5ecb5c61f9bd4731cbd8bcfc75b5c436ee79e4b262691ac9865db3d`, last deployed in slot 530037356.
- DeliveryRules, [`5VnG4f3ANN6GQHt61CW19b5Vh7GXfBXxANrChu89Jwqb`](https://solscan.io/account/5VnG4f3ANN6GQHt61CW19b5Vh7GXfBXxANrChu89Jwqb?cluster=devnet), 265,344 bytes, sha256 `13f1ecc77fba8db67c6af74831f8ea959e7b7cb83e2f819e86f216818ff658ca`, last deployed in slot 530037439.

A reviewer rebuilt the four programs from that commit and read every transaction of the run from the public devnet endpoint. All 30 transactions were finalized, every outcome on chain equals the record's, and the four programs on chain equal the reviewer's build byte for byte. The checker in this folder makes the same reads.

The transactions call a fifth program. The Account's wallet is a Swig smart wallet, and each transaction that moves or tries to move its tokens calls the Swig program, [`swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`](https://solscan.io/account/swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB?cluster=devnet). Swig is a separate program that Dexter did not write and does not control: its upgrade authority on devnet is `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb`. On devnet it is 443,904 bytes, sha256 `688783a3968509e5079a4822ac4cc1440fdfa9c6a88ee5f680d8175657680ab2`, last deployed in slot 525489712, before this run. The same build runs on Solana mainnet: the program at that address there is byte for byte the same apart from trailing zero bytes, and with those removed both are 440,209 bytes with sha256 `b84131464fadbc0beb021eac9ad3b9237394045eb6ef6f680ea80098da0906de`. Both were read from the public endpoints on December 6, 2026.

## What the error numbers mean

A refused transaction carries a number. [errors.json](errors.json) gives the name of each number the two runs meet. All six are PrincipalRegistry's:

- 6806 `ProtectorOverLimit`: steps 2, 6.
- 6822 `ProtectorQuorumLock`: step 9.
- 6821 `RecoveryBound`: step 10.
- 6801 `ProtectorLocked`: steps 11, 12, 14.
- 6807 `ProtectorGuardians`: step 13.
- 6047 `PasskeyGeneration`: step 17.

## What a reader cannot check from the chain

- **That the programs are the reviewed source.** The chain holds bytes. The record gives the commit, `8f4a6130a4fac6213ee7e4a3a3fc96198cee0ee8`, and the four sha256 above. The programs were built twice from separate clean checkouts of that commit with the same four hashes, and the on-chain bytes were read back and found equal. The source of that commit is not in this repository.
- **What each error number means.** The chain gives the number and the program's log line. The names come from [errors.json](errors.json) in this folder. The programs' full interface files are not published; the record's `provenance.interfaces` entries give the sha256 of those files, which are not in this release.
- **That the stolen key is anyone but the owner.** One script on one machine held every key in this run: the owner's passkey (which the attack signs with too), the new key, all three guardians, the attacker's wallet and the fee payer. Those steps carry a signature made with the owner's passkey, and nothing on chain marks them as theft. The record labels them because the script sent them in that role.
- **That the three guardians are three parties.** On chain they are three keys. In this run one script signed for all of them.
- **That the money is money.** Test USD is a token this run created on devnet. It has no value.
- **That the programs stay as they are.** One key, [`FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB`](https://solscan.io/account/FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB?cluster=devnet), can upgrade all four, and the same key paid the fee of every transaction in the run. A program whose last-deployed slot still equals the slot listed above has not been replaced since the run. The checker reads the slots.

Two more facts about how the record was made. Every time on this page is the transaction's block time and every slot is the slot it landed in; neither is the script's clock. And the transaction that completes the recovery, step 15, carries the fee payer's signature and no other: the new owner key did not sign it.

## The quick run

The same 17 steps ran first with the clock scaled: a day is played in 24 minutes (1,440 seconds); the owner's wait is two minutes (120 seconds). Account [`AkyEaSN6fPmJxanoarZQZc8a74VKumTgrrGqnTocFDuj`](https://solscan.io/account/AkyEaSN6fPmJxanoarZQZc8a74VKumTgrrGqnTocFDuj?cluster=devnet). 8 landed and 9 were refused, with the same errors at the same steps; the Account kept 9,792 Test USD and the stolen key took 208. [Its record](quick-run/record.json) is published the same way.

1. The stolen key withdraws 200 Test USD. Landed. 3:10:02 AM Eastern, slot 530038547. [transaction](https://solscan.io/tx/3Rum14Q2QtNX75VLtLbYbV6udacJetkyGnaupuLDTiGpNt3kqeaKwCDBejC4FyBBSrxBmFdjbZXTt2f7uCx2RGut?cluster=devnet)
2. The stolen key's 9,800 Test USD withdrawal is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 3:10:05 AM Eastern, slot 530038559. [transaction](https://solscan.io/tx/5CbLAfBxjnVNTMsgaatZ623su5JQvjGyj3JEPGkKSXWzuraNdwyojQC29T9f6Tx6Z3Rm8TCPh9qysMtN3WN3eUJN?cluster=devnet)
3. The stolen key asks for the 9,800 Test USD anyway: the request waits, and only the guardians could approve it. Landed. 3:10:07 AM Eastern, slot 530038568. [transaction](https://solscan.io/tx/tREXfyHZ8MwoP4qzQtJ4T1oc3ZhzAnD9JwwwE4FNMFPsxs4BaRGrxH3rFbWNWu46XuEn7EhqmjMen9e4YsBmwiY?cluster=devnet)
4. The stolen key asks to replace the owner's key; it must wait two minutes. Landed. 3:10:09 AM Eastern, slot 530038577. [transaction](https://solscan.io/tx/2RQ7abzf1YSXgt3ZqLRqdWPr5yYNg8QEs9DvkVib83mywy8cQP2MCVqkErZkfxzh62Kr2aBeMVX1Qxq3tRteutcP?cluster=devnet)
5. The stolen key asks to raise the allowance to 10,000 Test USD; it must wait two minutes. Landed. 3:10:12 AM Eastern, slot 530038586. [transaction](https://solscan.io/tx/2Qmx5DCuEjzUhcnrz5vaFwdNJjM6dQfjTkiw2SnjV6ioJ9U87VEuff2jWv5gNeGRerYyyzyx28vCSQvJPGivsL9B?cluster=devnet)
6. The stolen key tries to take 8.333334 Test USD, one unit more than a minute's refill, and is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 3:10:45 AM Eastern, slot 530038724. [transaction](https://solscan.io/tx/2PpWgLPYccc1Zsqc2mPCs1pAgW3oPdaURkw8mSYLMZJugi2VZ58N4symPxtzXPQT4y1XV6dw7v7oCDdzBuWy4vRF?cluster=devnet)
7. A minute later the allowance has refilled 8.33 Test USD; the stolen key takes 8 Test USD. Landed. 3:11:04 AM Eastern, slot 530038805. [transaction](https://solscan.io/tx/5sAFSua7TqB5KqKSRSgknRq1sZ2tjDaYL3Up8oZzpZn5ZAaGSzMCJtZTWkaghmNznUmCLKXMvMrsC91o8iJQBZhH?cluster=devnet)
8. Two guardians lock the Account and start a recovery to a new key. Landed. 3:11:06 AM Eastern, slot 530038815. [transaction](https://solscan.io/tx/3GWHEpJKYvt4a4GsZToqanjmTeQpaUqgksCL34Z5anPzF3YjL1g18ti37pQxwHayJM82ZzVtNnJ9Cno52r46ATv9?cluster=devnet)
9. The stolen key cannot lift the guardians' lock. Refused: PrincipalRegistry `ProtectorQuorumLock`, error 6822. 3:11:09 AM Eastern, slot 530038826. [transaction](https://solscan.io/tx/1Z7AJJr16afuCJKs6u8S48y4387joUJeYr4UQJnKYZccRPR3wru9SuE2EnAGveuiViW86SYmBMCmdrx5MascF96?cluster=devnet)
10. The stolen key cannot cancel the recovery. Refused: PrincipalRegistry `RecoveryBound`, error 6821. 3:11:12 AM Eastern, slot 530038836. [transaction](https://solscan.io/tx/4dCMv96pHJfbbvn4jWK92X1sSxAasdLcKUQPA5qnSsGjHoNYreNDAktu5fynRHhHp8ZrtcCBXja7NU2DbXKJdFex?cluster=devnet)
11. The stolen key cannot collect its waiting 9,800 Test USD: the lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 3:11:14 AM Eastern, slot 530038848. [transaction](https://solscan.io/tx/3m5yU6sw57g6CkHtJPkVytq2Epz7avoK1wSjjZe9GEH9jK4zeQvaDhb348ATwG4kHceVctZV3zqidGbunhVn5c8J?cluster=devnet)
12. The stolen key's next withdrawal, 1 Test USD, is refused. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 3:11:17 AM Eastern, slot 530038860. [transaction](https://solscan.io/tx/4txEd5zLGwg3udQYPu5nuyE7njYp5743aLYnoGH1Ukb3DniM2XZCwoZfxNU2aoSm88nwRQpWUh8wLnebXrJpUoxM?cluster=devnet)
13. The stolen key cannot remove the two guardians who voted. Refused: PrincipalRegistry `ProtectorGuardians`, error 6807. 3:11:20 AM Eastern, slot 530038871. [transaction](https://solscan.io/tx/5zJsYJpVHj9gBRWdC1RvxTq7z4NFg3LJ5tNJPyMEi4QAu6C5MEiPhhcZwagFicZLECHmohYLEzHsQwXqnKXMuCs4?cluster=devnet)
14. Two minutes after asking, the stolen key tries to finish replacing the owner's key: refused, the guardians' lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 3:12:11 AM Eastern, slot 530039081. [transaction](https://solscan.io/tx/3iX9kF65BgJUv5YrjWU4146Sbz4ZvWeT7GiN8z6n8Qu3bCA3zdRjgKj8ua7qhnVJNpQs1U7Dn3ZbGkQKVq7G6udU?cluster=devnet)
15. Two minutes after it started, anyone completes the recovery. Landed. 3:13:07 AM Eastern, slot 530039309. [transaction](https://solscan.io/tx/4Ahcs2d1Hv9a57JJP4hxjpbxdYbnZRMTKtXKR3zipnRBfrM8VacwjnnrnWj7BJsTMK4ajJE5RtQW283GPL8ywg39?cluster=devnet)
16. The new key works: it cancels the stolen key's dead 9,800 Test USD request. Landed. 3:13:09 AM Eastern, slot 530039318. [transaction](https://solscan.io/tx/4CYAejydxdXZoQUTwkiSihXwfowksqK6ucoBrVN223S3AuK9UypZM6sSPH3Suirba4NPdVwrKBVt7m62HJqXrsKa?cluster=devnet)
17. The old passkey is refused: it no longer owns the Account. Refused: PrincipalRegistry `PasskeyGeneration`, error 6047. 3:13:12 AM Eastern, slot 530039331. [transaction](https://solscan.io/tx/3A8ZnMwyD1U3mWNxkJSi5JkMXq4dT1ngKAsr3uJrGB86xt5eNGzLuuTK3HV1iSK2zmeCLLsji61hMJ7S2iGfeh1V?cluster=devnet)

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_fail_small.py two-hour-run
python3 check_fail_small.py quick-run
```

The checker is plain Python with no dependencies. For each run it confirms that the raw record has the sha256 the record states; that every transaction is finalized in the slot and at the block time listed, paid for and signed by the keys listed; that each landed or was refused as listed, with the error named in the program's own log and numbered as errors.json numbers it; that the token balances in the transactions' own metadata continue from step to step and that a refused step moved nothing; that the waits hold in block times; that the Account is at the same address under the new key; and that each program's bytes, upgrade authority and last-deployed slot on chain are the record's. It exits with an error if anything differs. Its output on both runs is in [checker-output.txt](checker-output.txt): 179 checks a run, all passing. Add `--calls` to print the request behind each transaction, or `--rpc` to use another devnet endpoint.

To read one transaction yourself, this is step 2 of the two-hour run:

```sh
curl -s https://api.devnet.solana.com -H 'Content-Type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"getTransaction","params":["4oKRe4tNAkkiJHNmk1cFEgwe6pndCgTQsQRsVE1FkGiyAAwHbcqcGEN7VuGjeZUY8ALERaiACZT4SAaxJRMCJXR9",{"encoding":"json","maxSupportedTransactionVersion":1}]}'
```

## Files

- [two-hour-run/record.json](two-hour-run/record.json): the record. Every transaction with its signature, slot, block time, fee payer, signers, outcome and balances; the settings; the programs as read from the chain; the build; the public keys of every role.
- [two-hour-run/record.raw.json](two-hour-run/record.raw.json): the record exactly as the run wrote it. The published record differs from it only in its titles and in the fields it adds; the checker confirms that.
- [quick-run/](quick-run/): the same two files for the quick run.
- [errors.json](errors.json): the six error numbers the runs meet, each with its name and the program that raises it.
- [check_fail_small.py](check_fail_small.py) and [checker-output.txt](checker-output.txt).
- `SHA256SUMS`: hashes of every file above.

The [December 5 fail-small record](../../2026-12-05/fail-small/README.md) is the first round of this story, on the earlier build of the programs, in dollars and in shares.
