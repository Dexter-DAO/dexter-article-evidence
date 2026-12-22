# Expectations addendum 44: corrections to addendum 41's plain-words findings, and stated conditions

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings of Dec 16, 11:20 PM ET onward. It changes no step, no outcome, no refusal row and no stated figure; addendum 45 makes the changes to Account 8 and to the rank-rule raises. Nothing pushed is edited. **Every sentence below that could be lifted into public text is Branch's to word.** Source lines are from the frozen build `29b76ec9`, `programs/principal-registry/src/`.

## 1. Addendum 41, section 3, "The finding, in plain words": corrected

**Addendum 41 said:** "A forged owner cannot raise the guardian threshold or the rank rule over a guardian list holding a guardian it does not control, because a new list must sign as its own quorum."

**That is wrong as a general statement.** A new list does have to sign as its own quorum (`recovery.rs:488-490`). But the votes for it may come from keys named in the new list itself (`signer_keys`, `recovery.rs:402-403`), and anyone can make a key record under any principal (`pq.rs:411-443`). So a forged owner can name a list of its own keys, post-quantum ones included, that meets the list's own threshold and rank rule. Attempt 2's 4.1a and 4.1b passed that check, and were refused later, at the end-date check (`recovery.rs:502`).

Account 8's raises (a) and (b) failed G2 only because of how they were built: each kept Q, a guardian the forger does not control, in the new list.

**What stops a forged owner's change of the guardian list or the rank rule:**
1. **The classical end date.** While a date is set and no G2 quorum of the current guardians cleared the change, the set of post-quantum guardians and both numbers of the rank rule stay as they are (`recovery.rs:499-503`, `EndDateNoStrongGuardian`).
2. **A guardian lock that lands inside the wait.** Under a quorum lock, the owner's waiting request is refused when it comes due (`protector.rs:600`, `waiting_admitted`, `ProtectorLocked`).
3. **Past the date, E1a.** A request under a classical owner key never matures by waiting (`protector.rs:543-546`).

**Where none of these stands, the forged owner can replace the guardian list with keys of its own and then take the Account.** This same run shows that on Account 3 (3.4), which has no date and no lock inside the wait, and, from addendum 45, on Account 8.

**Corrected finding, in plain words:** "A forged owner's change to the guardians or their rule is stopped by the classical end date, or by a guardian lock within the wait. With neither, it can replace the guardians with keys of its own."

## 2. Addendum 41, section 4, "The finding, in plain words": corrected

**Addendum 41 said:** "Where nobody locks within the wait, a forged owner can stretch the wait to 30 days and switch off pauses below quorum. A guardian quorum still freezes the Account at once. Its recovery then takes the stretched 30 days."

**The first sentence stands. The second is true only of the two settings Account 8 changes,** not of Account 8's position. Where nobody locks within the wait and no date is set, the forged owner could also have filed a guardian-list change built from its own keys (section 1). That change would have landed at maturity, and then no quorum of the true guardians would remain to freeze anything. Addendum 45 runs exactly that on Account 8.

**Corrected finding, in plain words:** "Where nobody locks within the wait, a forged owner can stretch the wait to 30 days and switch off pauses below quorum. If the true guardians then lock, the recovery takes the stretched 30 days. If they never lock within the wait, and no classical end date is set, the forger can also replace the guardians themselves."

## 3. One stated condition: step 2.4 (EXPECTED 2.4; REFUSAL-LINES.md row 170)

2.4 "one unit more" is refused `FundingCashShortfall` 6033 by ClaimsCore at index 3 only if the Account's own instant limit passes the request first.
- **The condition:** that limit must have refilled at least 1.000000 since 2.1 drained it, by the program's clock. That takes 432 s at 200 over 86,400 s (`protector.rs:236-246`, `:257`).
- **Not stated before, and why it held anyway:** on devnet, attempt 2 sent 2.4 1,462 s after 2.1.
- **What the driver now does:** it sends 2.4 only once the chain's `AssetLimit` shows the refill, using its stored `updated_at` plus the refill time plus 5 s.
- This is a construction condition. The stated outcome does not change.

## 4. The other plain-words sentences in addenda 41 to 43, checked against the same standard

