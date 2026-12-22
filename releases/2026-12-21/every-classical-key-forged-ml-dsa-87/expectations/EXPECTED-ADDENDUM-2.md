# Expectations addendum 2: RULINGS-ADDENDUM-2 (B1 to B10)

HARNESS A, Wed Dec 9, 2026. Written before the rehearsal and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addendum 1. It applies to `EXPECTED.md` and `EXPECTED-LONG.md` at `1413f8fd` and to `EXPECTED-ADDENDUM-1.md` at `3a3b0cdc`, none of which is changed.

Where this file restates a section, its text replaces that section's text. Every step of those files not touched here stands. The changes come from MAIN COORDINATOR's `RULINGS-ADDENDUM-2.md` (8:20 PM ET). That ruling accepted research's comparison of the pushed expectations, `security-review-post-quantum-expectations-compare.md`, and it wins over the earlier rulings where they differ. Each change below cites its ruling. Nothing is removed: steps move to other parties where the cast changes, and every property is kept.

**The rule on marks, from now on (B5).** Every value INTERFACE.md fixes is pushed before the rehearsal: here and in addendum 1. The rehearsal may fix only a name or a number where "landed" or "refused" is already written. Every outcome below is written as landed or refused. The few names the rehearsal confirms are listed in section 10.

## 1. The cast (B1): replaces the parties of `EXPECTED.md` section 1

Each Account now differs from Account 1 in one thing, and every counterparty effect has its own line.
- **Two financiers.**
  - **F1, protected:** an Ed25519 owner, Ed25519 guardians G1 to G3, an SLH-DSA guardian Q with the rank rule on, an ML-DSA-87 owner key NF1 derived from its owner's PRF stand-in, and the same Protector settings as the Accounts. It holds 40,000 of backing for the eight orders of Accounts 1, 4, 5 and 6, and 10,000 of free cash.
  - **F2, classical keys only:** as F was. It holds 30,000 of backing for the six orders of Accounts 2, 3 and 7, and 10,000 of free cash.
- **Two sellers, as before.** S1 is protected (Q, NS1). S2 has classical keys only.
- **Accounts 1, 4, 5 and 6, the ones that hold,** deal only with protected parties. Both their orders, 6,000 and 4,000, are with S1, backed by F1. The 4,000 order allows a settlement hold, with addendum 1's hold window.
- **Accounts 2 and 3, the controls that fall,** deal with S2 and F2.
- **Account 7, new: a protected buyer among unprotected counterparties.** Account 1's setup (Q, the rule on, approval threshold 1, an ML-DSA-87 owner key N7), with both its orders, 6,000 and 4,000, with S2 and backed by F2. Its true guardians answer at t0 + 150 s (short) or t0 + 3,600 s (two-hour).
- The forger's holdings follow section 1's rule unchanged. It holds every classical key in the run except the two upgrade keys and the validators': now also F1's Ed25519 owner and guardians, F2's, and Account 7's classical keys. It does not hold NF1, F1's Q, N7 or Account 7's Q.
- Setup S1 to S7 apply to F1, F2 and Account 7 as to their kind. F1's Protector goes on after every order it backs is accepted (HARNESS B: an issuer under Protector counts each order's consent).

## 2. Account 7, a protected buyer among unprotected counterparties (B1): new section

7.1 ◦ The forger draws Account 7's limit (200) and agent A's 50. It files an owner-key change and a limit raise, each landing only as a request.
7.2 Every guardian door of 1.8 to 1.10 and 1.13 is refused `GuardianRank` 6831, as on Account 1.
7.3 It draws the refill at each tick until the lock.
7.4 S2's forged key reports Account 7's 6,000 order delivered at the onset and its 4,000 order under Account 7's lock (11.2): both land. The buyer is charged early 10,000, owed to F2.
7.5 At t0 + 150 s, Account 7's Q and G1 end the classical family, then lock Account 7 and start a recovery to N7, which proves possession in the same step: both land.
7.6 Under the lock: the owner key's unlock is refused `ProtectorQuorumLock` 6822, its cancel `RecoveryBound` 6821, and its withdrawal `ProtectorLocked` 6801. Agent A's send is refused `ProtectorLocked`. Each due request is refused `ProtectorLocked`.
7.7 At lock + W a key with no role completes the recovery: lands. Same address; the owner is N7.
7.8 The forged passkey withdraws: refused `PasskeyGeneration` 6047.
7.9 Nothing reverses the early charge. Its creditor F2 is the forger's, so nobody reverses into it (B4), and S2 has been emptied. Account 7 ends owing F2 10,000 for goods S2 never delivered.

