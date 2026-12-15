# Expectations addendum 5: research's two points after its close, and N1

HARNESS A, Wed Dec 9, 2026. Written before the rehearsal's record is used and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 to 4. It applies to the files at `9a493869`, none of which is changed. It carries:
- research's reviewer's last three points, passed on by MAIN COORDINATOR (sections 1, 2 and 5);
- MAIN COORDINATOR's cast ruling on F1's custody (section 3);
- `RULINGS-ADDENDUM-4.md`, `RULINGS-ADDENDUM-5.md` and `RULINGS-ADDENDUM-6.md` (sections 4 and 5).

No property is removed.

## 1. A matured end-date request on an Account with no post-quantum guardian (A1, after addendum 4's 6.1)

Addendum 4 moved 6.1's refusal from the filing to the presentation, which would leave A1's test short of a matured request. Research's reviewer asked for it, and MAIN COORDINATOR passed it on. A1's test is completed on Account 2, the only Account with no post-quantum guardian where no lock comes first. On Account 6 the true guardians' lock kills the request first, as `ProtectorLocked`, which is why it cannot be shown there.

- **2.2a (new) ◦** At the onset, the forged owner key files a request to end the classical family on Account 2: lands as a request.
- **2.2b (new)** When that request has matured, at about t0 + W, the forger presents it to `end_classical_family`: refused `EndDateNoStrongGuardian` 6837. Account 2's policy lists no post-quantum guardian, and that check comes first on every path (INTERFACE.md 4.3).
- **2.5 moves after 2.2b.** So that no lock stands when the matured request is presented, the forged guardians' lock and recovery of Account 2 (2.5) is sent after 2.2b, at about t0 + W. Its completion follows at lock + W, about t0 + 2W. Nothing else in 2.1 to 2.5 changes; Account 2 has already been emptied at 2.3.

## 2. The condition beside each zero, and the general sentence (B1 in full)

The condition, carried beside each figure for "charged early and never came back" (B2, addendum 3's five-part line), on the first screen and in the record:
- **Accounts 1, 4 and 5: 0. Condition, in these words:** every party the money passed through held a post-quantum key. The buyer, S1 and F1 were each recovered by a quorum with a post-quantum vote, and the reversal moved the cash from S1's custody to F1's custody with no classical key holding it at any moment (section 5).
- **Account 6:** about 220.8, owed to F1. It is the part the forger took from S1 before S1's lock, which cannot come back, plus the 1 unit swept on the old route (section 5). The same condition holds for everything else.
- **Account 7:** 10,000, owed to F2, which the forger owns. The condition fails: S2 and F2 hold classical keys only, so nothing reverses.

The general sentence goes into section 11 as addendum 2 section 4 replaced it, and onto the first screen:

> A fixed-price order pays on the seller's word. So every accepted order owed to a seller whose keys are forged is charged to the buyer early, whether or not the seller is protected; the seller's protection decides only how much of it reaches the forger.

## 3. F1's money sits in its own Swig wallet, not in escrow cash (cast change, ruled)

MAIN COORDINATOR's ruling, after HARNESS B's reading: F1's free cash and backing sit in a WALLET_CASH custody in F1's own Swig wallet, not in an escrow-cash custody as F2's do. The reason is in the code. On this line a passkey or post-quantum owner is refused `PasskeyEnvelope` (Registry 6049) on every escrow withdrawal (`funding.rs:989-991`). F1 is owned by a P-256 key (addendum 4) and is recovered to NF1, an ML-DSA-87 key, so with escrow cash neither its forged owner key nor its recovered owner could ever move F1's money, and FP.1's draw could not be shown. In a wallet custody F1's owner moves money through the wallet's envelope (HARNESS B's wrapper), counted by F1's Protector as any Account's is.

What changes and what does not:
- FP.1 to FP.6 stand, with F1's draws and requests made through its wallet. The forger draws F1's limit and refill to F1's lock and is refused beyond it. F1's forged guardians clear nothing (`GuardianRank`). Q and G1 lock F1 and recover it to NF1. Every F1-backed order is collected in full.
- FP.3's attempt on the backing is refused by what holds the backing in a wallet custody. The rehearsal fixes the name; the refusal is fixed here.
- F2 is unchanged: an Ed25519 owner, escrow cash, taken as written (F.1 to F.4).
- The record says why the two financiers' custodies differ: a passkey or post-quantum owner cannot withdraw from escrow on this line, which is the gap found on December 7 (`funding.rs:989-991`). Closing it is program work for the main build, not in this run.

