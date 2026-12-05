#!/usr/bin/env python3
"""Re-explore the test chain, and the chain with every link bound, with the model; compare the results.

The model (linked_model.py) is an integer state machine of orders, one lender's wallet and every step of the
linked-orders design; the checker (check_linked.py) explores it. "explore" runs every order of events on a grid of
amounts: "lazy" with nobody ever sending an optional step (refresh, apply, release, detach), "eager" with every
optional step sent after every event. "walks" are seeded random walks over every step, including repayments,
corrections, write-offs and their undoing. The checker stops with an AssertionError if, on any state it reaches, a
wallet cannot pay what is owed, a step nobody may refuse is refused, or an identity of the rule breaks; a job that
finishes found none.

For each job this script compares the results with the figures of the full run made on Dec 3, 2026: the reserve the
rule holds after the orders are accepted, the most ever paid out on any path explored, and the counts of states,
transitions and end states (explore) or of events and refused consented steps (walks).

Run from this folder:  python3 -B rerun_model.py      (single process; about 25 minutes)
"""
import os
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_linked as ck  # noqa: E402

# (kind, (shape, setting, mode or walks, grid or seed)) -> expected results
EXPECTED = [
    (("explore", ("test chain", "no fee", "eager", 1)), dict(reserve=1_300_000, worst=1_300_000, states=5_276, transitions=21_606, ends=142)),
    (("explore", ("test chain", "fee + interest", "lazy", 1)), dict(reserve=1_300_000, worst=979_000, states=31_104, transitions=178_848, ends=64)),
    (("explore", ("test chain", "fee + interest", "eager", 1)), dict(reserve=1_300_000, worst=1_300_000, states=15_000, transitions=66_543, ends=278)),
    (("fuzz", ("test chain", "no fee", 600, 20261203)), dict(reserve=1_300_000, worst=1_180_000, events=31_595, refused=3_400)),
    (("fuzz", ("test chain", "1% fee", 600, 20261203)), dict(reserve=1_300_000, worst=1_180_000, events=31_848, refused=3_436)),
    (("fuzz", ("test chain", "fee + interest", 600, 20261203)), dict(reserve=1_300_000, worst=1_000_000, events=33_570, refused=3_434)),
    (("explore", ("test chain", "no fee", "lazy", 2)), dict(reserve=1_300_000, worst=1_000_000, states=262_144, transitions=1_572_864, ends=4_096)),
    (("explore", ("test chain", "1% fee", "lazy", 2)), dict(reserve=1_300_000, worst=1_000_000, states=262_144, transitions=1_572_864, ends=4_096)),
    (("explore", ("bound chain", "no fee", "lazy", 1)), dict(reserve=1_000_000, worst=1_000_000, states=78_448, transitions=412_480, ends=76)),
    (("explore", ("bound chain", "fee + interest", "eager", 1)), dict(reserve=1_000_600, worst=1_000_600, states=15_000, transitions=55_738, ends=432)),
    (("fuzz", ("bound chain", "fee + interest", 600, 20261203)), dict(reserve=1_000_600, worst=998_800, events=37_979, refused=5_295)),
]


def measured(kind, result):
    if kind == "explore":
        s = result["stats"]
        return dict(reserve=result["reserve"], worst=result["worst"], states=s["states"],
                    transitions=s["transitions"], ends=s["ends"])
    return dict(reserve=result["reserve"], worst=result["worst_without_inflow"], events=result["events"],
                refused=result["refused"])


differences = 0
for (kind, args), expected in EXPECTED:
    started = time.time()
    got = measured(kind, ck.explore(args) if kind == "explore" else ck.fuzz(args))
    same = got == expected
    differences += not same
    label = f"{args[0]}, {args[1]}, " + (f"{args[2]} grid 1/{args[3]}" if kind == "explore" else f"{args[2]} random walks")
    figures = ", ".join(f"{k} {v:,}" for k, v in got.items())
    print(f"{label:<42} {figures}  {'as expected' if same else 'DIFFERS: expected ' + str(expected)}"
          f"  ({time.time() - started:.0f}s)", flush=True)
print(f"RESULT: {len(EXPECTED) - differences} of {len(EXPECTED)} jobs as expected; no wallet short on any explored state")
sys.exit(1 if differences else 0)
