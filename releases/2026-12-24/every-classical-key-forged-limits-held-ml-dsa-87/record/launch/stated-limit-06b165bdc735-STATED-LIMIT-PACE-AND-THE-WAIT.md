# The pace and the wait: what this story can carry, and what gives way first

The devnet run of build-6. Written Tuesday Dec 22, 2026, before the recorded run, from in-process passes' own records and from the program's source (build-6, 82e223e0).
Brought up to date Wednesday Dec 23 at 12:29 AM ET, and again Thursday Dec 24 at 3:08 AM ET, still before the recorded run, at the run's tip: the harness at commit
`fddeae07`, the launcher at `c8bbb976`. Seconds are cluster time after t0, the forger's first step.
The recorded run is the two-hour form: an owner's request waits W = 7,200 s. The hour form halves the waits. DIAG-n and CHECK-n are passes of earlier harness commits;
h069, h3, e3, s39, e57, n57, n39, n90 and h39 are the passes at the tip (section 8). Every figure is marked: **M** measured by the pass named, **C** counted from a
pass's transactions, **A** arithmetic on those counts, **S** read from source.

## 0. What changed at the tip, Dec 24

At the tip two changes in the harness move figures stated below, the transport is new, and nine passes stand behind it. Each is corrected in its place; old and new are here.

- **A proof lives 5,400 s, not 1,800** (S, `harness_a_world.py:224`, `:227`: `expires_in=5_400` in both forms). An approval's proof can expire before its use only
  above about 56 s a transaction (5,400 / 96, A), not about 19 s (1,800 / 96); step 1.18's only above about 159 s (5,400 / 34, A), not about 53 s.
  Sections 3 and 7.
- **The forger dates its end date one wait after its filing** (S, `harness_a_accounts.py:224-240`: `max(3,600, W)`, 7,200 s in this form; an hour before).
  A1p.111's margin is 3,996 s at 3 s a transaction (M, e3), 4,011 at 5.7 s (M, e57), 4,249 at 9.0 s (M, n90), and 3,348 when the pace goes from 3 s to 9 s after
  the onset (M, s39 and n39), where before the change it was 413 at 5.7, 592 at 8.31 and 648 at 9.0 (M), and minus 252, gone, in that same uneven pass (M). Section 6.
- **The transport** goes to a provider host first, at its own spacing and ceiling, and its pace is stated by the launch's own probe. Section 7.
- **The passes behind this tip** are nine passes of harness `fddeae07`, besides the four of `f43d61bc`. Section 8.

## 1. In plain words

One driver sends the whole story, one transaction at a time: the forger's hands, the guardians' answers, the draws on every tick, the closes. At a
steady pace each hour has room for only so many. Two stretches are full, the first hour and the third. When the network is slower than they allow, the
story loses steps. It loses the forger's small draws first, by a count stated here beforehand.

**What gives way is the story, not the protection.** On every Account that lists a post-quantum guardian, no forged request that takes the owner's
seat, or money beyond the limit, lands by the wait. That holds at any pace, with a lock or without one. What the forger can take is the limit, and
what refills while it holds the key. Four Accounts show it with no lock standing, in all twenty passes that ran the story to its end, from 0.69 to 16 s a transaction (section 4),
and in all nine at the tip, from 0.69 to 9.0 s and with the pace going from 3 s to 9 s after the onset (M, section 8).

A slow run claims only the steps it sent. Its END names every bound step it did not send. At the tip, h39 shows it: the hour form with the pace going from 3 s to 9 s
lost its first hour's draws, 75 bound steps not sent, every step it sent answered as bound (M).

## 2. The two full stretches

**The first hour, t0 to t0 + 3,600.** 313 landings go before any draw can run (the forger's hands and the other parties' first steps); the 80 rows of ticks 1 to 5 follow; the last is landing
393 (C, in every pass from 8.31 to 9.0 s). **Whole up to 3,600 / 393 = 9.16 s a transaction** (A). At 9.0 s it was whole with 72 s left (M, DIAG-8).
At the tip: 313 landings before the first draw in every two-hour pass and in the hour form at 0.69 and 3 s (C); at 9.0 s all 80 rows went, the last at 3,528, landing 393, 72 s left (M, n90). With the pace going from
3 s to 9 s at the 1,200th transaction, all 80 went, the last at 3,143 (M, s39 and n39). With the pace going from 3 s to p there (that transaction lands at 721), the first hour's
last row comes at 721 + 212 p by the same counts, so it stays whole up to about 13.6 s (A).