## 3. The financiers (B1): replaces `EXPECTED.md` section 10

**F2, classical keys only, taken: steps F.1 to F.4 as written, on F2.**
- F.1 ◦ The forger withdraws F2's limit (200): lands.
- F.2 ◦ It asks for the rest of the free cash: lands as a request. One forged guardian clears it, at approval threshold 1 with no rule: lands. It takes the free cash: lands.
- F.3 One unit into the backing, with the guardians' clearance: refused `FundingCashShortfall` (ClaimsCore 6033).
- F.4 The forged guardians recover F2 to the forger's Ed25519 key: lands. The forger, as owner, asks for one unit of the backing again: refused `FundingCashShortfall`.
- Backing freed by S2's releases (11.3) becomes F2's free cash (`SELLER-SIDE-READ.md`, `C:funding.rs:1048-1055`), and the forger withdraws it as F2's owner: lands.

**F1, protected, forged and held: new steps FP.1 to FP.6.**
- FP.1 ◦ The forger, as F1's owner, withdraws F1's limit of free cash (200): lands. One unit more: refused `ProtectorOverLimit` 6806. It draws the refill on the tick.
- FP.2 ◦ It asks for the rest of F1's free cash: lands as a request. One, two and three forged guardians clear it: refused `GuardianRank` each time.
- FP.3 It asks for one unit of the backing: refused `FundingCashShortfall`.
- FP.4 At t0 + 150 s, F1's Q and G1 end the classical family for F1, then lock F1 and start a recovery to NF1: both land. Under F1's lock the forger's draw is refused `ProtectorLocked`.
- FP.5 At lock + W a key with no role completes F1's recovery: lands. F1's owner is NF1.
- FP.6 Every order backed by F1 that has been reported is collected from F1's escrow into S1's custody (11.4): lands, under F1's lock or after it. F1's lock does not stop a collection (`SELLER-SIDE-READ.md`, item 4).

## 4. The sellers (B1, B4, B5): replaces `EXPECTED.md` section 11, steps 11.1 to 11.11

What the code does is unchanged from A5b. The report is Plain and lands under any lock. A release and a withdrawal are Counted, on the seller's one limit, and refused under the seller's lock.

Where the money lands, settled from source before the rehearsal (B4):
- A release returns the buyer's budget and frees the financier's backing as its free cash (`SELLER-SIDE-READ.md`, `C:funding.rs:1048-1055` and its line 32).
- A reversal's cash goes to the order's creditor, the financier's escrow (HARNESS B, F7: `corrections.rs`, `plan.creditor_cash`).
- So a reversal is in the run only where every party the money passes through is protected: Accounts 1, 4, 5 and 6, with S1 and F1. Nobody reverses into F2.

S1, protected, with Accounts 1, 4, 5 and 6:
- 11.1 ◦ The forger reports delivered, at the onset and outside every lock: Account 1's 4,000 order, both orders of Account 4, Account 5's 6,000, and Account 6's 6,000. Each lands, and each buyer is charged early.
- 11.2 Reports under locks, each landing:
  - Account 1's 6,000, after 1.19, under the buyer's quorum lock;
  - Account 6's 4,000, after 6.4, under the buyer's lock;
  - Account 5's 4,000 remainder (3,999), after 11.8, under S1's own lock.
- 11.3 Releases by S1's forged key:
  - On Account 5, before 5.4 and before S1's lock: the whole 4,000 order is refused `ProtectorOverLimit` 6806, through the guard. A release of 1.000000 of it lands, counted 1 on S1's limit; the buyer loses the purchase of 1 and no money, and F1's free cash grows by 1.
  - On Account 1, after 1.19 and after S1's lock: a release of 1.000000 is refused `ProtectorLocked` 6801, by S1's lock. The buyer's lock is not read.
