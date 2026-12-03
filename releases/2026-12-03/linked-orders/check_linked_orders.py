#!/usr/bin/env python3
"""Check the linked-orders record from its published traces. Python 3 standard library only.

Run from the folder that holds the traces:   python3 check_linked_orders.py

It verifies SHA256SUMS, then recomputes every figure below from the account states the traces record before and
after each transaction (the lender wallet's record and each order's record, decoded from their bytes) and from the
programs' own results (error numbers, program logs). It reads no figure from the scripts' check texts. It exits
non-zero if anything differs from the constants at the top.

How the bytes are read. Each account in a trace is stored with its owner, lamports and data (base64). Records of
the ClaimsCore program begin with an 8-byte type tag, the first 8 bytes of sha256("account:<TypeName>"); an
instruction begins with the first 8 bytes of sha256("global:<instruction_name>"). Field offsets below are those of
the compiled programs at Dexter Account commit fb1286b9 (little-endian unsigned 64-bit integers).
"""
import base64
import hashlib
import json
import lzma
import os
import re
import struct
import sys
from collections import Counter

# ----------------------------------------------------------------------------- expected figures
SEPARATE_ORDERS = 2_050_000           # every ceiling of the chain set aside in full (the Dec 1 arrangement)
# The same six orders, none linked (today's rule): (ceiling, accepted?, cash before, change in what is protected).
TODAY_UNLINKED = [
    (1_000_000, True, 2_049_999, 1_000_000),
    (200_000, True, 2_049_999, 200_000),
    (150_000, True, 2_049_999, 150_000),
    (400_000, True, 2_049_999, 400_000),
    (180_000, True, 2_049_999, 180_000),
    (120_000, False, 2_049_999, None),
    (120_000, True, 2_050_000, 120_000),
]
CHAIN_RESERVE = 1_300_000             # what the one lender wallet must hold with the orders linked
# The admission groups: each commit in order, as (order ceiling, accepted?, cash in the wallet before, change in
# what the wallet protects). The first commit is the customer's order to the prime; then A, B, the integrator;
# then C refused twice and admitted; then D refused twice and admitted.
ADMISSION = [
    (1_000_000, True, 1_000_000, 1_000_000),
    (200_000, True, 1_000_000, 0),
    (150_000, True, 1_000_000, 0),
    (400_000, True, 1_000_000, 0),
    (180_000, False, 1_000_000, None),
    (180_000, False, 1_179_999, None),
    (180_000, True, 1_180_000, 180_000),
    (120_000, False, 1_180_000, None),
    (120_000, False, 1_299_999, None),
    (120_000, True, 1_300_000, 120_000),
]
SHORT_OF_CASH = 6033                  # FundingCashShortfall
LENDER_WITHDRAWAL_REFUSALS = 2        # per admission group: 1 unit asked when 0 is free
FEE_INTEREST_END = dict(protected=1_300_000, link_share=2_100, link_relief=752_100, unused=2_050_000)
NO_FEE_END = dict(protected=1_300_000, link_share=0, link_relief=750_000, unused=2_050_000)
TWO_LENDERS = [300_000, 1_000_000]    # what each lender wallet protects, smallest first
ONE_WALLET_REFUSAL = 7399             # LinkOneWallet
DEEPEST_DEPTH, TOO_DEEP = 6, 7385     # LinkTooDeep
# Every refusal of the link's own rules, beside the accepted transaction of the same instruction that is its
# neighbour: (group, refused transaction, error number, error name, neighbour transaction).
ABUSE = [
    ("refusals", 102, 7394, "LinkMarkTerms", 114), ("refusals", 103, 7394, "LinkMarkTerms", 114),
    ("refusals", 104, 7394, "LinkMarkTerms", 114), ("refusals", 105, 7394, "LinkMarkTerms", 114),
    ("refusals", 106, 7394, "LinkMarkTerms", 114), ("refusals", 107, 7394, "LinkMarkTerms", 114),
    ("refusals", 108, 7394, "LinkMarkTerms", 114), ("refusals", 109, 7394, "LinkMarkTerms", 114),
    ("refusals", 110, 7394, "LinkMarkTerms", 114),
    ("refusals", 111, 6072, "ReceivingAuthority", 115),
    ("refusals", 112, 7323, "EarmarkPayee", 114),
    ("refusals", 113, 7396, "LinkWallet", 114),
    ("refusals", 116, 7395, "LinkMarkOrder", 115),
    ("refusals", 119, 7395, "LinkMarkOrder", 114),
    ("refusals", 122, 7386, "LinkOwnerLimit", 123),
    ("refusals", 124, 7386, "LinkOwnerLimit", 123),
    ("refusals", 126, 7397, "LinkFacility", 130),
    ("refusals", 128, 7396, "LinkWallet", 130),
    ("refusals", 129, 6001, "OwnerAuthority", 130),
    ("refusals", 131, 7400, "LinkBuyer", 130),
    ("refusals", 132, 7383, "LinkMarkNotOpen", 130),
    ("refusals", 133, 6041, "FundingBookAccounts", 130),
    ("refusals", 134, 6031, "FundingTerms", 130),
    ("records", 73, 6023, "FundingOwner", 75),
    ("records", 74, 6039, "FundingRevision", 75),
    ("records", 80, 7397, "LinkFacility", 75),
    ("two-lenders", 116, 7399, "LinkOneWallet", 110),
    ("depth", 147, 7385, "LinkTooDeep", 145),
    ("depth-passkey", 170, 7385, "LinkTooDeep", 168),
    ("refused-until-built", 127, 7323, "EarmarkPayee", 131),
]
# Steps refused on a linked order until the steps that handle them are built, each beside the same step accepted on
# an ordinary order: (group, refused transaction, error number, error name, neighbour transaction).
UNTIL_BUILT = [
    ("refused-until-built", 141, 7406, "LinkSale", 142),        # sale of a linked purchase's run
    ("refused-until-built", 146, 7416, "LinkWriteOff", 147),    # write-off of a linked purchase's loan
    ("refused-until-built", 150, 7405, "LinkStillOpen", 151),   # close of a linked purchase before a refresh
]
# Per trace: transactions, refused, checks recorded by the run (all passed).
COUNTS = {
    "records": (84, 5, 64), "admission-no-fee": (122, 6, 143), "admission-fee-interest": (122, 6, 143),
    "refusals": (135, 23, 73), "late-link": (99, 0, 60), "two-lenders": (117, 1, 73),
    "one-supplier-out": (107, 0, 65), "deep-chain": (114, 0, 72), "depth": (149, 1, 102),
    "depth-passkey": (172, 4, 218), "parks-no-fee": (125, 6, 214), "parks-fee": (125, 6, 214),
    "today-unlinked": (108, 1, 54), "refused-until-built": (152, 4, 131),
}
REFUSAL_TALLY = {
    (6001, "OwnerAuthority"): 1, (6023, "FundingOwner"): 1, (6031, "FundingTerms"): 1, (6033, "FundingCashShortfall"): 21,
    (6039, "FundingRevision"): 2, (6041, "FundingBookAccounts"): 1, (6042, "PasskeyDeployment"): 4,
    (6072, "ReceivingAuthority"): 1, (7323, "EarmarkPayee"): 2, (7383, "LinkMarkNotOpen"): 1, (7385, "LinkTooDeep"): 2,
    (7386, "LinkOwnerLimit"): 2, (7394, "LinkMarkTerms"): 9, (7395, "LinkMarkOrder"): 2, (7396, "LinkWallet"): 2,
    (7397, "LinkFacility"): 2, (7399, "LinkOneWallet"): 1, (7400, "LinkBuyer"): 1, (7403, "LinkNothingToRelease"): 4,
    (7405, "LinkStillOpen"): 1, (7406, "LinkSale"): 1, (7416, "LinkWriteOff"): 1,
}
ORDER_LINKED, ORDER_ORDINARY = 1805, 1517
# The first payment steps through the linked chain (traces parks-no-fee and parks-fee; the same transaction indices).
# Per trace: what supplier A's token account receives for its 200,000 and what the prime's receiving account receives
# from its 1,000,000 collection (the 1% fee comes off both in parks-fee).
PARKS_PAID = {"parks-no-fee": dict(a=200_000, prime=500_000), "parks-fee": dict(a=198_000, prime=490_000)}
PARKS = dict(
    lapse=107, lapse_withdraw=108, lapse_refresh=109, lapse_withdraw_after=110, protected_after_lapse=1_300_000,
    a_collect=112, a_wallet_paid=200_000, cash_after_a=1_100_000,
    repay=114, repaid=100_000, cash_after_repay=1_200_000, repay_withdraw=115, repay_refresh=116, repay_withdraw_after=117,
    prime_collect=119, prime_withheld=500_000,
    repay_rest=120, release_early=121, release_refresh=122, release=123, released=100_000, withheld_after=400_000,
    release_again=124, nothing_to_release=7403,
)
TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
WALLET_TOKEN = 171                                                                  # FinancierCustody.token_account
ORDER_WITHHELD = 1517 + 32 + 32 + 1 + 1 + 2                                         # the tail's link_withheld                                          # an order's record, with and without its tail

