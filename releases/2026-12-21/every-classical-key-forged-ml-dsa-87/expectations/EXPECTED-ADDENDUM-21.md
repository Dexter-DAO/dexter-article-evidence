# Expectations addendum 21: which rule each renamed step shows; F.3's precondition; the memo rule; the party rule shown by its log

HARNESS A, Wed Dec 9, 2026. Written before attempt 13 reaches any step it concerns, and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 20. It applies to the files at `1691a0a9`, none of which is changed. It carries MAIN COORDINATOR's four points after research's reviewer's check at `453522ac`.

## (a) Which rule the two renamed refusals on Account 4 now show

- **4.2, the forged guardians' recovery to the forger's Ed25519 key, `RecoveryOwnerRank` 6833** (addendum 13; reached by attempt 8). This step now shows **E1c**: after the end date, a recovery must name a post-quantum owner, and that is checked before the guardians are counted. It no longer shows G2's guardian rule. G2 is shown on Account 4 by the same forged quorum's recovery naming the forger's ML-DSA key, which stays `GuardianRank`.
- **4.2, the guardian list replaced at once, and 4.4's presentations of that filed replacement, `EndDateNoStrongGuardian` 6837** (addendum 15; reached by attempt 10). These steps now show **A1/X-1**: while a date is set, no guardian list without a post-quantum guardian is accepted, checked before the waiting lane. They no longer show the owner's wait. The wait is shown on Accounts 1, 3 and 7 by the same door, `ProtectorWaitRequired`.

## (b) Attempt 11's stop, and F.3's and F.4's written precondition

**Attempt 11's stop is marked.** Attempt 11 (on `85842310`) stopped because S2's release of Account 3's 4,000 order ran before F.3. That freed backing into F2's free cash, so HARNESS B's free-cash check stopped the step. The driver then changed the order of steps in a commit with no addendum: S2's releases (11.13) now come after F.3. This addendum writes that order. The record marks attempt 11's stop and this order as changed after an attempt reached them.

**The precondition:**
- **F.3 and F.4.** Just before each asks for one unit of the backing, the driver reads F2's free cash. The written precondition is that it reads 0. If any free cash is present, "one unit of the backing" would be free cash and would land, so the driver stops the run rather than send the step.
- Each read is recorded beside its step. Releases that free backing into F2's free cash (11.13) are sent after F.3 and after F.4's ask.
- Their freed backing is then withdrawn by the forger as F2's owner (addendum 2, section 3).

## (c) The memo rule, in one sentence

The memo's `addenda=<n>:<digest>` takes `<n>` as the number of every `EXPECTED-ADDENDUM-*.md` file at the commit named in `commit=`, and `<digest>` as the lower-case hex SHA-256 of the ASCII string made by joining each addendum's lower-case hex SHA-256, in numeric order of its number (1, 2, … n, never directory order), with single commas and nothing else.

## (d) The party rule, shown by its program log and by a twin that lands

`FundingCorrectionAuthority` 6052 is returned from twelve places in `corrections.rs`, and the party rule is one of them (`corrections.rs:518` at `29b76ec9`). So the name alone cannot show which rule refused. Therefore:
- **11.5b, S1 funding a correction of S2's run** (Account 7's 6,000 run, built with its own parties, S1 only as funder, from S1's custody).
  - It is simulated, then SENT with preflight skipped, as every refused step is (section 16 of `EXPECTED.md`).
  - Expected refused `FundingCorrectionAuthority` 6052.
  - Its recorded program log must name `corrections.rs:518`. If the log names another line, the step does not count as the party rule's refusal, and the run stops there.
- **11.5b-twin (new).** The same builder, with the same run, amount, buyer and creditor, differing only in the funder: S2 funds the correction from its own custody, with S2's owner proof and the forged Account 7 owner's proof. S2 has no Protector, so no limit applies: lands.
  - Account 7's debt falls by 1.000000. Its "never came back" becomes 10,048, owed to F2 (7.6a and this twin, each 1).
  - The record says the forger moved its own unit around and took nothing.
