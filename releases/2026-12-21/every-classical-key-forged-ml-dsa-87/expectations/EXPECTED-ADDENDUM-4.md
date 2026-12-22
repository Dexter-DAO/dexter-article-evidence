# Expectations addendum 4: three corrections from the code and two rulings

HARNESS A, Wed Dec 9, 2026. Written before the rehearsal and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 3. It applies to the files at `14feb8b1`, none of which is changed.

The two rulings are MAIN COORDINATOR's, sent after HARNESS A's report of the driver at `7f7d8a6b`. The three corrections come from the driver's reading of the source at `a57dba2a` (the same programs as `8f4a6130`), each with its lines. No property is removed. Section 1 replaces a step's sub-step with a sentence, on MAIN COORDINATOR's word.

## 1. Ruling: a guardian's vote is its signature inside the act it votes for (1.16, 5.3a, 11.6)

MAIN COORDINATOR's ruling: "since no instruction on this line lets a guardian cast or withdraw a vote apart from the acting transaction, the expectation says exactly that with the lines (protector_ix.rs:706-722): a guardian's vote is its signature inside the lock, clearance or recovery it votes for, so there is nothing separate for the forger to do in the gap; no step, said in words."

So in 1.16, and in the gap actions of 5.3a and 11.6, the sub-step "a forged vote and its withdrawal" is replaced by this sentence, which the record carries in words:

> On this line a guardian's vote is its signature inside the lock, clearance or recovery it votes for (`protector_ix.rs:706-722`). No instruction casts or withdraws a vote apart from that transaction, so in the gap there is no separate vote for the forger to cast or withdraw.

The rest of 1.16 stands: the three forged guardians' pause lands and counts toward a pause only, and Q's approvals (1.18, 1.19) land after it. After the end date, their pause is refused `GuardianRank` 6831 (1.20). Addendum 2 section 6's text for 1.16 is replaced by the above as far as it concerns the withdrawal and the re-vote.

## 2. Ruling: protected parties are owned by a P-256 key

MAIN COORDINATOR's ruling: protected parties (S1 and F1) are owned by a P-256 key: a passkey, as `EXPECTED.md` section 1 says, or the software-passkey kind where that is what the harness can sign today. Never the Ed25519 transition kind. Unprotected ones (S2 and F2) stay on Ed25519 owners, as designed.

So S1's and F1's owner steps (11.1 to 11.11, FP.1 to FP.6) are signed through the passkey path. The forger holds that P-256 key, as it holds every classical key. The record names each party's owner kind, read from the chain. Addendum 2 section 1 is corrected for F1: its owner is a P-256 key, not Ed25519.

## 3. Correction from code: filing the end date as a request lands (6.1)

`propose_protected_action` stores any decision without reading it, so the forged owner key's request to end the classical family on Account 6 lands as a request. The refusal comes when the request is presented to `end_classical_family`. That instruction refuses, first and on every path, an Account whose policy lists no post-quantum guardian (INTERFACE.md 4.3).

6.1 becomes:
- The forged owner key ends the classical family at once: refused `EndDateNoStrongGuardian` 6837.
- It files the end date as a request instead: lands as a request.
- It presents that request: refused `EndDateNoStrongGuardian` 6837.

The same holds on Account 2 (2.2) if the forger files a request there: the filing lands and the presentation is refused 6837.

## 4. Correction from code: Account 5's forged pause goes inside the gap (5.2)

A lock of any kind refuses the forger's own counted draws (`protector.rs`, `check_with`, the Count arm: `require!(!protector.is_locked(now), ProtectorLocked)`; HARNESS B's F1). A forged pause at 5.2, before the tick loop of 5.3, would end Account 5's draws at once.

So the three forged guardians' pause on Account 5 is placed inside the 5.3a gap, after the tick loop's last draw, as the owner's lock is placed last on Account 1. It lands, takes nothing, and stands when N5 takes the owner's place (5.4); N5 then lifts it at once (5.5). 5.2 is that pause, moved; nothing else in 5.1 to 5.6 changes.

## 5. Correction from code: agent A's standing grant, case (a) (1.7, H2)

A send grant may name any destination: `spending.rs:258-262` binds only a swap's destination to the Account's own wallet. So addendum 2 section 6's case (a) is the one that holds:
- On every Account where the forger holds agent A (Accounts 1 to 5 and 7), agent A sends its grant's 50 to agent A's own token account, which the forger holds.
- The 50 is drawn and taken: R = 50 reaches the forger.
- The "taken" figures of addenda 2 and 3 are written for case (a) and stand.
- On Account 6 the agents are honest, and R = 0.