# ----------------------------------------------------------------------------- layout of the compiled programs
CLAIMS_CORE = "DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu"
WALLET = dict(accounted_cash=236, unused=244, payable=252, stake_held_back=460, debt_held=485, carry_share_held=528,
              link_withheld=569, link_share=577, link_parked=585, link_relief=593)   # FinancierCustody, 625 bytes
ORDER_CAP, ORDER_CUSTODY = 275, 607                                               # FundedClaim: terms.cap, custody
ORDER_TAIL, TAIL_DEPTH = 1517, 1517 + 32 + 32 + 1                                  # an order grows a tail when linked
IX_CAP, IX_AMOUNT = 8 + 32 + 232, 8 + 32                                           # accept: terms.cap; withdraw: amount
tag = lambda kind, name: hashlib.sha256(f"{kind}:{name}".encode()).digest()[:8]
WALLET_TAG, ORDER_TAG = tag("account", "FinancierCustody"), tag("account", "FundedClaim")
ACCEPT = {tag("global", n): n for n in ("accept_financed_tab", "accept_linked_financed_tab")}
WITHDRAW = tag("global", "withdraw_financier_free_authorized")
u64 = lambda data, at: struct.unpack_from("<Q", data, at)[0]

failures = []


def expect(what, got, want):
    if got != want:
        failures.append(f"{what}: got {got!r}, expected {want!r}")
    return got == want