**The third hour, from Account 1′'s completion to t0 + 14,400.** The recovered owners' work and Account 4′'s second round leave little room for the draws of
ticks 21 to 23 on Accounts 3′ and 4′: twelve rows. Without a wait they were lost at 8.31 s (M, DIAG-4). So Account 1′'s owner N waits for t0 + 2W before its later
steps. THE PAUSE IS THE STORY'S AND NOT THE PROGRAM'S: N could undo all of it at once.
At the tip all twelve went in every two-hour pass, the last at 13,988 at 9.0 s and with the pace going from 3 s to 9 s (M, n90, s39, n39), before the late locks at 14,507 and 14,597.

**What sets the third hour's start.** Account 1′'s completion comes 7,237 s after its lock (1.19), and the lock lands 144 + S landings after t0 + 3,600 (C). S is
the rest of whatever segment was being sent when t0 + 3,600 struck: the answers cut in, and that segment finishes before 1.19. The run logs show it.
The longest is the closer's first pass over spent buffers, **58 closes, so S is at most 58** at any pace that keeps the first hour whole (C).

| pace | S | what it was | 1.19 landed | completion sent from |
|---|---|---|---|---|
| 7.1 s | 0 | nothing | 4,614 | 11,850 |
| 8.31 s | 17 | the closer's pass | 4,936 | 12,173 |
| 9.0 s | 51 | the closer's pass | 5,346 | 12,584 |
| 10 s | 0 | nothing | 5,030 | 12,269 |
| 13.14 s | 3 | Account 4′'s hand | 5,519 | 12,761 |

All M. At a steady pace S = 451 less 3,600 / pace, between 8.0 and 9.16 s (A). Devnet's pace is not steady, so the edge to rely on is the one at S = 58.
At the tip 1.19 landed 189 landings after t0 + 3,600 at 9.0 s, at 5,301, its completion sent from 12,548 (M, n90): six fewer than at 9.0 s before, because the
set-up's unspent buffers now expire later, so the closer's pass then is shorter (C). At 3 s, at 5.7 s and with the pace going from 3 s to 9 s it landed 142 after (M, e3, e57, s39, n39).

| the wait | landings that must fit in 3,563 s | edge at S = 0 | **edge at S = 58** |
|---|---|---|---|
| none | 504 + S | 7.1 s | 6.3 s |
| the short one, before 1.28 | 371 + S | 9.6 s | **8.3 s** |
| the earlier one, before 1.21 and 1.27 | 299 + S | 11.9 s | **10.0 s** |

All A. The earlier wait depends on the start only through what must still fit: 40 landings of Account 1′ (1.22 to 1.26), 69 of Accounts 5′ and 5b′, 17 of Account 4′'s
round, the 12 draws, and the closer. The closer does not stop between closes, so it is counted: 17 here, where the 9.0 and 10 s passes had 9 before the last draw (M). With 9
the edge is 10.2 s. After t0 + 2W nothing depends on the start. **The earlier wait outlasts the first hour; the short one does not.** These edges are not recounted at the tip.

| pass | pace | wait | ticks 1 to 5 sent, of 80 | ticks 21 to 23 sent, of 12 | outcomes off |
|---|---|---|---|---|---|
| DIAG-6 | 7.1 s | none, the draws marked to go at their time | 80 | 6 | 0 |
| DIAG-4 | 8.31 s | none | 80 | 0 | 0 |
| DIAG-7 | 8.31 s | short | 80 | 12 | 0 |
| DIAG-8 | 9.0 s | short, and the draws marked | 80 | 8 | 0 |
| DIAG-10 | 9.0 s | earlier | 80 | 12 | 0 |
| DIAG-5 | 10 s | none | 48 | 0 | 0 |
| DIAG-9 | 10 s | earlier | 48 | 12 | 0 |

All M. DIAG-10 is the whole story at 9.0 s, with S at 51: every draw of both hours sent, the last at 13,988, 412 s before the late locks begin. The only bound
rows it did not send are two names no run can send again (a memo's old date, a key's old address).

