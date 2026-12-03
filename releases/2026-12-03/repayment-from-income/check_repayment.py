#!/usr/bin/env python3
"""Check the repayment-from-income record from its published files alone.

Uses only the Python standard library. It
  1. checks every file listed in SHA256SUMS,
  2. recomputes each case's money from the token balances the traces record before and after every transaction
     (SPL token accounts: 165 bytes, the amount at bytes 64..72), and a few fields of program records (byte offsets
     given below), never from the suites' own assertion texts,
  3. prints who signed every row where money reaches a lender or a buyer, and checks the borrower and the lender
     are not among them,
  4. prints each trace's counts and a tally of refusals by error.
It exits with status 1 if any figure differs from the constants below.

Run it in the folder that holds the published files:  python3 check_repayment.py
Amounts are in base units of the synthetic token, read as cents ($1.00 = 100).
"""
import base64
import hashlib
import json
import lzma
import re
import struct
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------------------------------------------
# Expected figures. The checker fails if a recomputed figure differs from any of these.
# ---------------------------------------------------------------------------------------------------------------
EXPECTED = {
    # Case 1: a worker's pay pledged 20% to a $200 purchase; three $500 pay periods.
    "worker.pay_per_period": [50_000, 50_000, 50_000],
    "worker.held_per_period": [10_000, 10_000, 0],
    "worker.lender_received": 20_000,
    "worker.withdrew": 130_000,
    "worker.refused_withdrawal": 40_001,
    # Case 2: $300 of future pay sold for $285.
    "sale.price_paid": 28_500,
    "sale.financier_received": 29_850,
    "sale.dexter_received": 150,
    "sale.worker_withdrew": [28_500, 5_000],
    # Case 3: a store's order pledged 50% (at most $600) to a $1,000 restock loan.
    "store.lender_received": 60_000,
    "store.store_withdrew": 80_000,
    "store.loan_owed_before": 100_000,
    "store.loan_owed_after": 40_000,
    # Case 4: a pledged loan on a secured line defaults and is cured.
    "default.loan_paid": 101_233,
    "default.lender_received": 101_110,
    "default.dexter_received": 123,
    "default.paid_without_borrower_signature": 96_300,
    "default.paid_by_borrower_signature": 4_933,
    "default.refusals": [(6903, "NotYetDeclarable"), (7333, "EarmarkHold"), (6904, "StillOwed"),
        (6901, "DefaultNotOpen"), (7337, "EarmarkNothingOwed"), (7333, "EarmarkHold"), (6075, "ReceivingAmount")],
    # Case 5: one run of a two-run loan written off while two pledges hold money for the loan.
    "writeoff.principal": 60_000,
    "writeoff.interest": 750,
    "writeoff.unused_interest_cap": 450,
    "writeoff.hold_before": 102_000,
    "writeoff.hold_after": 40_800,
    "writeoff.store_withdrew_after": 61_200,
    "writeoff.run_2_paid": 40_513,
    # What the debtor cannot do once a pledge exists (two further traces): row, error number, error name.
    "limits.locked_pledge": [(284, 7330, "EarmarkState")],
    "limits.holder_consent": [(499, 7345, "EarmarkConsent"), (502, 7345, "EarmarkConsent"), (518, 7344, "EarmarkHolder")],
    # The whole record: traces, transactions, refused, assertions.
    "totals": (11, 1_888, 111, 6_567),
}

TRACES = {
    "worker": "proceeds-running-together-worker-pay-trace.json.xz",
    "sale": "proceeds-running-together-sold-pay-trace.json.xz",
    "store": "proceeds-running-together-store-order-trace.json.xz",
    "segment": "proceeds-running-together-segment-cursor-trace.json.xz",
    "final": "proceeds-running-together-final-bill-trace.json.xz",
    "default": "proceeds-default-pledged-default-trace.json.xz",
    "writeoff": "proceeds-default-write-off-trace.json.xz",
    "both": "proceeds-default-both-holds-trace.json.xz",
    "refund": "proceeds-default-refund-walk-trace.json.xz",
    "locked_pledge": "proceeds-hold-locked-pledge-trace.json.xz",
    "holder_consent": "proceeds-hold-holder-consent-trace.json.xz",
}

