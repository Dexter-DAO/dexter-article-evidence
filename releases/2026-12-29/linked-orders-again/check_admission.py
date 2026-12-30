#!/usr/bin/env python3
"""Checks that a chain of six linked orders is admitted with 1,300,000 in the lender's wallet and refused with one unit less,
on the Dexter Account programs of December 29, 2026.

Python's standard library only:   python3 check_admission.py

Every figure is worked out from what each trace recorded: the instructions' own bytes, the wallet record's cash before each
step, the program's error, and every observed account before and after. The run's own check texts are not used.
"""
import base64, hashlib, json, lzma, re, struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRACES = {  # file: SHA-256 of the unpacked trace, as published here
    "linked-orders-admission-no-fee-trace.json.xz": "3af2ff624026d0ed8e63359526530e3dcf2bbb6f3e2b7954014091f6c053680b",
    "linked-orders-admission-fee-interest-trace.json.xz": "8bde350b72e722f4abda6a5710dd0a19ca306db64daff8966bca0d2165af1ebd",
}
PROGRAMS = {
    "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS": "a3c5752fcaac380df1c8bc187fafa6d047d02ac81c525efff6661115433cdab9",
    "DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu": "1fe0537030c4e2c42a44c3bd65cd4f877f78ff65f7a438d0c513cd73326cd055",
    "DEXissgoPzcY4bDsGfyKjy1bMxh3VFZ8yDChjjLrLg6x": "8c31f0faea0bda979243b19a7e780727937968976bca40a54d3adf5f1176a53a",
}
CLAIMS_CORE = "DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu"
# Each commit in order: the order's size, whether it was admitted, the cash in the lender's wallet before it.
STEPS = [(1_000_000, True, 1_000_000), (200_000, True, 1_000_000), (150_000, True, 1_000_000), (400_000, True, 1_000_000),
         (180_000, False, 1_000_000), (180_000, False, 1_179_999), (180_000, True, 1_180_000),
         (120_000, False, 1_180_000), (120_000, False, 1_299_999), (120_000, True, 1_300_000)]
SEPARATE, LINKED, SHORT_OF_CASH = 2_050_000, 1_300_000, 6033
tag = lambda kind, name: hashlib.sha256(f"{kind}:{name}".encode()).digest()[:8]
COMMITS = {tag("global", n) for n in ("accept_financed_tab", "accept_linked_financed_tab")}
LINKED_COMMIT, WITHDRAW, WALLET = tag("global", "accept_linked_financed_tab"), tag("global", "withdraw_financier_free_authorized"), tag("account", "FinancierCustody")
number = lambda data, at: struct.unpack_from("<Q", data, at)[0]
SIZE_AT, AMOUNT_AT, CASH_AT = 8 + 32 + 232, 8 + 32, 236  # in a commit, in a withdrawal, in the wallet's record
wrong = []


def check(ok, what):
    if not ok:
        wrong.append(what)


def data(entry):
    return base64.b64decode(entry["data"])


def refusal(tx):
    err = tx["result"].get("err")
    return None if err is None else err["InstructionError"][1].get("Custom")


def cash(tx, when, wallet):
    return number(data(tx[when][wallet]), CASH_AT)


for name, digest in TRACES.items():
    raw = lzma.decompress((HERE / name).read_bytes())
    check(hashlib.sha256(raw).hexdigest() == digest, f"{name}: fingerprint")
    trace = json.loads(raw)
    loaded = {p["program"]: p["sha256"] for p in trace["loaded_programs"]}
    for address, sha in PROGRAMS.items():
        check(loaded.get(address) == sha, f"{name}: loaded {address}")
    commits, withdrawals, linked = [], [], 0
    for tx in trace["transactions"]:
        for ix in tx["instructions"]:
            if ix["program_id"] == CLAIMS_CORE:
                b = bytes.fromhex(ix["data_hex"])
                if b[:8] in COMMITS:
                    commits.append((tx, number(b, SIZE_AT)))
                    linked += b[:8] == LINKED_COMMIT
                elif b[:8] == WITHDRAW:
                    withdrawals.append((tx, number(b, AMOUNT_AT)))
    first = commits[0][0]["observed_before"]
    wallet = next(k for k, v in first.items() if v and data(v)[:8] == WALLET and number(data(v), CASH_AT) > 0)
    print(name)
    check(len(commits) == len(STEPS), f"{name}: ten commits")
    for (tx, size), (want_size, admitted, want_cash) in zip(commits, STEPS):
        code, before = refusal(tx), cash(tx, "observed_before", wallet)
        check((size, code is None, before) == (want_size, admitted, want_cash), f"{name}: order of {want_size:,} with {want_cash:,}")
        if not admitted:
            check(code == SHORT_OF_CASH, f"{name}: refused for want of cash")
            check(all(tx["observed_before"].get(k) == v for k, v in tx["observed_after"].items()), f"{name}: a refusal changed an account")
        print(f"  order of {size:>9,} with {before:>9,} in the wallet: {'admitted' if code is None else f'refused, error {code}'}")
    check(linked == len(STEPS) - 1, f"{name}: every order after the first is linked")
    total = sum(size for (tx, size) in commits if refusal(tx) is None)
    check(total == SEPARATE, f"{name}: the six orders add up to {SEPARATE:,}")
    last, asked = withdrawals[-1]
    held = cash(last, "observed_before", wallet)
    check((asked, held, refusal(last)) == (1, LINKED, SHORT_OF_CASH), f"{name}: the lender cannot take out one unit")
    print(f"  the six orders add up to {total:,}; the wallet holds {held:,}, and the lender's request for {asked} unit is refused, error {refusal(last)}")

for w in wrong:
    print("DIFFERS", w)
print("Everything checked out." if not wrong else f"{len(wrong)} differ.")
sys.exit(1 if wrong else 0)