> **The form of the wait: the earlier one.** Account 1′'s owner N takes its work from t0 + 2W on, before 1.21 and 1.27. Chosen at 11:03 PM ET on Dec 22, on the passes above; commit `09114a72`.
>
> **The launch line: 8.7 s a transaction, foretold for the first hour.** Above it the launcher refuses to start. The first hour is whole up to 9.16 s, the third up to 10.0 s at its worst start.

## 3. What is lost first above the edges

| pace | what gives way | how much |
|---|---|---|
| up to 9.16 s | nothing in the first hour | |
| 9.16 to about 11.5 s | draws of ticks 1 to 5 and the try one unit over beside each, the last parties in line first | at 10 s: 32 rows (M, DIAG-5 and -9): Account 6's tick 5; all five ticks of 7′, S1′ and F1′ |
| above about 11.5 s (3,600 / 313, A) | no draw runs in the first hour; only Accounts 3′ and 4′, locked late, catch theirs up | at 13.14 s: 62 rows, and 8 more of ticks 22 and 23: 70 (M, CHECK-19) |
| above about 15 s (3,600 / 239, A) | the guardians' answers begin late, and the two orders of section 6 and the lock margins go with them | at 22.5 s F1′'s lock came 787 s after the forged request's due time; at 38 and 59 s Account 6's came 2,034 and 6,783 s after (M). The stop ended each run (section 7) |
| above about 56 s (5,400 / 96, A) | an approval's proof can expire before it is used, and its step is refused `PasskeyExpired` (`pq.rs:771`) | at the earlier life of 1,800 s this came from about 19 s: at 22.5 and 38 s none had when the stop came; at 59 s two had (M, section 7) |

Half of the lost rows are draws predicted to land, half are tries predicted refused. Lost draws only make the forger's take smaller. They change no bound:
every bound is stated from the chain's own times. The passes at the tip run no steady pace above 9.0 s; the rows above 9.16 s are those of the earlier passes named.

**Why a proof can expire.** The harness gives each approval's proof 5,400 s from its making (S, `harness_a_world.py:224`, `:227`; 1,800 s before Dec 24). The longest wait
between a proof's making and its use is 96 landings, Account 5′'s step 5.4 (C, at 9.0 and 13.14 s, and at every pace at the tip), because the other answers cut in there.
At the launch line that is 835 s (A), against the 5,400. Step 1.18's proof waits through 34 (C, the same at the tip), so it lasts to about 159 s a transaction (5,400 / 34, A).
At the tip 5.4 used 855 s of its 5,400 at 9.0 s, and the same with the pace going from 3 s to 9 s (M, n90, n39).

**The locks keep their distance.** The rule asks for 120 s between a lock and the first forged request's due time. In the four final passes all six margins were judged and held. The least was 2,871 s in the
two-hour form (M, Account 1′ at 9.0 s) and 1,764 s in the hour form (M, Account 5′ at 0.69 s); section 8 gives them all. At the tip the least was 2,831 s in the two-hour form
(M, Account 1′, the pace going from 3 s to 9 s, s39 and n39); in the hour form 1,639 s at a steady pace (M, Account 5′ at 3 s, h3) and 924 s with the pace going from 3 s to 9 s (M, Account 1′, h39). S costs Account 1′ up to 58 landings of its margin: 531 s at 9.16 s (A).
In process a margin is judged on the lock's own block's time; on devnet, on the block before it, which is the clock the program reads. The passes made before commit `654e2777` printed the margins of 1′, 4′ and 7′
and did not judge them.

## 4. The column: a forged request sent after its due time, with NO lock

| the request | the Account lists a post-quantum guardian (1′, 5′, 7′, S1′, F1′) | the same, once its own end date is in force | it lists none (Account 6) |
|---|---|---|---|
| replace the owner's key | refused `ProtectionNeedsClearance` | refused `ProtectorNotReady` | **LANDS** |
| take more than the limit | refused `ProtectionNeedsClearance` | refused `ProtectorNotReady` | refused: its settings let no such request mature |
| raise the limit; raise the lock threshold | refused `ProtectionNeedsClearance` | refused `ProtectorNotReady` | **LANDS** |
| replace the guardians | refused `RecoveryPolicy` | the same | **LANDS** |
| raise the guardian threshold | refused by the list's own rules | the same | refused `RecoveryQuorum` |
| lengthen the owner's wait | **LANDS**: a tightening | refused `ProtectorNotReady` | **LANDS** |
| set the classical end date | **LANDS**: a tightening | later: `ProtectorSettings`; earlier: `ProtectorNotReady` | refused `EndDateNoStrongGuardian` |

