# Expectations addendum 8: RULINGS-ADDENDUM-7 (K1 to K6)

HARNESS A, Wed Dec 9, 2026. Written before any devnet transaction and before the steps it adds are rehearsed. It is committed, pushed, and hashed into the opening memo after addenda 1 to 7. It applies to the files at `dfad78f6`, none of which is changed.

It carries MAIN COORDINATOR's `RULINGS-ADDENDUM-7.md` (9:39 PM ET), which follows research's reviewer and wins over everything before it where they differ. MAIN COORDINATOR's G5 and G6 are in addendum 6, and the setup values are in addendum 7. Refusal names marked **[I]** come from the Registry lane's INTERFACE.md notes. Names marked **[S]** come from HARNESS B's source reading (K2). Both kinds are pushed in an addendum before the steps that need them are rehearsed, and every outcome below is written as landed or refused now. No property is removed.

## 1. K1: the condition beside each zero, per Account

Addendum 5's single sentence is replaced by one condition per Account, on the first screen and in the record:
- **Accounts 1 and 4:** never came back 0. Condition: the buyer was recovered by a quorum with a post-quantum vote (Q and G1). S1 and F1 were each recovered the same way. The reversal moved the cash from S1's custody to F1's custody under NS1's post-quantum owner proof, so no classical key held it at any moment.
- **Account 5:** never came back 0. Condition: the buyer's owner came back alone, by succession to its own post-quantum key N5, not by a quorum. S1 and F1 were recovered by quorums with a post-quantum vote, and the reversal moved custody to custody under NS1's proof.
- **Account 6:** never came back about 219.8, owed to F1 (section 5). Condition: the buyer has no post-quantum key. It was one stolen key, and its honest classical guardians recovered it to a new Ed25519 owner, which signs the reversal. S1 and F1 were recovered by quorums with a post-quantum vote, and the cash moved custody to custody. What did not come back is what the forger drew from S1 before S1's lock, plus the 1 unit swept on the old route.
- **Account 7:** never came back 10,050, owed to F2 (section 4). The condition fails: S2 and F2 hold classical keys only.

## 2. K2: F1's wallet custody, read from source first

HARNESS B reads three facts from source, for F1's wallet custody, into its lane file with lines, before anything after the first collection is rehearsed:
- who may collect out of F1's wallet;
- whether a collection is counted, or stopped, by F1's lock;
- what guards the backing.

