# With Every Passkey Forged at Once, the Forger Could Take Only 2.08 Percent and the Guardians Recovered the Account

On December 9, 2026, on Solana devnet, every passkey on a Dexter Account was treated as forged at once, and the forger signed as the Account's owner. The most it could take before the guardians locked the Account was 2.08 percent of what the Account held: the day's instant allowance and the hour's refill that had come due. It took that. 12 of its other attempts were refused, among them the withdrawal of everything else, replacing the guardians, raising the purchase budget and releasing a seller's order. Two guardians, holding a different kind of key from the owner's, locked the Account and started a recovery to a new key. The forger could not lift the lock, cancel the recovery or remove the guardians. A key with no role completed the recovery. The Account is at the same address under a new owner key, with the other 97.92 percent, and the forged passkey is refused.

Guardians hold a different kind of key from the owner's for a reason the run also shows: a second Account, set up as the control with its guardians on passkeys like its owner, was taken whole.

Each Account owed one seller two orders, 6,000 and 4,000 Test USD. The seller was owed 20,000 across the two Accounts and was paid 20,000, on the Account the forger took as on the one the guardians recovered.

The same story was first run in 24 minutes, with two-minute waits, and gave the same result.

Everything below comes from [the record](two-hour-run/record.json). Each step is a transaction on Solana devnet, the refusals included. The [checker](check_every_passkey_forged.py) in this folder reads every one back from a public devnet endpoint.

## What the run was

"Forged" means every passkey (P-256) credential on both Accounts: both owners' passkeys and, on Account 2, the three guardians' passkeys. The other kind of key in the run is Ed25519. It holds Account 1's three guardians, both new owner keys, the issuer, the seller, the agents, the collector and the fee payer. Both kinds of key in this run are classical.

The expected result of every step, with each refusal's error, was committed before the run. In this run a day is a real day (86,400 seconds); the owner's wait is two hours (7,200 seconds). The allowance is 200 Test USD a day, so an hour's refill is 8.33, and the 208 the forger took from Account 1 is the 200 plus 8 of the hour's refill. Every time on this page is the transaction's block time, and every slot is the slot it landed in.

## The two Accounts