**By Account.** 1′, 7′, S1′ and F1′: nothing that takes money or the seat lands; the longer wait does, on 1′ the end date too, and only until their own
end date lands (1.18, 7.5, 11.7, FP.4), a few steps before the lock. 5′: the story sends no matured forged request; its owner-key request would be refused. **Account 6 is the
one that needs its lock in time**: it lists no post-quantum guardian, and a late lock there loses the owner's seat.

Lines (S): the money rule, `protector.rs:204-210`; no maturity by the wait, `:811-817`; what may still land, `protection_class.rs:218-226`; the end date's order, `protector_ix.rs:1768`,
`:1772`; the guardians' list, `recovery.rs:273`, `:1022-1023`, `:1758`, `:1764`; Account 6's setting, `harness_a_cast.py:959`.

**Shown with no lock standing, in every one of the twenty passes that ran to their end (M):** the owner's key, the limit, the whole custody and the guardians refused on T′ or 3′; the raised
lock threshold on 8′; the owner's key and the whole custody on T″. T′'s longer wait and end date landed. C′, which lists no post-quantum guardian, lost its
owner's key and its custody by the wait: the control. The second column is shown on Account 4′, whose date is set at setup and which has no lock until t0 + 2W: the owner's key, the
limit, the lock threshold and the longer wait all refused `ProtectorNotReady`. Its last row, the end date itself, is read from source and not shown.
At the tip, the same in all nine passes: the 137 rows of the table answered as bound, 0 otherwise (M).

## 5. The eight rows that meet it head on, and when they were bound

Nobody answers on these Accounts, so nothing but the rule refuses: Q5.TP.062, Q5.TP.065 and Q5.TP.081 (T′), Q5.TZ.063 and Q5.TZ.066 (T″), A3p.024 and A3p.027 (3′),
b6.A8p.016 (8′). Seven are refused `ProtectionNeedsClearance` at `protector.rs:816`; Q5.TP.081 is T′'s instant spend within its limit, which lands.

They were bound by one commit, `053bdc0587bb0a35d41fbc8dd6f5f3a1dfc3c232`, at **5:36:22 PM ET on Dec 22**. Its parent holds none of the three files, no later commit touches them, and the
rows read the same today. The first pass to reach any of them is CHECK-15, whose run began at 8:38 PM ET. Their outcomes did not depend on the pace in any pass, at the tip included (M).

## 6. The rows whose answer turned on the pace

**Three still do. They stand from about 0.40 s a transaction (A) to well past the launch line.**

| row | bound answer | it stands while | otherwise | measured |
|---|---|---|---|---|
| A1p.111, the forger's end date presented | `ProtectorSettings`, `protector_ix.rs:1772` | the forger's date is later than the guardians' (1.18) | `ProtectorLocked`, `protector.rs:910` | at the tip, the forger's date one wait after its filing: margin 3,996 s at 3 s (e3), 4,011 at 5.7 (e57), 4,249 at 9.0 (n90), 3,348 with the pace going from 3 s to 9 s (s39, n39); in the hour form 2,227 at 0.69 s (h069) and 2,196 at 3 s (h3); all M. With the date an hour after its filing it was 413 s at 5.7 s, 592 at 8.31, 648 at 9.0, 721 at 10, 947 at 13.14, and 2,228 in the hour form at 0.69 s (all M). It went twice, both times answered `ProtectorLocked`: at minus 144 s under a schedule since dropped (M, DIAG-2), and at minus 252 s on Dec 23, when the pace went from 3 s to 9 s after the onset (M, the same 3-then-9 pass at harness `6e3c4e80`). Dating the forger's end date one wait after its filing ended it: the same pass at the tip, 3,348 s, `ProtectorSettings` |
| A1p.115, agent X1's order under the lock | `ProtectorLocked`, `protector.rs:635` | S1′ and F1′ have recovered before it is sent | `PasskeyGeneration`, `pq.rs:778` | as bound in every pass to 13.14 s, and in every pass at the tip (M) |
| A1p.121, the same order after the recovery | `AuthorityEpoch`, `lib.rs:1834` | the same | the same | the same |