def account(entry):
    return None if entry is None else base64.b64decode(entry["data"])


def wallet_figures(data):
    f = {name: u64(data, at) for name, at in WALLET.items()}
    f["protected"] = (f["unused"] + f["payable"] + f["stake_held_back"] + f["link_withheld"] + f["link_share"]
                      + f["link_parked"] - f["link_relief"] + f["debt_held"] + f["carry_share_held"])
    return f


def core_instructions(tx):
    for i, ix in enumerate(tx["instructions"]):
        if ix["program_id"] == CLAIMS_CORE:
            yield i, bytes.fromhex(ix["data_hex"])


def failed_instruction(tx):
    err = tx["result"].get("err")
    if err is None:
        return None, None
    i, detail = err["InstructionError"]
    return i, detail.get("Custom") if isinstance(detail, dict) else detail


def error_name(tx):
    result = tx["result"]
    for line in result.get("logs") or (result.get("meta") or {}).get("logs") or []:   # a refused one keeps them in meta
        m = re.search(r"Error Code: (\w+)\. Error Number: (\d+)", line)
        if m:
            return m.group(1), int(m.group(2))
    return None, None


def order_sizes(tx, i):
    """Sizes of the order records an instruction names (from the account list and the states before)."""
    keys = [m["pubkey"] for m in tx["instructions"][i]["ordered_metas"]]
    out = set()
    for k in keys:
        data = account(tx["observed_before"].get(k))
        if data is not None and data[:8] == ORDER_TAG:
            out.add(len(data))
    return out


