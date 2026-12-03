"""The second model's reserve against its own brute-force worst case, for the test chain and the two-lender shape.

Uses model_final.py (the second model, written from the specification's words) for the reserve, and oracle_final.py
(a separate search for the most net cash that can still leave a wallet, which uses none of the rule's figures) for
the worst case. Orders earn all or nothing; with interest, a one-dollar earn is also tried so a full interest cap can
be booked on a tiny debt. Prints one line per shape, setting and wallet.

Run from this folder:  python3 -B tightness_test_chain.py
"""
import sys

sys.dont_write_bytecode = True
from model_final import build, Params, SETTINGS        # noqa: E402
from oracle_final import Oracle, TooBig                # noqa: E402

failures = 0
for shape in ("test chain", "two lenders"):
    for name, kw in SETTINGS.items():
        m = build(Params(**kw), shape)
        for w in m.wallets:
            wid = w["id"]
            today = w["unused"] + w["payable"]          # today's rule: every open ceiling in full
            reserve = m.protected(wid)
            worst = Oracle(m, wid, fracs=(1,), max_states=2_000_000).worst(m)
            line = f"{shape:<12} {name:<15} wallet {wid}  today {today:>9,}  reserve {reserve:>9,}  worst case {worst:>9,}"
            if kw.get("int_cap_bps"):
                try:
                    tiny = Oracle(m, wid, fracs=(1,), tiny_earn=True, eager_refresh=True, max_states=1_500_000).worst(m)
                    worst = max(worst, tiny)
                    line += f"  with tiny earns {tiny:>9,}"
                except TooBig:
                    line += "  with tiny earns: too big"
            ok = worst <= reserve
            failures += not ok
            print(line + ("  TIGHT" if worst == reserve else ("  covered" if ok else "  SHORT")), flush=True)
print("RESULT:", "no wallet short at admission" if not failures else f"{failures} short")
sys.exit(1 if failures else 0)