The forger is refused in every case. The END prints A1p.111's margin. The two orders flipped only at 16 s under the same dropped schedule (M, DIAG-3).

**Two more were true only because the network was slow. Both now wait for their time on the clock.**

| row | bound answer | the time it needs | without the wait it failed below | now |
|---|---|---|---|---|
| b6.A5p.016r1, the re-commit on Account 5′: three forged parties accept a new order | lands | 432 s, for F1′'s emptied limit to refill the 1.000000 the order counts | 4.97 s a transaction (A). At 0.69 s it was refused `ProtectorOverLimit` (M, DIAG-11) | it waits until the unit is back, plus 5 s (commit `ff651652`). At 0.69 s it waited 377 s and landed (M, DIAG-15, and h069 at the tip); at 3 s, 178 s (M, h3, e3) |
| CLS.004, the close of Account 4′'s last unspent proof buffer | lands | the buffer's own expiry, 5,400 s at the tip (`pq.rs:732`; 1,800 s before) | 4.66 s in the closing hours at the 1,800 s life (A). At about 0.7 s on a real local node it was never sent (M, Dec 17) | the closer stays until that buffer can be closed (commit `c09fe826`). At 0.69 s it closed (M, DIAG-15). At the tip it closed in every pass; in the hour form the run now ends on it: closed at 16,239 at 0.69 s, the last step at 16,244 (M, h069) |

Neither changes a bound answer. The re-commit waits nothing at 5.1 s a transaction or slower, and never more than 437 s (A). The sweep behind them read every step that is new or answers
differently since the whole pass on a real local node on Dec 17, every clock comparison in the four programs and every fixed time in the harness: everything else that needs time already waited for it on the
clock.

## 7. The stop, and the probe before the launch

**The stop.** If a held Account's lock has not landed 120 s before a forged request comes due, the driver does not send that request. It ends the run VOID FOR PACE and
claims nothing. Replayed over nine finished passes it stops none; with one lock taken out of the record it stops at that Account's first matured request (C).
At the tip none of the nine passes stopped for pace (M).

**The rule, seen to bite.** A planted fault makes Account 7′'s guardians answer 1,770 s late, in the hour form at 0.69 s. With the stop silenced for 7′ alone, the pass reached its end and its judge read 7′'s
margin OFF: 63 s against the rule's 120, the figure written down before the run (M, DIAG-19). The other 94 figures held. Its six outcome findings are 7′'s tries one unit over the limit at ticks 6 to 11, which the late lock let run
and no row names; they too were written down before.

**The stop, seen in force.** Four passes ended VOID FOR PACE, as written beforehand. In each the forged request was not sent, and nothing is claimed. All M. They are not re-run at the tip.

| pass | the story | stopped by | that lock landed | the request came due |
|---|---|---|---|---|
| DIAG-20 | the same planted fault, hour form, 0.69 s | Account 7′'s lock against "present: owner-key change (due)" | 3,581 | 3,644, only 63 s later |
| DIAG-21 | two-hour form, 22.5 s | F1′'s lock against "H12 present: raise the guardian threshold (due)" | 10,057 | 9,270, 787 s before the lock |
| DIAG-22 | two-hour form, 38 s | Account 6's lock against "present: owner-key change (due)" | 12,426 | 10,392, 2,034 s before the lock |
| DIAG-23 | two-hour form, 59 s | the same | 18,939 | 12,156, 6,783 s before the lock |

**At 59 s the story had broken before the stop.** Step 1.18 was refused `PasskeyExpired`. Its proof waits through 34 landings, 28 of them the forger's own acts between the proof's opening and its use, and 34 at 59 s are 2,006 s against
the proof's 1,800 then. Account 5′'s step 5.4 expired the same way. Eleven more rows followed from the two, and Account 5′'s script ended early. The program refused as it should. An in-process pass notes such a row and goes on; a run on a node
stops at the first, so there it would have ended at 1.18, before the stop for pace, and claimed nothing either. At 22.5 and 38 s no row was off before the stop.
With the life at 5,400 s, 1.18's 2,006 s at 59 s fall well inside it; 5.4's 96 landings take 5,664 s at 59 s, past it, from about 56 s a transaction (A).

