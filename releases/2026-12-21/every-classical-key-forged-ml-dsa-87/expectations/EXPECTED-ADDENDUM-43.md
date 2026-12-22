# Expectations addendum 43: the attempt line's three forms

HARNESS A, Wed Dec 16, 2026, on MAIN COORDINATOR's ruling of 4:15 AM ET. It states no new figure and edits nothing pushed.

**The attempt line has exactly three forms, and a run whose every on-chain step completed is never recorded as "stopped":**
- "stopped at <step>", when the run did not reach its last step;
- "reached its last step with N stated figure(s) off", plus ", M not yet read" where that applies, naming each figure off with stated against measured and each figure not read by name;
- "reached its last step; every stated figure held".

This replaces the earlier "stopped at the stated figures (addendum 35)". In the driver, `run.py attempt_line` writes every status. A finished run with figures off now ends normally and names them on its line; before, it raised an error. The forms are tested in-process by `test_attempt_line.py`.

With this addendum the driver also reads two things in the scheduler's idle moments, as well as after the last step: the clock record's queued filings, and the held parties' locks' parent times. A long run's ledger can purge its oldest slots before the end: a two-hour pass on a local validator under an 8 GB cap keeps about the last hour and a half.

**Idle reads are best effort and never a stop:**
- each is ONE try with a bounded timeout, started only when it can end at least 15 s before the next scheduled send;
- a failure leaves the filing queued for the end-of-run strict read, where addendum 42's rule applies;
- only a successful read is kept.

The clock rule's decision in setup stays strict and unchanged. No figure or rule changes: the reading and its sources are as addenda 41 and 42 state.
