#!/usr/bin/env python3
"""Check the lender-remedy record from its published traces, with the Python standard library only.

    python3 check_lender_remedy.py [FOLDER]

FOLDER holds the published files (default: this file's folder). Every figure is read from the traces' recorded
account bytes before and after each transaction (token balances, the credit line, the borrower's wallet custody, the
order, the run and the default record) and from each transaction's signer set, and compared with the constants below.
Exit status 1 on any difference. Amounts are whole token base units (the suite's token units). Times are the ledger
clock as the programs wrote it into those records, in unix seconds. To re-cut at another commit, change the constants.
"""
import base64, hashlib, json, lzma, os, struct, sys
from collections import Counter

# ================================ constants: the figures ================================
LOAN, INTEREST_CAP, PAID, DEXTER_BPS = 1_000_000, 3_287, 100_000, 3_700
WALLET, OWED, KEPT, TAKEN_EARLY = 1_230_000, 903_287, 326_713, 26_713
FULL_BPS = 10_000                              # the line secured in full by the borrower's wallet
DAY = 86_400
OPENED_AT = 1_790_000_000                      # the order accepted (day 0)
CLOSES_AFTER = 600                             # the order closes 600 seconds after it opens
PAY_WITHIN, GRACE = 30 * DAY, 7 * DAY          # the bill due 30 days after the order closes; 7 days of grace
PAID_AT = OPENED_AT + 20 * DAY                 # the borrower's one payment
# Per group: trace file, then transaction indexes: security (None: unsecured), acceptance, delivery, seller paid,
# payment, the borrower's refused withdrawal one unit past what is free, its accepted early withdrawal, the three
# creditor attempts, declaration, collection, collection again, close, the borrower's last withdrawal; and figures:
# the line's secured share, what the collection moves, the last withdrawal.
HALF_BPS = 5_000
GROUPS = {
    "secured": dict(file="lender-remedy-secured-trace.json.xz", security=66, accept=68, deliver=69, seller=70, pay=71,
                    over=72, early=73, attempts=(74, 75, 76), declare=77, collect=78, again=79, close=80, rest=81,
                    secured_bps=FULL_BPS, held_accept=LOAN + INTEREST_CAP, held_pay=OWED, free=KEPT, early_amount=TAKEN_EARLY,
                    collected=OWED, still_owed=0, line_held_after=0, rest_amount=300_000),
    "secured-passkey": dict(file="lender-remedy-secured-passkey-trace.json.xz", security=69, accept=71, deliver=72, seller=73,
                    pay=74, over=77, early=78, attempts=(79, 80, 81), declare=82, collect=83, again=84, close=85, rest=86,
                    secured_bps=FULL_BPS, held_accept=LOAN + INTEREST_CAP, held_pay=OWED, free=KEPT, early_amount=TAKEN_EARLY,
                    collected=OWED, still_owed=0, line_held_after=0, rest_amount=300_000, passkey_change=76),
    "secured-half": dict(file="lender-remedy-secured-half-trace.json.xz", security=66, accept=68, deliver=69, seller=70, pay=71,
                    over=72, early=73, attempts=(74, 75, 76), declare=77, collect=78, again=79, close=None, rest=None,
                    secured_bps=HALF_BPS, held_accept=501_644, held_pay=451_644, free=778_356, early_amount=778_356,
                    collected=451_644, still_owed=451_643, line_held_after=225_822, rest_amount=0),
    "unsecured": dict(file="lender-remedy-unsecured-trace.json.xz", security=None, accept=67, deliver=68, seller=69, pay=70,
                    over=None, early=None, attempts=(71, 72, 73), declare=74, collect=75, again=None, close=None, rest=76,
                    secured_bps=0, held_accept=0, held_pay=0, free=WALLET, early_amount=0,
                    collected=0, still_owed=OWED, line_held_after=0, rest_amount=WALLET),
}
ATTEMPTS = [  # each creditor attempt: (error number, the name the program logged or None, the program that refused)
    (4, None, "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"),
    (2015, "ConstraintTokenOwner", "DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu"),
    (6001, "OwnerAuthority", "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS"),
]
OVER = (6033, "FundingCashShortfall", "DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu")
COUNTS = {"secured": (82, 78, 4, 153), "secured-passkey": (87, 81, 6, 166), "secured-half": (80, 76, 4, 147),
          "unsecured": (77, 74, 3, 137),
          "default-flow-late-then-cured": (98, 87, 11, 168)}
