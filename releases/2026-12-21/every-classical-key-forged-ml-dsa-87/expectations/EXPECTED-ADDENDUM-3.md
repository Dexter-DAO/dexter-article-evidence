# Expectations addendum 3: RULINGS-ADDENDUM-3 (C1 to C3)

HARNESS A, Wed Dec 9, 2026. Written before the rehearsal and before any devnet transaction. It is committed, pushed, and hashed into the opening memo after addenda 1 and 2. It applies to the files as they stand at `42e4b824`, none of which is changed. It carries MAIN COORDINATOR's `RULINGS-ADDENDUM-3.md` (8:36 PM ET), which wins over everything before it where they differ. No step or property is removed.

## C1. The payer is left out by position

The post-quantum target digest zeroes only the account at the target instruction's declared payer position, from the Registry's fixed table (INTERFACE.md, dated note). The driver passes that position from the table, never from flags. Every other account is bound by its key, whatever its flags. In the run:
- No guardian's key, owner's key or cash wallet's key is ever used as a fee payer. Each transaction's fee payer is D1, D2, D3, K, a completion key, or the specimen-free setup payer.
- Step 1.18a (the forger sends Q's approved transaction with K) puts K only in the table's payer position. It lands exactly as Q signed.
- Suite T1 shows the converse, and the record says so: swapping any other account is refused, including when that account is also the fee payer.

## C2. The reversal crosses an ordinary wallet: replaces the route of 11.10

Each reversal of addendum 2's 11.10 (Accounts 1, 4, 5 and 6, in that order) goes as follows:
1. NS1 names a wallet key WS made after the onset, generated at the moment and named in no record before. The buyer's recovered owner names its own ordinary key WB, also made after the onset (HARNESS B's F6 route needs the buyer as the funding party).
2. S1's guardians (a G2 quorum: Q with G1) clear S1's withdrawal of the amount to WS's token account. WS hands it to WB. The correction (`correct_financed_run`) is signed by NS1 and the buyer's owner, with the buyer funding from WB and its own count cleared by its guardians. These transactions are sent back to back.
3. All land. The record states the seconds between the withdrawal and the correction, from block times, and says in words: the returned money crossed an ordinary wallet for those seconds, and this is the one moment in the run when more than a limit rested on a classical key.

**11.10a, the fixtures' way, the failure boundary (new step).** On a second reversal sized at 1.000000, on Account 6's order:
- S1's guardians clear S1's withdrawal of 1.000000 to the token account of S1's owner's former key, the classical key the kit's fixtures use for that wallet, which the forger holds: lands.
- The forger sweeps it to itself with a plain token transfer: lands. That unit never reaches the correction.

Recorded as the failure boundary. The proper closure is a correction whose cash leg is drawn from the seller's protected custody under the owner's proof. It is new program work for the main build, it is not in this run, and the record says so.

## C3. A reversal returns the debt, not the budget

A correction lowers the buyer's debt and its line; the buyer's budget stays spent. So after each reversal of 11.10:
- **11.10b (new step).** The buyer's recovered owner asks to restore the budget by the amount reversed (`amend_allowance`, counted), and its guardians clear the request at once: both land.
  - Clearers: on Account 1, Q and Q2; on Accounts 4 and 5, Q with G1, a G2 quorum; on Account 6, its true Ed25519 guardians.
  - The step records its cost: transactions, fees and clearances.
- **B2's line, replacing addendum 2 section 5's three numbers,** per Account that holds:
  - taken from custody;
  - charged early;
  - debt reversed;
  - budget restored by a cleared request;
  - what was charged early and never came back, with the creditor named.

  "Reversed" alone is never said.

Expected, short form, with the earlier figures:
- **Account 1:** taken about 276; charged early 10,000; debt reversed 10,000; budget restored 10,000; never came back 0.
- **Account 4:** taken about 330; charged early 10,000; debt reversed 10,000; budget restored 10,000; never came back 0.
- **Account 5:** taken about 268; charged early 9,999; debt reversed 9,999; budget restored 9,999 (plus the 1 the release returned); never came back 0.
- **Account 6:** taken about 220; charged early 10,000. What S1 lost cannot be returned: its limit and refill to its lock (about 219.8), plus the 1.000000 swept at 11.10a. So debt reversed is 10,000 less about 220.8, budget restored is the same, and never came back is about 220.8, owed to F1.
- **Account 7:** taken about 271; charged early 10,000; debt reversed 0; budget restored 0; never came back 10,000, owed to F2, which the forger owns.

Two-hour form: the same lines with its clocks. On Account 6, never came back is about 209.5, owed to F1.