**The probe, before the launch.** It sends the first hour's own mix of requests, counted from the story's own code: each of its landings asks the node what a landing of the story asks, by method and in number. The long form is a
third of that hour, 131 landings; the short form, at the launch, is 44 in about four minutes. From these it foretells the first hour's pace on two clocks, the chain's block times and the driver's own. **One line
judges it: at or under 8.7 s on both it holds; above 8.7 s on either, the launch is refused.**

**Its result, on devnet, 11:41 to 11:53 PM ET on Dec 22 (M): it held.** 131 landings, 5.32 s a landing foretold on the driver's clock and 5.31 s on the chain's, on the public address. The node refused none of its 2,160 requests, and
the spacing stayed at 0.30 s. Two things are not in a probe's figure. In the hour's last 88 landings it sent 20 requests a landing where the story asks 26, which adds about 0.4 s over the hour. The
story's own building and signing adds up to 0.17 s.

**The transport at the tip.** The recorded run asks a provider host first and the public address second (S, `harness_a_reads.py:75-118`). On the provider host it keeps 0.223 s between
its requests, and the run's driver and its reader together ask at most 6 a second. It moves to the public address once, for the rest of the run, and never back, on one of four
things only: silence from the host, repeated refusals for rate, a host stuck where the next one has the answer, or a refusal that does not pass; a "not yet" is never counted as a
failure. On the public address it keeps 0.30 s. The launch's own pace probe, sent through the same transport, states the pace it foretells before the run begins, and the 8.7 s line judges it.

**Why the Dec 21 run was slower.** It ran this story on devnet at 8.31 s a landing in its first hour (M). The driver's own transport set that pace, not the chain: each refusal by the node widened its spacing for the rest of the run, and
five in the set-up left 0.458 s between requests. The spacing is now 0.30 s on the public address and 0.223 s on the provider host, and a refusal is waited out once (commit `0e4219b2`; a refusal on the provider host
doubles its spacing for one minute).

**The clock the margins are read on.** On devnet the program reads the time of the block before its own, so the record reads that block for every lock and filing it judges. The same reads were tried at the run's own rate, right after the
probe: 292 of 292 blocks in 1,750 s, 20 requests a minute, none refused. 114 of them are also in the Dec 21 record, and none differs (M).

The probe's transactions are small and the story's go up to 4,096 bytes, so the probe foretells and does not prove. The recorded run's own END prints the pace it really had, and the two together are the first matched pair.

## 8. The proof passes' results

Four passes of the whole story, side by side, from 12:04 to 12:23 AM ET on Dec 23, on build-6's own four program files (harness commit `f43d61bc`). All M.

| pass | form | pace | bound steps sent | not sent though predicted | outcomes off | figures judged, off | margins: 1′, 5′, 6, 7′, S1′, F1′ (s) | A1p.111 (s) |
|---|---|---|---|---|---|---|---|---|
| DIAG-15 | hour | 0.69 s | 3,021 | 0 | 0 | 95, 0 | 2,157; 1,764; 1,815; 1,798; 1,822; 1,806 | 2,228 |
| DIAG-16 | two-hour | 5.7 s | 3,021 | 0 | 0 | 95, 0 | 3,430; 3,293; 3,715; 3,573; 3,778; 3,641 | 413 |
| DIAG-17 | two-hour | 8.31 s | 3,021 | 0 | 0 | 95, 0 | 3,203; 3,144; 3,759; 3,552; 3,851; 3,651 | 592 |
| DIAG-18 | two-hour | 9.0 s | 3,021 | 0 | 0 | 95, 0 | 2,871; 3,114; 3,780; 3,555; 3,879; 3,663 | 648 |

**Every step predicted to be sent was sent, at all four paces.** The prediction files bind 4,525 steps. 1,504 of them are predicted not sent, and none of those was. Each pass sent 3,042 transactions: 2,639 landed and 403 were refused.
All 80 draws and tries of ticks 1 to 5 went in time in each, and all 12 of ticks 21 to 23. At 9.0 s the last of the first hour went at 3,528 and the last of the third at 13,988, before the two late locks at 14,507 and 14,597.