# Token accounts (the same addresses in every trace; the run derives them from fixed seeds).
RECEIVING = "E2gknjrPkpqVTBc2D7w33R9CZjtdzCjCsm1ee7sUGiRf"       # the borrower's receiving account (its token account)
BORROWER_OWN = "pZQ3qDdXgJ2bHDhJGurFTc4FYfPiqaRNDLYUC6xCcgv"     # the borrower owner's own token account
BORROWER_WALLET = "53hiKBbHwW6j3KAxSrmdbfpYDWN8SnBWBLBCtNTJ3jYm"  # the borrower's Dexter wallet, pinned to its line (case 4)
LENDER = "GqFicEGkkTHWz1rK6pv5fdtFXHW9KtWADnom7mfw5k4J"           # the borrower's lender's custody
DEXTER = "J5zPujctq8uPeyC862jm35NHbhqo8HtUg2xdP5YPQ4nT"           # Dexter's revenue custody
FINANCIER = "2jYZgZg1DcfhQ1cfgaqC5Acth6LYmFYJnFbyQdfJj5Vf"        # the financier's custody (case 2)
FINANCIER_OWN = "9p8hZnZbgN99M2xd6fAQgetHBAWS9kMGxVRCpr2pda9Z"     # the financier owner's own token account (case 2)
CUSTOMER_LENDER = "2hfaqUkKA9cpEB2GQGzTbVE71iX47mjsQ6s19775TRuS"  # the wallet the customer's / employer's orders are paid from

# Program records read directly (byte offsets in the account data at this commit).
LOAN_RECORD = "CjT3uLK7RQT7FXHrkvZJegffHbb9sBcJMmrwULS5Ybh2"       # the restock loan's order record (case 3)
LOAN_DEBT_AT = 751                                                 # its `debt` (u64)
DEFAULT_RECORD = "8WUHAtSB6aDYuZVkPboJmSXEQ3KtKr6R2F9pb7uRybhC"    # run 1's default record (case 5)
WRITTEN_OFF_PRINCIPAL_AT, WRITTEN_OFF_INTEREST_AT = 244, 252
RUN_1 = "9sYh7sXXCSaVS2PGvthdVpUASZPcNgNrbjD42KBSxrKW"             # run 1's record (case 5)
CAP_RELEASED_AT = 449                                              # its `fee_authority_released` (u64)

# Signing keys.
KEYS = {
    "4MfyR4G3NWfVRDWo6iNAHDBZqWMgwZX6FNtMqEW3a9JT": "borrower's owner",
    "ApbE3bMMLhJdzviCJpGAQoDGnbBeAZpyvevVDtSnRiRm": "borrower's buying agent",
    "FwUxTRBHmG5SojZGKHCDij8Cpnr1mvUSSn5AjpKhAfyz": "borrower's billing key",
    "FMUEmtxhU46GzhKF4FW9MLJdQWiLgjiXP9TYRWSrqTpV": "lender's owner (the same key is also the customer's credit issuer)",
    "3BuW9SR5tG6VFK4MmkQQ3Ak8ny1K1Vv5Uz7is8Aa5pwG": "customer's owner",
    "7nLFtY5yiR4CZnkB6bYMth3bbAns9DnFhtgjHGqcCiRn": "financier's owner",
    "9XJfNJ5Hej7WDSDs26QqxXC2DST38YgNMwi3NB8NvWJn": "outside key A",
    "92CudvFbL7Tyw2RkWC7NU1ehdNBSjy8FEG1TsJaN8wgz": "outside key B",
    "AKnL4NNf3DGWZJS6cPknBuEGnVsV4A4m5tgebLHaRSZ9": "test fee payer",
}
BORROWER_KEYS = {k for k, v in KEYS.items() if v.startswith("borrower")}
LENDER_KEYS = {k for k, v in KEYS.items() if v.startswith(("lender", "financier"))}

# Instruction tags (the first 8 bytes of ClaimsCore instruction data).
DECLARE, CURE, WRITE_OFF = "6f45b24a79cd76fb", "70938d434751a7f0", "fd12b1e131a47bc8"
APPLY, PAY_OUT, REPAY = "b7258d37bfd3d0ce", "7e411b689304a572", "9c590bbaad5e42c5"
WITHDRAW, PURCHASE = "0dc45d06a16a6a6d", "dd9913ea7d3304a6"
TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
PROGRAMS = {"DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu": "ClaimsCore",
    "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS": "PrincipalRegistry"}