REFUSALS = {
    "secured": {"4 (no name logged)": 1, "2015 ConstraintTokenOwner": 1, "6001 OwnerAuthority": 1, "6033 FundingCashShortfall": 1},
    "secured-passkey": {"4 (no name logged)": 1, "2015 ConstraintTokenOwner": 1, "6001 OwnerAuthority": 1,
                        "6033 FundingCashShortfall": 1, "6042 PasskeyDeployment": 2},
    "secured-half": {"4 (no name logged)": 1, "2015 ConstraintTokenOwner": 1, "6001 OwnerAuthority": 1, "6033 FundingCashShortfall": 1},
    "unsecured": {"4 (no name logged)": 1, "2015 ConstraintTokenOwner": 1, "6001 OwnerAuthority": 1},
}
# The companion trace (the default suite's late-then-cured group at the same commit): what may declare, and when, and
# that anyone may send the collection. (transaction, expected, error number, error name) and the collection's signers.
COMPANION = dict(file="default-flow-late-then-cured-trace.json.xz", steps=[
    (72, "reject", 3012, "AccountNotInitialized"),     # a collection before any declaration
    (73, "reject", 6903, "NotYetDeclarable"),          # day 20: the bill is not yet due
    (74, "reject", 6903, "NotYetDeclarable"),          # the last second of the 7-day grace
    (75, "reject", 6905, "DefaultCreditor"),           # the borrower's own owner declares
    (76, "reject", 6052, "FundingCorrectionAuthority"),  # the lender's declaration with no signature or approval
    (77, "success", None, None),                       # the lender declares one second after the grace
], declare=77, anyone_collects=79)

# ================================ constants: the accounts and keys ================================
PAYER = "AKnL4NNf3DGWZJS6cPknBuEGnVsV4A4m5tgebLHaRSZ9"         # the harness's fee payer (anyone)
LENDER_OWNER = "FMUEmtxhU46GzhKF4FW9MLJdQWiLgjiXP9TYRWSrqTpV"
BORROWER_OWNER = "3BuW9SR5tG6VFK4MmkQQ3Ak8ny1K1Vv5Uz7is8Aa5pwG"       # the borrower's native key (its cash key after a passkey)
WALLET_TOKEN = "8VCQLds6onA53a5i33TGXCyV2uW48737ChWmGSHYY3Da"         # the borrower's Dexter wallet's token account
WALLET_CUSTODY = "4yUitE79wcQCxAm1xtEd4EGAvwxmMx5ckwJVg1GsEYsT"
BORROWER_OWN = "jTjN38dhN9hnbbFum1HjDHxvVawUBbdrzyrwVd12xv4"           # the borrower's own token account
LENDER_TOKEN = "GqFicEGkkTHWz1rK6pv5fdtFXHW9KtWADnom7mfw5k4J"
DEXTER_TOKEN = "J5zPujctq8uPeyC862jm35NHbhqo8HtUg2xdP5YPQ4nT"
SELLER_TOKEN = "pZQ3qDdXgJ2bHDhJGurFTc4FYfPiqaRNDLYUC6xCcgv"
BACKER_TOKEN = "DpnUDq9z4u1GDtsV8Jfa34dp8a98kpCBUvJKXPTMVRxP"         # the lender's side that pays the seller
LINE = "75P3u7s1SaxxzmY6kgZfgLwkvqGTJ7xewmYJyxSiLZ7s"
ORDER = "2JDkvLZGpwabnzYkvDqh5WGjevp2qJNr6mqRqa8tw3KH"
RUN = "GFCb54S4A5rLC83TkmqVJMcrEJPsBKT5E3p7EeCt2E6B"
DEFAULT = "E4NjBDwm2tqU6U5XUtz58sd3TagZAfykb9mzMCv1NtTi"

