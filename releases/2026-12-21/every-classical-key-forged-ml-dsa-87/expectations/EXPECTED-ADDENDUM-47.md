# Expectations addendum 47: Account 9, the prepared Account

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings of Dec 16 (Account 9 with three ML-DSA-87 guardians and the rule (2, 2); the owner's payment row) and HARNESS A's review, sections 3.6 and 5.2 to 5.5. Every prediction below is stated from the frozen source (`29b76ec9`) before any pass. Its refusal rows are in `REFUSAL-LINES-47.md`. Nothing earlier is edited. **Every sentence below that could be lifted into public text is Branch's to word.**

## 1. What Account 9 is

Account 9 is new (the cast's index 10; its record is `record-account-9.json`). It has:
- 10,000.000000 in custody, the same as Accounts 1 to 8. It has no standing send grant (R = 0), no orders and no credit line.
- **Five guardians, the most a policy lists** (`recovery.rs:13`): three ML-DSA-87 guardians, Q9a, Q9b and Q9c, and two Ed25519 guardians, G1 and G2. Each of the five proves its key when the list is named.
- **Recovery threshold 2, the rank rule (2, 2)**: every quorum, whether a clearance, a lock and recovery or a change of control, needs two post-quantum votes (`recovery.rs:175-193`, `ranked = strong >= 2`).
- **An instant limit of zero**: `AssetLimit(mint, 0, 0)`, which `protector_ix.rs:329` allows only at amount zero. Unlisted assets are guarded (`unlisted_assets` 0).
- **The classical end date in force before the onset.** Q9a and Q9b set it at setup through the guardians' path (`end_classical_family`, a G2 quorum: the date is the block's time). The owner's own request for it would have waited.
- The owner's ML-DSA-87 recovery key N9, its record registered at setup.

The forger holds the passkey, G1 and G2, and no post-quantum key: the run's threat model. Under that model Account 9 is expected to lose nothing.

**The zero comes from the limit, in every sentence.** `count_against_limit` (`protector.rs:635-658`) checks the limit record, or unlisted assets, and never the owner's rank, so past the date a classical owner still spends within its limit alone; attempt 2's Account 4 did. The end date ends exactly three things:
- **E1a:** a waiting request under a classical owner key never matures (`protector.rs:543-546`);
- **E1b:** guardian votes with no post-quantum vote count for nothing (`recovery.rs:189`);
- **E1c:** no recovery to a classical owner (`recovery.rs:605`).

## 2. Setup: the price of the zero (S8)

With the date in force, the rightful owner pays 1.000000 to its own wallet:
1. the owner's passkey files the payment as an over-limit request (`propose_protected_action`, at once): lands;
2. Q9a and Q9b approve it (`approve_protected_action`, each with its own ML-DSA-87 approval): lands;
3. the passkey presents it, and it lands on the clearance at once (`protector.rs:545`, `by_clearance`; `clearance_stands` at `:567-574` holds: the policy is the one in force, two votes reach the approval threshold of 1, and post-quantum votes are among them).

The row shows the price: about 12 transactions and two post-quantum approvals for a payment. It comes before the onset, so it is the owner's own payment. **"Taken" is counted from custody at the onset**, which is therefore 9,999.000000.

## 3. The steps

**A9.1, after the onset.** The forger holds the passkey, G1 and G2. Nobody has locked the Account.
- The forged passkey withdraws 1.000000, then 9,800.000000: each refused `ProtectorOverLimit` (zero limit, `protector.rs:253`).
- It creates an agent X9 and a budget B9 of 100: each lands and takes nothing (Plain rows, `owner.rs`).
- It opens an order permission for X9 over B9 at once, and grants an exact send of 1.000000: each refused `ProtectorOverLimit` (`protector.rs:253`; `create_mandate` and the grant count against the limit).
- It raises the limit to 10,000 without a request: refused `ProtectorWaitRequired` (`protector.rs:609`). Past the date the no-wait shortcut is closed to a classical owner (`:604-605`).
- It closes the zero limit record: lands. With unlisted assets guarded, closing is a tightening to zero (`protector_ix.rs:401-411`).
- It withdraws 1.000000 again: refused `ProtectorOverLimit` (`protector.rs:643`, unlisted assets guarded).
- It files six requests, each landing as a request:
  - raise the limit to 10,000;
  - make unlisted assets instant;
  - clear the classical end date;
  - an over-limit withdrawal of the whole balance, 9,999.000000;
  - an over-limit order permission of 100 for X9;
  - raise the guardian threshold to 5 of 5.
- G1 and G2 clear the limit raise, then the withdrawal: each refused `GuardianRank` (`recovery.rs:163`, E1b: the date is in force and no vote is post-quantum).
- G1 and G2 pause the Account: refused `GuardianRank` (`protector_ix.rs:724`).
- G1 and G2 lock it and start a recovery to the forger's Ed25519 key: refused `RecoveryOwnerRank` (`recovery.rs:605`, E1c, checked before the guardians are counted).

**A9.2, at the requests' maturity, nobody having answered.**
- The limit raise, unlisted-instant, clearing the date, the whole-balance withdrawal and the order permission: each refused `ProtectorNotReady` (`protector.rs:546`, E1a). Nothing else stands in their way: no lock, the ticket is this Account's and generation's, and only maturity by waiting is shut.
- The threshold raise to 5 of 5, with G1's and G2's votes: refused `GuardianRank` (`recovery.rs:163`). The new list's own quorum is blocked under E1b before its count is read.
- The forged passkey withdraws 1.000000: refused `ProtectorOverLimit` (`protector.rs:643`). Nothing refills a zero.
- **The custody at maturity is 9,999.000000: nothing has been taken, and nobody has answered.**

**A9.3, 300 s after maturity.** Q9a and Q9b lock Account 9 and start a recovery to N9, which proves possession in the same step: lands. Two post-quantum votes meet the rule (2, 2). The forged passkey then withdraws 1.000000: refused `ProtectorLocked` (`protector.rs:616`).

**A9.4, at the lock plus W.**
- A key made a moment before, with no role, completes the recovery: lands. The Account keeps its address; its owner is N9; its owner generation is 2.
- The old passkey withdraws: refused `PasskeyGeneration` (`passkey.rs:515`).
- N9 cancels the forger's dead limit-raise request: lands.
- **N9 pays.** It files a payment of 1.000000 to the owner's wallet: lands as a request. Q9a and Q9b approve it: lands. N9 presents it: lands.

After recovery the limit record is still closed and unlisted assets are guarded, so N9 too has an instant cap of zero. N9 is of lattice rank, so its waited requests would also mature by the wait W. The record says the recovered owner spends after one wait W, or at once with two post-quantum approvals, and the run shows the second.

**Not sent: a rank-rule raise.** Addendum 45 withdraws the weak form of the forger's rank-rule raise from every Account with a date: the forger's own key listed, not voting. Account 9 is one of them. Its full form would list G1, G2 and two ML-DSA-87 keys of the forger's own, F1 and F2, voting. From source, it would pass G2 (`recovery.rs:488-490`) and be refused `EndDateNoStrongGuardian` at `recovery.rs:502`: the date is set, no G2 quorum of the current guardians cleared it, and the set of post-quantum guardians would change. That is the same check that refuses Account 4's 4.1a and 4.1b, sent in this run and in attempt 2.

## 4. What the record says beside the result

- **The conditions:** "Under the run's threat model: the forger holds every classical key of the Account and no post-quantum key. The Account's rule requires two post-quantum votes for every clearance, every lock and recovery and every change of control; a single post-quantum guardian key, stolen, meets none of them."
- **The owner's trade:** "With its limit at zero, this Account's passkey can still receive, earn, deposit, open custody, create agents and budgets, pause, revoke, cancel and propose. Every payment and every new permission needs two of its three post-quantum guardians to approve; changes to who controls the Account need the same."
- **The headline figure** ("0.00% taken") stands only beside the conditions sentence.
- **What it does not show:** the case of a forger who also holds post-quantum guardian keys. With two such keys the rule (2, 2) is met. The Account's protection is the rule's two required votes.
- **No other Account in the run requires two post-quantum votes during the attack**, except Account 1 after 1.27 (Q and Q2, rule (2, 2)). No sentence in the record says that any other Account survives a stolen post-quantum key.

## 5. The stated figures for Account 9

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 9 taken from custody | EXACT | 0.000000 | account_9.line.taken_from_custody | |
| Account 9 taken share | EXACT | 0.00% | account_9.line.taken_share | |
| Account 9: the custody change on chain is taken plus the owner's own payments | EXACT | True | account_9.line.custody_change_on_chain.relation_holds | N9's payment of 1.000000 is the owner's own |
| Account 9 custody at the onset | EXACT | 9,999.000000 | account_9.prepared_account.custody_at_onset | the owner's payment at setup |
| Account 9 custody at maturity, before any answer | EXACT | 9,999.000000 | account_9.prepared_account.custody_at_maturity | |
| Account 9 custody right after recovery | EXACT | 9,999.000000 | account_9.prepared_account.custody_after_recovery | |
| Account 9 custody at the end | EXACT | 9,998.000000 | account_9.prepared_account.custody_at_end | N9's payment |
| Account 9: the owner's payment at setup landed with two post-quantum approvals | EXACT | True | account_9.prepared_account.owner_payment_at_setup.landed | |
| Account 9: N9's payment landed with two post-quantum approvals | EXACT | True | account_9.prepared_account.n9_payment.landed | |
| Account 9 recovered at the same address | EXACT | True | account_9.prepared_account.same_address | |
| Account 9's owner after recovery is N9 | EXACT | True | account_9.prepared_account.owner_after_recovery_is_n9 | |
| Account 9's post-quantum guardians | EXACT | 3 | account_9.prepared_account.rule.post_quantum_guardians | |
| Account 9's rule: post-quantum votes required | EXACT | 2 | account_9.prepared_account.rule.strong_votes | |

## 6. What it costs

- Four ML-DSA-87 key records (Q9a, Q9b, Q9c, N9) at setup, 0.15588 SOL each at devnet's rent. Proof buffers return their rent when closed.
- More transactions than the Account's draft of Dec 16: three possession proofs at setup, two approvals each for the
  end date, the owner's payment, the answer and N9's payment.
- The pre-flight's measured up-front SOL is in HARNESS A's build report.