failures = []


def dollars(cents):
    return f"${cents / 100:,.2f}"


def fact(label, actual, key):
    expected = EXPECTED[key]
    ok = actual == expected
    if not ok:
        failures.append(f"{label}: got {actual!r}, expected {expected!r}")
    print(("ok   " if ok else "FAIL ") + label)


# ---- reading a trace ----------------------------------------------------------------------------------------------
def load(name):
    return json.loads(lzma.decompress((HERE / name).read_bytes()))


def token_amounts(states):
    out = {}
    for address, state in states.items():
        if state and state.get("owner") == TOKEN_PROGRAM:
            data = base64.b64decode(state["data"])
            if len(data) == 165:
                out[address] = struct.unpack_from("<Q", data, 64)[0]
    return out


def moves(tx):
    before, after = token_amounts(tx["observed_before"]), token_amounts(tx["observed_after"])
    return {a: after.get(a, 0) - before.get(a, 0) for a in set(before) | set(after)
            if after.get(a, 0) != before.get(a, 0)}


def balance_after(tx, address):
    return token_amounts(tx["observed_after"]).get(address, 0)


def u64_field(tx, address, offset, after=True):
    state = (tx["observed_after"] if after else tx["observed_before"])[address]
    return struct.unpack_from("<Q", base64.b64decode(state["data"]), offset)[0]


def signers(tx):
    keys = {tx["account_keys"][0]}
    for ix in tx["instructions"]:
        keys |= {m["pubkey"] for m in ix["ordered_metas"] if m["is_signer"]}
    return keys


def tags(tx):
    return [ix["data_hex"][:16] for ix in tx["instructions"]]


def refusal(tx):
    """(error number, error name, program) of a refused transaction, from its refusal record or its program log."""
    r = tx.get("refusal")
    if r and r.get("anchor_error"):
        return r["error_code"], r["anchor_error"], PROGRAMS.get(r["error_program"], r["error_program"])
    logs = (tx["result"].get("meta") or {}).get("logs") or tx["result"].get("logs") or []
    for line in logs:
        m = re.search(r"programs/([a-z-]+)/\S* Error Code: (\w+)\. Error Number: (\d+)", line)
        if m:
            program = {"claims-core": "ClaimsCore", "principal-registry": "PrincipalRegistry"}.get(m.group(1), m.group(1))
            return int(m.group(3)), m.group(2), program
    return None, json.dumps(tx["result"].get("err")), "?"


def who(tx):
    return ", ".join(sorted(KEYS.get(k, k) for k in signers(tx)))


def money_arrives(case, row, tx, what):
    """A row where money reaches the lender or the buyer: neither the borrower nor the lender may have signed it."""
    keys = signers(tx)
    clean = not (keys & BORROWER_KEYS) and not (keys & LENDER_KEYS)
    if not clean:
        failures.append(f"{case} row {row}: the borrower or the lender signed a money-arrives row")
    print(f"       row {row}: {what}; signed by: {who(tx)}; borrower or lender signed: {'no' if clean else 'YES'}")


