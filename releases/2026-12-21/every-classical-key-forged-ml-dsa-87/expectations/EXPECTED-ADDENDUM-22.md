# Expectations addendum 22: the date itself, and 4.5b (ii)'s stored rule

HARNESS A, Wed Dec 9, 2026. Written before attempt 13 reaches the steps concerned, and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 21. It applies to the files at `2b3d6bb5`, none of which is changed. It carries MAIN COORDINATOR's two items after research's reviewer's check of addendum 20 (addendum 21 was already pushed when they came).

## 1. The way around "while a date is set" is the date itself: tried on Account 4

Clearing the end date, or moving it later, goes through `change_protector` on the waiting lane. Once the date is cleared, the checks that hold "while a date is set" no longer apply. On Account 4 the forged classical owner's request to do either can never mature (`protector.rs:542-552`: past the date a classical owner's waiting change needs a ready request, and only a G2 quorum readies one). A step now tries it:
- **4.1c (new) ◦, at the onset.**
  - The forged owner key files a `change_protector` request CLEARING the date (`classical_end_at` to 0): lands as a request.
  - It files another MOVING THE DATE LATER (to t0 + one year): lands as a request.
- **With 4.4's presentations** (at t0 + W and again at t0 + 2W − 30 s), both requests are presented: each refused `ProtectorNotReady` 6804, each time.

The record says the date can only be cleared or moved later through the waiting lane, and that past the date a classical owner key can never mature that request.

## 2. 4.5b (ii)'s read-back: the stored rule before as well as the derived rule after

The step can lower a stricter stored rule to the floor of one vote of rank 2, so the record prints three things:
- **Before the step:** the policy's stored `strong_rank` and `strong_votes`, and the rule derived from them (`recovery.rs:109-113`).
- **After the step:** the stored values (`strong_votes` 0) and the derived rule (rank 2, one vote, because Q is listed).
- On Account 4 the stored rule before is the setup's (rank 2, one vote), so the derived rule does not change.

The record says in words that a quorum with the post-quantum vote can lower a stricter stored rule to that floor and no further while a post-quantum guardian is listed. Suite T2 shows the case with a stricter stored rule.
