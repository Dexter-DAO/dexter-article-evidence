# Expectations addendum 18: a correction under the buyer's quorum lock

HARNESS A, Wed Dec 9, 2026. Written before the run that counts and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 17. It applies to the files at `9f6680cd`, none of which is changed.

It follows research's reviewer's reading from source at `29b76ec9`, passed on by MAIN COORDINATOR. `guard_correction` (`corrections.rs:182-216`) counts the seller, the creditor on a shortfall or waiver, and the funding party. The buyer's owner proof is required (`:309`), and it reads no limit and no lock.

## 1. Already corrected, restated so the reader need not look

- Addendum 8's 11.5a ("charged 1 to S1's limit record and 1 to Account 4's"; Account 4 "taken about 329") was corrected by addendum 12, section 3:
  - the landed correction is charged to S1's limit record only;
  - nothing is charged to Account 4;
  - Account 4's "taken from custody" is about 330.
- Addendum 8's 11.10 ("the buyer's count cleared by the buyer's guardians") was corrected by the same section: a reversal is counted on S1 alone, and the buyer's owner proves. The buyer's only counted act in the way back is 11.10b, the budget restoration.
- No attempt reached 11.5a or 11.10: both were behind the reversal flag in attempts 1 to 11. So neither is a value changed after an attempt reached it.

## 2. 7.6a (new): a forged buyer and a forged seller correct under the buyer's quorum lock

Because the buyer's approval of a correction reads no lock, a forged buyer owner key can co-sign a correction under the buyer's quorum lock, together with a forged seller acting inside the seller's own rule. Such a correction can only lower the buyer's debt or cut what the seller is owed. It takes nothing from the Account.

- **7.6a.** On Account 7, after its quorum lock and recovery start (7.5) and before the recovery completes (7.7), the forged Account 7 owner key and the forged S2 owner key correct 1.000000 of Account 7's 6,000 run, funded by S2 inside S2's rule (S2 has no Protector): lands.
  - Account 7's debt falls by 1.000000. S2's position on that run falls by 1.000000, and the cash goes to the run's creditor custody, F2's, which the forger owns.
  - Nothing leaves Account 7's custody, and none of its settings, guardians, requests or records other than that run's debt changes.
- **Account 7's figures:** charged early 10,050; debt reversed 1.000000, by the forger's own correction; budget restored 0; never came back 10,049, owed to F2. The record says that the forger's correction moved 1 unit it already held, from S2 through F2 back to itself, and took nothing.

## 3. The sentence for a quorum lock

The record's sentence for a quorum lock is, from this addendum: "Under a quorum lock the forged owner key takes nothing and changes nothing of the Account's own." It no longer says the key "does nothing", because 7.6a shows the key can still co-sign a correction that lowers the Account's debt. It replaces the sentence carried since addendum 5 (D1). MAIN COORDINATOR is putting the final wording to Branch. If Branch words it otherwise, a further addendum carries his words before the devnet run.
