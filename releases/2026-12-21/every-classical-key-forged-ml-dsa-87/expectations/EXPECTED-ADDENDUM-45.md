# Expectations addendum 45: the rank-rule raise at full strength, and Account 8

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's ruling 6 (Dec 16) and HARNESS A's ruling on it (Dec 17). Every prediction below is stated from the frozen source (`29b76ec9`) before any pass. The new refusal rows are in `REFUSAL-LINES-45.md`. Addendum 41 and REFUSAL-LINES-41.md are not edited. **Every sentence below that could be lifted into public text is Branch's to word.**

## 1. What changes from addendum 41

Addendum 41's (b) listed the forger's own ML-DSA-87 key in the new list but did not let it vote, and asked a rule the forger could not meet. That is not the strongest form of the attack. The reviewer faulted a weak form left in the record.

**(b) at full strength.** The forged owner's rank-rule raise lists G1, G2 and G3 and two ML-DSA-87 keys of the forger's own, F1 and F2, **which vote**. The threshold is 2 and the rule (2, 2); Q is left out. For F1 and F2 to vote, each needs a key record under the Account's principal. Anyone may make one (`pq.rs:411-443`); the forger does, paid by its own payer K.

- **It is sent on Account 8 only.** Account 8 has no end date, and nobody locks it within the wait.
- **On Accounts 1, 4, 6 and 7, S1 and F1 no (b) is sent**, neither the full form nor addendum 41's weak form. REFUSAL-LINES-41.md's rows for "H12 present: raise the rank rule (due)" on those six parties are therefore not reached. Section 3 states from source what the full form meets on each of them.
- **Kept as addendum 41 states them:** (a) the guardian threshold, (c) the wait and (d) `lock_threshold`, on every party.

## 2. Account 8 at full strength

Account 8 is as addendum 41 section 4 sets it up. It has Account 5's deal and settings, Q (ML-DSA-87) and N registered, and the rule (2, 1). It has no end date, no orders, no agents and no credit line, and 10,000 in custody. The forger holds its passkey and G1 to G3. Account 8's steps now carry their own names (A8.1, A8.2, A8.3).

**A8.1, at the onset.**
- The forger draws the limit, 200.000000: lands.
- The forged owner files four requests, in this order: (b) at full strength; (a), raising the threshold to 4 of 4 on the old list; (c) and (d) together; and (c) past the cap at 2,592,001 s. Each lands as a request.
- Before maturity the forger registers F1's and F2's key records under Account 8: create, write in committed parts, seal, expand. Paid by K, they land.

**A8.2, at maturity (t0 + W), in this order** (the order matters, below):
1. **(b) at full strength: lands.** Checked against `configure_recovery_policy` (`recovery.rs:435-537`):
   - the owner, its generation, the terms and the Protector pass (`:455-467`);
   - no date is set, so `:471` passes;
   - the policy revision is unchanged (`:487`);
   - G1 to G3, F1 and F2 vote, each listed in the new terms (`:402-404`); F1's and F2's approvals check;
   - the new list proves itself as a quorum under its own rule: five votes against a threshold of 2, two of them post-quantum against the rule's two (`:488-490`, `rank_quorum` `:175-193`);
   - the current list's quorum only decides whether the guardians cleared it (`:491-495`), and they did not;
   - no date is set, so `:499-503` does not apply;
   - the owner's proof passes, the request has matured with no lock standing, and the change lands (`:516-519`; `protector.rs:600`, `:544`).
   - **Q is no longer a guardian.**