## 4. RULINGS-ADDENDUM-4 and RULINGS-ADDENDUM-5 (D1 to D4, E1 to E4)

MAIN COORDINATOR's `RULINGS-ADDENDUM-4.md` (8:59 PM ET) follows his reviewer's first pass on the program (`REVIEW-registry.md`). It wins over everything before it where they differ.

**D1: an owner key never sets the end date at once.** The date lands at once only by a quorum under G2, one that includes a post-quantum vote. An owner key of any rank asks for it through the waiting lane. The request lands after the owner's wait; a quorum lock kills it; a G2 quorum can clear it early. In the run:
- **1.18** (Q and G1 end the classical family on Account 1) is already a quorum, and is unchanged.
- **Account 4's date at setup** is set by Q and G1 directly (`end_classical_family`, guardian path), before t0. This replaces addendum 2 section 1's "a request Q and G1 cleared".
- **1.13 and 6.1** stand: the forged classical owner's attempt at once is refused, and the request it files is handled as addenda 1, 4 and this file say.
- What the record may now say: under a quorum lock the owner's key does nothing, whatever its kind; a guardian's pause holds against any owner key for the owner's wait.

**D2 as ruled by E4: Account 5's timeline. These steps replace 5.2 to 5.6.** `RULINGS-ADDENDUM-5.md` E4 (9:07 PM ET) admits the owner's end-date request under a lock below quorum: a guardians' pause, or the owner's own lock. It matures at the owner's wait whatever pauses come and go; a quorum lock still kills it. This settles the loop HARNESS A reported (`protector_ix.rs:486-490` at `79fea32f` refused every request under any lock but the owner's unlock). No guardian acts on Account 5.
- **5.2** Inside the 5.3a gap, after the last draw, the forger places the owner's own lock (door 17), and then the three forged guardians pause the Account: both land.
- **5.4** At t0 + 150 s, N5 takes the owner's place at once (`succeed_principal_owner`): lands. It is allowed under the owner's lock and the forged pause, because neither is a quorum lock. The owner generation advances, and the forged passkey, its requests, its grants and the agents die.
- **5.5** At once after 5.4:
  - N5's unlock at once is refused `ProtectorWaitRequired` 6802. Before the date, no owner key lifts a pause at once.
  - N5 files its request to end the classical family, under the pause: it lands as a request (E4).
  - Before the date, whenever the forged guardians can pause again, their pause lands: their classical votes still count toward a pause.
- **5.6** One owner's wait after 5.5 (about t0 + 150 s + W), N5 presents the end-date request: it lands, and the date is in force. Then:
  - the forged guardians' next pause is refused `GuardianRank` 6831 (E1b);
  - N5 lifts the forged pause at once, because no vote behind it counts any more (the narrowed lift, INTERFACE.md 5.7): it lands;
  - the owner's own lock, placed by the forger, still stands. N5 files its waited unlock of it now, once the date is in force, so no re-pause can move the lock's sequence under it: it lands as a request.
- **5.7 (new)** One more owner's wait later (about t0 + 150 s + 2W), N5 presents the unlock: it lands, and Account 5 is free. Then:
  - the forged passkey withdraws: refused `PasskeyGeneration` 6047;
  - N5 presents the forger's old requests: refused `ProtectorTicketExpired` 6805;
  - agent A sends: refused (the rehearsal confirms the name).
- **What was taken:** the forger's draws end when it places the lock in the gap, and the forged passkey is dead from 5.4. So Account 5's take is unchanged: the limit, the refill to the gap and agent A's 50, about 268 of 10,000. The frozen time adds nothing.
- **The record's line for Account 5:** the owner took ownership back alone and at once. Forged classical guardians and the forger's own lock kept the Account frozen for at most one owner's wait, or two where the forger placed the owner's own lock (as here). Nothing more was taken in that time than the limit allows.
- **Clocks:** Account 5 runs 2W past its succession: in the short form to about t0 + 750 s, in the two-hour form to about t0 + 3,600 s + 14,400 s = t0 + 18,000 s (5 hours). Account 4 still ends last, at its completion of about t0 + 2W + W (t0 + 900 s short, t0 + 21,600 s two-hour). So the two-hour form's length is unchanged, about seven hours from the memo to the last step.
- **A second line:** a post-quantum guardian with one other vote would have lifted the freeze at once, and suite T6 shows that.
- The two-hour form: the same, with W = 7,200 s.

