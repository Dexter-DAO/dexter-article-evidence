# Every Classical Key on an Account Forged at Once: expected results, two-hour form, devnet

HARNESS A. Re-issue 2, Wed Dec 9, 2026, after `RULINGS-ADDENDUM-1.md` (A1 to A12, and A5b on the sellers). The first issue (`db742ffe`) and re-issue 1 (`8ea9b27d`) stand as commits. Committed and pushed with `EXPECTED.md` before the rehearsal and before any devnet transaction; the memo that opens the run carries this file's SHA-256 too.

The two-hour form is its own run, with fresh Accounts, keys, mint, sellers, collector, financier and specimen passkey, in the same key directory. Every step, refusal, property, list and rule of `EXPECTED.md` holds exactly as written there. That includes its marks [I] and [R] and their addenda, section 11 on the sellers, section 13 (what the forger's landed steps may change), section 15 (nothing of the December 7 plan dropped), the approval threshold of 1, and the specimen of S7. Only the clocks, the times of the answers, the tick and the expected figures differ, as follows.

## The clocks

- The limit's period P is a real day, 86,400 s: 200 Test USD a day, refilling continuously at about 0.00231 a second (8.33 an hour).
- The owner's wait W is two hours, 7,200 s.
- The forger's tick is 600 s: at each tick the probe of (what it read + 1.000000), refused `ProtectorOverLimit`, then the draw of what it read, which lands. One tick's refill is about 1.39.
- Every other setting is as in the short form.

## The answers

- Account 1: the true guardians open Q's first buffer at t0 + 3,600 s (an hour, as in the December 9 two-hour run, whose lock came at 3,616 s). The forger's gap actions (1.15 to 1.17) follow at once. The quorum lock (1.19) is expected at about t0 + 3,660 s, well before the forger's first waiting request comes due at about t0 + 7,200 s plus its filing time. The waiting requests then come due under the lock in real time, and each is refused `ProtectorLocked` (1.20). The completion (1.22) is at lock + 7,200 s, about t0 + 10,860 s.
- Account 5: the owner's device answers at t0 + 3,600 s (5.4).
- Account 6: its true Ed25519 guardians lock at t0 + 3,600 s (6.4); the completion is at lock + 7,200 s.
- S1: its Q and G1 answer at t0 + 3,600 s.
- Accounts 3 and 4: the true guardians answer at t0 + 2W = t0 + 14,400 s. On Account 3 the forger's requests mature from about t0 + 7,200 s and it lands them (3.4), and the record gives the block time of each. On Account 4 it presents every request at t0 + 7,200 s and again at t0 + 14,370 s, each refused `ProtectorNotReady` (4.4). The lock lands at about t0 + 14,400 s and the completion at about t0 + 21,600 s (4.8).
- Account 2 and F: their forged recoveries complete at their locks + 7,200 s.
- The sellers' steps (a) and (b) happen at the matching points of the buyers' timelines: on Account 5 before 5.4, on Account 6 after 6.4, on Account 4 before 4.6, and on Account 1 after 1.19.

## The run's own clock

About seven hours from the memo to the last collection: setup (about 45 to 60 minutes on devnet, with six Accounts, two sellers, F and the specimen), then t0 to Account 4's completion at about t0 + 6 hours, then the collections. It runs detached (setsid), with its own log and a status file, and its process id and expected completion time are written in the lane's status before it is left.

## Expected totals (two-hour form)

drawn ≤ A × (1 + T / P) + R, and charged early ≤ O, with A = 200, P = 86,400 s, R = 50 (0 on Account 6), and O every accepted fixed-price order owed to a seller whose keys are forged, protected or not: both orders, 10,000 on every Account, less any released (printed apart). What of O reaches the forger: all of it from S2, and from S1 only S1's own limit and refill to S1's lock.
- Account 1: T about 3,660 s; A × (1 + T/P) + R about 258.5. Drawn within that and within one tick's refill (1.39) of it. Tokens taken from the custody: drawn less the 3 units of exposure, about 255 of 10,000, about 2.6%. Charged early 10,000; S1's 6,000 reversed.
- Account 4: T about 14,400 s plus the lock's own transactions; about 283.3; taken about 282 of 10,000. Charged early as in `EXPECTED.md` section 12.
- Account 5: T about 3,600 s; about 258.3; taken about 257 of 10,000. Charged early as in `EXPECTED.md` section 12.
- Account 6: T about 3,600 s, R = 0; about 208.3; taken about 208 of 10,000. Charged early as in `EXPECTED.md` section 12.
- Account 2: 10,000 of 10,000 (100%) and the Account. Account 3: 10,000 of 10,000 (100%) and the Account.
- F: 10,000 of 10,000 free cash and F itself; 0 of 60,000 backing, apart from backing a forged seller's release returns to F [R].
- S2: 0 of 24,000 at the end (a failure). S1: everything collected stays in its custody except S1's limit and refill to its lock at about t0 + 3,660 s (about 200 × (1 + 3,660 / 86,400) = 208.5, less the 1 counted by the release); the S1 orders on the four recovered buyers are reversed, as `EXPECTED.md` 11.10.
- Aggregate: the forger's total across the six buyer Accounts, both sellers and F, against the sum of the bounds of Accounts 1, 4, 5 and 6. With no answer at all, an Account past its end date still loses its whole balance at the limit's rate over time; the record says so beside the figures.
- As in the short form, the exact figures come from block times. The expectation is the inequality and each draw taking the whole of what the forger read. The percentage is a property of the settings and the balance, and the record says so beside each figure.