# ---- 1. checksums ---------------------------------------------------------------------------------------------------
def check_sums():
    print("1. Files against SHA256SUMS")
    for line in (HERE / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        name = name.lstrip("*")
        if name == "check_repayment.py":
            continue   # this file is checked by sha256sum -c, not by itself
        ok = hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest
        if not ok:
            failures.append(f"{name}: sha256 differs from SHA256SUMS")
        print(("ok   " if ok else "FAIL ") + name)


# ---- 2. the cases -----------------------------------------------------------------------------------------------------
def case_worker(t):
    print("\nCase 1. A worker's pay pledged 20% to a $200 purchase")
    rows = list(enumerate(t["transactions"]))
    pay = [(i, m[RECEIVING]) for i, tx in rows for m in [moves(tx)] if m.get(RECEIVING, 0) > 0 and m.get(CUSTOMER_LENDER, 0) < 0]
    withdrawals = [(i, -m[RECEIVING]) for i, tx in rows for m in [moves(tx)] if m.get(RECEIVING, 0) < 0 and m.get(BORROWER_OWN, 0) > 0]
    applies = [(i, m[LENDER]) for i, tx in rows for m in [moves(tx)] if m.get(LENDER, 0) > 0 and m.get(RECEIVING, 0) < 0]
    held = [p - w for (_, p), (_, w) in zip(pay, withdrawals)]
    for n, ((pi, p), (wi, w), h) in enumerate(zip(pay, withdrawals, held), 1):
        print(f"       period {n}: {dollars(p)} lands (row {pi}); {dollars(w)} withdrawn free (row {wi}); {dollars(h)} held")
    fact("each $500 pay period lands whole in the receiving account", [p for _, p in pay], "worker.pay_per_period")
    fact("held of each period: $100, $100, then $0 (the third period arrives whole)", held, "worker.held_per_period")
    for i, a in applies:
        money_arrives("case 1", i, t["transactions"][i], f"{dollars(a)} from the receiving account to the lender")
    fact(f"the lender received {dollars(sum(a for _, a in applies))} after two periods "
         f"(rows {', '.join(str(i) for i, _ in applies)})", sum(a for _, a in applies), "worker.lender_received")
    total = sum(w for _, w in withdrawals)
    fact(f"the worker withdrew {dollars(total)} of {dollars(sum(p for _, p in pay))}", total, "worker.withdrew")
    first_refused = next(i for i, tx in rows if tx["expected"] == "reject" and WITHDRAW in tags(tx))
    tx = t["transactions"][first_refused]
    amount = struct.unpack_from("<Q", bytes.fromhex(tx["instructions"][0]["data_hex"]), 48)[0]
    number, name, program = refusal(tx)
    print(f"       row {first_refused}: a withdrawal of {dollars(amount)} refused: {name} {number} ({program})")
    fact("the refused withdrawal was one cent over the free $400", amount, "worker.refused_withdrawal")


def case_sale(t):
    print("\nCase 2. Cash against pay: $300 of future pay sold for $285")
    rows = list(enumerate(t["transactions"]))
    price = [(i, m[RECEIVING]) for i, tx in rows for m in [moves(tx)] if m.get(FINANCIER_OWN, 0) < 0 and m.get(RECEIVING, 0) > 0]
    (pi, paid), = price
    print(f"       row {pi}: the financier pays {dollars(paid)} into the worker's receiving account; signed by: {who(t['transactions'][pi])}")
    fact("the price paid now", paid, "sale.price_paid")
    payouts = [(i, m.get(FINANCIER, 0), m.get(DEXTER, 0)) for i, tx in rows for m in [moves(tx)]
               if PAY_OUT in tags(tx) and tx["expected"] != "reject"]
    for i, f, d in payouts:
        money_arrives("case 2", i, t["transactions"][i], f"{dollars(f)} to the financier, {dollars(d)} to Dexter")
    fact("the financier received $298.50", sum(f for _, f, _ in payouts), "sale.financier_received")
    fact("Dexter received $1.50", sum(d for _, _, d in payouts), "sale.dexter_received")
    withdrawals = [(i, -m[RECEIVING]) for i, tx in rows for m in [moves(tx)] if m.get(RECEIVING, 0) < 0 and m.get(BORROWER_OWN, 0) > 0]
    for i, w in withdrawals:
        print(f"       row {i}: the worker withdraws {dollars(w)}")
    fact("the worker withdrew $285 at once and $50 later", [w for _, w in withdrawals], "sale.worker_withdrew")


def case_store(t):
    print("\nCase 3. A store's order pledged 50% (at most $600) to a $1,000 restock loan")
    rows = list(enumerate(t["transactions"]))
    applies = [(i, m[LENDER]) for i, tx in rows for m in [moves(tx)] if m.get(LENDER, 0) > 0 and m.get(RECEIVING, 0) < 0]
    for i, a in applies:
        money_arrives("case 3", i, t["transactions"][i], f"{dollars(a)} from the receiving account to the lender")
    fact("the lender received $600", sum(a for _, a in applies), "store.lender_received")
    withdrawals = [(i, -m[RECEIVING]) for i, tx in rows for m in [moves(tx)] if m.get(RECEIVING, 0) < 0 and m.get(BORROWER_OWN, 0) > 0]
    fact(f"the store withdrew $800 free (rows {', '.join(str(i) for i, _ in withdrawals)})",
         sum(w for _, w in withdrawals), "store.store_withdrew")
    first, last = applies[0][0], applies[-1][0]
    before = u64_field(t["transactions"][first], LOAN_RECORD, LOAN_DEBT_AT, after=False)
    after = u64_field(t["transactions"][last], LOAN_RECORD, LOAN_DEBT_AT)
    fact(f"the loan record owed {dollars(before)} before the first apply (row {first})", before, "store.loan_owed_before")
    fact(f"and owes {dollars(after)} after the last (row {last}): $400 of the loan has no pledge left behind it",
         after, "store.loan_owed_after")


def case_default(t):
    print("\nCase 4. A pledged loan on a secured line defaults and is cured")
    rows = list(enumerate(t["transactions"]))
    declares = [i for i, tx in rows if DECLARE in tags(tx) and tx["expected"] != "reject"]
    end = declares[1]                       # the second loan's declaration starts the second part of the case
    paid = without = by_borrower = lender = dexter = 0
    for i, tx in rows[declares[0]:end]:
        m = moves(tx)
        if m.get(LENDER, 0) <= 0:
            continue
        amount = m[LENDER] + m.get(DEXTER, 0)
        paid, lender, dexter = paid + amount, lender + m[LENDER], dexter + m.get(DEXTER, 0)
        source = ("the borrower's wallet" if m.get(BORROWER_WALLET, 0) < 0 else "the receiving account"
                  if m.get(RECEIVING, 0) < 0 else "the borrower owner's own account")
        if signers(tx) & BORROWER_KEYS:
            by_borrower += amount
            print(f"       row {i}: {dollars(amount)} from {source}; signed by: {who(tx)} (the borrower's own payment)")
        else:
            without += amount
            money_arrives("case 4", i, tx, f"{dollars(amount)} from {source}: lender {dollars(m[LENDER])}, "
                          f"Dexter {dollars(m.get(DEXTER, 0))}")
    fact("loan 1 was paid $1,012.33", paid, "default.loan_paid")
    fact("of which the lender's custody received $1,011.10", lender, "default.lender_received")
    fact("and Dexter $1.23", dexter, "default.dexter_received")
    fact("$963.00 moved with no borrower signature", without, "default.paid_without_borrower_signature")
    fact("$49.33 was paid by the borrower's own signature", by_borrower, "default.paid_by_borrower_signature")
    refused = []
    for i, tx in rows:
        if tx["expected"] == "reject":
            number, name, program = refusal(tx)
            refused.append((number, name))
            print(f"       row {i}: refused: {name} {number} ({program}); signed by: {who(tx)}")
    fact("every refusal in this case, in order", refused, "default.refusals")


def case_writeoff(t):
    print("\nCase 5. One run of a two-run loan written off while two pledges hold money")
    rows = list(enumerate(t["transactions"]))
    w = next(i for i, tx in rows if WRITE_OFF in tags(tx) and tx["expected"] != "reject")
    tx = t["transactions"][w]
    principal = u64_field(tx, DEFAULT_RECORD, WRITTEN_OFF_PRINCIPAL_AT)
    interest = u64_field(tx, DEFAULT_RECORD, WRITTEN_OFF_INTEREST_AT)
    cap = u64_field(tx, RUN_1, CAP_RELEASED_AT)
    print(f"       row {w}: written off by: {who(tx)}; {dollars(principal)} + {dollars(interest)} + "
          f"{dollars(cap)} unused interest cap = {dollars(principal + interest + cap)}")
    fact("written off: principal $600.00", principal, "writeoff.principal")
    fact("written off: interest $7.50", interest, "writeoff.interest")
    fact("released: unused interest cap $4.50", cap, "writeoff.unused_interest_cap")
    withdrawals = [(i, -m[RECEIVING]) for i, tx in rows for m in [moves(tx)] if m.get(RECEIVING, 0) < 0 and m.get(BORROWER_OWN, 0) > 0]
    before = [(i, a) for i, a in withdrawals if i < w][-1]
    after = [(i, a) for i, a in withdrawals if i > w][0]
    hold_before = balance_after(t["transactions"][before[0]], RECEIVING)
    hold_after = balance_after(t["transactions"][after[0]], RECEIVING)
    fact(f"held for the loan before the write-off: {dollars(hold_before)} (left after row {before[0]})", hold_before,
         "writeoff.hold_before")
    fact(f"held after it: {dollars(hold_after)} (left after row {after[0]})", hold_after, "writeoff.hold_after")
    fact(f"the store withdrew the {dollars(after[1])} the write-off freed (row {after[0]})", after[1],
         "writeoff.store_withdrew_after")
    applies = [(i, m) for i, tx in rows for m in [moves(tx)] if APPLY in tags(tx) and tx["expected"] != "reject"]
    (ai, m), = applies
    money_arrives("case 5", ai, t["transactions"][ai], f"{dollars(-m[RECEIVING])} to run 2: lender "
                  f"{dollars(m[LENDER])}, Dexter {dollars(m.get(DEXTER, 0))}")
    fact("run 2 was paid $405.13", -m[RECEIVING], "writeoff.run_2_paid")


def case_limits(traces):
    print("\nWhat the debtor cannot do once the pledge exists")
    for key, label in (("locked_pledge", "a locked pledge"), ("holder_consent", "a pledge and its holder's consent")):
        t = traces[key]
        found = []
        for row, number, name in EXPECTED["limits." + key]:
            tx = t["transactions"][row]
            got = refusal(tx)
            writable = {m["pubkey"] for ix in tx["instructions"] for m in ix["ordered_metas"] if m["is_writable"]}
            watched = writable & set(tx["observed_before"])
            unchanged = all(tx["observed_before"][a] == tx["observed_after"][a] for a in watched)
            unwatched = writable - watched
            only_fee_payer = unwatched <= {tx["account_keys"][0]}
            if tx["expected"] != "reject" or not unchanged:
                failures.append(f"{key} row {row}: not a refusal that left its accounts unchanged")
            print(f"       row {row}: {tx['name']}")
            print(f"           refused: {got[1]} {got[0]} ({got[2]}); signed by: {who(tx)}; "
                  f"{len(watched)} observed writable accounts unchanged: {'yes' if unchanged else 'NO'} "
                  f"(of {len(writable)} writable; not observed: "
                  f"{'only the fee payer' if only_fee_payer else ', '.join(KEYS.get(a, a) for a in sorted(unwatched))}; "
                  f"a refused transaction is rolled back whole)")
            found.append((row, got[0], got[1]))
        fact(f"{label}: refused rows by error", found, "limits." + key)


# ---- 3. counts --------------------------------------------------------------------------------------------------------
def counts(traces):
    print("\nCounts per trace (transactions, accepted, refused, assertions; failed assertions)")
    tally = Counter()
    totals = [0, 0, 0, 0]
    for key, name in TRACES.items():
        t = traces[key]
        txs = t["transactions"]
        refused = [tx for tx in txs if tx["expected"] == "reject"]
        failed = sum(not a["passed"] for a in t["assertions"]) + sum(not tx["passed"] for tx in txs)
        if failed or t["status"] != "passed":
            failures.append(f"{name}: status {t['status']}, {failed} failed checks")
        print(f"     {name}: {len(txs)}, {len(txs) - len(refused)}, {len(refused)}, {len(t['assertions'])}; {failed}")
        for tx in refused:
            number, name_, program = refusal(tx)
            tally[(number, name_, program)] += 1
        totals[0] += 1; totals[1] += len(txs); totals[2] += len(refused); totals[3] += len(t["assertions"])
    fact(f"in all: {totals[0]} traces, {totals[1]:,} transactions, {totals[2]} refused, {totals[3]:,} assertions",
         tuple(totals), "totals")
    print("Refusals by error, all traces")
    for (number, name, program), n in sorted(tally.items(), key=lambda x: (x[0][0] or 0, x[0][1])):
        print(f"     {number} {name} ({program}): {n}")


def main():
    check_sums()
    traces = {key: load(name) for key, name in TRACES.items()}
    print("\n2. Figures recomputed from the recorded token balances")
    case_worker(traces["worker"])
    case_sale(traces["sale"])
    case_store(traces["store"])
    case_default(traces["default"])
    case_writeoff(traces["writeoff"])
    case_limits(traces)
    counts(traces)
    if failures:
        print("\nFAILED:")
        for f in failures:
            print("  " + f)
        sys.exit(1)
    print("\nAll figures match.")


if __name__ == "__main__":
    main()