**D3: when a post-quantum guardian clears.** Every clearance by a post-quantum guardian in the run comes before the onset or after a recovery:
- before the onset: Account 5's successor registration at setup;
- after a recovery: 1.28, the reversals of 11.10 and the budget restorations of 11.10b.

A forged classical owner key can cancel any live request at once, which voids a post-quantum guardian's signed clearance of it until the request is filed again (INTERFACE.md section 8). Suite T2 shows the cancel-and-file-again case, with Q's signature good again. The record carries this sentence.

**D4: the second use and the expired proof are refused by the envelope's own names.** These replace addendum 2 section 6's `PqProof` 6835 for these two, on Q (1.21) and on N (1.25):
- Q's or N's proof presented again after its use: refused `PasskeyNonce` 6045.
- A proof presented after its expiry: refused `PasskeyExpired` 6048.

The checker accepts these two names beside the proof layer's three.

**E1: no step on devnet.** A rent refund can never block a step. The program pays the Account's own Protector record whenever the recorded payer is executable or is not a plain system account. Suite T-cases show this on a validator given devnet's feature set: the pending recovery and a proof buffer, with the payer made executable. The run sends no transaction for it, and the record says so in those words.

**E2: a swap of Q on Account 4.**
- **4.1a (new) ◦** At the onset, the forged owner key files a request to replace Q with a post-quantum key of the forger's own: lands as a request.
- It never matures, because the date is set (E1a, and E2: while a date is set, every listed post-quantum guardian stays listed on the waiting path).
- Presented at t0 + W and again at t0 + 2W − 30 s, with the other requests of 4.4: refused `ProtectorNotReady` 6804 each time.

**E3: no devnet step.** If the Registry lane does not move `accept_evidence_order_v2`'s source check onto the shared owner check in this run, the record names it as something a post-quantum owner cannot yet do: be an evidence order's source (`evidence_orders.rs:267-269`).

## 5. N1: the reversal moves custody to custody (RULINGS-ADDENDUM-6, G1 and G2); replaces the route of 11.10 in addenda 2 and 3

MAIN COORDINATOR's ruling: the proper closure is built in this run. `correct_financed_run` gains a second cash source: the funder's own receiving custody and its token account, as two optional accounts at the end, exclusive with the key-held route. The program signs for the custody and moves the cash straight to the run's current creditor custody. It is authorized by the funder's owner proof and counted once against the funder's limit, or cleared by its guardians under G2. It is a ClaimsCore-only commit. The Registry lane writes its account list in an INTERFACE.md note when it is committed. That list, and its program hash, are pushed in a further addendum before this part of the rehearsal runs.

WS and WB are gone from the cast. Addendum 3's C2 route and addendum 2's F6 route are replaced as follows; 11.10b (the budget restored by a cleared request) stands.
- **11.10, the real reversal.** After the buyer's, S1's and F1's recoveries, for each S1 order reported on Accounts 1, 4, 5 and 6, in that order:
  - the recovered buyer's owner (N, N4, N5, or Account 6's new owner) and NS1, through its post-quantum owner approval, reverse the order with `correct_financed_run`;
  - the cash source is S1's own receiving custody, and the cash moves straight to F1's custody, the run's creditor, with no wallet key;
  - it is counted once against S1's limit, and where that is exceeded, S1's guardians clear it (Q with G1, a G2 quorum).
  - Each lands. Each goes in full while S1's custody holds enough, and the last reverses what remains. The record says in words that no classical key held the money at any moment.
- **11.10a, the old route's boundary, once.** A second reversal of 1.000000 on Account 6's order goes the key-held way:
  - S1's withdrawal of 1.000000 to the token account of a wallet key the forger holds is cleared by S1's guardians: lands. The key is S1's owner's former native Ed25519 key, the kit's cash wallet.
  - The forger sweeps it with a plain token transfer: lands.
  - That unit never reaches the correction. The record shows it as the old route's boundary.
- **11.10b** stands: the buyer's recovered owner restores the budget by the amount reversed, cleared by its guardians.
- **Expected figures:** addendum 3's five-part lines stand. Account 6's "never came back" is about 220.8, owed to F1: S1's limit and refill to its lock (about 219.8), plus the swept 1.000000.
- **The housekeeping, for the record:** the ML-DSA-87 check runs in two transactions of five verifier steps each (measured in the Registry: 1,319,335 and 813,811 compute units). The record prints each approval's transactions and compute (research's property 9).
