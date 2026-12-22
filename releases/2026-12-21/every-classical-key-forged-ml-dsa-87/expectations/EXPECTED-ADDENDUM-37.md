# Expectations addendum 37: where four restated figures came from, and the three dry passes

HARNESS A, Mon Dec 14, 2026. Written and pushed before the memo of the devnet run, and counted in its digest with addenda 1 to 36. It changes no expectation.

## (a) The four EXACT figures that changed from the Dec 9 statement

Addendum 35 restated four EXACT figures of the two-hour form, from their Dec 9 values:
- Account 7: debt reversed 0 → 2, and never came back 10,050 → 10,048;
- S2: what reached the forger 22,050 → 22,049;
- F2: the forger's take 18,000 → 17,952.

They follow from steps added by later addenda:
- 7.0a, the post-onset order of 50 (addenda 8 and 9). Its 50 left F2's free cash and reached the forger through S2.
- 11.5b's twin, S2 funding a 1-unit correction of Account 7's run (addendum 21). Its 1 went from S2's custody to F2.
- 7.6a, the forged buyer's and S2's 1-unit correction under Account 7's lock (addendum 18).
- F.2b and F.5, the forger taking the units those corrections paid into F2 (addenda 24 and 29).

They do not depend on the wait.

They are not stated ahead of any run. **The same values were observed first in attempts 41 and 42** (`rehearsal/20261210T085615Z` and `rehearsal/20261215T014709Z`: Account 7 debt reversed 2.000000 and never came back 10,048.000000; F2 forger took 17,952.000000; S2 forger took 22,049.000000), and only then restated in addendum 35. Addendum 35's line that none of its changed figures was "taken from a run" is not the whole truth for these four.

## (b) The three dry passes of the two-hour form, at build `a96d323d` and the 224-row table, every comparison on

| Pace (s per transaction) | Transactions | Exceptions | Outcome mismatches | Payer shortfalls | Figures off (of 98) | Least held margin | Folder |
|---|---|---|---|---|---|---|---|
| 13.14 (three times the slowest Dec 9 devnet pace) | 1,877 | 0 | 0 | 0 | 0 | 2,824 s (Account 5) | `preflight/20261215T035508Z` |
| 4.38 (the slowest Dec 9 devnet pace) | 1,923 | 0 | 0 | 0 | 0 | 3,343 s (Account 5) | `preflight/20261215T040154Z` |
| 1.9 (the fastest the public endpoint allows) | 1,921 | 0 | 0 | 0 | 0 | 3,488 s (Account 5) | `preflight/20261215T040200Z` |

All three are clean. They ran in one process on LiteSVM with the frozen programs and the wallet program `299d0219…`, at devnet's rent rate and with the devnet funding, so they are dry passes, not runs on a cluster.
