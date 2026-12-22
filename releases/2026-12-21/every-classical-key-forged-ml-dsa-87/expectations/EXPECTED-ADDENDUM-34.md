# Expectations addendum 34: the new wallet program, Account 4's full restoration, Account 5's third span, twin Account 5b

HARNESS A, Mon Dec 14, 2026. Written and committed LOCALLY (not pushed; the push waits for Branch's word) before any pre-flight or run reached the steps or setup it concerns, and before any devnet transaction. It is counted in the opening memo's digest with addenda 1 to 33, with the twin's rows of `REFUSAL-LINES.md` in the same commit. It applies to the files at `bfa05821`. It carries MAIN COORDINATOR's rulings of Dec 14, after attempt 41. Lines marked **stated from source** were read from the frozen source at `29b76ec9` by HARNESS A before any run or pass reached the step.

## 1. The wallet program's pin: a setup value changed because the cluster changed

On Dec 14, 2026, Swig (`swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB`) changed on devnet and on mainnet. Both clusters now run one file: 485,768 bytes, sha256 **`299d02195b68343e503203685aa204ed7834528a5790b3df4d2d43032e346230`**. On devnet it was last deployed at slot 533,102,305, under upgrade authority `yRtJa2jbNRv5KR7qKTi4ZFQ1GGjbkyPHra5C7G4NtPb`.
- MAIN COORDINATOR dumped it with the pinned Agave 4.4.0 `program dump`, the same method as the Dec 9 pin. HARNESS A verified the hash.
- It replaces the pin `4bed1e8b…` (473,064 bytes) of addendum 16, which is on neither cluster now. Swig's public repository shows nothing after Nov 5, so what changed is not known from source.
- The change was made before any run on the new file.
- The four Account programs do not change (`29b76ec9`; Note 9's hashes).

**The rule for the run on it:** if any step behaves differently on `299d0219` than it did on `4bed1e8b` (in attempt 41's record), the run stops and the difference is reported to MAIN COORDINATOR as a finding. That covers a landing that becomes a refusal or the reverse, or a different error, program, index, file, line or amount. No expectation, driver code or schedule is changed to get past it. Compute-unit differences alone are not a finding unless a step runs out.

## 2. Account 4's budget is restored whole (ruling 3a)

11.10b on Account 4 restores the WHOLE 10,000 reversed, the forger's own 1-unit 11.5a correction included. Addendum 8 wrote 10,000, and that expectation stands. Attempt 41 restored 9,999, because the restoration covered only what the defenders' reversal cut plus the forger's 11.4a repayment.
- **The request for Account 4's 6,000 order:** N4 (Account 4's recovered owner, ML-DSA) asks `amend_allowance` with ceiling = the current one plus 6,000. That is the debt the reversal cut (5,999) plus the forger's 11.5a unit (1). It is filed as an over-limit request for 6,000, since a raise counts against the limit.
- **Its clearance:** Q (SLH-DSA, guardian role) with G1 (Ed25519) clear it at once, a G2 quorum with a post-quantum vote, so the clearance stands past the date.
- **It then lands with its ticket.** The ticket's amount equals the 6,000 counted (`protector.rs:529-531`). The 4,000 order's request restores 4,000 as before. Account 4's budget restored: 10,000.
- If the program refuses the request, the run stops, and an addendum follows only then, marked changed AFTER observation.

## 3. Account 5's third span (ruling 3b; record only)

The record gives three spans in block times:
- the lock placed to the lock gone;
- **N5's filings to the lock gone**;
- the lock gone to the first payment.

The record's line reads: "the lock is gone within one owner's wait of the owner's filings, whichever lock the forger chooses; where the forger also closed the spending limit, spending within a limit returns at most one more wait later; nothing taken beyond the limit." No expectation changes.

## 4. Twin Account 5b: the owner's lock alone (ruling 3c; addendum 31, section 1)

The setup is Account 1's protection setup with Q and a registered successor N5b, 10,000 in custody, and no orders or agents, with the same Protector settings as Account 5. No guardian pauses.
- **5b.1 to 5b.3, the gap.** The forger draws the limit, lowers it to 1, closes the limit record and places the owner's own lock: each lands.
- **5b.4.** N5b takes the owner's place at once: lands. The lock is below quorum.
- **5b.5.** N5b files the end-date request and the waited unlock at once: both land as requests. Under a lock below quorum the gate admits exactly these two (`protector_ix.rs:494-510`).
- **5b.6, at the owner's wait after the filings.**
  - N5b presents the waited unlock: it lands, and the Account is free. The ticket's address matches the unchanged lock sequence, its generation is N5b's, no quorum lock moved it, it was filed after the lock, and it is ready by the wait (`protector.rs:526-546`).
  - N5b presents the end-date request: lands.
  - N5b pays 1.000000 through the wallet: refused **`ProtectorOverLimit` 6806, principal_registry, index 3, `protector.rs:643`**. **Stated from source:** the Account is unlocked (616 passes), no ticket, the limit record is closed (638-642), and unlisted assets are not instant.
  - N5b files the limit request: lands as a request.
- **5b.6a, one owner's wait later.**
  - The limit request lands, and a payment within it lands.
  - The forged guardians pause: refused **`GuardianRank` 6831, principal_registry, index 0, `protector_ix.rs:724`**. **Stated from source:** the date is in force, classical votes with no post-quantum vote are blocked, and the quorum check fires before the lock threshold is read.
- **The record:** 5b's three spans in block times, as for Account 5. The two refusals' rows are in `REFUSAL-LINES.md` in this commit.

## 5. The record of attempt 41, corrected

Attempt 41's counts, from its own `transactions.json` and `refusal-logs.json`: 1,745 sent, 1,496 landed, 249 refused on chain, and 39 refused at simulation and never sent, each as expected. The earlier "1,445 landed, 300 refused" was wrong. The correction is a dated note beside that record (`CORRECTION-20261214.md`), in `ATTEMPTS.json` and in the lane file.