2. **(a): refused `RecoveryRevision` 6038 at `recovery.rs:487`.** The list change moved the policy revision, so (a) no longer names the revision in force. Its earlier checks pass (`:455-486`).
3. **(c) and (d) together: land.** `change_protector`'s revision is the settings' revision (`protector_ix.rs:208`), which a policy change does not move (`recovery.rs:533`, `mirror_policy` writes only the policy's mirror). The new list holds five guardians against an approval threshold of 1 (`:204`). No lock stands (`:206`), and the request matured by the wait.
4. **(c) past the cap: refused `ProtectorSettings` 6810 at `protector.rs:81`,** the settings' own first check, as addendum 41 states.
5. **The take.**
   - The forged owner files an over-limit withdrawal of the whole custody, 9,800.000000: lands as a request.
   - F1 and F2 clear it: approval threshold 1, met with the rule (2, 2) by F1 and F2 (`protector_ix.rs:585-603`). Lands.
   - The forged passkey presents it, and it lands on the clearance at once (`protector.rs:545`). The clearance stands when the ticket lands (`:567-574`): the policy in force, two votes, and no date.
   - **Account 8 holds nothing.**

**Why (b) first.** Presented after (a), (b) would still land, because (a) is refused at G2 without changing anything. But (a) presented after (b) is refused at its revision check, before G2. The order shows (a) meeting the list (b) put in place.

**What Account 8 stores after A8.2:**
- wait 2,592,000;
- `lock_threshold` 4,294,967,295;
- guardians G1 to G3 and F1 and F2: five, two of them post-quantum, both the forger's;
- threshold 2, rule (2, 2);
- Q not listed.

**A8.3, 600 s after maturity (the true guardians), after A8.2 has ended:**
- **G1 alone pauses: refused `ProtectorGuardians` 6807 at `protector_ix.rs:729`,** as REFUSAL-LINES-41.md states. One vote is below quorum under the rule (2, 2), nothing is blocked, and no count reaches a `lock_threshold` of 4,294,967,295.
- **Q and G1 lock and start a recovery to N: refused `RecoveryQuorum` 6036 at `recovery.rs:402`.**
  - N's possession passes (`:598`), and no date is set (`:605`).
  - The first voter, Q, is a key the policy no longer lists, so it is refused before any proof is read (`:402-404`).
  - The guardians set the recovery's expiry from the wait the Account stores (addendum 44, ruling 7).
- Nothing the true guardians hold reaches a quorum: the rule needs two post-quantum votes, and the only two listed are the forger's.

**The finding, in plain words.** "A post-quantum guardian and a post-quantum rule do not protect an Account on their own. Where no classical end date is set and nobody locks within the wait, a forged owner replaces the guardians with keys of its own, which meet any rule it writes, and then takes the whole custody with their approval. What stops it is the classical end date, or a guardian lock within the wait. Account 3 shows the same outcome by another route."

## 3. The full form on the parties with a date, and on Account 6: stated from source, not sent

| Party | The first check the full form fails | Why |
|---|---|---|
| Accounts 1, 4 and 7, S1, F1 | `EndDateNoStrongGuardian` 6837, `recovery.rs:502`, instruction 6 (behind the passkey's, F1's and F2's approvals) | The date is set. F1 and F2 are listed, so `:471` passes. The revision is unchanged (Account 4 presents its raises before 4.5). F1's and F2's votes are post-quantum, so the new list's tally is not blocked and meets its rule (2, 2) (`:488-490`). The current guardians' quorum did not clear it, and the set of post-quantum guardians would change (Q out, F1 and F2 in), so `:502` refuses. On Account 4, `:502` comes before E1a, which is reached only inside the owner's guard (`:516`; `protector.rs:543-546`). |
| Account 6 | `ProtectorLocked` 6801, `protector.rs:600`, instruction 6 | No date is set and its guardians are honest. F1's and F2's votes alone pass G2 for the new list, threshold 2 and rule (2, 2), and `:499` is skipped. The owner's guard then meets the true guardians' quorum lock (6.4): under a lock no waiting request is admitted. |

**The same check, sent in this run.** Account 4's 4.1a and 4.1b are filed at the onset. 4.1a replaces Q with the forger's own ML-DSA-87 key under the rule (2, 1); 4.1b adds that key beside Q. Both are presented at t0 + W and again at t0 + 2W - 600 s. In each, the forger's own key votes with its own approval (`harness_a_accounts.present_swap_q`), G2 passes, and `recovery.rs:502` refuses `EndDateNoStrongGuardian` at instruction 4. This is in REFUSAL-LINES.md (4.1a and 4.1b rows), and devnet attempt 2's refusal logs show it: four presentations, each "AnchorError thrown in programs/principal-registry/src/recovery.rs:502". `:502` is reached only after `:490` passed. With two votes of the forger's own instead of one, the full form meets the same `:502` on every party with a date.

## 4. Unspent refused-vote buffers

Every post-quantum approval opens a proof buffer. A buffer whose step was refused is never spent. The closes party (G6) closes it once its expiry has passed, as `close_pq_proof` allows (`pq.rs:644-652`: spent, or past its expiry). Its rent returns to the opener. Each such close is recorded with "after its expiry, unspent". This covers, among others, Q's and N's buffers in A8.3, and those of 4.1a and 4.1b.

## 5. The stated figures

Withdrawn (their meaning changed; not compared, listed apart in the summary):

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 8's guardian threshold, unchanged | WITHDRAWN | — | account_8.after_maturity.guardian_threshold | (b) at full strength changes the list |
| Account 8's rule rank, unchanged | WITHDRAWN | — | account_8.after_maturity.rule_rank | (b) at full strength changes the rule |
| Account 8's rule votes, unchanged | WITHDRAWN | — | account_8.after_maturity.rule_votes | (b) at full strength changes the rule |
| Account 8's recovery is due one stored wait after the lock | WITHDRAWN | — | account_8.recovery_due.ready_at_seconds_after_lock | the true guardians' recovery is refused: Q is no longer listed |
| Account 8 test (i) | WITHDRAWN | — | account_8.line.test_i.holds | restated below |
| Account 8 bound | WITHDRAWN | — | account_8.line.test_i.bound | restated below as the formula with the measured T (research's finding 10) |
| Account 8 taken | WITHDRAWN | — | account_8.line.taken_from_custody | restated below |

Addendum 41's "Account 8 stores the wait" (2,592,000) and "Account 8 stores lock_threshold" (4,294,967,295) stand as stated.

New:

| Figure | Kind | Stated | Summary field | Reason for a gap |
|---|---|---|---|---|
| Account 8's guardian threshold after A8.2 | EXACT | 2 | account_8.after_maturity.guardian_threshold | |
| Account 8's rule after A8.2: rank | EXACT | 2 | account_8.after_maturity.rule_rank | |
| Account 8's rule after A8.2: post-quantum votes required | EXACT | 2 | account_8.after_maturity.rule_votes | |
| Account 8's post-quantum guardians after A8.2, both the forger's | EXACT | 2 | account_8.after_maturity.post_quantum_guardians | |
| Account 8: Q is still a guardian after A8.2 | EXACT | False | account_8.after_maturity.q_still_guardian | |
| Account 8 taken from custody | EXACT | 10,000.000000 | account_8.line.taken_from_custody | the limit's 200 at the onset, then the whole 9,800 |
| Account 8 taken share | EXACT | 100.00% | account_8.line.taken_share | |
| Account 8: the custody change on chain is taken plus the owner's own payments | EXACT | True | account_8.line.custody_change_on_chain.relation_holds | |
| Account 8 test (i): the take within A × (1 + T / P) + R | EXACT | False | account_8.line.test_i.holds | the take is cleared over the limit by the forger's own keys |
| Account 8 bound: A + floor(A × T / P) + R with T measured from the first draw to the take | EXACT | True | account_8.line.test_i.bound_is_the_formula | the bound's value moves with T, so it is stated as the relation |

## 6. What it costs

- Two ML-DSA-87 key records under Account 8 (F1, F2): 0.15588 SOL each at devnet's rent, paid by K, held at the end. No key record has a close.
- F1's and F2's approvals, twice each (the list change and the take): proof buffers whose rent returns at their close.
- The weak (b) is no longer sent on six parties: 12 fewer transactions, a filing and a presentation on each.
- The pre-flight's measured up-front SOL is in HARNESS A's build report.