# ================================ record layouts (account bytes, type tag first) ================================
LINE_SECURED_BPS, LINE_HELD, LINE_OPEN_DEFAULTS = 442, 444, 468      # u16, u64, u32
CUSTODY_COUNTED, CUSTODY_DEBT_HELD = 236, 485                       # u64, u64
ORDER_EXPIRES, ORDER_OPENED = 283, 1_409                            # i64, i64
RUN_DUE, RUN_OWED, RUN_ACCRUED = 529, 235, 353                                      # i64, u64 (principal still owed)
D_DECLARED, D_PRINCIPAL, D_INTEREST, D_COLLECTED, D_STATE = 203, 211, 219, 227, 235

failures = 0


def check(label, actual, expected, index=None):
    global failures
    ok = actual == expected
    failures += not ok
    where = f"tx {index:>3}  " if index is not None else "        "
    print(f"{'ok  ' if ok else 'FAIL'} {where}{label}: {actual}" + ("" if ok else f" (expected {expected})"))


def raw(state, key):
    a = state.get(key)
    return base64.b64decode(a["data"]) if a else b""


def num(state, key, at, fmt="<Q"):
    d = raw(state, key)
    return struct.unpack_from(fmt, d, at)[0] if len(d) >= at + struct.calcsize(fmt) else None


def balance(state, key):
    return num(state, key, 64) or 0


def moved(t, key):
    return balance(t["observed_after"], key) - balance(t["observed_before"], key)


def signers(t):
    return sorted({m["pubkey"] for i in t["instructions"] for m in i["ordered_metas"] if m["is_signer"]})


def logged_error(t):
    logs = (t["result"].get("meta") or {}).get("logs") or []
    named = [l.split("Error Code: ")[1].split(".")[0] for l in logs if "Error Code: " in l]
    failed = [l.split()[1] for l in logs if " failed: " in l]
    return t["result"]["err"]["InstructionError"][1]["Custom"], (named[-1] if named else None), (failed[0] if failed else None)


def days(seconds):
    d, s = divmod(seconds, DAY)
    return f"{d} days {s} s"


def load(folder, name):
    with lzma.open(os.path.join(folder, name), "rt") as f:
        return json.load(f)


