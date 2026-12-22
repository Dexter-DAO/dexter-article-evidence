# Expectations addendum 51: the files outside the addenda that the memo binds

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's ruling after research's reviewer read `fa6aa662`. It changes no step, no outcome, no refusal row and no stated figure. Nothing pushed is edited.

**Why.** The memo commits to the three base files by their own sha256, and to the addenda by the digest of their sha256 values. Until this addendum, nothing in the memo or in any addendum bound the other files an outsider is asked to trust:
- the four refusal-row files (275 rows), against which every refusal's file and line are judged;
- `fixed-by-rehearsal.json`;
- the two held files outside the addenda.

They rested only on `commit=`, a commit in a private repository. This addendum lists each of them with its sha256. It is counted in the addenda digest like every addendum, so the memo binds each file listed here. A file's hash cannot be inside itself, so this addendum lists no addendum. Every hash below is of the file's final bytes at the commit that carries this addendum. The release's `verify_post_quantum_run.py` checks each one: a released file against its own bytes, a held file against `HELD.txt` and, once published, against its bytes.

**The held module.** Its path in the release, `driver/held-module.py`, is neutral; the release's `HELD.txt` lists it at that path. Anyone with the private branch at the memo's commit finds the one driver module with this sha256.

**The plan.** `FOLLOW-UP-RUN-PLAN.md` was a report file, not on the branch. Its exact bytes are now copied into the branch as a held file, `held/FOLLOW-UP-RUN-PLAN.md`, beside this addendum. Its sha256, `a703059f…`, is the one addendum 41's line 3 already names. Anyone with the private branch at the memo's commit can check it, as for every held file.

| File (its path in the release) | sha256 | Released or held | Bytes |
|---|---|---|---|
| `expectations/REFUSAL-LINES.md` | `4a4286edaafb0c5ac0b4f35b7f1a090bafa011418ce5114b70653fe614f9a8ec` | released | 84,364 |
| `expectations/REFUSAL-LINES-41.md` | `9b4c46b3abee390d31f26e9dffc909a3d7dcd31ceab364e66199a9491385424b` | released | 12,019 |
| `expectations/REFUSAL-LINES-45.md` | `629ca9f8cb13002f141b21b534bc04d7e5981334a4281b56a384e3544a2bcdf8` | released | 2,682 |
| `expectations/REFUSAL-LINES-47.md` | `8b1274704ae9e6554e54ab3cdd6b1d4d7df0764e04618611d885a0f4bf8b8043` | released | 7,813 |
| `expectations/fixed-by-rehearsal.json` | `167a33c18efc91f9a70d2abd82e5741beb98557ce189bdf45acb61b7e75c23c9` | released | 2,174 |
| `driver/held-module.py` | `571797cc091439c54eef456e31495ba7174742a9c845f76e7b0fefbb5cb66ca5` | held: one module of the driver | 20,110 |
| `plan/FOLLOW-UP-RUN-PLAN.md` | `a703059f44dd802d42b07961a79981b39f9e55af0bae317834b7b2c881273934` | held: the run's plan, on the branch as `held/FOLLOW-UP-RUN-PLAN.md` | 36,746 |

**What the memo binds, in all:**
- 3 files by their own sha256 in the memo: `EXPECTED.md`, `EXPECTED-LONG.md` and `threat-model.json`;
- every addendum by the addenda digest. Two are held, 41 and 49, and are counted by their sha256 in `HELD.txt`;
- the 7 files above by their sha256 here: 5 released and 2 held.

The verify script prints that count.