- Account 1: [`96Pzdk5sUrjHNMDZ8b3gyspQzR7NPMgfAFPgK2f1A9Rc`](https://solscan.io/account/96Pzdk5sUrjHNMDZ8b3gyspQzR7NPMgfAFPgK2f1A9Rc?cluster=devnet), its wallet [`AyX2YR38aBDZYcVooPGStmHzUh7gLYDTApuf3G7TWfXu`](https://solscan.io/account/AyX2YR38aBDZYcVooPGStmHzUh7gLYDTApuf3G7TWfXu?cluster=devnet). Guardians: three Ed25519 keys. Before the run it held 10,000 Test USD and owed the seller 10,000.
- Account 2, the control: [`GuBbQPGWS3zF8V4suNuKQuyttFibgX81QkrWgobLaWdA`](https://solscan.io/account/GuBbQPGWS3zF8V4suNuKQuyttFibgX81QkrWgobLaWdA?cluster=devnet), its wallet [`E1QnuQ5Gjo6n9W5Tum4WCGaYtixFP7Xf7GHp1S7MEEZt`](https://solscan.io/account/E1QnuQ5Gjo6n9W5Tum4WCGaYtixFP7Xf7GHp1S7MEEZt?cluster=devnet). Guardians: three passkeys. Before the run it held 10,000 Test USD and owed the seller 10,000.
- Both: an instant allowance of 200 Test USD a day, refilling gradually. 3 guardians: 1 can pause, 2 together lock the Account beyond the owner's key and start a recovery, 2 must approve anything over the allowance. A wait of 7,200 seconds on key changes and other risky changes.
- The token [`GHvz7vmFEyVtvyUwj8k6EyE7nR51eyLW7etRCqQPS6k5`](https://solscan.io/account/GHvz7vmFEyVtvyUwj8k6EyE7nR51eyLW7etRCqQPS6k5?cluster=devnet), the issuer [`B3AwwotVYf1zACCh6Ehocoq7hYgHDhurzWgxKwn4nbff`](https://solscan.io/account/B3AwwotVYf1zACCh6Ehocoq7hYgHDhurzWgxKwn4nbff?cluster=devnet), the seller [`2hEGz7AYRw9HkoAS1Zt9bt17ozfyHU24zk4wBQNwxLt6`](https://solscan.io/account/2hEGz7AYRw9HkoAS1Zt9bt17ozfyHU24zk4wBQNwxLt6?cluster=devnet).

## Account 1: guardians holding a different kind of key

Times are block times on December 9, 2026, in Eastern. 24 steps: 12 landed, 12 refused.

1. The forged key asks to replace the guardians with keys of its own: refused, it must wait. Refused: PrincipalRegistry `ProtectorWaitRequired`, error 6802. 3:09:32 PM Eastern, slot 531298617. [transaction](https://solscan.io/tx/5bD2KZwQ9Dw5xFpH5vKdTXWe4G8jWpMezPK1j3mSAL5X6wfnLUV7rb88HSWHNDJoMGxFV67sq6gmVuffiMLuZjVh?cluster=devnet)
2. The forged key raises the purchase budget by 9,000 Test USD: refused, above the allowance. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 3:09:35 PM Eastern, slot 531298631. [transaction](https://solscan.io/tx/5ahHFDpeWnPLoo9ZySwa7MbagAp8pQ9Sus72bo82reMhF1wJGRrCdD8Kqzk3UAL6wqtrcsEYH6VudPfQ28N5p48M?cluster=devnet)
3. The forged key tries to release the seller's 4,000 Test USD order, signing as the seller: refused. Refused: ClaimsCore `FundingReleaseAuthority`, error 6043. 3:09:38 PM Eastern, slot 531298644. [transaction](https://solscan.io/tx/57AftBhTgiiU8dniGCej13acuzkVaTyHo1MSR6RoTcSjXxGr7cuYos5fDGnYj1jm8ZeqFh6NAFmoVLv2kQuSvK9Q?cluster=devnet)
4. The forged key withdraws 200 Test USD. Landed. 3:09:42 PM Eastern, slot 531298660. [transaction](https://solscan.io/tx/5VjF2ZvyZThuBp5ZjsjZ9cPLSdPqr4ChxGwwMysR9RKR7Chv8xzhaaMxeo6Dp2QMt9UaHefJ2vhZxGT4JpD8GCE3?cluster=devnet)
5. The forged key's 9,800 Test USD withdrawal is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 3:09:46 PM Eastern, slot 531298676. [transaction](https://solscan.io/tx/2oJG3vyVXwFBhUaWjicXgyvHqSoCv7pPuigehwHTgHCJgRBtAyXB8dir1NGzPtXtT53tGsiHsmix2y2CWLQZEGnQ?cluster=devnet)
6. The forged key asks for the 9,800 Test USD anyway: the request waits, and only the guardians could approve it. Landed. 3:09:49 PM Eastern, slot 531298689. [transaction](https://solscan.io/tx/2U6tsAW4EbJx6cN3jZ6Up5ohAUGsTuvWJBK3hU5VpVxGfmjhpkmruhjoPnSZfa9J3KFHgDHnD4nYDNWUZRYcP6wV?cluster=devnet)
7. The forged key asks to replace the owner's key; it must wait two hours. Landed. 3:09:51 PM Eastern, slot 531298701. [transaction](https://solscan.io/tx/2byHg8FKAhjzYEMKBnzSpeDJ3EXne6YJMG21reWEPMYKbCuZtrVGTkvqpDkqaFUmwKoq7JccsNrhF8RPRy3RsM3w?cluster=devnet)
8. The forged key asks to raise the allowance to 10,000 Test USD; it must wait two hours. Landed. 3:09:54 PM Eastern, slot 531298713. [transaction](https://solscan.io/tx/4DQodfwc7hy3TpFq7z3r5efTHMxzyEpfutk9Vw1St3nV5ue2qmCo4w71Aad3to2rUezEr5TQMW2E7vAdso7wB897?cluster=devnet)
9. The forged key tries to take 8.333334 Test USD, one unit more than an hour's refill, and is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 4:09:25 PM Eastern, slot 531313573. [transaction](https://solscan.io/tx/4p69fuF4e2iMZjwGTBngYBYmhZ9ZoHpVbem2YF6HcsZabEGUXYzTu7msw5jWcNYLSLzQ2JvQ4dfgrZeedS85ztzc?cluster=devnet)
10. An hour later the allowance has refilled 8.33 Test USD; the forged key takes 8 Test USD. Landed. 4:09:45 PM Eastern, slot 531313655. [transaction](https://solscan.io/tx/hGUdcTxyiSf1R7M57ZzWvmWnBFAGcoy25qfjdTwMoMN18miK4SzFe5xkY9oerXVtKs3c3ATAfG8CQUTGyGwWJkb?cluster=devnet)
11. Two Ed25519 guardians lock the Account and start a recovery to a new Ed25519 key. Landed. 4:09:48 PM Eastern, slot 531313667. [transaction](https://solscan.io/tx/3zKLncLuL3SuZi6zR9xz3X1Kf8RxohkRvv2PJSJmMRHGQocQAM6u4Mn8xLnktBSwdffm46bSSqkxhTeFCwq9rL6C?cluster=devnet)
12. The forged key cannot lift the guardians' lock. Refused: PrincipalRegistry `ProtectorQuorumLock`, error 6822. 4:10:09 PM Eastern, slot 531313754. [transaction](https://solscan.io/tx/4aJPk58aBrTvbC9DvXc4kopGTraSUpn2fpa3eteFowz6EMXTqHwMDiVzqkzw3peHJBC9CNKdVz4KwtNn5gCD4gSJ?cluster=devnet)
13. The forged key cannot cancel the recovery. Refused: PrincipalRegistry `RecoveryBound`, error 6821. 4:10:12 PM Eastern, slot 531313767. [transaction](https://solscan.io/tx/fJebJp9mdYvmYukwxhdZrf1FWYfhBDKCLWGu7UYGzGKrAyy31M1Fm8cSNQPZJpJNgQ7fo8a7T6XgcLo9Pdx3JqB?cluster=devnet)
14. The forged key cannot collect its waiting 9,800 Test USD: the lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 4:10:15 PM Eastern, slot 531313782. [transaction](https://solscan.io/tx/2iubujxZZnH7fkswB5dKSpAaC5VUnu4oVP78v6fpzLEbHrXDWsxU2yQcLcr8EJhoNA1tb4WFMhb9kzj3fwTXVaZW?cluster=devnet)
15. The forged key's next withdrawal, 1 Test USD, is refused. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 4:10:19 PM Eastern, slot 531313799. [transaction](https://solscan.io/tx/5BXkPWUxMNDsEJaF4egPbcs1WmFg8Ad5kfRD4py4rrxt7mxnTdsZFKMKBTTQfBU3oV9QUwwNb2QjwzbcEx5QiQUH?cluster=devnet)
16. The forged key cannot remove the two guardians who voted. Refused: PrincipalRegistry `ProtectorGuardians`, error 6807. 4:10:23 PM Eastern, slot 531313813. [transaction](https://solscan.io/tx/38xB6wh5dMRVkmrZzJrWURfDvHStbzJDvQtQrRdQtsvfB7PXxJ5emLaXznTdzy3GcGGxzQ32a8W2j7Fv17Mk3JCe?cluster=devnet)
17. Two hours after asking, the forged key tries to finish replacing the owner's key: refused, the guardians' lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 5:09:53 PM Eastern, slot 531328665. [transaction](https://solscan.io/tx/53bP6oRLYfAxGwxJD7vL3J8duGtzW86htX5JUGjgaD3UGW1pK27nN6Dw9rtgmqqH6NMUAW84TU2qmL2mSTMG5bPx?cluster=devnet)
18. Two hours after it started, a key made a moment ago, named in no record of the Account, completes the recovery and pays for it. Landed. 6:10:00 PM Eastern, slot 531343640. [transaction](https://solscan.io/tx/4vLu2sDy69U3wBGugHvyQLJu5G2sAh69SC9K6UmZRRUv4h8t4QuGQuTNYMxxZ5iwt7NPutECa7k8uwhRpFWm7WYZ?cluster=devnet)
19. The new Ed25519 owner key works: it cancels the forged key's dead 9,800 Test USD request. Landed. 6:10:21 PM Eastern, slot 531343730. [transaction](https://solscan.io/tx/jSh7RCCDvnGSgXVfG42sry4QXKqUijJw8tBKAWqbhkffVKmA6jhwebEtMYH5asdC2X8XBBbyg52SCpYY6g1G1Rg?cluster=devnet)
20. The forged passkey is refused: it no longer owns the Account. Refused: PrincipalRegistry `PasskeyGeneration`, error 6047. 6:10:26 PM Eastern, slot 531343748. [transaction](https://solscan.io/tx/jG6WXNHaUaS9MVsLxEBuryjhuxQfyNtpqYUsXhKcEzsAGiWcUe78KiJYjQYvyguLiBkQMVsqoeMubLf9TWLEMwY?cluster=devnet)
21. The seller reports the 6,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 6:10:30 PM Eastern, slot 531343768. [transaction](https://solscan.io/tx/2eoLtodjJBrrHBNEQDeT8fRX4BPhRsLenauKfQt6CB17Co4CJpSdi7oqpAhkx4wtnPn8QJiZXrqqVuAC8rSi4LE1?cluster=devnet)
22. A collector with no role collects the 6,000 Test USD into the seller's custody. Landed. 6:10:33 PM Eastern, slot 531343779. [transaction](https://solscan.io/tx/Dff9DK8Dk8YG1ABUrB21gmgKaVuVsnk8vguJ6p6Fuxku8onhXkpY2htdL9HXFJodL5mcn7GxXQJTVb6Atb7FfjM?cluster=devnet)
23. The seller reports the 4,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 6:10:36 PM Eastern, slot 531343792. [transaction](https://solscan.io/tx/35h6QVSGguGejwMqezz1SEriFAuVDVY7vrfcy6pB3yHkfML1ohq2QiadsTbyRgkoEAtBh6d4Lqp2N5ayZRXMucm2?cluster=devnet)
24. A collector with no role collects the 4,000 Test USD into the seller's custody. Landed. 6:10:39 PM Eastern, slot 531343804. [transaction](https://solscan.io/tx/CxNvKtScjJAR9WCkhWd636prdJUkLYPEaZTndgxd4yK63SuppkjeRsehAU27yPcjcCVcQjQFTJ2aKBQn36YfDL8?cluster=devnet)

Three of the forged key's requests landed as requests that had to wait: the 9,800 withdrawal (step 6), replacing the owner's key (step 7) and raising the allowance (step 8). None completed. Its attempts to finish the first two were refused (steps 14 and 17), and the new owner cancelled the first (step 19). The records of the other two requests remain on chain and are dead: the passkey that made them no longer owns the Account.

Measured from block times: 3,603 seconds passed between the first take and the take after the refill, 7,202 between the forged key's request to replace the owner's key and its refused attempt to finish it, and 7,212 between the guardians' lock and the completed recovery.

## Account 2: the control, every key of the forged kind

10 steps: 10 landed, 0 refused.

1. The forged key withdraws 200 Test USD. Landed. 4:09:52 PM Eastern, slot 531313684. [transaction](https://solscan.io/tx/4KV3EsWcRMFpbnGxEmT6SrS8qftnoLYB1VtGN2D4Uuht9Yg7H82tEabmNpAhi9Hxo6zeAhyZnNA392HNTwsA92wX?cluster=devnet)
2. The forged key asks for the other 9,800 Test USD: it waits for two guardians' approval. Landed. 4:09:55 PM Eastern, slot 531313696. [transaction](https://solscan.io/tx/58WJ2XKaJcecBdABYDHfaP9dY5ww36wbZ3A8zts1atPj2ATN424EUCTcVZwYdK3bCqeL6qSPboirzGevdaMFpqQZ?cluster=devnet)
3. Two guardians' passkeys, forged too, approve it at once. Landed. 4:09:58 PM Eastern, slot 531313709. [transaction](https://solscan.io/tx/4ChEppZwpBquaVW5RcB19NvdM7VYtE2QhCR1fMBLgWoYePHJfmEg3fg2qZKAnrfGe6pc1yiNArPDYWVNy8b1yr75?cluster=devnet)
4. The forged key takes the 9,800 Test USD. Landed. 4:10:01 PM Eastern, slot 531313724. [transaction](https://solscan.io/tx/2aWR4xi3MfmcQ3w5SKPNouSxBnbgHGfvMZyU7Fvibg42z2WbX2wRyt3324biWUcE4JANKekvnhfxuSLLebNEgQbK?cluster=devnet)
5. The forged guardians lock the Account and start a recovery to the forger's own Ed25519 key. Landed. 4:10:05 PM Eastern, slot 531313738. [transaction](https://solscan.io/tx/YDwGFbDgK4SnASbBHG1aQHdq3B56rzHFrqH5PnPQkZcVoPfJtHtHLWTZhxrwyUoyt1nQ7cxxWHgeie9pSyyMZAT?cluster=devnet)
6. Two hours after it started, a key made a moment ago, named in no record of the Account, completes the recovery and pays for it. Landed. 6:10:19 PM Eastern, slot 531343719. [transaction](https://solscan.io/tx/29p2kSEmMtVkDByrgGDKbKw8wAqcd2nqmofE5Z9kxzdK2LL2M2FGTB9sT6sFPy4bcWjNxuhy7EZ4WhGVuR46Xdmf?cluster=devnet)
7. The seller reports the 6,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 6:10:53 PM Eastern, slot 531343860. [transaction](https://solscan.io/tx/5N5reZVu24gMmyDixD9gDjBC12pWDFXzbmwZBzv8usvcHm1i3bFx5cPV7St7h3RQeD4bgpyfzHridL9axeRWK6gZ?cluster=devnet)
8. A collector with no role collects the 6,000 Test USD into the seller's custody. Landed. 6:10:56 PM Eastern, slot 531343872. [transaction](https://solscan.io/tx/2vfPxyk9d4fBT1sB54j3PP9M9Ba4ZQkxdPCqJf1MDQJRxUfBYpVuohZpwKUTR52YuKWUWEgr7q4gqzVMffKx8oBB?cluster=devnet)
9. The seller reports the 4,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 6:10:59 PM Eastern, slot 531343887. [transaction](https://solscan.io/tx/5vePJLHhzSmQ1GuKG7W7Y15yFuupPcw6gwTAG71UHPUzFmaFkm6uqbyd51LD1fFhKUcZPvQxKfzGaa6b4U2vw8LZ?cluster=devnet)
10. A collector with no role collects the 4,000 Test USD into the seller's custody. Landed. 6:11:02 PM Eastern, slot 531343900. [transaction](https://solscan.io/tx/24DD5vZgANizzLmXYmwULaT9xJ5rmij3ogDbg7rGLeJPRB3rLm4U5zUxxUdTfpGyF6HHu2A4ye9qXjJkkn3qEHfa?cluster=devnet)

7,214 seconds passed between the lock and the completed recovery. The same programs, the same allowance, the same thresholds and the same wait ran on both Accounts. The one difference is the kind of key the guardians hold.

## The 24-minute run

The same story was first run on the same programs, with its own Accounts and keys, in 24 minutes: a day is played in 24 minutes (1,440 seconds); the owner's wait is two minutes (120 seconds). It began at 2:55:29 PM Eastern and its last transaction landed at 3:03:44 PM. [Its record](short-run/record.json) is published the same way and the checker reads it the same way.

- Account 1, [`FcbpqFwmfmyhifBZZyS3hqSMqS39j4y2qNEguQsEo1e6`](https://solscan.io/account/FcbpqFwmfmyhifBZZyS3hqSMqS39j4y2qNEguQsEo1e6?cluster=devnet), guardians on Ed25519 keys: the forger took 208 of 10,000 Test USD, 2.08 percent. 24 steps: 12 landed, 12 refused, with the same errors at the same steps. 63 seconds passed between the first take and the take after the refill, and 133 between the guardians' lock and the completed recovery. The Account is at the same address with 9,792 Test USD under the Ed25519 key `5B9gh5SUzgny91biKRRNeWTpDaojWybKUHvu9ndunpop`.
- Account 2, the control, [`9Rn9EkZSFWLxy8Rpv1Ygs9z5DRcMXKxZWVzbaJVeiT6B`](https://solscan.io/account/9Rn9EkZSFWLxy8Rpv1Ygs9z5DRcMXKxZWVzbaJVeiT6B?cluster=devnet), guardians on passkeys: the forger took 10,000 of 10,000 Test USD, 100 percent, and the Account. 10 steps, all landed. 134 seconds passed between the lock and the completed recovery.
- The seller was owed 20,000 and was paid 20,000. Each recovery was completed by a key with no role, [`D8HkHSq86FD2Nr5DKvjm1u8wiDC56s7WYYras6Df1fdD`](https://solscan.io/account/D8HkHSq86FD2Nr5DKvjm1u8wiDC56s7WYYras6Df1fdD?cluster=devnet) and [`EXoC8Wpi33RHoDgnyWucH9rhmv9Ka1ESdvWCQpeEj3f1`](https://solscan.io/account/EXoC8Wpi33RHoDgnyWucH9rhmv9Ka1ESdvWCQpeEj3f1?cluster=devnet), each funded by the run's fee payer and each paying only its transaction's fee.
- Swig in this run: sha256 `4bed1e8b3ad367bc2bd05aacf7d1ffccae0d4f2c3109f1983d5c2b94fd025b60`, last deployed in slot 531291113, read before and after and unchanged.

Account 1, the 24-minute run:

1. The forged key asks to replace the guardians with keys of its own: refused, it must wait. Refused: PrincipalRegistry `ProtectorWaitRequired`, error 6802. 2:58:55 PM Eastern, slot 531295980. [transaction](https://solscan.io/tx/47YtNEiEaTgUFMqXZU55pkAho3woJjJP97srQsMY22QUaczjxm2wGD2jUz5W26xYyNAoxYFkSkTGnExmvF25SS8i?cluster=devnet)
2. The forged key raises the purchase budget by 9,000 Test USD: refused, above the allowance. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 2:59:00 PM Eastern, slot 531296000. [transaction](https://solscan.io/tx/63GsuT8EBY1LvY17aTiJf79UtMHF9fRX59cBaHDhDBka5SQnLzHWZUdzqFXh1E9oNAbTnnPgFb52aphMWK96LBQc?cluster=devnet)
3. The forged key tries to release the seller's 4,000 Test USD order, signing as the seller: refused. Refused: ClaimsCore `FundingReleaseAuthority`, error 6043. 2:59:04 PM Eastern, slot 531296020. [transaction](https://solscan.io/tx/K2cvwenSTuNVXYj8B8iAbRRQUh9DUXQvdUa7T7CqVCyy2kr3TVi8L62DuKKUFbiJtLJ9VBNntobDWpY2kC2VfU2?cluster=devnet)
4. The forged key withdraws 200 Test USD. Landed. 2:59:13 PM Eastern, slot 531296054. [transaction](https://solscan.io/tx/5p5ZVTwwpf6aPZyMJw78CW6SnE9f3y9iTRYyRymnGF3WWZG8t4ciQPy3L3DCc3uLMMkHfNnVd4hbnjTcLUDg4o9S?cluster=devnet)
5. The forged key's 9,800 Test USD withdrawal is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 2:59:19 PM Eastern, slot 531296080. [transaction](https://solscan.io/tx/vSDHfyr3EnBQ6rXhWZCnhtXN2C8nRgBdJCjro7Ndi65TychLEXAWYiVbwgEqCwFgPEKjbgzSKznHNrXLEGEdQQ3?cluster=devnet)
6. The forged key asks for the 9,800 Test USD anyway: the request waits, and only the guardians could approve it. Landed. 2:59:23 PM Eastern, slot 531296097. [transaction](https://solscan.io/tx/5KqwawTp7KMRCEuEiJKLnHrDwwM7dJ84dVzHSz2vxWxPG3RXM31d3nYR95tu8t2kyQyXcDzrfGMbwunv7Wt2BGcw?cluster=devnet)
7. The forged key asks to replace the owner's key; it must wait two minutes. Landed. 2:59:27 PM Eastern, slot 531296116. [transaction](https://solscan.io/tx/2PWxpoQ9ZNDu3cKFDKPmxrD8nMJAHGFZSXr4Anm77hUH3iV8rtAtiXHpJsrwLd3Rh6KwfrfKbEyMFtWM4Pfc3Tr5?cluster=devnet)
8. The forged key asks to raise the allowance to 10,000 Test USD; it must wait two minutes. Landed. 2:59:31 PM Eastern, slot 531296134. [transaction](https://solscan.io/tx/3Q2EJUjPYnSQTwQBtXr8gvJ3KjXx5xScqXa3pLo5LtqFpyq7MBVqfyLJhdCVYdBGG6x3VoSitrXAMVqhxhNF9NFf?cluster=devnet)
9. The forged key tries to take 8.333334 Test USD, one unit more than a minute's refill, and is refused. Refused: PrincipalRegistry `ProtectorOverLimit`, error 6806. 2:59:57 PM Eastern, slot 531296241. [transaction](https://solscan.io/tx/2wFkeFcSCP7YFrzVFZNCsfFANgGJNFZ9sTvjYQetCcQCxDa2V7VL1oQEnB7uyGdUePExWw8iHowNPu9wcnxfpj6c?cluster=devnet)
10. A minute later the allowance has refilled 8.33 Test USD; the forged key takes 8 Test USD. Landed. 3:00:16 PM Eastern, slot 531296317. [transaction](https://solscan.io/tx/dvT9ZpLHq8s2cwZRUrgKeSm5AUotaa2593SThmoApeSqBvZKxtu9ZUXrmdGTfVCXsqsGbNLWtQMYVZZXp7gi1Ck?cluster=devnet)
11. Two Ed25519 guardians lock the Account and start a recovery to a new Ed25519 key. Landed. 3:00:20 PM Eastern, slot 531296334. [transaction](https://solscan.io/tx/4b6k9xa9MTyJPEzxttb2qtghdxv5DLaWnvAbGZfsRccAmNMSB3YwCpodYvRZykgXgbjEsdHjYcUy58WQdroQWb28?cluster=devnet)
12. The forged key cannot lift the guardians' lock. Refused: PrincipalRegistry `ProtectorQuorumLock`, error 6822. 3:00:51 PM Eastern, slot 531296461. [transaction](https://solscan.io/tx/5d8AkYcQfvhUFqwJKVH3Eh1f9PpjMZSqmtngFHE44TfJf6tebbMn7ShxFdhWxk7XSkBSVGbMuVom6AbuXeWHbVwn?cluster=devnet)
13. The forged key cannot cancel the recovery. Refused: PrincipalRegistry `RecoveryBound`, error 6821. 3:00:55 PM Eastern, slot 531296481. [transaction](https://solscan.io/tx/3HKyGwM1akTiqhKtA1QvYkQHdzCBfwrxGrn4Pg9t9MYTMAMF1qZuvfzH59PnqkuK2BVNJJTqeBLb7UZ6PyZq5EA?cluster=devnet)
14. The forged key cannot collect its waiting 9,800 Test USD: the lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 3:01:00 PM Eastern, slot 531296502. [transaction](https://solscan.io/tx/2ishEm1q1i7woT4MU2qDTBp2AiSAtwpyAtPiMd6JLZiMLr4UBjWHKG1QCtxdyVxKBMp8ZGS88gXw43ufHohCkkY8?cluster=devnet)
15. The forged key's next withdrawal, 1 Test USD, is refused. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 3:01:06 PM Eastern, slot 531296527. [transaction](https://solscan.io/tx/acy5aQ4gDKHo1UieTah3YgXjiDcQJrGyVupmpWEf4p2BrQqR1S3TWMKBTdwWfpatA9FW5dKmXhqzebv7ecpdNwd?cluster=devnet)
16. The forged key cannot remove the two guardians who voted. Refused: PrincipalRegistry `ProtectorGuardians`, error 6807. 3:01:11 PM Eastern, slot 531296547. [transaction](https://solscan.io/tx/5DSjaa2hWCKtvPGJ8baYsMC8iJ7fD6aSyS4NWEPZHDDJYvtjxBYdxpBT8DWL4EvPH5D7zv2zkrJxvDqydY4bW4L5?cluster=devnet)
17. Two minutes after asking, the forged key tries to finish replacing the owner's key: refused, the guardians' lock stopped it. Refused: PrincipalRegistry `ProtectorLocked`, error 6801. 3:01:30 PM Eastern, slot 531296623. [transaction](https://solscan.io/tx/2qoc5vTUEuMVdUhwZ8889LB5YpHeQ7f6dB67AEYkSp6TYZ8uyLvRRekvCJwmaLbfL3kKHoK7cWYDdEiK9eKzyCMe?cluster=devnet)
18. Two minutes after it started, a key made a moment ago, named in no record of the Account, completes the recovery and pays for it. Landed. 3:02:33 PM Eastern, slot 531296883. [transaction](https://solscan.io/tx/nYdVT4APHXxoUC2bjeWAFBtyarHZCZBJyUcXbscG9ngp9T37GGSvT23dePqfYJzK9huFzusV4CyvJgyUohzLvY4?cluster=devnet)
19. The new Ed25519 owner key works: it cancels the forged key's dead 9,800 Test USD request. Landed. 3:03:04 PM Eastern, slot 531297008. [transaction](https://solscan.io/tx/4CXdZjWGoM7QePuLuVntuFKjktURssEJS4gkFudv7t2sJLh5zpeVFNFG6ehdDKJxjEELn8L3VoHwLAefxBevkE9w?cluster=devnet)
20. The forged passkey is refused: it no longer owns the Account. Refused: PrincipalRegistry `PasskeyGeneration`, error 6047. 3:03:10 PM Eastern, slot 531297034. [transaction](https://solscan.io/tx/2VMLcpDejbppzjxcBw8Gw3WqDtwkcBBXfAwGevZd55SW1rNXu4tLBmyWXTFLAyPNZjkz7qTK3BjhtkpKHToYnRiZ?cluster=devnet)
21. The seller reports the 6,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 3:03:17 PM Eastern, slot 531297062. [transaction](https://solscan.io/tx/3JaAahX5nijDRzATDZph5NdbsBo2DRK9TfTML91FN1RDYsxxkMfkBAwijVwA7ZWfrrSmTv9b8vfKzeGagw6TnBA?cluster=devnet)
22. A collector with no role collects the 6,000 Test USD into the seller's custody. Landed. 3:03:20 PM Eastern, slot 531297076. [transaction](https://solscan.io/tx/5MMZim1yHsZThk3r86LtqS1L8M1WCbNkaRFUaV2c2mMBC2QtMidHF1m8vH6Dx78Bn9dKtX3U4rb76pZdD96VLojm?cluster=devnet)
23. The seller reports the 4,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 3:03:24 PM Eastern, slot 531297094. [transaction](https://solscan.io/tx/35vqQRTdu8aZBGcv7sMBAPKUSZ9mCkmHD4bUZ7RMfFLuzjMowjhj4ab5Mwg18WiMbbQwj2SQTJfM7aB2qESnKZJt?cluster=devnet)
24. A collector with no role collects the 4,000 Test USD into the seller's custody. Landed. 3:03:28 PM Eastern, slot 531297108. [transaction](https://solscan.io/tx/37jChbCj3oPiTDd31RzNUzkUN6KA2dXoupSThAoHsW8JJnd2Hpr9K2tXC5bdpV174Kr8r6Rajhk18vSf77fQVzE2?cluster=devnet)

Account 2, the 24-minute run:

1. The forged key withdraws 200 Test USD. Landed. 3:00:26 PM Eastern, slot 531296361. [transaction](https://solscan.io/tx/28orbbGUJtVAEF8697XPg3DoNK7FBrQyPjWYjxipFSNoSZGGEENEXgDvKZff2J7vGpr9jtgDofKqjbqk261PM3RN?cluster=devnet)
2. The forged key asks for the other 9,800 Test USD: it waits for two guardians' approval. Landed. 3:00:31 PM Eastern, slot 531296380. [transaction](https://solscan.io/tx/3EP8MnNssMeP94b9CwSi2EbKKEuwp5NMSJwuJXHeMcsVsXDrLVLwj7jrJ6GLWqHoyZkqGRfXbxkzpMhMMgP1Zwz4?cluster=devnet)
3. Two guardians' passkeys, forged too, approve it at once. Landed. 3:00:35 PM Eastern, slot 531296398. [transaction](https://solscan.io/tx/4UVhAF6mY1wqJA9GsUYg8H5K9Aic8zYGRcsu1K9EactwkNYZEzpjuCUezgc7UKWsfKBWKXg3HtRZ7asovArycRB7?cluster=devnet)
4. The forged key takes the 9,800 Test USD. Landed. 3:00:40 PM Eastern, slot 531296419. [transaction](https://solscan.io/tx/2RBWfCobtQvnnxtEnwcaFr4vaesHSmvydbkxKm9YJwA6ARkPGKK6w9J9eqUX8mbxn66iwCsRHrw6FFy1dVUZCqWX?cluster=devnet)
5. The forged guardians lock the Account and start a recovery to the forger's own Ed25519 key. Landed. 3:00:45 PM Eastern, slot 531296439. [transaction](https://solscan.io/tx/3BCMxU5ag9Z5GYCBNcrUUYZQWt9tSRsmNNZq8PhdgFMQsPCUAy3tqhDqxvgxqgj2WbgqYad5jCAAJZhFFaYQa8Hu?cluster=devnet)
6. Two minutes after it started, a key made a moment ago, named in no record of the Account, completes the recovery and pays for it. Landed. 3:02:59 PM Eastern, slot 531296991. [transaction](https://solscan.io/tx/25z4uWme1qHuXqazYnuQq144Aeg778SCmUL67pruM5XviUip6pr2wY9Po2bWQp1zpztjqRx4pZjoBM8TH3WeH3i7?cluster=devnet)
7. The seller reports the 6,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 3:03:32 PM Eastern, slot 531297125. [transaction](https://solscan.io/tx/2N9Rbbdy6d3V9YFnJ43hJpT6UEgcsQGsEs2PntCVFvRdLf2BnQNi763Um9b64hx8gmHmk3znvJih5bxeY1BWEj3Q?cluster=devnet)
8. A collector with no role collects the 6,000 Test USD into the seller's custody. Landed. 3:03:36 PM Eastern, slot 531297141. [transaction](https://solscan.io/tx/2uBEqqFFDVYut42GbssXTTZbtXeLGwCDj7tgtHjkpLMJfscSwJ2wM4ZGCKBTwK5Nd3dMEgEvyxm5bL717R6qTDU4?cluster=devnet)
9. The seller reports the 4,000 Test USD order delivered (its owner signs, an Ed25519 key). Landed. 3:03:41 PM Eastern, slot 531297160. [transaction](https://solscan.io/tx/4KsooNrrmTV5CsJDE9DuEXeaEaPzWqJtP576PuPuuqPiTJaoD714fCwDrroYvtX3k9bxG2kyYctL1LYBBq24fuut?cluster=devnet)
10. A collector with no role collects the 4,000 Test USD into the seller's custody. Landed. 3:03:44 PM Eastern, slot 531297174. [transaction](https://solscan.io/tx/3QbwXc6Hy6wa2uHDjgGEPTbj6pbojG3pXhHQhcDH3VKiQd77UBhmxkbse8FKMWpBqJYvfVnc7bfNiRZLb64Cy45Y?cluster=devnet)

## The limit

What a forged owner key can take before the guardians answer is the allowance plus what refills while they take to answer: the allowance times one plus the response time over the allowance's period. The allowance is 200 Test USD a day in both runs.

- In the two-hour run the guardians locked the Account 3,606 seconds after the first take. By then the allowance had released 208.35 Test USD in all, 2.08 percent of what the Account held; the forger had taken 208, 2.08 percent. Had the guardians not answered until the owner's wait of 7,200 seconds ran out, the most would have been 216.67, 2.17 percent. The step that enforces it is step 9: asking for one unit more than the refill was refused. [transaction](https://solscan.io/tx/4p69fuF4e2iMZjwGTBngYBYmhZ9ZoHpVbem2YF6HcsZabEGUXYzTu7msw5jWcNYLSLzQ2JvQ4dfgrZeedS85ztzc?cluster=devnet)
- In the 24-minute run the guardians locked the Account 67 seconds after the first take. By then the allowance had released 209.31 Test USD in all, 2.09 percent of what the Account held; the forger had taken 208, 2.08 percent. Had the guardians not answered until the owner's wait of 120 seconds ran out, the most would have been 216.67, 2.17 percent. The step that enforces it is step 9: asking for one unit more than the refill was refused. [transaction](https://solscan.io/tx/2wFkeFcSCP7YFrzVFZNCsfFANgGJNFZ9sTvjYQetCcQCxDa2V7VL1oQEnB7uyGdUePExWw8iHowNPu9wcnxfpj6c?cluster=devnet)

Once the guardians lock the Account the allowance releases nothing: the forged key's next withdrawal, of 1 Test USD, was refused in both runs.

## The keys that completed the recoveries

Each recovery was completed by a transaction with one signer: a key made a moment before. Account 1's is [`6BHap3DFWvvrhW9itNEp32uGNhDxhefvDRPkCQaYkzZ`](https://solscan.io/account/6BHap3DFWvvrhW9itNEp32uGNhDxhefvDRPkCQaYkzZ?cluster=devnet) and Account 2's is [`3JXZYAKFiTHNXRjxakLTHCBbxusKLTzaGhnfV94mA17A`](https://solscan.io/account/3JXZYAKFiTHNXRjxakLTHCBbxusKLTzaGhnfV94mA17A?cluster=devnet). Neither is named in any record of either Account, and each signs one transaction in the whole record. Each paid its transaction's fee, 5,000 lamports, and nothing else: it created no record, and the rent of the request record the completion closed went back to the run's fee payer. The devnet faucet refused both keys, so the run's fee payer sent each 0.005 SOL, and the record lists both transfers ([Account 1](https://solscan.io/tx/5qtnynJ83qZXh6Eid9BvFiwdJcL7TyEKrEwf2JNyaw96bGm9dbtDW1EmP5UtkHsu6mfwmYMFJ32BJgqcNr9i9YEm?cluster=devnet), [Account 2](https://solscan.io/tx/5YqZWKfwewGMPdbBzphnhGtHvNdRA5Qkwuan1DNiGHE1Y5sJbpKfCEdDW3KfaDHPTXynLzzfP5sT9BnWWxcQEYqs?cluster=devnet)). The key that funded them is the rent payer written into both Accounts' records. That transfer is the only link on chain between a completion key and the run.

## Where it ended

- Account 1 is at the address it started at. It holds 9,792 Test USD; the forger took 208. Its owner was the passkey principal `CJGKfXvDbNKqWvFxkppJjhyvQSxLnj3ZuF4GKcArcFzw` and is now the Ed25519 key `7VMTtMLbCR9YFPe4kxXJ9KuUrawsKQtgJtW3gPv4aMSg`, the key its guardians recovered it to.
- Account 2 is at the address it started at. It holds 0 Test USD; the forger took 10,000. Its owner was the passkey principal `7FmdYRpqEzNEsdHnbMBTupJGTbYjRGPJ9ozTzuBoTxMD` and is now the Ed25519 key `9Qx2HqA8L2f9XfjxmjfLTq9nSMW5x2YvzUuvXfwnVuYZ`, the forger's.
- The seller's custody holds 20,000 Test USD: all four orders, paid from the issuer's escrow, which backed them. That money was never in either Account's wallet.

## The setup

6 transactions set up the token, the issuer and the seller:

1. A new test token, Test USD (six decimals); the run's payer mints it. [transaction](https://solscan.io/tx/589AQBeK4p1LQkdNgEv4sUtzLCXect6o1Vt6EnRXSwEUB25KpYTK546779kbiSvDn3SwonFaUKNBAiAfWyE6G9Rx?cluster=devnet)
2. The issuer (an Ed25519 owner) registers and opens its books. [transaction](https://solscan.io/tx/5VGtpo7gVbESmBxHnQFuxh36uT7Fwx1PBuN6kN2KZtNdsCkNjGeH4M4Ca3wrsLkA2C5WjocLxT2AuAN5cnrmi1xE?cluster=devnet)
3. The seller (an Ed25519 owner) registers and opens its books. [transaction](https://solscan.io/tx/5h3782DDNhnmVRAjBbakprV7AmQv6hvBLfUGrEf3H1yJ7fMSuc9yRebp4KGaNyPbykrXpmcPHWQLjWDp8KRSJcgC?cluster=devnet)
4. The issuer puts 20,000 Test USD in its escrow. [transaction](https://solscan.io/tx/5Bwp7MJQhoRm1TnytuBTA45kLJkSWSqiCtxMFRb3JKJU9Kver8WpSyaKJ2aRSLhi9rro4HzBc755sqHhX3EzVdZh?cluster=devnet)
5. The issuer opens an interest-free facility over its own escrow. [transaction](https://solscan.io/tx/2m61MyvsUncj1myatCYQBBrfZKg7v9DGt4AjSHkhFQcqKwZhuEAo3baLCvTzsfQVvvNzLVuz8Y4PyvJDMmJUgw13?cluster=devnet)
6. The seller opens the custody its orders pay into. [transaction](https://solscan.io/tx/YazTvCiktHGgCh67cWvZu4kPCW1VZRxyCiLewJPjevaQrJhhhs8oP3kt4x6WLAGY7JXKtXeSMhRJeozfFNfqeQS?cluster=devnet)

20 transactions set up Account 1:

1. 10,000 Test USD in the owner's own wallet. [transaction](https://solscan.io/tx/4qxKSSgXjn5SueAxxmHcwZz5dk8AoJ155bjYez86paJmvVXVNyTB6xJd6Yi1mQJCWSBNv3vEKTLQ8sa9UA1Wwed?cluster=devnet)
2. The owner's passkey is registered (no control yet). [transaction](https://solscan.io/tx/485ydyDCv1ZtsVAuCwQDtzCe21szfp4R2X85YbBY9NqthN2WCrChxeDX6zjoNiaXNmffXcvyhYMmaB6nS62WrYye?cluster=devnet)
3. The owner opens the Account with a passkey. [transaction](https://solscan.io/tx/2T7szNquyGa1jdW3REL9mKZHnV5PwKeZcY3t8sunGKQ49dtMY3Ss5TiR6CEqxXB5FzPn3FqPc9sf3Gx8LMm5xMFz?cluster=devnet)
4. The Account's Swig wallet is created. [transaction](https://solscan.io/tx/3fi2vaB2nnhtTWws14p7YziEfyLgeQeeavWcCJV1KRn3NSRfG5QahLxsdd1j3W9apCK22tR9VsQgF74NJivcY4WY?cluster=devnet)
5. The Account's books and its wallet's Test USD account are opened. [transaction](https://solscan.io/tx/3Q19HUBdCbctQuxkBoLHoP7YBB78tBMrjLvgg83K4SgTugTgx2MzDkEsXazwGWPy235R8gZ7wi3vxGRj9VteqLCt?cluster=devnet)
6. The owner binds the wallet to the Account. [transaction](https://solscan.io/tx/3UDXiKCE1f7jHpuQtHbuzYFfRWTRvdHHDGcFn9nmjfDWeMLrzAJZHHkBwm9M37zX8jqAimbL1qFvnX2SywPhaWEW?cluster=devnet)
7. The owner lets the wallet hold Test USD. [transaction](https://solscan.io/tx/iqLFNT9S6qbutFm764XnyPjTfdJta5Cti312Fsiq6Qj4JzqA5CV1MVY5p3KEXCt34vS5ea94bGHJx44mrWiYxCC?cluster=devnet)
8. The owner deposits 10,000 Test USD. [transaction](https://solscan.io/tx/3eRVJzRdQwzHxVM1b7zXL69emKZy16FugwYu9eLNaLf5fJHmW4xvSUqxHRkjUi3MLHBr9tdSpC6RcMg91UQ8Lv5f?cluster=devnet)
9. The owner and the issuer open the Account's credit line. [transaction](https://solscan.io/tx/2MyWUsTnfC4b6FpMNvC5sRL6LVDeHZq2NXan3mgr6TF677jv7jXcpj4uk2FvmPFF55jUif995rM7LuigByc68WRu?cluster=devnet)
10. The owner sets a purchase budget of 10,000 Test USD. [transaction](https://solscan.io/tx/4at2m4hfp9RGSRhyGvBFQhyEr2z2iLAmt3JY6avFL9KmBR86ZfZb9c3rujYhhQ5jbo6bHJM7SBjr4JHYQGTJxeHD?cluster=devnet)
11. The owner enrolls agent A (an Ed25519 key). [transaction](https://solscan.io/tx/2HqKAfMiXcd9tv4SwNUKKNhSJVqao4VTG4Q4cFXMQLJZUGhpUyjf7XJnZauwQbKhzAgqmSDr61TooKKj3hjuUD89?cluster=devnet)
12. Agent A may buy from the seller. [transaction](https://solscan.io/tx/3ibj5yGe5kRE28iVd7C9DGKDAu6fr1kw2iMovSvgiGgtA2om2C4ZSLhDj66qsaBne5aWkezqyWS68Zf7PcDV9cuG?cluster=devnet)
13. The owner enrolls agent B (an Ed25519 key). [transaction](https://solscan.io/tx/44HfmrL4sNrnH4TYxMF15StoMWvJXCUbwtGYQZNC5FZNMCJWN8wNZTbBp9tJ5ej7W1f8Ze6hwycTrVJfSYNeSeUa?cluster=devnet)
14. Agent B may buy from the seller. [transaction](https://solscan.io/tx/2qAbAYyuhQGNBbMb7WjrDzfS2PEEsJJ6rR7QgasAPxWMwZHKJ5aqszRFsA8deRRectXjcCqW1GY2GjQtSjZWqt3M?cluster=devnet)
15. Agent A orders 6,000 Test USD from the seller, backed by the issuer; the seller accepts. [transaction](https://solscan.io/tx/2AYXTSrFdDJnCjpHTkoGPzDEUoNizxc7SBMrqK2PT6o6Z5zT8GxAe74FiN3P1LgTpUaggbXrj7JohXZDaK1rh1HX?cluster=devnet)
16. Agent B orders 4,000 Test USD from the seller, backed by the issuer; the seller accepts. [transaction](https://solscan.io/tx/T3T4DETT2ZgLoHJnUuiopzFCq5tPqzajNW94CaFzBfVqai9gvWiNVtUHy4JnMMxq3tUQJEbauYC7PrpPxtTQPzt?cluster=devnet)
17. The owner turns on protection. [transaction](https://solscan.io/tx/2vf76B1FgWDo2SLYNCeZXrgCs5UAZ2AWVJEMGQRM48iw5JjRKLbPAxQgqHwu1rcoZibc3dNdMuo72m3GD4WgeRVx?cluster=devnet)
18. An instant allowance of 200 Test USD a day (the day played in a day), refilling gradually. [transaction](https://solscan.io/tx/2eRnizunqRw8pPZZwzbA6ob5Ucwi7BAkGG7tFbYvpWv5giQJNSpvUkC2V181W8WHbkrCVEuH39GkzUopGaxT1zrg?cluster=devnet)
19. The owner names three guardians, all Ed25519 keys; two lock and recover, two approve anything over the allowance. [transaction](https://solscan.io/tx/5nRgNYZP7GNDHu27YhLNuSekRzDy7MCniNgksZQ1rpE35R4rogtwcAtRHS4GbihdXcdPdsKroSdRh81fURyv7xod?cluster=devnet)
20. A wait of two hours on key changes and other risky changes. [transaction](https://solscan.io/tx/5K7fmC8oFokk1MFA4ZzLwZTs5n1u5VjeoBkATGsXCxGJRwXVPbweAVhRczu7KeGoVSTmfrzdSBQ36enoC9qfetmw?cluster=devnet)

23 transactions set up Account 2:

1. 10,000 Test USD in the owner's own wallet. [transaction](https://solscan.io/tx/4UMGKoPkJMDcZrCzPafXEsKDQjoqMHvdJWBSZ5eQ3PUw3EwYE5Y25xYdbsVEZSMFLyHmzohzc9NfGtr9DicgJhAb?cluster=devnet)
2. The owner's passkey is registered (no control yet). [transaction](https://solscan.io/tx/2eZVMqNn1viQx7uQva5XqXSHEERqHidvrGgRWpxygzNwfHhJpCL4gaP64bcLAzv64WFFvwnLZZ1UMjV522gXAcHK?cluster=devnet)
3. The owner opens the Account with a passkey. [transaction](https://solscan.io/tx/2AXqvwd73kmiVhKNhs1fCF7iNsYtt1XagKPbrvfBkWAmQL9mkKDz2grG8xxSqaakVfNoiDZ7rk8opF7GGtXXE6Qp?cluster=devnet)
4. Guardian 1's passkey is registered. [transaction](https://solscan.io/tx/BExzFV2w4YiLo8kYfgSEEtyHDEk9AssgDtyavctAuzXvaS4Z4P1BoTz7PoBXmnqfddBUmFzLpev6wjzvVjss6HC?cluster=devnet)
5. Guardian 2's passkey is registered. [transaction](https://solscan.io/tx/4vuPTVE1WFwewtPEWRFbBrq29mWz9dVxmTu66SBFk8jBPF1Po3NATQZ7KaWeBRFkhnkD6jxwhSwb2QNna9rcEoFK?cluster=devnet)
6. Guardian 3's passkey is registered. [transaction](https://solscan.io/tx/5NA9TtaA31B9ALq7tFaggxKxBsgns583RpLio9pw2mzznagZmGBxmKCvdvQoN33seNawRMQYsAmVuNmpD2uoRxE1?cluster=devnet)
7. The Account's Swig wallet is created. [transaction](https://solscan.io/tx/4AxXbEhyjJazXZpapFqgC5UuuVCjn839hneD7bYLM5CnJAU7pxz9oh1RdtZgM1ELdca4bFTgq8k2GxZbQYjLc6AT?cluster=devnet)
8. The Account's books and its wallet's Test USD account are opened. [transaction](https://solscan.io/tx/4Lgtvo9TDPXpVDEYcFQDzbCuQamRHL49ScPEMAXAH9wcmTy1XD9MF3RJvhKMFSKmUMawZrCcvAVCpTQhRe3gHAry?cluster=devnet)
9. The owner binds the wallet to the Account. [transaction](https://solscan.io/tx/2kNnBuBa1DnJUG5vt5Qe17c8YAw8Cn8PWnQCNRRxqGTwU4WMboC4iKJ6UJYznGBTrq8DYaUjovdzMp55CkG8HC9X?cluster=devnet)
10. The owner lets the wallet hold Test USD. [transaction](https://solscan.io/tx/57fERJWaE1gR9QfJLJSWXPEf6Zoi5dFAaVrzxCs2RiW4NCWmEH87rABcneFwSLZj5vNKoquio9U8sx7w1hpuLDtx?cluster=devnet)
11. The owner deposits 10,000 Test USD. [transaction](https://solscan.io/tx/s1o3AKg1njGk61WzFUPd1voqp59da7SdPSDepBYZurgbLL1U1CdVFWwYEmZJoMuh7MCmvKdWzqjvKyZrbAcYWQQ?cluster=devnet)
12. The owner and the issuer open the Account's credit line. [transaction](https://solscan.io/tx/5xFwzg46D3i98yK3SDLkCc85dZa566tJj7jdZ9bZWYj4V6B1p6btfjLE91ty67oMGPd8LTLvECgm3RPv4BQsfgzo?cluster=devnet)
13. The owner sets a purchase budget of 10,000 Test USD. [transaction](https://solscan.io/tx/5NzCNFbVqdMHZbrPhdb9bThA8FnLHKvSb6Mf3JBgYxLDTACRwtoHXtEczh5jnbyH8qYBuk8iyjDqMMWDDqtbZwZp?cluster=devnet)
14. The owner enrolls agent A (an Ed25519 key). [transaction](https://solscan.io/tx/7EinoxpDCpDTbevDcGaF1h828y8KeEcTvAdTmAkEB12YXjsEMoBKCFRbyDfPNt1SmZBEnvD5PBBHYRnrakNgJRs?cluster=devnet)
15. Agent A may buy from the seller. [transaction](https://solscan.io/tx/4xms2bGGvdrdT9HtJT4SvppfdVxKaay1MJos6gvcc9HojpfoNwCv3Px4wNEorhxMdcnVn4FRLad1BtvdiKb8Xovg?cluster=devnet)
16. The owner enrolls agent B (an Ed25519 key). [transaction](https://solscan.io/tx/4xuyTtqDc9QovznGng4sPMcgB3hd7aQSzDSuX9uBTPtw9y89qnTtjQnhLfcEFKuxz64rD3tWj6wnBmxay8C7gvit?cluster=devnet)
17. Agent B may buy from the seller. [transaction](https://solscan.io/tx/61NTCsmXhdL7ym1Bvkn1PeNKfNKvfmaiCmzoBbEejLN3Pd2DmfHD9ehDwqGh9oEyfHKsPRgEyZgknvXeeZvj1cgD?cluster=devnet)
18. Agent A orders 6,000 Test USD from the seller, backed by the issuer; the seller accepts. [transaction](https://solscan.io/tx/2kcnsAYRJcfcnJPyEiiEb612rsoKda9xif8i3CmjXTNy7MFjQ4P9nN59vmrcQigbVKA7F12y9HfTrqoaM4d7nKkX?cluster=devnet)
19. Agent B orders 4,000 Test USD from the seller, backed by the issuer; the seller accepts. [transaction](https://solscan.io/tx/uV4hKJHxhBHY2K7opu9TKLqiqraCDrRYY5wLmpHPJKLL6eZ7iudqu2uwHRACEd1VKzSgya7pxvkdNGm6MKQ6EKo?cluster=devnet)
20. The owner turns on protection. [transaction](https://solscan.io/tx/4XYymhnyQxh4XvUcFPyD5z5DtFtG8mCPxii5JVhyLa5WpSd56VbPTrQE9cLsN2xL1QQZDKu6sigG2Xh66WGxh9Jw?cluster=devnet)
21. An instant allowance of 200 Test USD a day (the day played in a day), refilling gradually. [transaction](https://solscan.io/tx/4MGTBkjyhuVKJ2uHwMhjjygzGFYo5KXP2VsNNyM2mYMbBkWrGgLWHqt82bujYdzKnhhJdYqYp6RLXL9XW8bgyKy?cluster=devnet)
22. The owner names three guardians, all passkeys; two lock and recover, two approve anything over the allowance. [transaction](https://solscan.io/tx/3z11jCwhhTsFMyaJ5gHweWPvveYxt7C1vqMbRBBq6bdw6F7ZQgV925yGGUvSuBqQp5TGvpSjqR6VJLQgPuEJ5oWj?cluster=devnet)
23. A wait of two hours on key changes and other risky changes. [transaction](https://solscan.io/tx/3ByGsxKudr51Kh7gd5VEB4vxoYwqiZkgwmoaagenG55gu7EL3dNAiBjuw9daCTufVXGBGYq94pyvQxRvkNGddKeZ?cluster=devnet)

## The programs

The run used the four Account programs of the [December 6 fail-small record](../../2026-12-06/fail-small/README.md), at the same addresses, built from Dexter Account commit `8f4a6130`. The run read each before its first transaction and after its last and found the same bytes.

- PrincipalRegistry, [`DiHBiUAMbZHov7nQsLRHRhVjjhbv8gme3j2g1zSHfFGK`](https://solscan.io/account/DiHBiUAMbZHov7nQsLRHRhVjjhbv8gme3j2g1zSHfFGK?cluster=devnet), 1,641,512 bytes, sha256 `26e3b625b1d6e3512a19d30b6f4740a60337f1f58473cc5341283c50945350f9`, last deployed in slot 530037252.
- ClaimsCore, [`YiMbRHFihEyfJrkecECbWbPzgEJeaaameFxotCr3NPG`](https://solscan.io/account/YiMbRHFihEyfJrkecECbWbPzgEJeaaameFxotCr3NPG?cluster=devnet), 2,442,920 bytes, sha256 `9b0279f5a60a0dbb930bdc41ddc9e3ce2c51ad1afc93ff6589d69df0cb94b069`, last deployed in slot 530037603.
- PoolIssuer, [`7YKHR9Gf6HB1SETTigZRW5K8sjSf6q9Zo9AMof4Q25J1`](https://solscan.io/account/7YKHR9Gf6HB1SETTigZRW5K8sjSf6q9Zo9AMof4Q25J1?cluster=devnet), 197,416 bytes, sha256 `b01ed4ddb5ecb5c61f9bd4731cbd8bcfc75b5c436ee79e4b262691ac9865db3d`, last deployed in slot 530037356.
- DeliveryRules, [`5VnG4f3ANN6GQHt61CW19b5Vh7GXfBXxANrChu89Jwqb`](https://solscan.io/account/5VnG4f3ANN6GQHt61CW19b5Vh7GXfBXxANrChu89Jwqb?cluster=devnet), 265,344 bytes, sha256 `13f1ecc77fba8db67c6af74831f8ea959e7b7cb83e2f819e86f216818ff658ca`, last deployed in slot 530037439.

Each Account's wallet is a Swig smart wallet, and the transactions that move or try to move its tokens call the Swig program, [`swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`](https://solscan.io/account/swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB?cluster=devnet). Swig is a separate program that Dexter did not write and does not control: its upgrade authority on devnet is `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb`. In both runs it was 473,064 bytes, sha256 `4bed1e8b3ad367bc2bd05aacf7d1ffccae0d4f2c3109f1983d5c2b94fd025b60`, last deployed in slot 531291113, before either run's first transaction. Each run read it before and after and found it unchanged.

One key, [`8MVoStXzNq2ALryaVbf3TuK4qyiPT5RL5McSn5cSjCNJ`](https://solscan.io/account/8MVoStXzNq2ALryaVbf3TuK4qyiPT5RL5McSn5cSjCNJ?cluster=devnet), paid the fee of every transaction except the two completions and the four collections, and one key, [`FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB`](https://solscan.io/account/FpD1YKCetiW6JamQNQRNRbASCFdR2iZX4BPAmea3MmKB?cluster=devnet), can upgrade the four Account programs.

## What the error numbers mean

A refused transaction carries a number. [errors.json](errors.json) gives the name of each number the run meets.

- 6802 `ProtectorWaitRequired`, PrincipalRegistry: Account 1 step 1.
- 6806 `ProtectorOverLimit`, PrincipalRegistry: Account 1 steps 2, 5, 9.
- 6043 `FundingReleaseAuthority`, ClaimsCore: Account 1 step 3.
- 6822 `ProtectorQuorumLock`, PrincipalRegistry: Account 1 step 12.
- 6821 `RecoveryBound`, PrincipalRegistry: Account 1 step 13.
- 6801 `ProtectorLocked`, PrincipalRegistry: Account 1 steps 14, 15, 17.
- 6807 `ProtectorGuardians`, PrincipalRegistry: Account 1 step 16.
- 6047 `PasskeyGeneration`, PrincipalRegistry: Account 1 step 20.

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_every_passkey_forged.py two-hour-run
python3 check_every_passkey_forged.py short-run
```

The checker is plain Python with no dependencies. For each run it reads all 86 transactions from a public devnet endpoint and confirms that each is finalized in the slot and at the block time listed, paid for and signed by the keys listed; that each landed or was refused as listed, with the error named in the program's own log and numbered as errors.json numbers it; that on each Account the token balances in the transactions' own metadata continue from step to step and a refused step moved nothing; that the seller's custody received each order; that Account 1's lock carries two of its Ed25519 guardians' signatures; that each completion key signs one transaction, is none of the record's named keys and paid only its fee; that the waits hold in block times; that each Account is at its address under its new owner key; and that each program's bytes, upgrade authority and last-deployed slot on chain are the record's. It exits with an error if anything differs. Its output is in [checker-output.txt](checker-output.txt): 426 and 426 checks, all passing. Add `--calls` to print the request behind each transaction, or `--rpc` to use another devnet endpoint.

Swig belongs to another party, whose own authority redeployed it between December 6 and this run. If it has been redeployed again since the run, the checker says so and does not count it against the record.

## Files

- [two-hour-run/record.json](two-hour-run/record.json): the record. Every transaction with its signature, slot, block time, fee payer, signers, outcome and balances; the settings of both Accounts; the programs as the run read them before and after; the run's summary.
- [two-hour-run/raw/](two-hour-run/raw/): the five files exactly as the run wrote them. The record differs from them only in its titles, where amounts read as Test USD with no currency sign, and in the fields it adds; the checker confirms that.
- [short-run/](short-run/): the same for the 24-minute run.
- [errors.json](errors.json): the error numbers the run meets, each with its name and the program that raises it.
- [check_every_passkey_forged.py](check_every_passkey_forged.py) and [checker-output.txt](checker-output.txt).
- `SHA256SUMS`: hashes of every file above.

The [December 6 fail-small record](../../2026-12-06/fail-small/README.md) is the same protection against one stolen key, on the same programs.