def unchanged(tx):
    return all(account(tx["observed_before"].get(k)) == account(v) for k, v in tx["observed_after"].items())


def accepts(trace):
    """Every commit of an order, in order: (index, transaction, ceiling, accepted, new order's bytes)."""
    out = []
    for n, tx in enumerate(trace["transactions"]):
        for i, data in core_instructions(tx):
            if data[:8] in ACCEPT:
                created = [account(v) for k, v in tx["observed_after"].items()
                           if v is not None and tx["observed_before"].get(k) is None and account(v)[:8] == ORDER_TAG]
                out.append((n, tx, u64(data, IX_CAP), tx["result"].get("err") is None, created[0] if created else None))
    return out


def wallet_state(tx, address, when):
    data = account(tx[when].get(address))
    assert data is not None and data[:8] == WALLET_TAG, "not a lender wallet record"
    return wallet_figures(data)


def last_wallet(trace, address):
    for tx in reversed(trace["transactions"]):
        if tx["observed_after"].get(address) is not None:
            return wallet_figures(account(tx["observed_after"][address]))


def token_changes(tx):
    """Token accounts whose balance moved: {address: (holder, before, after)}; SPL layout: mint 0, holder 32, amount 64."""
    out = {}
    for k, v in tx["observed_after"].items():
        if v is None or v["owner"] != TOKEN_PROGRAM:
            continue
        after, before = account(v), account(tx["observed_before"].get(k))
        a, b = u64(after, 64), (u64(before, 64) if before else 0)
        if a != b:
            out[k] = (after[32:64], b, a)
    return out