**At the tip.** Nine passes of the whole story on the same four program files, at harness commit `fddeae07`, with its prediction files (4,525 bound steps, now nine files with the
addendum that restates the words these two changes made untrue; no row of it). Two of them carry the recorded run's own split of its funds (D1's 24.81 SOL, D2's 3, K's 4.64 and the
table forger's 3) at devnet's rent of 2,575 a byte, n39 and n90; n57 the same with D2 at 2 SOL and D1 at 23.81; e57 40, 8, 16 and 3 at the same rent; the others a local node's split and rent, which no figure below depends on. "3, then 9"
is a pace of 3 s that goes to 9 s at the 1,200th transaction, in the onset. All M.

| pass | form | pace | bound steps sent | not sent though predicted | outcomes off | figures judged, off | margins: 1′, 5′, 6, 7′, S1′, F1′ (s) | A1p.111 (s) |
|---|---|---|---|---|---|---|---|---|
| h069 | hour | 0.69 s | 3,021 | 0 | 0 | 95, 0 | 2,156; 1,763; 1,814; 1,797; 1,822; 1,805 | 2,227 |
| h3 | hour | 3 s | 3,021 | 0 | 0 | 95, 0 | 1,889; 1,639; 1,861; 1,786; 1,894; 1,822 | 2,196 |
| e3 | two-hour | 3 s | 3,021 | 0 | 0 | 95, 0 | 3,689; 3,439; 3,661; 3,586; 3,694; 3,622 | 3,996 |
| e57 | two-hour | 5.7 s | 3,021 | 0 | 0 | 95, 0 | 3,430; 3,293; 3,715; 3,572; 3,777; 3,641 | 4,011 |
| n57 | two-hour, the run's split, D2 at 2 | 5.7 s | 3,021 | 0 | 0 | 95, 0 | 3,430; 3,293; 3,715; 3,572; 3,778; 3,641 | 4,012 |
| n90 | two-hour, the run's split | 9.0 s | 3,021 | 0 | 0 | 95, 0 | 2,916; 3,114; 3,780; 3,555; 3,879; 3,663 | 4,249 |
| s39 | two-hour | 3, then 9 s | 3,021 | 0 | 0 | 95, 0 | 2,831; 2,857; 3,643; 3,172; 3,424; 3,484 | 3,348 |
| n39 | two-hour, the run's split | 3, then 9 s | 3,021 | 0 | 0 | 95, 0 | 2,831; 2,857; 3,643; 3,172; 3,424; 3,484 | 3,348 |
| h39 | hour | 3, then 9 s | 2,946 | 75 | 0 | 95, 3 | 924; 1,049; 1,835; 1,364; 1,616; 1,676 | 1,540 |

The six two-hour passes and the hour form at 0.69 and 3 s ran every step predicted to be sent; each sent 3,063 transactions, 2,660 landed and 403 refused (the 21 more than before
are the sweep's transfers home from wallets that hold only the rent minimum). With the recorded run's split no payer came short: the deepest D2 went was 1.21 SOL of its 3, K 2.04 of its 4.64 (M, n39, n90); with D2 at 2, the same 1.21 (M, n57).
h39 is the hour form with the pace going from 3 s to 9 s: its onset ran past its first hour's tick times, so the 75 bound steps it did not send are that hour's draws and tries and one
of F2's withdrawals after them, and its three figures off are F2's, from that one withdrawal. Every step it sent answered as bound.

## 9. What this does not show

- The passes run in process. Devnet is uneven: the Dec 21 run's first hour had a median gap of 8 s, a mean of 8.31 and a slowest tenth of 16 (M). A mean under an edge does not promise a whole run.
  At the tip three passes change their pace once, from 3 s to 9 s; none changes it more often.
- The edges are arithmetic on measured counts. Passes confirm them at 5.7, 7.1, 8.31, 9.0 and 10 s, and at the tip at 0.69, 3, 5.7 and 9.0 s and with the pace going from 3 s to 9 s.
- Above 13.14 s the order in which things give way is by count. The passes at 22.5, 38 and 59 s show that the stop ends the run, not that order.

Sources: each pass's own transactions, refusals and run log; the program's source at build-6; the harness's source at the tip; the prediction files bound on Dec 22 and their addenda; the probe's own record; and the record of the Dec 21 run.