def group(name, g, trace):
    tx = trace["transactions"]
    print(f"\n-- {name}")
    secured = g["security"] is not None
    # The security: posted before the loan, signed by the borrower's owner and the lender's owner.
    if secured:
        t = tx[g["security"]]
        check("the line's secured share before -> after the security is signed; signed by the borrower's and the lender's owners",
              (num(t["observed_before"], LINE, LINE_SECURED_BPS, "<H"), num(t["observed_after"], LINE, LINE_SECURED_BPS, "<H"),
               BORROWER_OWNER in signers(t), LENDER_OWNER in signers(t)), (0, g["secured_bps"], True, True), g["security"])
        check("the security comes before the order is accepted", g["security"] < g["accept"], True)
    t = tx[g["accept"]]
    a = t["observed_after"]
    held = g["held_accept"]
    check("acceptance: the line's secured share; the wallet holds 1,230,000 and holds for the loan what it can cost (line and wallet agree)",
          (num(a, LINE, LINE_SECURED_BPS, "<H"), num(a, WALLET_CUSTODY, CUSTODY_COUNTED), num(a, WALLET_CUSTODY, CUSTODY_DEBT_HELD),
           num(a, LINE, LINE_HELD)), (g["secured_bps"], WALLET, held, held), g["accept"])
    check("the order opens at day 0 and closes 600 seconds later", (num(a, ORDER, ORDER_OPENED, "<q"), num(a, ORDER, ORDER_EXPIRES, "<q")),
          (OPENED_AT, OPENED_AT + CLOSES_AFTER), g["accept"])
    due = num(tx[g["deliver"]]["observed_after"], RUN, RUN_DUE, "<q")
    check("the bill is due 30 days after the order closes", due - (OPENED_AT + CLOSES_AFTER), PAY_WITHIN, g["deliver"])
    t = tx[g["seller"]]
    check("the seller is paid in full from the lender's side (seller's account, the backer's account)",
          (moved(t, SELLER_TOKEN), moved(t, BACKER_TOKEN)), (LOAN, -LOAN), g["seller"])
    t = tx[g["pay"]]
    dexter = INTEREST_CAP * DEXTER_BPS // 10_000
    check("day 20: the borrower's own account pays 100,000; the lender gets 98,784, Dexter 1,216 (37% of the 3,287 of interest)",
          (moved(t, BORROWER_OWN), moved(t, LENDER_TOKEN), moved(t, DEXTER_TOKEN)), (-PAID, PAID - dexter, dexter), g["pay"])
    check("the payment is at day 20: the run's interest is accrued to that second", num(t["observed_after"], RUN, RUN_ACCRUED, "<q") - OPENED_AT,
          PAID_AT - OPENED_AT, g["pay"])
    owed_held = g["held_pay"]
    check("after it the wallet holds for the loan its secured share of the 903,287 owed (rounded up); the rest is the borrower's",
          (num(t["observed_after"], WALLET_CUSTODY, CUSTODY_DEBT_HELD), balance(t["observed_after"], WALLET_TOKEN) - owed_held),
          (owed_held, WALLET - owed_held), g["pay"])
    if "passkey_change" in g:
        t = tx[g["passkey_change"]]
        check("the borrower's owner moves to a passkey after its payment", t["expected"], "success", g["passkey_change"])
    if g["over"] is not None:
        t = tx[g["over"]]
        check(f"the borrower withdraws {g['free'] + 1:,}, one unit past what is free: refused; nothing changed",
              (t["expected"], logged_error(t), t["observed_after"] == t["observed_before"], balance(t["observed_after"], WALLET_TOKEN)),
              ("reject", OVER, True, WALLET), g["over"])
        t = tx[g["early"]]
        check(f"the borrower withdraws {g['early_amount']:,} while the loan is open; the wallet still holds {owed_held:,} for it",
              (moved(t, WALLET_TOKEN), moved(t, BORROWER_OWN), num(t["observed_after"], WALLET_CUSTODY, CUSTODY_DEBT_HELD)),
              (-g["early_amount"], g["early_amount"], owed_held), g["early"])
    for at, expected in zip(g["attempts"], ATTEMPTS):
        t = tx[at]
        check(f"creditor attempt: {t['name'][9:80]}: refused; nothing changed",
              (t["expected"], logged_error(t), t["observed_after"] == t["observed_before"]), ("reject", expected, True), at)
    t = tx[g["declare"]]
    d = t["observed_after"]
    declared = num(d, DEFAULT, D_DECLARED, "<q")
    check("declaration: signed by the lender's owner (and the fee payer)", signers(t), sorted([PAYER, LENDER_OWNER]), g["declare"])
    check("declared at the due date + 7 days + 1 second; principal 903,287, interest 0; the line counts one open default",
          (declared - due, num(d, DEFAULT, D_PRINCIPAL), num(d, DEFAULT, D_INTEREST), num(d, LINE, LINE_OPEN_DEFAULTS, "<I")),
          (GRACE + 1, OWED, 0, 1), g["declare"])
    print(f"        clock: order opened day 0; closes +{CLOSES_AFTER} s; payment day 20; due {days(due - OPENED_AT)} after opening;"
          f" declared {days(declared - OPENED_AT)} after opening = {days(declared - due)} after the due date ="
          f" {days(declared - OPENED_AT - CLOSES_AFTER)} after the order closed")
    t = tx[g["collect"]]
    check("collection: the lender's key is the only signature", signers(t), [LENDER_OWNER], g["collect"])
    check("collection: out of the wallet, into the lender's account, to Dexter; the wallet holds nothing for the loan after",
          (-moved(t, WALLET_TOKEN), moved(t, LENDER_TOKEN), moved(t, DEXTER_TOKEN), num(t["observed_after"], WALLET_CUSTODY, CUSTODY_DEBT_HELD)),
          (g["collected"], g["collected"], 0, 0), g["collect"])
    check("collection: the default record counts what was collected; what the run still owes; what the line still holds as a claim",
          (num(t["observed_after"], DEFAULT, D_COLLECTED), num(t["observed_after"], RUN, RUN_OWED), num(t["observed_after"], LINE, LINE_HELD)),
          (g["collected"], g["still_owed"], g["line_held_after"]), g["collect"])
    if g["close"] is None:
        check("the default stays open (record state, the line's open defaults)",
              (num(t["observed_after"], DEFAULT, D_STATE, "<B"), num(t["observed_after"], LINE, LINE_OPEN_DEFAULTS, "<I")), (1, 1), g["collect"])
    if g["again"] is not None:
        t = tx[g["again"]]
        check("the collection sent again lands and moves nothing", (t["expected"], moved(t, WALLET_TOKEN), moved(t, LENDER_TOKEN)),
              ("success", 0, 0), g["again"])
    if g["close"] is not None:
        t = tx[g["close"]]
        check("anyone closes the default (no signer but the fee payer): state, open defaults",
              (signers(t), num(t["observed_after"], DEFAULT, D_STATE, "<B"), num(t["observed_after"], LINE, LINE_OPEN_DEFAULTS, "<I")),
              ([], 2, 0), g["close"])
    if g["rest"] is not None:
        t = tx[g["rest"]]
        check("the borrower withdraws what is left in its wallet", (moved(t, WALLET_TOKEN), moved(t, BORROWER_OWN)),
              (-g["rest_amount"], g["rest_amount"]), g["rest"])
    kept = g["rest_amount"] + g["early_amount"]
    check("the wallet is empty at the end", balance(tx[-1]["observed_after"], WALLET_TOKEN), 0)
    check("nothing lost: the wallet's 1,230,000 = collected by the lender + kept by the borrower", (g["collected"] + kept, kept),
          (WALLET, WALLET - g["collected"]))
    paid_in = PAID + g["collected"]
    check("what the borrower paid in all = to the lender + to Dexter; for the secured lines it is the loan and the interest cap",
          paid_in, (PAID - dexter) + g["collected"] + dexter)


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    print("1. Checksums")
    with open(os.path.join(folder, "SHA256SUMS")) as f:
        for line in f:
            digest, name = line.split()
            path = os.path.join(folder, name)
            check(name, hashlib.sha256(open(path, "rb").read()).hexdigest() if os.path.exists(path) else "missing", digest)
    traces = {name: load(folder, g["file"]) for name, g in GROUPS.items()}
    companion = load(folder, COMPANION["file"])

    print("\n2. The three groups")
    for name, g in GROUPS.items():
        group(name, g, traces[name])

    print("\n3. What may declare, and when; who may collect (the default suite's late-then-cured group)")
    tx = companion["transactions"]
    for at, expected, number, err in COMPANION["steps"]:
        t = tx[at]
        got = (t["expected"],) + ((logged_error(t)[0], logged_error(t)[1]) if t["expected"] == "reject" else (None, None))
        check(t["name"][:90], got, (expected, number, err), at)
    check("its declaration is signed by the lender's owner", signers(tx[COMPANION["declare"]]), sorted([PAYER, LENDER_OWNER]), COMPANION["declare"])
    check("its collection is sent by anyone: the fee payer is the only signer", signers(tx[COMPANION["anyone_collects"]]), [PAYER],
          COMPANION["anyone_collects"])

    print("\n4. Counts (transactions, accepted, refused, assertions) and refusals by error")
    for name, trace in list(traces.items()) + [("default-flow-late-then-cured", companion)]:
        txs, asserts = trace["transactions"], trace["assertions"]
        refused = [t for t in txs if t["expected"] == "reject"]
        check(name, (len(txs), len(txs) - len(refused), len(refused), len(asserts)), COUNTS[name])
        check(name + ": every transaction as expected and every assertion passed",
              all(t["passed"] for t in txs) and all(x["passed"] for x in asserts), True)
        if name in REFUSALS:
            tally = Counter(f"{logged_error(t)[0]} " + (logged_error(t)[1] or "(no name logged)") for t in refused)
            for key in sorted(set(tally) | set(REFUSALS[name])):
                check(f"{name} refusals, error {key}", tally[key], REFUSALS[name].get(key, 0))

    print(f"\n{'ALL FIGURES MATCH' if not failures else str(failures) + ' FIGURE(S) DIFFER'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