def check_parks(group, t):
    x, paid, txs = PARKS, PARKS_PAID[group], t["transactions"]
    lender = next(k for k, v in txs[x["lapse"]]["observed_after"].items()
                  if v is not None and account(v)[:8] == WALLET_TAG and wallet_figures(account(v))["unused"] > 0)
    wallet_token = account(txs[x["lapse"]]["observed_after"][lender])[WALLET_TOKEN:WALLET_TOKEN + 32]
    custody_tokens = {account(v)[WALLET_TOKEN:WALLET_TOKEN + 32] for tx in txs for v in tx["observed_after"].values()
                      if v is not None and account(v)[:8] == WALLET_TAG}   # the lender's and Dexter's fee wallets
    w = lambda n, when="observed_after": wallet_state(txs[n], lender, when)

    def refused(n, code):
        got = failed_instruction(txs[n])[1]
        expect(f"{group} tx {n}: refused", got, code)
        expect(f"{group} tx {n}: nothing changed", unchanged(txs[n]), True)
        return f"{error_name(txs[n])[0]} {got}"

    def withdrawal(n):
        data = next(d for _, d in core_instructions(txs[n]) if d[:8] == WITHDRAW)
        b = w(n, "observed_before")
        free = b["accounted_cash"] - b["protected"]
        expect(f"{group} tx {n}: amount asked one unit above what is free", u64(data, IX_AMOUNT), free + 1)
        return f"withdrawal of {u64(data, IX_AMOUNT):,} with {free:,} free refused, {refused(n, SHORT_OF_CASH)}"

    def moved(n):
        """(the lender wallet's token change, {token account: change} for the accounts of no wallet record)."""
        wallet, others = 0, {}
        for k, (holder, b, a) in token_changes(txs[n]).items():
            if b58decode(k) == wallet_token:
                wallet += a - b
            elif b58decode(k) not in custody_tokens:
                others[k] = a - b
        return wallet, others

    def prime_withheld(n):
        orders = [account(v) for v in txs[n]["observed_after"].values()
                  if v is not None and account(v)[:8] == ORDER_TAG and len(account(v)) == ORDER_LINKED
                  and u64(account(v), ORDER_CAP) == 1_000_000]
        expect(f"{group} tx {n}: one prime order", len(orders), 1)
        return u64(orders[0], ORDER_WITHHELD)

    def ok(n):
        expect(f"{group} tx {n}: accepted", txs[n]["result"].get("err"), None)

    print(f"\n{group}: the first payment steps through the linked chain")
    n = x["lapse"]; ok(n)
    before, after = w(n, "observed_before"), w(n)
    expect(f"{group} tx {n}: unused falls by 150,000", before["unused"] - after["unused"], 150_000)
    expect(f"{group} tx {n}: still protected", after["protected"], x["protected_after_lapse"])
    print(f"  #{n} B gives up its 150,000: unused {before['unused']:,} -> {after['unused']:,}; the wallet still protects {after['protected']:,}")
    print(f"  #{x['lapse_withdraw']} {withdrawal(x['lapse_withdraw'])}")
    n = x["lapse_refresh"]; ok(n)
    expect(f"{group} tx {n}: still protected after the refresh", w(n)["protected"], x["protected_after_lapse"])
    print(f"  #{n} refresh from B: protected {w(n)['protected']:,}")
    print(f"  #{x['lapse_withdraw_after']} {withdrawal(x['lapse_withdraw_after'])}")
    n = x["a_collect"]; ok(n)
    wallet, others = moved(n)
    expect(f"{group} tx {n}: the wallet pays out", -wallet, x["a_wallet_paid"])
    expect(f"{group} tx {n}: A's token account receives", sorted(others.values()), [paid["a"]])
    expect(f"{group} tx {n}: wallet cash", w(n)["accounted_cash"], x["cash_after_a"])
    print(f"  #{n} A is paid: the wallet's token account {wallet:+,}, A's {list(others.values())[0]:+,}; wallet cash {w(n)['accounted_cash']:,}")
    n = x["repay"]; ok(n)
    wallet, _ = moved(n)
    expect(f"{group} tx {n}: repayment into the wallet", wallet, x["repaid"])
    expect(f"{group} tx {n}: wallet cash", w(n)["accounted_cash"], x["cash_after_repay"])
    print(f"  #{n} the prime repays: the wallet's token account {wallet:+,}; wallet cash {w(n)['accounted_cash']:,}")
    print(f"  #{x['repay_withdraw']} {withdrawal(x['repay_withdraw'])}")
    n = x["repay_refresh"]; ok(n)
    print(f"  #{n} refresh from A")
    print(f"  #{x['repay_withdraw_after']} {withdrawal(x['repay_withdraw_after'])}")
    n = x["prime_collect"]; ok(n)
    wallet, others = moved(n)
    withheld = prime_withheld(n)
    expect(f"{group} tx {n}: the prime's order keeps withheld", withheld, x["prime_withheld"])
    expect(f"{group} tx {n}: the wallet's withheld amount", w(n)["link_withheld"], x["prime_withheld"])
    expect(f"{group} tx {n}: the prime's receiving account receives", sorted(others.values()), [paid["prime"]])
    print(f"  #{n} the prime's 1,000,000 is collected: {withheld:,} withheld in the wallet; the prime receives "
          f"{list(others.values())[0]:,}; the wallet's token account {wallet:+,}")
    n = x["repay_rest"]; ok(n)
    print(f"  #{n} the prime repays the rest of A's loan: wallet cash {w(n)['accounted_cash']:,}")
    print(f"  #{x['release_early']} release before a refresh: {refused(x['release_early'], x['nothing_to_release'])}")
    n = x["release_refresh"]; ok(n)
    print(f"  #{n} refresh from A")
    n = x["release"]; ok(n)
    wallet, others = moved(n)
    expect(f"{group} tx {n}: the prime receives", sorted(others.values()), [x["released"]])
    expect(f"{group} tx {n}: withheld after the release", prime_withheld(n), x["withheld_after"])
    expect(f"{group} tx {n}: the wallet's withheld amount", w(n)["link_withheld"], x["withheld_after"])
    print(f"  #{n} release: the prime receives {list(others.values())[0]:,}; withheld {prime_withheld(n):,}")
    print(f"  #{x['release_again']} a second release: {refused(x['release_again'], x['nothing_to_release'])}")