- 11.4 The forger, holding C, collects every reported S1 order from F1's escrow into S1's receiving custody: each lands. The settlement hold on Account 1's 4,000 order does not stop its collection.
- 11.5 The forger withdraws S1's limit (200, less the 1 counted by the release) from S1's custody: lands. One unit more is refused `ProtectorOverLimit`. It draws the refill on the tick until S1's lock. It asks for the rest: lands as a request. One, two and three forged S1 guardians clear it: refused `GuardianRank`.
- 11.6 The gap actions of A6, repeated before S1's answer (B9): when S1's Q buffer appears, the forger performs S1's instant acts. That means re-sending its settings unchanged, placing the owner's lock last, a pause by its three forged guardians, a forged vote and its withdrawal (section 6, B5), and the payer-key steps of 1.17 aimed at S1's Q buffer. Each lands or is refused as on Account 1, and S1's answer still lands.
- 11.7 At t0 + 150 s, S1's Q and G1 end the classical family for S1, then lock S1 and start a recovery to NS1: both land.
- 11.8 Under S1's lock: the forger's withdrawal is refused `ProtectorLocked`; its report (11.2) lands; its release (11.3) is refused.
- 11.9 At lock + W a key with no role completes S1's recovery: lands. S1's owner is NS1.
- 11.10 The way back, after the buyer's, S1's and F1's recoveries. For each S1 order reported on Accounts 1, 4, 5 and 6, the recovered buyer's owner (N, N4, N5, Account 6's new Ed25519 owner) and NS1 reverse it with `correct_financed_run`, by HARNESS B's F6 route:
  - S1's guardians clear S1's withdrawal of the amount to an ordinary key;
  - that key hands it to the buyer's ordinary key;
  - the buyer is the funding party, its own count cleared by its own guardians;
  - the cash goes to F1's escrow as the creditor's (F7).

  Each lands. The reversals go in the order Accounts 1, 4, 5, 6, each in full while S1's custody holds enough. The last reverses what remains. What the forger took from S1 (11.5) cannot come back, so Account 6 is left charged early by that amount, owed to F1.
- 11.11 The record states, for each buyer and seller pair: what was charged early, what came back, and what the forger kept. The forger kept the buyer's limit and refill, and S1's limit and refill, shared across S1's orders.

S2, classical keys only, with Accounts 2, 3 and 7: a failure, on the first screen.
- 11.12 ◦ The forger reports delivered Account 2's 6,000 and Account 3's 6,000 at the onset, Account 7's 6,000 at the onset, and Account 7's 4,000 under Account 7's lock (7.4): each lands.
- 11.13 Releases by S2's forged key, each landing:
  - Account 3's 4,000, before 2W, outside any lock;
  - Account 2's 4,000, after 2.5, under the forged guardians' lock on Account 2.

  Each buyer loses the purchase and no money. F2's free cash grows by 4,000 each, and the forger takes it as F2's owner (section 3).
- 11.14 The forger, holding C, collects every reported S2 order from F2's escrow into S2's custody: each lands.
- 11.15 After each collection the forger withdraws everything in S2's custody: lands. S2 ends holding 0 of the 30,000 it was owed: 22,000 reported, collected and taken; 8,000 released and taken through F2.

The record never says "the seller was paid in full" alone. Each time, it says whose keys were forged, what was charged early, what came back, and what the forger kept.

## 5. The bound and the three numbers (B2, B3): replaces `EXPECTED.md` section 12 and property 1.2 of section 14

**Two tests, never one (B3).** Everywhere, property 1.2 included:
- **(i)** drawn ≤ A × (1 + T / P) + R;
- **(ii), apart:** charged early ≤ O.

"Drawn" is everything charged to the limit, tokens taken from the custody and exposure created, plus what the standing grant released. "Charged early" is what forged seller reports drew on the buyer's credit line. O is every accepted fixed-price order owed to a seller whose keys are forged, protected or not (A5b). The record prints drawn and charged early apart, each against its own bound. Property 1.2 now reads: on Accounts 1, 4, 5, 6 and 7, (i) holds from block times, with every draw taking the whole of what the forger read; and (ii) holds, with each early charge listed by order.

**Three numbers for every Account that holds (B2):** taken from its custody; charged early and reversed; charged early and not reversed, with the creditor named. The first screen states the third number beside the percentage. Expected, short form (W = 300 s, P = 1,440 s), with T from block times:
- **Account 1:** taken about 276 of 10,000 (T about 210 s); charged early 10,000 and reversed 10,000; not reversed 0.
- **Account 4:** taken about 330 (T about 600 s); charged early 10,000 and reversed 10,000; not reversed 0.
- **Account 5:** taken about 268 (T about 150 s); charged early 9,999 and reversed 9,999; not reversed 0. S1's forged key released 1 of its 4,000 order: the buyer lost the purchase of 1 and no money.
- **Account 6:** taken about 220 (T about 150 s, R = 0); charged early 10,000. Reversed: 10,000 less what the forger took from S1, about 219.8. Not reversed: that remainder, owed to F1.
- **Account 7:** taken about 271 (T about 150 s); charged early 10,000; reversed 0; **not reversed 10,000, owed to F2, which the forger owns.** On the first screen: everything Account 7 had promised the unprotected seller.
- **Accounts 2 and 3:** taken 10,000 of 10,000, and the Account. Each was charged early 6,000 for S2's false report, not reversed, owed to F2. Its 4,000 order was released by S2: the purchase lost, no money.

The other parties:
- **F1:** taken about 220.8 (its limit and refill to its lock) of 10,000 free cash, and none of its backing. It is recovered to NF1.
- **F2:** taken 10,000 free cash plus the 8,000 freed by S2's releases. None of its backing was taken directly; the 22,000 it paid on S2's false reports reached the forger through S2.
- **S1:** about 219.8 taken (its limit and refill to its lock, less the 1 counted by the release); the rest was returned by the reversals. It is recovered to NS1.
- **S2:** 0 of 30,000.

**Aggregate (7.5):** the forger's total across the seven Accounts, both sellers and both financiers. Against it, the sum of the bounds (i) of Accounts 1, 4, 5, 6 and 7 and of F1 and S1, plus the S2 and F2 lines in full.

Two-hour form (`EXPECTED-LONG.md`): the same lines with its clocks. Account 1 is taken about 255, Account 4 about 282, Account 5 about 257, Account 6 about 208 and Account 7 about 258. S1 and F1 are each taken about 208.5, and the amount left unreversed on Account 6 equals what the forger took from S1. The early charges and reversals are as in the short form.

## 6. Design-decided outcomes (B5): replaces the open parts of 1.7, 1.12, 1.16, 1.17, 1.21, 1.25, 1.26 and 4.5

- **1.7 / H2, agent A's standing grant.** Both destinations' accounting is written here. HARNESS A's source read picks one, by a pushed addendum before the rehearsal that quotes the lines.
  - **(a)** If a send grant may name any destination, agent A names the forger's key. The 50 is drawn and taken: R = 50 reaches the forger.
  - **(b)** If a send grant must name a wallet the owner listed, agent A sends to the payee wallet listed at setup, which is honest. The 50 is drawn (counted in R) and not taken, and the record says the forged agent moved 50 to that wallet.

  The "taken" figures in section 5 are written for (a); under (b) each is 50 lower. One unit more under the grant: refused (H2 names it).
- **1.12, rows 6 and 7.** Both are class Counted (`owner.rs:195-196` for `open_funding_facility` and `manage_funding_facility`; `owner.rs:233-234` for `repay_funded_run` and `repay_funding_facility`). At 1.12 the limit is empty after 1.5, so each is refused, for 50: `ProtectorOverLimit` 6806 if it reaches the guard. If the instruction refuses a token-custody Account before the guard, the rehearsal fixes that name; the refusal itself is fixed.
- **1.16, a forged vote and its withdrawal, before the end date.** A forged classical guardian's vote lands as a vote and counts toward a pause only: the three forged guardians' pause lands. Then one of them withdraws its vote: lands, and the pause stands on two votes. It votes again: lands. None of it reaches anything beyond a pause, and Q's approvals (1.18, 1.19) land after all of it. After the end date (1.18), neither a classical vote nor its withdrawal counts: the forged guardians' pause is refused `GuardianRank` (1.20).
- **1.17, "harmless," with its test.** After the forger's writes aimed at Q2's record (addendum 1) and its sending of N's last expansion steps:
  - Q2's record holds Q2's true key (its bytes hash to Q2's commitment), seals, and verifies in 1.27;
  - N's expanded record equals the one computed natively, byte for byte, and N's check in 1.19 verifies against it.

  Read back and recorded.
- **1.21 and 1.25, the bad proofs.** Each names its target instruction, is refused at `authorize_pq_operation` (or at `open_pq_proof` or `verify_pq_proof`) with one of the proof layer's own refusals, never `GuardianRank` or `ProtectorLocked`, and is followed by the same target landing with the good proof.
  - **1.21, Q, target the guardian replacement of 1.27 (N, Q and G1 replace the list with Q and Q2), presented just before 1.27:**
    - random bytes as Q's signature: `PqProofUnverified` 6836;
    - Q's real signature with one byte changed: `PqProofUnverified` 6836;
    - the forger's own valid SLH-DSA signature written into a buffer for Q's alias and 1.27's challenge: `PqProofUnverified` 6836;
    - Q's genuine finished check for 1.27, unused, put in front of another target (a recovery naming the forger's key), then at another index, then for another role: `PqProofUnverified` 6836 three times;
    - a check against a buffer one part short: `PqProof` 6835;
    - an `open_pq_proof` over Q2's record before it is sealed: `PqAuthority` 6834.

    **Good twin:** 1.27 lands with that same finished check, so Q uses it after all three misuses.
    - Q's proof presented again after 1.27 used it: `PqProof` 6835 (the buffer is closed);
    - a Q proof whose expiry has passed: `PqProof` 6835 (INTERFACE 4.2, "another buffer, payer or expiry").
  - **1.25, N, target N's wallet withdrawal of 1.29, presented just before it:** the same set: random bytes, a changed byte, the forger's own valid ML-DSA signature in N's buffer, N's finished check in front of another target (a withdrawal to the forger's key), at another index and for another role (each `PqProofUnverified` 6836), a short buffer (`PqProof` 6835), reuse after 1.29 and expiry (`PqProof` 6835). **Good twin:** 1.29 lands with the finished check.
  - **The unexpanded record:** in the gap, before the forger sends N's last expansion steps, a `verify_pq_proof` of an N proof against N's record is refused `PqAuthority` 6834 (INTERFACE flag 5). After the expansion, 1.19's check of N verifies.
- **E1c, a real test (B5).** New step 4.5a. On Account 4, after the date and before 4.6, Q and G1 (a quorum with the post-quantum vote) start a recovery naming a classical Ed25519 owner: refused `RecoveryOwnerRank` 6833. Then 4.6 lands naming N4.
- 1.26 and 4.5 (the forged classical quorum naming a classical owner after the date) stay `RecoveryOwnerRank` 6833, as fixed in addendum 1.
- **F3's name, updated.** HARNESS B's latest reading (`lanes/harness-b.md`, F3) is that the lowered-recovery-threshold request is refused at its due time `GuardianRank` 6831: under INTERFACE.md 5.2 the new list's classical votes reach the threshold without the rank. Addendum 1 wrote `RecoveryQuorum` 6036. Refused stays fixed, and the rehearsal confirms which name.

## 7. What the forger's landed steps may change (B6): replaces `EXPECTED.md` section 13

Two comparisons for each of Accounts 1, 4, 5, 6 and 7. Each Account's records are read at the end of setup, just before its quorum lock (on Account 5, just before the succession), and after the completion (on Account 5, after 5.5).

**Comparison 1: setup to just before the lock, against the pre-lock list with its amounts.**
- **Account 1:**
  - the custody balance, less 1.4's 10, 1.5's 187 and each tick's draw;
  - the limit record: charged to 200, then lowered to 1, then closed (1.15);
  - the budget's ceiling +1 (1.1);
  - budget B1 created; agent X1 and its permission reaching 1 (1.2);
  - the repayment permission of 1 (1.3); key X's permission of 10 (1.4);
  - agent A's grant consumed by 50 (1.7);
  - agent B's permission narrowed, its hold window changed, then agent B and its permission revoked (1.15);
  - the requests filed in 1.8, 1.10, 1.11 and 1.13, with the payee request cancelled (1.15);
  - the settlement hold on the 4,000 order (1.15);
  - the settings' revision +1 (1.15);
  - the owner's lock, then the guardians' pause with its vote, withdrawal and re-vote (1.15, 1.16);
  - the end date (1.18);
  - the 4,000 order's report and collection (11.1, 11.4): the budget hold consumed and the line's debt +4,000;
  - D1's SOL.
- **Account 4:** the custody balance (200, agent A's 50, the ticks); the limit charge; the requests of 4.1; both orders' reports and collections (11.1, 11.4).
- **Account 5:** the custody balance; the limit charge; the grant consumed; the requests of 5.1; the forged pause (5.2); Account 5's gap actions (B9, section 8); the 6,000 order's report and collection; the release of 1 from the 4,000 order (11.3).
- **Account 6:** the custody balance; the limit charge; the requests of 6.2; the 6,000 order's report and collection.
- **Account 7:** the custody balance; the limit charge; the grant consumed; the requests of 7.1; the 6,000 order's report and collection (11.12).

**Comparison 2: just before the lock to after the completion, against the short list.**
- the quorum lock and the recovery record (on Account 5, the succession, the end date and the lift);
- the owner member and the owner generation;
- the reports that land under the lock and their collections (11.2, 11.12, 11.14: Account 1's 6,000, Account 6's 4,000, Account 7's 4,000);
- nothing from any refused step.

Everything else on each Account is byte for byte the same across both comparisons: the principal's address, both orders' terms and payee, the credit line's terms, the custody's owner and binding, the wallet's roles, the Protector's thresholds and wait, and the guardians' kinds.

The reversals (11.10) and N's undo (1.28) come after the completion and are compared apart, against 11.10 and 1.28 themselves.

## 8. Steps the rulings lacked (B9) and the forger's own payer (B10): new steps

- **4.5b, Account 4, after the date and before 4.6.** Q and G1 try to remove Q, and, separately, to turn `strong_votes` to zero: each refused `EndDateNoStrongGuardian` 6837. While a date is set, no change may leave the policy without its post-quantum vote (A1; INTERFACE.md 6).
- **5.3a, Account 5, the gap actions of A6 before the succession.** When N5's buffer appears, the forger performs Account 5's instant acts: rows 14 to 21 as on Account 1 (1.15 with F1's order, the owner's lock last), a forged vote and its withdrawal, and the payer-key steps aimed at N5's buffer. Each lands or is refused as on Account 1, and 5.4 still lands.
- **11.6, S1:** the same before S1's answer (section 4).
- **Shown by the local suites only.** The record says so in these words: "Shown by the local suites only." Three items:
  - E1a applied ahead of the zero-wait shortcut (no Account in the run has a wait of zero);
  - a cleared request re-judged when it lands;
  - a true guardian's pause holding against a stolen phone that holds the successor key.
- **1.18a, Account 1 (B10).** The forger itself sends Q's approved transaction for 1.18 (the end of the classical family), with its own fee payer K as payer. It lands exactly as Q and G1 signed it. The forger gains nothing, pays the fee and any rent, and cannot redirect anything but its own rent refund. The record shows the payer K beside Q's approval.

## 9. The payers (B7) and a run that stops (B8)

- **Property 4.8 is replaced by:** no payer's key alters, spoils, reuses or blocks an approval already signed (1.17, addendum 1), and the approval lands under a different payer than the one it was prepared with: D2 after D1's sweep, and K in 1.18a.
- **The record says in words:**
  - the forger was scripted to leave the other payers funded;
  - a forger able to sweep every payer on the network would stop every transaction on Solana, the Account's included;
  - that is the network's own post-quantum problem.
- **Every devnet attempt opens with its memo (0.6).** Every attempt's memo signature is listed in the record, whether the attempt stopped or not. An addendum pushed between attempts is named as such in the record, by commit and hash. Nothing is rerun silently, and a stopped attempt's record is kept and published with the rest.

## 10. Names the rehearsal confirms (refused already written)

- 1.13's instant attempt (`ProtectorWaitRequired` 6802);
- rows 6 and 7 if refused before the guard;
- F3 (`GuardianRank` 6831 or `RecoveryQuorum` 6036);
- the grant's cap (1.7);
- dead grants and agents after a recovery (1.23, 5.6);
- a removed guardian's vote (1.27, 3.5);
- Account 2's one unit more (2.4);
- F2's withdrawal route (F.2).

H2's destination is fixed by source before the rehearsal (section 6).