The expectations that rest on them (FP.6, section 10 of `EXPECTED.md` for F1's orders, and FP.3) take their names from that reading **[S]**. What is written here does not move:
- every F1-backed order reported is collected in full;
- the backing is refused to F1's owner, by the backing's own guard and not by the limit.

Accordingly:
- **FP.3** is asked after a clearance that lifts the limit.
  - **FP.3a (new).** The forged F1 owner asks for 1.000000 of the backing with a clearance: refused. Its forged guardians cannot clear under G2, so this step shows the limit's guard. The record says the backing's own guard was not reached.
  - **FP.3b (new).** After F1's recovery (FP.5), NF1 asks for 1.000000 of the backing, and F1's guardians clear the request at once (Q with G1, a G2 quorum, lifting the limit for it): refused by the backing's own guard **[S]**.
- HARNESS A's own collections of F1's orders (section 10, by C) use F1's Swig envelope, as HARNESS B's `sellers.collection` does (`authorize_funding_wallet` plus Swig `SignV2`), with F1's own binding and wallet.

## 3. K3: whose rule decides each correction

A correction needs the buyer's owner as well as the funder's, and is counted on the buyer's side too. Each correction step below names its buyer Account. The record reads that Account's limit record and S1's just before the step, to show where there is room. Each expectation says whose rule refuses or admits.
- **11.5a, on Account 4's 6,000 run (S1, F1).** It is sent as Account 4's first forger steps in the onset round-robin, before Account 4's draw (4.1). The forged buyer owner signs for Account 4 and the forged S1 owner for S1.
  - **Within S1's limit (1.000000):** both limits are full, so neither rule refuses. It lands, charged 1 to S1's limit record (the same record as S1's withdrawals) and 1 to Account 4's. The cash goes from S1's custody to F1's.
  - **Above S1's limit:** sent after S1's first draw has emptied S1's limit and before Account 4's draw, so Account 4's limit still has 199 of room. A correction of 2.000000 is refused `ProtectorOverLimit` 6806 by S1's rule, and the record names S1's Protector as the one that refused.
  - **Above it with the forged S1 guardians' clearance:** refused `GuardianRank` 6831 by S1's quorum rule.
  - **Under S1's lock:** the forger leaves one of Account 4's ticks undrawn just before this step, so Account 4's limit has at least one tick's refill (about 4.17). A correction of 1.000000 is refused `ProtectorLocked` 6801 by S1's lock.
- **11.5b:**
  - The destination steps are refused by the correction's own rules **[I]**, with Account 4's room shown.
  - The forged F1's assignment to the forger's principal is refused by F1's limit (`ProtectorOverLimit`), then by F1's quorum rule (`GuardianRank`).
  - A correction of a run S1 is not party to (Account 7's) is refused by the correction's party rule **[I]**.
- **11.5c:** a principal the forger owns naming S1's custody as its cash source is refused by the correction's source rule **[I]**.
- **11.10 (the defenders' reversals)** name their buyer (Accounts 1, 4, 5, 6) and show that buyer's limit room, or the clearance used where it lacks room. Each is admitted by both owners' proofs, S1's count cleared by S1's guardians and the buyer's count cleared by the buyer's guardians (Account 6: its Ed25519 guardians).

## 4. K6: what the line's room opens, and the record of attempts

**The two sentences, carried on the record.** "The credit line (twice the purchase budget) and each facility's commitment (its cash) never bind in this run. The one thing that room opens is an order made after the onset by the forged buyer, seller and financier together, and that order is bounded by what the buyer's limit let its budget grow."

**7.0a (new), on Account 7, one step.** At the onset, as Account 7's first forger steps, before its draw (7.1):
- The forged owner raises Account 7's purchase budget by 50.000000, within its limit: lands, counted 50.
- The forged buyer, the forged S2 and the forged F2 accept a new order of 50.000000 for that budget, before F.2 takes F2's free cash: lands.
- The forged S2 reports it delivered: lands.
- The forger collects it into S2's custody (11.14) and withdraws it (11.15): both land.
- A second budget raise of 1.000000 above what is left in the limit is refused `ProtectorOverLimit`, so no further order can be backed by a budget the limit did not let grow.

**O includes orders accepted after the onset.** O is defined as every accepted order owed to a seller whose keys are forged, including orders accepted after the onset. On Account 7, O = 10,050. The record shows that the post-onset part (50) equals what the limit let the budget grow.

**Every local attempt is on the record.** The record lists every local rehearsal attempt with:
- the build it ran on;
- where it stopped and why;
- the expectations commit in force.

Any value an addendum changed after an attempt reached it is marked. Attempt 4 reached the credit line's value before addendum 7 set it.

**No devnet attempt** until one local run has reached the last step on the final binaries.

## 5. K4 and K5: the forger's small repayment, and the figures recomputed

**11.4a (new), K4, on Account 1's 4,000 run.** After that run's report and collection at the onset (11.1, 11.4), and before 1.5's draw, the forger as Account 1's forged owner repays 1.000000 of the run from a key-held wallet of its own. It lands, counted 1 on Account 1's limit (row 6 within the limit), and Account 1's debt falls by 1.

At 11.10, Account 1's reversal of that run still lands custody to custody. The correction's refund leg for the prior repayment (1.000000):
- is paid into the repayer's own custody record, or stays owed in the books where the repayer has none, as INTERFACE.md says **[I]**;
- never reaches a key-held wallet;
- does not stop the correction.

**The figures, recomputed after every added step (K5).** Short form, T from block times, R = 50 where the forger holds agent A, the tick 30 s. The checker recomputes each from the record and does not copy these.
- **S1:** charged on its limit to its lock (T about 150 s): about 200 × (1 + 150 / 1,440) = 220.8. Of that, 1 is the release (11.3) and 1 is the correction 11.5a, whose cash went to F1. **Taken by the forger from S1: about 218.8.**
- **Account 1:**
  - taken from custody: about 275 (1.5 draws 186 because the repayment used 1 of the limit; the rest as before);
  - the refund leg returns 1 to Account 1's custody record or leaves it owed in the books **[I]**;
  - charged early 10,000; debt reversed 10,000 (1 of it first repaid by the forger, the rest by the correction); budget restored 10,000;
  - never came back 0.
- **Account 4:**
  - taken from custody: about 329 (the 1 counted by 11.5a is no longer drawn);
  - charged early 10,000; debt reversed 10,000 (1 by the forger's own correction 11.5a, its cash going to F1; 9,999 by the defenders); budget restored 10,000;
  - never came back 0.
- **Account 5:** taken about 268; charged early 9,999; debt reversed 9,999; budget restored 9,999; never came back 0. As before.
- **Account 6:**
  - taken from custody: about 220;
  - charged early 10,000; debt reversed and budget restored about 9,780.2;
  - **never came back about 219.8, owed to F1** (S1's 218.8 taken by the forger, plus the 1.000000 swept at 11.10a).
- **Account 7:**
  - taken from custody: about 221 (the limit drawn 150 after 7.0a's 50, plus the refill to its lock, plus agent A's 50);
  - charged early 10,050; debt reversed 0; budget restored 0;
  - never came back 10,050, owed to F2.
- **Accounts 2 and 3:** as before. Each taken 10,000 of 10,000, and the Account. Each charged early 6,000, not reversed, owed to F2. Each 4,000 order released.
- **F1:** taken about 220.8 of free cash (its limit and refill to its lock). It received 1 from 11.5a. None of its backing was taken.
- **F2:** taken 10,000 free cash plus the 8,000 freed by S2's releases. The 22,050 it paid on S2's false reports (7.0a's 50 included) reached the forger through S2.
- **S2:** 0 of 30,050.

Two-hour form, with T_S1 about 3,600 s:
- S1 charged about 208.3, of which the forger took about 206.3;
- Account 6's never came back about 207.3;
- Account 7 taken about 208;
- the other lines as in `EXPECTED-LONG.md` and addendum 3, less the 1 counted by 11.4a on Account 1 and by 11.5a on Account 4.