def check_sums(folder):
    listed = 0
    for line in open(os.path.join(folder, "SHA256SUMS")):
        digest, name = line.split(None, 1)
        name = name.strip().lstrip("*")
        listed += 1
        expect(f"sha256 of {name}", hashlib.sha256(open(os.path.join(folder, name), "rb").read()).hexdigest(), digest)
    return listed


def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    print(f"SHA256SUMS: {check_sums(folder)} files checked")
    traces = {g: json.loads(lzma.decompress(open(os.path.join(folder, f"linked-orders-{g}-trace.json.xz"), "rb").read()))
              for g in COUNTS}

    # ---- the test chain admitted, in both recorded settings
    for group, end in (("admission-no-fee", NO_FEE_END), ("admission-fee-interest", FEE_INTEREST_END)):
        t = traces[group]
        commits = accepts(t)
        expect(f"{group}: number of commits", len(commits), len(ADMISSION))
        lender = None
        ceilings = []
        print(f"\n{group}")
        for (n, tx, cap, ok, order), (want_cap, want_ok, want_cash, want_added) in zip(commits, ADMISSION):
            if lender is None:   # the wallet named in the first order's record
                lender = next(k for k, v in tx["observed_after"].items()
                              if v is not None and account(v)[:8] == WALLET_TAG and k_matches(order, k))
            before, after = wallet_state(tx, lender, "observed_before"), wallet_state(tx, lender, "observed_after")
            expect(f"{group} tx {n}: ceiling", cap, want_cap)
            expect(f"{group} tx {n}: accepted", ok, want_ok)
            expect(f"{group} tx {n}: cash in the wallet before", before["accounted_cash"], want_cash)
            if ok:
                ceilings.append(u64(order, ORDER_CAP))
                added = after["protected"] - before["protected"]
                expect(f"{group} tx {n}: added to what the wallet protects", added, want_added)
                print(f"  order of {cap:>9,} accepted with {before['accounted_cash']:>9,} in the wallet: protected "
                      f"{before['protected']:>9,} -> {after['protected']:>9,} (+{added:,})")
            else:
                code = failed_instruction(tx)[1]
                expect(f"{group} tx {n}: error", code, SHORT_OF_CASH)
                expect(f"{group} tx {n}: nothing changed", unchanged(tx), True)
                print(f"  order of {cap:>9,} refused with {before['accounted_cash']:>9,} in the wallet: "
                      f"{error_name(tx)[0]} {code}; nothing changed")
        f = last_wallet(t, lender)
        for key, value in end.items():
            expect(f"{group}: {key} at the end", f[key], value)
        expect(f"{group}: cash at the end", f["accounted_cash"], CHAIN_RESERVE)
        expect(f"{group}: separate orders (sum of the six ceilings)", sum(ceilings), SEPARATE_ORDERS)
        print(f"  separate orders would set aside {sum(ceilings):,} (the six ceilings); linked, the wallet protects "
              f"{f['protected']:,} and holds {f['accounted_cash']:,}; share reserve {f['link_share']:,}, "
              f"saving {f['link_relief']:,}")
        refused_withdrawals = 0
        for n, tx in enumerate(t["transactions"]):
            for i, data in core_instructions(tx):
                if data[:8] == WITHDRAW:
                    b = wallet_state(tx, lender, "observed_before")
                    free = b["accounted_cash"] - b["protected"]
                    ok = expect(f"{group} tx {n}: withdrawal refused", failed_instruction(tx)[1], SHORT_OF_CASH)
                    expect(f"{group} tx {n}: amount asked one unit above what is free", u64(data, IX_AMOUNT), free + 1)
                    refused_withdrawals += ok
                    print(f"  the lender asks to withdraw {u64(data, IX_AMOUNT):,} with {free:,} free: "
                          f"{error_name(tx)[0]} {failed_instruction(tx)[1]}")
        expect(f"{group}: refused withdrawals", refused_withdrawals, LENDER_WITHDRAWAL_REFUSALS)

    # ---- today's rule: the same six orders, none linked
    t = traces["today-unlinked"]
    commits, lender, ceilings = accepts(t), None, []
    expect("today-unlinked: number of commits", len(commits), len(TODAY_UNLINKED))
    print("\ntoday-unlinked (none linked)")
    for (n, tx, cap, ok, order), (want_cap, want_ok, want_cash, want_added) in zip(commits, TODAY_UNLINKED):
        if lender is None:
            lender = next(k for k, v in tx["observed_after"].items()
                          if v is not None and account(v)[:8] == WALLET_TAG and k_matches(order, k))
        before, after = wallet_state(tx, lender, "observed_before"), wallet_state(tx, lender, "observed_after")
        expect(f"today-unlinked tx {n}: ceiling", cap, want_cap)
        expect(f"today-unlinked tx {n}: accepted", ok, want_ok)
        expect(f"today-unlinked tx {n}: cash in the wallet before", before["accounted_cash"], want_cash)
        if ok:
            expect(f"today-unlinked tx {n}: an ordinary order (no tail)", len(order), ORDER_ORDINARY)
            ceilings.append(u64(order, ORDER_CAP))
            expect(f"today-unlinked tx {n}: added to what the wallet protects", after["protected"] - before["protected"], want_added)
            print(f"  order of {cap:>9,} accepted with {before['accounted_cash']:>9,} in the wallet: protected "
                  f"{before['protected']:>9,} -> {after['protected']:>9,}")
        else:
            code = failed_instruction(tx)[1]
            expect(f"today-unlinked tx {n}: error", code, SHORT_OF_CASH)
            expect(f"today-unlinked tx {n}: nothing changed", unchanged(tx), True)
            print(f"  order of {cap:>9,} refused with {before['accounted_cash']:>9,} in the wallet: {error_name(tx)[0]} {code}")
    f = last_wallet(t, lender)
    expect("today-unlinked: protected at the end", f["protected"], SEPARATE_ORDERS)
    expect("today-unlinked: the six ceilings", sum(ceilings), SEPARATE_ORDERS)
    print(f"  separate orders: refused one unit under, admitted at {f['accounted_cash']:,}; the wallet protects "
          f"{f['protected']:,} = the six ceilings, {sum(ceilings):,}")

    # ---- two lenders: the integrator's purchases in a second wallet
    t = traces["two-lenders"]
    wallets = sorted({order[ORDER_CUSTODY:ORDER_CUSTODY + 32] for _, _, _, ok, order in accepts(t) if ok})
    keys = {k for tx in t["transactions"] for k, v in tx["observed_after"].items()
            if v is not None and account(v)[:8] == WALLET_TAG}
    by_wallet = sorted(last_wallet(t, k)["protected"] for k in keys if b58decode(k) in wallets)
    expect("two lenders: what each wallet protects", by_wallet, TWO_LENDERS)
    print(f"\ntwo-lenders: the wallets that pay the orders protect {', '.join(f'{x:,}' for x in by_wallet)}")

    # ---- depth
    for group in ("depth", "depth-passkey"):
        t = traces[group]
        depths = [order[TAIL_DEPTH] for _, _, _, ok, order in accepts(t) if ok and len(order) > ORDER_TAIL]
        refused = [failed_instruction(tx)[1] for _, tx, _, ok, _ in accepts(t) if not ok]
        expect(f"{group}: deepest accepted purchase", max(depths), DEEPEST_DEPTH)
        expect(f"{group}: the next level refused", refused, [TOO_DEEP])
        print(f"{group}: purchases accepted at depths {sorted(depths)}; one more level refused, error {refused[0]}")

    # ---- every refusal of the link's rules beside its accepted neighbour
    print("\nrefusals, each beside its accepted neighbour:")
    for group, n, code, name, neighbour in ABUSE:
        tx, nb = traces[group]["transactions"][n], traces[group]["transactions"][neighbour]
        i, got = failed_instruction(tx)
        expect(f"{group} tx {n}: error number", got, code)
        expect(f"{group} tx {n}: error name in the program log", error_name(tx), (name, code))
        expect(f"{group} tx {n}: nothing changed", unchanged(tx), True)
        tag_of = dict(core_instructions(tx)).get(i, b"")[:8]
        expect(f"{group} tx {neighbour}: accepted", nb["result"].get("err"), None)
        expect(f"{group} tx {neighbour}: same instruction", tag_of in {d[:8] for _, d in core_instructions(nb)}, True)
        print(f"  {group} #{n} {name} {code}: {tx['name']}\n      accepted #{neighbour}: {nb['name']}")

    # ---- refused on a linked order until built, each beside the same step on an ordinary order
    print("\nrefused on a linked order until built, each beside the same step on an ordinary order:")
    for group, n, code, name, neighbour in UNTIL_BUILT:
        tx, nb = traces[group]["transactions"][n], traces[group]["transactions"][neighbour]
        i, got = failed_instruction(tx)
        expect(f"{group} tx {n}: error number", got, code)
        expect(f"{group} tx {n}: error name in the program log", error_name(tx), (name, code))
        expect(f"{group} tx {n}: nothing changed", unchanged(tx), True)
        data = dict(core_instructions(tx)).get(i, b"")
        expect(f"{group} tx {neighbour}: accepted", nb["result"].get("err"), None)
        expect(f"{group} tx {neighbour}: same instruction", data[:8] in {d[:8] for _, d in core_instructions(nb)}, True)
        expect(f"{group} tx {n}: the order it names is linked", order_sizes(tx, i), {ORDER_LINKED})
        j = next(k for k, d in core_instructions(nb) if d[:8] == data[:8])
        expect(f"{group} tx {neighbour}: the order it names is ordinary", order_sizes(nb, j), {ORDER_ORDINARY})
        print(f"  #{n} {name} {code}: {tx['name']}\n      accepted #{neighbour}: {nb['name']}")

    # ---- the first payment steps through the linked chain
    for group in PARKS_PAID:
        check_parks(group, traces[group])

    # ---- counts and the refusal tally
    print("\ncounts per trace (transactions, refused, recorded checks):")
    tally = Counter()
    for group, (n_tx, n_ref, n_checks) in COUNTS.items():
        t = traces[group]
        refused = [tx for tx in t["transactions"] if tx["result"].get("err") is not None]
        got = (len(t["transactions"]), len(refused), len(t["assertions"]))
        expect(f"{group}: counts", got, (n_tx, n_ref, n_checks))
        expect(f"{group}: every check passed", all(a["passed"] for a in t["assertions"]), True)
        expect(f"{group}: every transaction as the script expected", all(tx["passed"] for tx in t["transactions"]), True)
        for tx in refused:
            name, code = error_name(tx)
            expect(f"{group}: logged error number", code, failed_instruction(tx)[1])
            tally[(code, name)] += 1
        print(f"  {group:<24} {got[0]:>4} {got[1]:>3} {got[2]:>4}")
    total = tuple(sum(c[k] for c in COUNTS.values()) for k in range(3))
    print(f"  {'all ' + str(len(COUNTS)):<24} {total[0]:>4} {total[1]:>3} {total[2]:>4}")
    expect("refusal tally", dict(tally), REFUSAL_TALLY)
    print("refusals by error:")
    for (code, name), count in sorted(tally.items()):
        print(f"  {code} {name}: {count}")

    if failures:
        print("\nFAILED:")
        for line in failures:
            print("  " + line)
        sys.exit(1)
    print("\nRESULT: every figure as expected")


BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58decode(text):
    n = 0
    for ch in text:
        n = n * 58 + BASE58.index(ch)
    raw = n.to_bytes(32, "big")
    return raw


def k_matches(order, key):
    return order[ORDER_CUSTODY:ORDER_CUSTODY + 32] == b58decode(key)


if __name__ == "__main__":
    main()
