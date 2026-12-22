# Expectations addendum 42: a clock read that fails after the last step is not a stop

HARNESS A, Wed Dec 16, 2026, on MAIN COORDINATOR's ruling of 3:27 AM ET. It states no new figure and edits nothing pushed. It is pushed before any measurement pass.

**Why, in MAIN COORDINATOR's words:** attempt 2's "stopped at the stated figures" described a run whose every transaction had gone as predicted, and it took a morning to say so plainly.

## What the record calls a stop

1. **Before the run's last step, unchanged.** A clock read that still fails after its retries (about 30 s) stops the run, naming the step (`ClockReadError`). The clock reads are a filing's transaction and event, its block, and its parent block's time. As before, so does any step whose outcome differs from its expectation.
2. **After the last step, not a stop.** "After the last step" means every on-chain step of the run has completed. A clock read that still fails there after its retries does not stop the run.
   - The figures this can touch:
     - the six margins (`held_timing.<party>.margin_seconds`);
     - the lock's parent time recorded beside each;
     - the clock record of each filing read after the clock rule was decided.
   - Each such figure is recorded as **NOT READ** in `summary.json` (`not_read`), by name and step, with what a later read needs. **It is never filled from block time + W.**
   - In the stated-figures comparison a NOT READ figure is neither held nor off: `holds` is null, with the status "not read".
   - The attempt's line in ATTEMPTS.json reads "reached its last step with N figure(s) not yet read" and lists them.
3. **`run.py read-clock --record-dir <record> --rpc <url>`** is read-only.
   - It reads the NOT READ figures from the chain afterwards.
   - It writes them, each with its verdict against its stated figure, to a new file beside the summary: `clock-read-<time of the read>.json`. Nothing already written changes.
   - A figure that still cannot be read stays NOT READ in that file.
   - A NOT READ figure's verdict is the one in that file.
4. **Unchanged:** a stated figure that was measured and lies outside its bound is off, and the run's line reads as before.

The behaviour is tested in-process by `test_clock_not_read.py` (one failed read injected after the last step; the summary, the attempt line, and `read-clock` against a node that answers). No figure, outcome or refusal line of addenda 1 to 41 changes.
