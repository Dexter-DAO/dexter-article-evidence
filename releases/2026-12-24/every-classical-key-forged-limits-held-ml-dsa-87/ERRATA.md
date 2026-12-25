# Errata for the December 24 Long Quantum Run Record

None of the 65 stamped files in `record/` or the 19 stamped files in `predictions/` was modified after stamping. The items below were identified during review by an AI reviewer Dexter runs (`STANDS WITH CORRECTIONS`) and are recorded here beside the unmodified stamped files.

## 1. Change of Parties Beside December 21 Comparisons

On build `b96760ee`, an Account whose owner holds a classical key cannot list a single post-quantum guardian because that list would not survive losing that guardian. All nine original December 21 parties (`Account 1`, `Account 3`, `Account 4`, `Account 5`, `Account 5b`, `Account 7`, `Account 8`, `S1`, and `F1`) stopped at refused setup (`ConfigureRecoveryPolicy`, error `6854` / `ListNotSurvivable`). The scripted thief never tried to take money from those nine originals.

Nine fresh prime parties (`Account 1'`, `Account 3'`, `Account 4'`, `Account 5'`, `Account 5b'`, `Account 7'`, `Account 8'`, `S1'`, and `F1'`) listing two ML-DSA-87 guardians carried those stories instead. Listing two post-quantum guardians does not mean two had to approve: on those prime Accounts under rule `(2, 1)`, one post-quantum vote approved alongside one classical guardian.

Ungraded narrative rows in `record/summary.json` (`figures_in_words`, lines `41428-41470`, `41520-41523`, `41538-41541`), `record/record-account-4p.json` (`11423-11428`), `record/run.log` (`1121`), and `record/launch/stated-limit-06b165bdc735-STATED-LIMIT-PACE-AND-THE-WAIT.md` (`210-215`, `257`, `262`) cite December 21 figures or pace factors without repeating this party-change and workload distinction inline. Read those rows as historical inputs rather than same-party comparisons.

## 2. Four Opening Lines in `summary.json` Pair Another Ceiling With the Graded Verdict

In `record/summary.json` (`first_lines` and `headline`, lines `70`, `86`, `102`, and `150`), the driver copied `test_i`'s ceiling and elapsed seconds while attaching the `holds` boolean from the separate graded row in `stated_figures.rows` (lines `40304`, `40397`, `40526`, and `40730`). Every actual take falls below both figures, and the graded row is the authoritative figure:

| Party | Actual Take (Test USD) | Displayed Ceiling in `first_lines` | Graded Ceiling in `stated_figures.rows` | Reason for Difference |
| --- | --- | --- | --- | --- |
| Account 4' | `281.178228` | `282.479166` | `282.476851` (`T = 14,030 s`) | 1-second difference between own and parent block |
| Account 5' | `257.009257` | `259.043981` (`T = 3,907 s`, succession) | `258.902777` (`T = 3,846 s`, owner lock) | Headline ended at succession; graded take row ended at earlier owner lock |
| Account 6 | `206.652775` | `207.951388` | `207.949074` (`T = 3,434 s`) | 1-second difference between own and parent block |
| Account 7' | `207.048609` | `258.416666` | `258.418981` (`T = 3,637 s`) | 1-second difference between own and parent block |

On Account 1', `taken_from_custody` is `253.953700` while `test_i.drawn` adds `3` Test USD of counted exposure (`256.953700`); both sit below the graded ceiling `258.500000` (`T = 3,672 s`). Also note `record/run.log` lines `3798-3799` cite older source line numbers for this accounting.

## 3. Account 9 Held 9,999 Test USD at Onset

`10,000.000000` Test USD was deposited into Account 9 at setup. Before the onset, the rightful owner paid `1.000000` Test USD, leaving **`9,999.000000` Test USD** in custody when the attack began. The forged keys took `0.000000` (`0 taken`). After two ML-DSA-87 guardians locked and recovered Account 9 to its new ML-DSA-87 owner `N9`, `N9` paid `1.000000` Test USD, leaving `9,998.000000` Test USD.

## 4. `END-REPORT-long-run.md` Line 52 Printed `held: 0` From the Wrong Field Name

An internal post-run note (`END-REPORT-long-run.md`, outside this stamped record) printed `stated figures rows: 95 held: 0` because its summary script looked up the JSON key `held` instead of `holds`. In `record/summary.json`, all 95 rows of `stated_figures.rows` have `"holds": true` (`all_hold: true`, `off: []`, `not_read: []`).

## 5. Reserved `record-run.json` Entry in `summary.json`

`record/summary.json` (`records.run`, line `6940`) lists the path `record-run.json`, which the driver registered when allocating its world map and never wrote to disk. No row in `record/transactions.json` has `part: "run"`, and all 3,021 signed transactions reconcile across the 33 party journals that are present and listed in `stamps/record-manifest.txt`.

## 6. The 15 Superseded Step Names Are Included in the 1,504 Excluded Bound Steps

`record/unsent.json` and run logs phrase the partition as `4525 bound steps: 3021 sent, 1504 predicted not sent and not sent, and beside it 15 SUPERSEDED NAMES`. The 15 superseded names are included in the 1,504 excluded steps, not in addition to them:

- `1,488` stopped-original steps (across the nine original parties that stopped at refused setup)
- `1` unallocated buffer close (`Q7.CLS.003a`)
- `15` superseded names replaced by new Q7 step rows, all 15 of which landed as predicted
- Total: `1,488 + 1 + 15 = 1,504`, and `3,021 + 1,504 = 4,525`.

## 7. Notes on Refusal Indices and Artifacts Outside the End Stamp

- Across the 403 refusals, 394 carry explicit numeric instruction indices in the bound refusal tables; seven rows in `refusal-lines-build6-q4-S1p-F1p-closes.md` (`46-52`) and two rows in `refusal-lines-build6-q3-primes-5-5b-8-and-6-9.md` (`20`, `25`) left the index to the port (`None`), where the driver fell back to its own index (`3` and `0` respectively).
- The rolling RPC archive (`rolling-snapshot.jsonl`, SHA-256 `c3a37419fdbc862664677fd68ef9baad7909275efaaf824533b7089272c7feff`) was written outside the 65-file end stamp and is not included in this folder.
- Three of the 19 verbatim stamped prediction files (`predictions-build6-q1-originals-market.json` line `10`, `predictions-build6-q2-primes-1-3-4-7.json` line `8`, and `predictions-build6-q3-primes-5-5b-8-and-6-9.json` line `7`) retain a server folder path referencing the earlier December 21 run and cannot be edited without breaking `stamps/expectations-manifest.txt` and the on-chain memo.
