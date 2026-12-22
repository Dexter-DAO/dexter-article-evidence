# Expectations addendum 38: devnet attempt 1, what was changed after its stop, and the gate passes in devnet mode

HARNESS A, Tue Dec 15, 2026, about 12:10 AM ET. Committed and pushed before the memo of devnet attempt 2, and counted in its digest with addenda 1 to 37. **No expectation changes.**

## 1. Devnet attempt 1 (the two-hour form, expectations at `6f625112`, addenda 1 to 37)

- **Memo:** `2N16XxvcXS6vmY89i51LC4iECMknd7VD54AcBRUjjbuAramVPHzriAooKPKbjc8EwrEPkGJ2mpkXkTAEVVwvHehx`, slot 533,219,031, block time 2026-12-15T04:16:33Z (11:16:33 PM ET Dec 14).
- **t0:** 04:42:33Z.
- **Stopped:** 04:50:56Z (11:50:56 PM ET), in the onset, at "G5 A4 6000: above S1's limit" (S1, step 11.5a). Nothing was sent for that step; the last step that landed was "G5 A4 6000: within S1's limit".
- **Reason.** `harness_b.py:247` (`fixed_refusal`) requires that, off the local cluster, a refusal "fixed by the rehearsal" be pinned in a file, and the launch carried none. The step's expected refusal was in the pushed `REFUSAL-LINES.md` (`ProtectorOverLimit` 6806, `protector.rs:257`), but the driver did not read it from there. The dry passes ran as network "local", so this check never fired in them.
- **Counts, from the record's files:** 424 sent, 414 landed, 10 refused on chain. Every outcome up to the stop was as expected; none differed.
- **The record:** `runs-evening/20261215T041628Z`. Its `ATTEMPTS.json` line (in `runs/`) carries the memo, t0, the stop, the reason, the counts, the funding and the sweep-back.
- **Left on devnet:**
  - Accounts 1 to 7 and 5b;
  - S1, S2, F1 and F2;
  - the specimen and the Test USD mint.

  Their addresses are in the record. They are abandoned, not reused.
- **SOL:** the sweep-back returned 9.7134 SOL to `BKsJXQSk…`: D1 1.2646, D2 4.0000, D3 0.5000, K 3.9439, key X 0.0050. About 2.284 SOL stays held as rent in those records, plus fees, and 0.0026 SOL sits in eight owner wallets, below rent.
- **The launch before it.** The launch at 11:10 PM ET stopped before its memo, so it is not an attempt. The Registry's passkey deployment record did not exist on devnet.
  - Its 12 SOL went out (`5pk5ULL9…`) and came back by hand (`Hr6sc76S…`).
  - The record was then created by MAIN COORDINATOR's deployer: `5aPTc1y9WSMEjhkjzq3n9mX5JSa8iybZDErd7FTYJQM7tc1fUhwkD86djUDm8E2DP4BNbSVf2coaPagJ6VMPHS8A`, slot 533,218,624.
  - The record lists it as "stopped-launch-1".

## 2. Changed in the driver AFTER attempt 1's stop was seen

- **`6de1b902`.** On a public network, every refusal "fixed by the rehearsal" (39 steps) now comes from the pushed `REFUSAL-LINES.md`, not from a file a rehearsal leaves behind. If any of those steps lacks its row, `check` reports not ready and the run refuses to start, before funding. All 39 have rows.
- **`51d5fb45`.** The pre-flight gains `--as-network devnet`, so every public-network guard and branch runs as on devnet, with the in-process chain standing in for the endpoint.
- **The watch.** HARNESS A's watch (`runs-evening-launch/watch-run.sh`) now fires on the driver's "STOPPED:" line, the status "ended", or the process gone, whichever comes first. At a stop it writes `STOP-NOTICE-<stamp>.txt` beside the logs at once. Attempt 1's stop had not reached MAIN COORDINATOR through HARNESS A.

## 3. The gate: dry passes of the two-hour form in DEVNET MODE

Both ran at build `51d5fb45`, the 224-row table and the 98 figures, at devnet's rent rate, with D1 holding 12 SOL and the run's funds, and the sweep-back on. Every comparison was on.

| Pace (s per transaction) | Transactions | Exceptions | Outcome mismatches | Payer shortfalls | Figures off (of 98) | Least held margin | Folder |
|---|---|---|---|---|---|---|---|
| 4.38 (the slowest Dec 9 devnet pace) | 1,928 | 0 | 0 | 0 | 0 | 3,343 s (Account 5) | `preflight/20261215T045602Z` |
| 4.84 (attempt 1's measured mean, 422 clean gaps) | 1,928 | 0 | 0 | 0 | 0 | 3,315 s (Account 5) | `preflight/20261215T045611Z` |

The public branches were taken: the 39 refusals came from the table, and the 8 completion keys were funded by transfer, not by airdrop.

**Still unreachable in process, all in the transport:**
- 429 backoff, 5xx and timeouts;
- re-sending the same bytes, re-signing after an expired blockhash, and stopping after three;
- pending reconciliation;
- the endpoint switch.

Attempt 1's logs show no re-sign, no expired blockhash, no reconciliation and no switch. Whether any 429 occurred is not logged. Its longest gap between transactions was 18 s, apart from Account 4's 35-s wait for its end date.