| Sentence | Verdict |
|---|---|
| 41 §5, the two outcome sentences at lines 85 and 86 (held; see addendum 48) | Stand. They sit in the held part. |
| 41 §7.1: the measurement changes. | Stand. They state no outcome. |
| 42: what the record calls a stop. | Stands. Addendum 46 extends it to every figure read before the last step. |
| 43: idle reads are best effort. | **Stands as a description, but it gave no coverage.** The idle reads never covered the spans' reads, which stopped the five-hour pass at 5.6a. Addendum 46 replaces the idle reader and that read. |

One sentence of HARNESS A's private build report said that the forger never takes Account 8. It is withdrawn there with a dated correction. It appears in no addendum, no summary writer and no `what_it_shows` string.

## 5. MAIN COORDINATOR's rulings 5 and 7 to 11

### (5) Wording

- Account 8's `what_it_shows` no longer says it shows "what matures" where nobody locks. It is restated per addendum 45 and points at Account 3.
- The sentence that the forger never takes the Account is withdrawn (section 4).

### (7) The guardians' prepared answer: the run's rule

The run's guardians set each recovery's expiry from the wait the Account stores at sending: `expires_at` later than now plus the stored wait plus the recovery life (`hb.recovery_args`, with the Account's stored wait read first where a forger could have changed it, as on Account 8). A recovery must expire after it comes due (`recovery.rs:670`, `RecoveryExpired`), and the stored wait can never exceed 30 days (`protector.rs:46`, `:81`). This has been in the build since Dec 16 (A8.3). For the guardians' tool it is on the before-mainnet list: read the wait from the Account, or lock first.

### (8) A `quorum_lock_term` of 0 freezes for good

Every Account in the run carries `quorum_lock_term = 0` (`harness_a_cast.Account.settings_value`; `financier.py`'s settings). With a term of 0 a quorum lock never lapses on its own (`protector.rs:198-217`). If an Account's only post-quantum guardian key were lost after a recovery had expired, nothing would lift its lock: the owner's key cannot (`protector_ix.rs:850`), the classical guardians lack the rank, and the term never ends. The condition, per Account:

| Account | Post-quantum guardians listed | Rule | Losing one post-quantum guardian key |
|---|---|---|---|
| 1 before 1.27 | 1 (Q) | (2, 1) | strands it (no quorum has the rank) |
| 1 after 1.27 | 2 (Q and Q2), both required | (2, 2) | strands it just the same |
| 3, 4, 5, 5b, 7 | 1 (Q) | (2, 1) | strands it |
| 8 | 1 (Q) until A8.2; then none of the true guardians' (addendum 45) | (2, 1), then (2, 2) | strands it before A8.2; after A8.2 the forger's list stands |
| 9 | 3 (Q9a, Q9b, Q9c) | (2, 2) | survives: two remain |
| S1, F1 | 1 (Q) | (2, 1) by default | strands it |
| 2, 6, S2, F2 | none | none | not applicable |

No step in the run loses a guardian key, so no outcome changes. The kit's default term above 0 (`protector.rs:198-217` supports one) goes on the before-mainnet list.

### (9) `lock_threshold` at its maximum is 0 under another name

"A lock_threshold above the guardian count does what 0 does: no pause below quorum. What stops a forged owner from switching pauses off is requiring the guardians' clearance to loosen it; that is key protection's change (Head B), not a cap."

The pause test is `lock_threshold > 0 && votes >= lock_threshold` (`protector_ix.rs:727`): at 0 it is false by its first half, at 4,294,967,295 by its second. Either way one guardian alone can no longer pause, and a quorum still locks.

### (10) Account 8's bound

Addendum 45 restates it as the formula with the measured time, so no stated figure depends on the network's pace.

### (11) What W1 to W7 are

W1 to W7 are the run's own checks of its key procedure, computed from values only the driver holds and written to its private state. **They cannot show how a key was generated.** What an outside reader can check from devnet alone: that the key records the run names exist, that each record's key hashes to its own commitment, that the keys are pairwise distinct, and that each key verifies the signatures the run's approvals carry, with an implementation that is not the program's. The statement of procedure itself is in the held addendum 49.
