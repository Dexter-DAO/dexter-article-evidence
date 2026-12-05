#!/usr/bin/env python3
"""Check the earning supply-chain record from its published trace, with the Python standard library only.

    python3 check_supply_chain.py [FOLDER]

FOLDER holds the published files (default: this file's folder). Every figure is read from the trace's recorded account
bytes before and after each transaction (token balances, the published-value account, the order and custody records),
never from the suite's events or check texts, and compared with the constants below. Exit status 1 on any difference.

Amounts are integers of base units. Both mints have six decimals (checked below); the suite reads one base unit as a
cent, so 1,000,000 is $10,000.00 and 946,970 base units of the earning token are 9,469.70 tokens. A published value
has six decimals: 1,100,000 is $1.10. To re-cut the record at another commit, change the constants and rerun.
"""
import base64, hashlib, json, lzma, os, struct, sys
from collections import Counter
from fractions import Fraction

# ================================ constants: the figures ================================
TRACE = "backing-join-supply-chain-trace.json.xz"
ENTRY, RISEN = 1_100_000, 1_150_000          # published values: at commit, and after the rise
SCALE = 1_000_000                            # tokens x value / SCALE = cash base units
FLOOR_BPS = 200                              # each order's fixed floor; the least a sale may bring
# Each buyer: tokens in at ENTRY (transaction that counted them), free tokens withdrawn while locked (refused at one more,
# the landed one), deposit after, tokens it holds at the end, cash it holds at the end, its owner's kind number.
BUYERS = {
    "customer":   dict(tokens_in=1_000_000, counted_at=113, refused_at=158, withdrawn_at=159, free=53_030, deposit=10_000,
                       tokens_after=65_800, cash_before=1_000_000, cash_after=1_016_865, owner_kind=1),
    "prime":      dict(tokens_in=750_000, counted_at=134, refused_at=160, withdrawn_at=161, free=39_772, deposit=10_000,
                       tokens_after=51_848, cash_before=0, cash_after=12_872, owner_kind=255),
    "integrator": dict(tokens_in=300_000, counted_at=148, refused_at=162, withdrawn_at=163, free=15_908, deposit=10_000,
                       tokens_after=26_739, cash_before=0, cash_after=5_159, owner_kind=255),
}
PASSKEY_CHANGE = 118                         # the customer's owner moves from its native key (255) to a passkey (1)
# Each order: buyer, seller, order (cash base units), commit, convert, collection, lock (earning base units), reserve,
# tokens sold, least, dollars the sale brought, Dexter's share, released back to the lock's owner.
ORDERS = [
    ("customer-to-prime",        "customer",   "prime",      1_000_000, 152, 180, 182, 946_970, 0, 887_312, 1_000_001, 1_016_865, 3_858, 59_658),
    ("prime-to-supplier-a",      "prime",      "supplier A",   200_000, 153, 185, 187, 189_394, 0, 177_463,   200_002,   203_450,   772, 11_931),
    ("prime-to-supplier-b",      "prime",      "supplier B",   150_000, 154, 189, 191, 142_046, 0, 133_097,   150_001,   152_561,   579,  8_949),
    ("prime-to-integrator",      "prime",      "integrator",   400_000, 155, 194, 196, 378_788, 0, 354_925,   400_001,   406_861, 1_544, 23_863),
    ("integrator-to-supplier-c", "integrator", "supplier C",   180_000, 156, 199, 201, 170_455, 0, 159_717,   180_002,   183_106,   695, 10_738),
    ("integrator-to-supplier-d", "integrator", "supplier D",   120_000, 157, 203, 205, 113_637, 0, 106_478,   120_001,   122_053,   463,  7_159),
]
ALL_OPEN = (157, 180)                        # the six locks all stand after the sixth commit, until the first convert
LOCKED_TOTAL = 1_941_290                     # 19,412.90 tokens
LOCKED_WORTH_AT_ENTRY = Fraction(213_541_900, 100)   # cash base units: $21,354.19
EARNED_WHILE_WAITING = Fraction(9_706_450, 100)      # cash base units: $970.645, reported as $970.65
RISE_AT = (170, 171, 172)                    # the published value is written to RISEN (170) while all six wait; the pool moves there
DEXTER_TOTAL = 7_911                         # earning base units
DEXTER_WORTH = Fraction(909_765, 100)        # its worth at RISEN in cash base units: $90.9765, reported as $90.98
STORY = (151, 205)                           # the transactions after which each custody's own check is read (55)
DECLARED_WRITES = 3                          # harness writes the trace declares (the published value, three times)
# Declared published-value writes (field `published_value_writes`): None = not declared at this commit. When a later
# commit declares them, set this to the list of (transaction the write precedes, value written) the trace declares.
PUBLISHED_VALUE_WRITES = [(101, 1_000_000), (111, 1_100_000), (170, 1_150_000)]   # (memo transaction right after it, value)
FEED_TIME = 1_790_000_000                    # the unix time each write states
# Where the gain went (all in whole base units; the reported figures, read as cents, as the record states them)
SOLD_TOTAL = 1_818_992                       # tokens sold to pay the sellers: 18,189.92
RETURNED_TOTAL = 122_298                     # tokens returned to their owners out of the locks: 1,222.98
GAIN_TOTAL = Fraction(9_706_450, 100)        # cash base units on the locked tokens, $1.10 to $1.15
GAIN_SOLD = Fraction(9_094_960, 100)         # on the tokens sold
GAIN_RETURNED = Fraction(611_490, 100)       # on the tokens returned
ORDERS_TOTAL = 2_050_000                     # the six orders: $20,500.00
POOL_PAID_TOTAL = 2_084_896                  # what the pool paid for the six sales: $20,848.96
LEASTS_TOTAL = 2_050_008                     # the six leasts: $20,500.08
OWNERS_KEEP = Fraction(8_185_195, 100)       # gain on sold less what Dexter took: $818.5195, reported $818.52
DEXTER_ABOVE_EXACT = Fraction(269, 100)      # cash base units Dexter took above an exact 10% of the gain on sold
REPORTED = dict(ten_percent="$90.95", orders="$20,500.00", pool_paid="$20,848.96", leasts="$20,500.08", owners_keep="$818.52", locked="19,412.90", gain="$970.65", sold="18,189.92", gain_sold="$909.50", dexter="$90.98",
                returned="1,222.98", gain_returned="$61.15")
COUNTS = (206, 195, 11, 841)                 # transactions, accepted, refused, assertions
REFUSALS = {"6033 FundingCashShortfall": 3, "6042 PasskeyDeployment": 2, "7370 BackingTokenPart": 6}

# ================================ constants: the accounts ================================
EARNING_MINT, CASH_MINT = "9LjUznpnTAuvJg2UC2jmNTsd7pDgfopfrjAHMaTnyswx", "AB3FQHskSYuWVw4M9EpGdxNzrAjBNiYGpbH4CVzLFene"
POOL_EARNING, POOL_CASH = "Eg3TuCXMUdBuAxHFy9FDGYw6R6ezGnRhZjpmi99dFhwA", "Fjsh31pnta2kiyZu9N1s81PAaxnfzERa6Kd19ydZ4ZEz"
DEXTER_EARNING = "DwzU59YuzvHWtktK82iHL7iGzYvC4D64QiGg5rcSrMxd"
CUSTOMER_PRINCIPAL = "B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H"
ACCOUNTS = {   # buyer: (earning custody, earning token account, cash custody, cash token account, principal)
    "customer":   ("9xvSwf8bYpyPkdKJyCnwprHTnriRqexqda41JuTwyMcZ", "E1aRqmsVmrzv76QK9Us4omKSzg2cBWKaik121ECmxeqk",
                   "3g5mZ2ntotzVpfDmijLknurndEX89cjTmJMgEumaHPMc", "2hfaqUkKA9cpEB2GQGzTbVE71iX47mjsQ6s19775TRuS",
                   "B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H"),
    "prime":      ("Dj6xSogk7jAKvueBnoFz4bU4s9Jhw72RSUirWARkQfaH", "2SrNxTMEuoER1QeoZAD2u8kskVxiyxjtCMqNXtikqRMM",
                   "8TEQycdsNGAH7p8NAo6AarvS7gNhDkxkEjDz8Bgakf4J", "8UAQKC7RQZsaHqrex85XzocLiJa3drwJWsYy5aypvepa",
                   "3MmRQYpGaN8UCW21jM46c3LXYTG1oaAMrUktp5vRqWRH"),
    "integrator": ("2h9PQsjJkSBc6Wi2jYhMFwhAzHUEiLiopxirvwkPPJfV", "6Cqg4hBvyEA7wXhbWd2PA7yX6YdPjXykENQmYeyovyDz",
                   "A4tsEAwpDuZCxv5BKrfRooBadPN52otgTuPhBbN1HurP", "F4nuLtukBaGteauEvMWVxZ6k9etRkoZfWh976vQZCkXy",
                   "EcvRv8BorTTJLJ7j7xqTvMyEHh2r7Q87ZLvQzbwXeRwk"),
}
ORDER_RECORDS = {
    "customer-to-prime": "D6WFppK7yWh9sTvHHBaGxvY3614JwmMZvNS4oHVxv5p9",
    "prime-to-supplier-a": "7wPEchMMmDnLPhX9GtTnzuxrarnbb1YxdgLFviYMayS8",
    "prime-to-supplier-b": "HDMtJTzxf7qS8fdj4dhnETLvG2M8A2UPWmwF181rvGAy",
    "prime-to-integrator": "Cn7xk6uA1C7EQc1Xyhocc9g92MJQLifrjVc6jrzcEU5m",
    "integrator-to-supplier-c": "4uspGj5V4BaTqAvomsT9588q8hL2WYtAUhqbjaQdvMyC",
    "integrator-to-supplier-d": "4NRJgeqkv2sxbxswh61oF3n45H6Wcz3VMpZjabfk7jLn",
}
PAYEES = {   # the seller's payout token account for each order
    "customer-to-prime": "5RveoRE4Uf8KwLW65PPMjXiJztJLwNQgrMUoN7CKnQ8g",
    "prime-to-supplier-a": "FeTQ3ZpTVMnW8tM2dpLySsDxnxDKgXdmXLWiaAo4zJrV",
    "prime-to-supplier-b": "85zbby1mTSnLwa6Qom2s4fkYfNNdpsYVU5o37PaGAtj1",
    "prime-to-integrator": "6GaMFjNyjPEujsY5be9uRkWnq8meZeiWNTAhsQqY6Gdy",
    "integrator-to-supplier-c": "DPrc5UdkSUfGxkbyVM7j2ksGXsG7o3MxkBGT4Wtb77zc",
    "integrator-to-supplier-d": "2MVx2LAtbaZZcW33RuiBgbqrBQr9PdrpuXTDUxdJRVNE",
}

# ================================ record layouts (account bytes, type tag first) ================================
FEED_TAG = bytes.fromhex("60b3454280814975")      # the published-value account; value i128 at 216
ORDER_TAG = bytes.fromhex("947b9c72b03df9b8")     # order record: token part, earned, seller's part, reserve at 1,481
CUSTODY_TAG = bytes.fromhex("f3c67994bc60c0d6")   # custody: counted 236, unused 244, payable 252, basis u128 504, locked 560
ORDER_BACKING_AT = 1_417 + 64
C_COUNTED, C_UNUSED, C_PAYABLE, C_BASIS, C_LOCKED = 236, 244, 252, 504, 560
PRINCIPAL_KIND, PRINCIPAL_GENERATION = 204, 273
ORDER_CUSTODY_AT = 1_417 + 32                     # order record: the earning custody that backs it (after the terms digest)
CUSTODY_PRINCIPAL_AT = 75                         # custody record: its principal
ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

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


def balance(state, key):
    d = raw(state, key)
    return struct.unpack_from("<Q", d, 64)[0] if len(d) >= 72 else 0


def moved(t, key):
    return balance(t["observed_after"], key) - balance(t["observed_before"], key)


def u64(state, key, at):
    return struct.unpack_from("<Q", raw(state, key), at)[0]


def custody(state, key):
    d = raw(state, key)
    assert d[:8] == CUSTODY_TAG, key
    return dict(counted=struct.unpack_from("<Q", d, C_COUNTED)[0], unused=struct.unpack_from("<Q", d, C_UNUSED)[0],
                payable=struct.unpack_from("<Q", d, C_PAYABLE)[0], basis=int.from_bytes(d[C_BASIS:C_BASIS + 16], "little"),
                locked=struct.unpack_from("<Q", d, C_LOCKED)[0])


def order(state, key):
    d = raw(state, key)
    if not d:
        return None
    assert d[:8] == ORDER_TAG, key
    return struct.unpack_from("<4Q", d, ORDER_BACKING_AT)   # token part, earned, seller's part, reserve


def published(t):
    values = {struct.unpack_from("<q", base64.b64decode(a["data"]), 216)[0] for a in t["observed_before"].values()
              if a and base64.b64decode(a["data"])[:8] == FEED_TAG}
    return values.pop() if len(values) == 1 else sorted(values)


def up(n, d):
    return -(-n // d)


def least_of(tokens):
    return up(up(tokens * RISEN, SCALE) * (10_000 - FLOOR_BPS), 10_000)


def logged_error(t):
    logs = (t["result"].get("meta") or {}).get("logs") or []
    named = [l.split("Error Code: ")[1].split(".")[0] for l in logs if "Error Code: " in l]
    return t["result"]["err"]["InstructionError"][1]["Custom"], (named[-1] if named else None)


def b58(text):
    n = 0
    for c in text:
        n = n * 58 + ALPHABET.index(c)
    return n.to_bytes(32, "big")


def cents(amount):
    """A cash amount in base units (an int or a Fraction) read as cents, rounded half up: $1,234.57."""
    whole = int(Fraction(amount) + Fraction(1, 2))
    return "$" + format(whole // 100, ",") + "." + "%02d" % (whole % 100)


def six(amount):
    """Base units read at the mints' six decimals, exactly: at least six places, more when the amount has a fraction of a
    base unit (gains in cash base units can end in a half)."""
    q = Fraction(amount) / 1_000_000
    places = 6
    while (q * 10 ** places).denominator != 1 and places < 12:
        places += 1
    n = q * 10 ** places
    whole = int(n)
    return f"{whole // 10 ** places}.{whole % 10 ** places:0{places}d}"


def tokens(n):
    return format(n // 100, ",") + "." + "%02d" % (n % 100)


def shown(label, mine, reported):
    flag = "" if mine == reported else f"   DIFFERS from the reported {reported}"
    print(f"        {label}: mine {mine}{flag}")


def setup_and_steps(tx):
    print("\n7a. Each buyer backs its own orders from its own tokens; the steps in the order they ran")
    for name, buyer, seller, amount, at, conv, coll, *_ in ORDERS:
        e_c, _, _, _, principal = ACCOUNTS[buyer]
        a = tx[at]["observed_after"]
        backing_custody = raw(a, ORDER_RECORDS[name])[ORDER_CUSTODY_AT:ORDER_CUSTODY_AT + 32]
        custody_owner = raw(a, e_c)[CUSTODY_PRINCIPAL_AT:CUSTODY_PRINCIPAL_AT + 32]
        check(f"{name}: backed by the buyer's own earning custody, whose principal is the buyer",
              (backing_custody == b58(e_c), custody_owner == b58(principal)), (True, True), at)
    rise = RISE_AT[0]
    for name, buyer, seller, amount, at, conv, coll, *_ in ORDERS:
        steps = [("commit", at, published(tx[at])), ("value published", rise, published(tx[rise])),
                 ("convert", conv, published(tx[conv])), ("collection", coll, published(tx[coll]))]
        check(f"{name}: " + " -> ".join(f"{s} tx {i} at {v}" for s, i, v in steps),
              ([i for _, i, _ in steps] == sorted(i for _, i, _ in steps), [v for _, _, v in steps]),
              (True, [ENTRY, RISEN, RISEN, RISEN]))


def where_the_gain_went(tx):
    print("\n7b. Where the gain went (base units; six decimals; read as cents)")
    rise = RISEN - ENTRY
    locked = sold = returned = 0
    gain_sold = gain_returned = Fraction(0)
    dexter_tokens, ten_percent = 0, Fraction(0)
    for name, buyer, seller, amount, at, conv, coll, lock, reserve, s, least, brought, share, released in ORDERS:
        e_c, e_t, *_ = ACCOUNTS[buyer]
        t = tx[conv]
        lock_seen = custody(t["observed_before"], e_c)["locked"] - custody(t["observed_after"], e_c)["locked"]
        sold_seen = moved(t, POOL_EARNING)
        share_seen = moved(t, DEXTER_EARNING)
        out_seen = -moved(t, e_t)
        back = lock_seen - sold_seen
        check(f"{name}: sold + returned = locked ({sold_seen} + {back} = {lock_seen})", (sold_seen + back, sold_seen, back),
              (lock, s, released), conv)
        g_s, g_r = Fraction(sold_seen * rise, SCALE), Fraction(back * rise, SCALE)
        tenth = g_s / 10                                     # 10% of the gain on the tokens sold, in cash base units
        rule = up(up(sold_seen, 10) * rise, RISEN)           # the program's rule: ceil(ceil(sold / 10) x rise / value)
        exact = tenth * SCALE / RISEN                        # that 10% in tokens at the value, unrounded
        check(f"{name}: Dexter's share = 10% of the gain on sold, in tokens at the value, rounded up once for the lock",
              (share_seen, rule, up(exact.numerator, exact.denominator)), (share, share, share), conv)
        print(f"        {name}: gain on sold {float(g_s):.2f} base units ({six(g_s)} at six decimals) / {cents(g_s)}; 10% = {float(tenth):.2f} / {cents(tenth)} = {float(exact):.4f} tokens;"
              f" taken {share_seen} ({cents(Fraction(share_seen * RISEN, SCALE))}); gain on returned {float(g_r):.2f} ({six(g_r)}) / {cents(g_r)};"
              f" returned before the share {back}, after it {back - share_seen}; out of the owner's account {out_seen} = sold + share")
        check(f"{name}: the share comes out of the owner's own tokens, not out of the lock (reserve {reserve}): tokens out = sold + share",
              out_seen, sold_seen + share_seen, conv)
        locked += lock_seen; sold += sold_seen; returned += back
        gain_sold += g_s; gain_returned += g_r; dexter_tokens += share_seen; ten_percent += tenth
    gain = Fraction(locked * rise, SCALE)
    check("totals: sold + returned = locked", (sold, returned, sold + returned), (SOLD_TOTAL, RETURNED_TOTAL, LOCKED_TOTAL))
    check("totals: gain on sold + gain on returned = gain on the locked tokens",
          (str(gain_sold), str(gain_returned), str(gain_sold + gain_returned), str(gain)),
          (str(GAIN_SOLD), str(GAIN_RETURNED), str(GAIN_TOTAL), str(GAIN_TOTAL)))
    orders = sum(o[3] for o in ORDERS)
    pool_paid = sum(-moved(tx[o[5]], POOL_CASH) for o in ORDERS)
    leasts = sum(least_of(moved(tx[o[5]], POOL_EARNING)) for o in ORDERS)
    dexter_worth = Fraction(dexter_tokens * RISEN, SCALE)
    keep = gain_sold - dexter_worth
    check("totals: the six orders; what the pool paid; the six leasts (from the tokens sold); kept by the owners of the gain on sold",
          (orders, pool_paid, leasts, str(keep)), (ORDERS_TOTAL, POOL_PAID_TOTAL, LEASTS_TOTAL, str(OWNERS_KEEP)))
    check("Dexter took above an exact 10% of the gain on sold (cash base units)", str(dexter_worth - ten_percent), str(DEXTER_ABOVE_EXACT))
    shown("the six orders", cents(orders), REPORTED["orders"])
    shown("the pool paid in all", cents(pool_paid), REPORTED["pool_paid"])
    shown("the six leasts", cents(leasts), REPORTED["leasts"])
    shown("the owners keep of the gain on sold", cents(keep), REPORTED["owners_keep"])
    print(f"          exact: {float(keep):.2f} cash base units")
    shown("locked tokens", tokens(locked), REPORTED["locked"])
    print(f"          exact: {locked} base units = {six(locked)} at six decimals")
    shown("their gain, $1.10 to $1.15", cents(gain), REPORTED["gain"])
    print(f"          exact: {six(gain)} at six decimals; {float(gain):.2f} cash base units")
    shown("tokens sold", tokens(sold), REPORTED["sold"])
    print(f"          exact: {sold} base units = {six(sold)} at six decimals")
    shown("gain on the tokens sold", cents(gain_sold), REPORTED["gain_sold"])
    print(f"          exact: {six(gain_sold)} at six decimals; {float(gain_sold):.2f} cash base units")
    shown("10% of the gain on sold, exactly ($90.98 less the reported 2.69 cents)", cents(ten_percent), REPORTED["ten_percent"])
    print(f"          exact: {float(ten_percent):.2f} cash base units; Dexter took {dexter_tokens} tokens = "
          f"{cents(Fraction(dexter_tokens * RISEN, SCALE))} ({float(Fraction(dexter_tokens * RISEN, SCALE)):.2f}): the per-lock rounding up adds "
          f"{float(Fraction(dexter_tokens * RISEN, SCALE) - ten_percent):.2f} cash base units")
    shown("Dexter took (worth at $1.15)", cents(Fraction(dexter_tokens * RISEN, SCALE)), REPORTED["dexter"])
    shown("tokens returned to their owners (before Dexter's share)", tokens(returned), REPORTED["returned"])
    print(f"          after Dexter's share, which comes out of the owners' free tokens: {tokens(returned - dexter_tokens)}")
    shown("gain on the tokens returned", cents(gain_returned), REPORTED["gain_returned"])
    print(f"          exact: {six(gain_returned)} at six decimals; {float(gain_returned):.2f} cash base units")
    print("        Dexter's tokens are counted in neither 'sold' nor 'returned': they are taken from the owner's free tokens at the convert,"
          " beside the sale; 'returned' is the lock less what was sold, before the share.")


def published_value_writes(trace, tx):
    print("\n7c. Declared published-value writes")
    writes = trace.get("published_value_writes")
    if writes is None:
        print("        not declared at this commit")
        check("the trace declares no published-value writes", None, PUBLISHED_VALUE_WRITES)
        return
    names = [t["name"] for t in tx]
    declared = []
    for w in writes:
        at = names.index(w["declared_under"]) if w["declared_under"] in names else None
        declared.append((at, w["value"]))
        t = tx[at]
        memo = [bytes.fromhex(i["data_hex"]).decode() for i in t["instructions"]]
        feed, second = raw(t["observed_before"], w["feed"]), raw(t["observed_before"], w["second_account"])
        check(f"write {w['write']}: declared by the memo transaction right after it, whose memo is the declaration",
              (memo, t["expected"]), ([w["declared_under"]], "success"), at)
        check(f"write {w['write']}: the feed account then reads the declared value and time; the second account holds the same bytes; "
              f"the owner is the declared one",
              (struct.unpack_from("<q", feed, 216)[0], struct.unpack_from("<I", feed, 208)[0], feed == second,
               t["observed_before"][w["feed"]]["owner"]), (w["value"], w["at"], True, w["owner"]), at)
        check(f"write {w['write']}: listed among the trace's harness writes with both accounts",
              trace.get("harness_writes", {}).get(w["declared_under"]), [w["feed"], w["second_account"]], at)
    feeds = {w["feed"] for w in writes}
    seen, changes = {}, []
    for i, t in enumerate(tx):
        for key in feeds:
            before = raw(t["observed_before"], key)
            if before and before != seen.get(key):
                changes.append(i)
            after = raw(t["observed_after"], key)
            if after:
                seen[key] = after
    check("every change of the published-value account's bytes falls at a declared write (none undeclared)",
          sorted(set(changes)), sorted(at for at, _ in declared))
    check("the declared writes (memo transaction, value)", declared, PUBLISHED_VALUE_WRITES)
    check("declared harness writes in the trace", len(trace.get("harness_writes", {})), DECLARED_WRITES)


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    print("1. Checksums")
    with open(os.path.join(folder, "SHA256SUMS")) as f:
        for line in f:
            digest, name = line.split()
            path = os.path.join(folder, name)
            check(name, hashlib.sha256(open(path, "rb").read()).hexdigest() if os.path.exists(path) else "missing", digest)
    with lzma.open(os.path.join(folder, TRACE), "rt") as f:
        trace = json.load(f)
    tx = trace["transactions"]

    print("\n2. Mints, owners and entry (six decimals; integers of base units)")
    for mint in (EARNING_MINT, CASH_MINT):
        d = next(raw(t["observed_after"], mint) for t in tx if raw(t["observed_after"], mint))
        check(f"mint {mint[:8]}: decimals", d[44], 6)
    for buyer, b in BUYERS.items():
        e_c, e_t, c_c, c_t, principal = ACCOUNTS[buyer]
        t = tx[b["counted_at"]]
        c = custody(t["observed_after"], e_c)
        check(f"{buyer}: tokens counted, published value, basis / tokens (its entry)",
              (c["counted"], published(t), Fraction(c["basis"], c["counted"])), (b["tokens_in"], ENTRY, ENTRY), b["counted_at"])
        check(f"{buyer}: owner kind at the end (1 passkey, 255 native key)", raw(tx[-1]["observed_after"], principal)[PRINCIPAL_KIND],
              b["owner_kind"])
    t = tx[PASSKEY_CHANGE]
    check("the customer's owner moves from a native key to a passkey, generation 1 -> 2",
          tuple((raw(t[s], CUSTOMER_PRINCIPAL)[PRINCIPAL_KIND], struct.unpack_from("<Q", raw(t[s], CUSTOMER_PRINCIPAL), PRINCIPAL_GENERATION)[0])
                for s in ("observed_before", "observed_after")), ((255, 1), (1, 2)), PASSKEY_CHANGE)

    print("\n3. Each order: the lock at commit (value at commit; dollars set aside)")
    for name, buyer, seller, amount, at, *_rest in ORDERS:
        lock, reserve = _rest[2], _rest[3]
        e_c, _, c_c, _, _ = ACCOUNTS[buyer]
        t = tx[at]
        e0, e1 = custody(t["observed_before"], e_c), custody(t["observed_after"], e_c)
        c0, c1 = custody(t["observed_before"], c_c), custody(t["observed_after"], c_c)
        check(f"{name}: order record created (token part, earned, seller's part, reserve)",
              (order(t["observed_before"], ORDER_RECORDS[name]), order(t["observed_after"], ORDER_RECORDS[name])),
              (None, (amount, 0, lock, reserve)), at)
        check(f"{name}: the owner of the lock is the buyer itself; its earning custody locks the lock; no token moves",
              (e1["locked"] - e0["locked"], e1["counted"] - e0["counted"]), (lock + reserve, 0), at)
        check(f"{name}: dollars set aside in the buyer's cash custody (unused, payable)", (c1["unused"] - c0["unused"],
              c1["payable"] - c0["payable"]), (0, 0), at)
        check(f"{name}: published value at commit; the lock's worth then (cash base units, exact)",
              (published(t), str(Fraction(lock * ENTRY, SCALE))), (ENTRY, str(Fraction(lock * ENTRY, SCALE))), at)
        check(f"{name}: the lock is the fewest tokens covering the order at 4% under the value",
              (lock * ENTRY * 9_600 >= amount * SCALE * 10_000, (lock - 1) * ENTRY * 9_600 < amount * SCALE * 10_000), (True, True))

    print("\n4. All six open at once, and what they earned while they waited")
    first, last = ALL_OPEN
    totals = {}
    for i in range(first, last):
        for buyer in BUYERS:
            a = tx[i]["observed_after"]
            if raw(a, ACCOUNTS[buyer][0]):
                totals.setdefault(buyer, set()).add(custody(a, ACCOUNTS[buyer][0])["locked"])
    locks = {b: sum(o[7] for o in ORDERS if o[1] == b) for b in BUYERS}
    check(f"each buyer's locked total, unchanged from tx {first} to tx {last - 1}", {b: sorted(v) for b, v in totals.items()},
          {b: [locks[b]] for b in BUYERS})
    check("locked across the six", sum(locks.values()), LOCKED_TOTAL)
    check("their worth at the entry value (cash base units)", str(Fraction(sum(locks.values()) * ENTRY, SCALE)), str(LOCKED_WORTH_AT_ENTRY))
    check("the published value while all six wait", [published(tx[i]) for i in RISE_AT], [RISEN] * len(RISE_AT), RISE_AT[0])
    check(f"first convert after the rise (tx {last})", (last > RISE_AT[1], published(tx[last])), (True, RISEN), last)
    earned = sum(Fraction(o[7] * (RISEN - ENTRY), SCALE) for o in ORDERS)
    check("earned while waiting = sum of locks x (value at convert - value at commit) / 10^6 (cash base units)", str(earned),
          str(EARNED_WHILE_WAITING))
    print("\n5. Each convert and collection: nothing lost")
    for name, buyer, seller, amount, at, conv, coll, lock, reserve, sold, least, brought, share, released in ORDERS:
        e_c, e_t, c_c, c_t, _ = ACCOUNTS[buyer]
        t = tx[conv]
        out_owner, into_pool, to_dexter = -moved(t, e_t), moved(t, POOL_EARNING), moved(t, DEXTER_EARNING)
        cash_in, pool_cash_out = moved(t, c_t), -moved(t, POOL_CASH)
        e0, e1 = custody(t["observed_before"], e_c), custody(t["observed_after"], e_c)
        print(f"-- {name}")
        check("published value at the convert", published(t), RISEN, conv)
        check("tokens sold (into the pool's vault), Dexter's share, out of the owner's account",
              (into_pool, to_dexter, out_owner), (sold, share, sold + share), conv)
        check("tokens out of the owner = Dexter's share + what the pool took in", out_owner, to_dexter + into_pool, conv)
        logs = (t["result"].get("meta") or {}).get("logs") or t["result"].get("logs") or []
        check("one trade through the pool (Whirlpool swaps in the convert)", sum("Instruction: SwapV2" in l or "Instruction: Swap" == l.split("Program log: ")[-1] for l in logs), 1, conv)
        check("dollars brought: out of the pool's dollar vault = into the owner's dollar account", (pool_cash_out, cash_in),
              (brought, brought), conv)
        check("at least the least: ceil(ceil(sold x value) x 98%), the 2% floor's worth", (least_of(sold), brought >= least),
              (least, True), conv)
        took = Fraction(sold * RISEN, SCALE) - brought
        print(f"        the pool's fee and its own price impact: the tokens' worth at the value {float(Fraction(sold * RISEN, SCALE)):.2f}"
              f" - dollars brought {brought} = {float(took):.2f} cash base units ({float(took / Fraction(sold * RISEN, SCALE)) * 100:.3f}%)")
        check("the lock falls to zero; released back to the owner = lock - sold; the owner nets released - share",
              (e0["locked"] - e1["locked"], e0["locked"] - e1["locked"] - sold, released - share), (lock, released, released - share), conv)
        check("Dexter's share = 10% of the gain on the tokens sold, in tokens at the value, rounded up (entry 1.10)",
              up(up(sold, 10) * (RISEN - ENTRY), RISEN), share)
        check("the order's record after the convert (token part, earned, seller's part, reserve)",
              order(t["observed_after"], ORDER_RECORDS[name]), (0, 0, 0, 0), conv)
        c = tx[coll]
        check("collection: the seller's payout account rises by exactly the order", moved(c, PAYEES[name]), amount, coll)
        check("collection: the same dollars leave the buyer's dollar account", -moved(c, c_t), amount, coll)
        check("the seller's dollars came out of the pool's dollar vault through the buyer's account; the rest stays the buyer's",
              (amount <= pool_cash_out, pool_cash_out - amount), (True, brought - amount))

    print("\n6. The chain: sellers that are also buyers")
    for buyer in ("prime", "integrator"):
        sold_to = [o for o in ORDERS if o[2] == buyer][0]
        pays = [o for o in ORDERS if o[1] == buyer]
        check(f"the {buyer} is paid (tx {sold_to[6]}) before its own converts and collections (from tx {min(o[5] for o in pays)})",
              sold_to[6] < min(o[5] for o in pays), True)
        check(f"the {buyer}'s payout account is not its wallet's dollar account (its orders do not spend what it was paid)",
              PAYEES[sold_to[0]] != ACCOUNTS[buyer][3], True)

    print("\n7. Each custody's own check after every story transaction; each owner's withdrawal at the edge; the end")
    checked = 0
    for i in range(STORY[0], STORY[1] + 1):
        a = tx[i]["observed_after"]
        for buyer in BUYERS:
            e_c, e_t, c_c, c_t, _ = ACCOUNTS[buyer]
            for cust, tok in ((e_c, e_t), (c_c, c_t)):
                c = custody(a, cust)
                if not (balance(a, tok) >= c["counted"] >= c["unused"] + c["payable"] + c["locked"]):
                    check(f"tx {i} {buyer} custody {cust[:8]} holds what it counts and protects", False, True, i)
                checked += 1
    check(f"custody checks from tx {STORY[0]} to {STORY[1]} ({STORY[1] - STORY[0] + 1} transactions x 6 custodies)", checked,
          6 * (STORY[1] - STORY[0] + 1))
    for buyer, b in BUYERS.items():
        e_c, e_t, c_c, c_t, _ = ACCOUNTS[buyer]
        r, w = tx[b["refused_at"]], tx[b["withdrawn_at"]]
        check(f"{buyer}: one unit past its free tokens refused; its free tokens leave; nothing locked moves",
              (r["expected"], logged_error(r), -moved(w, e_t), custody(w["observed_after"], e_c)["locked"]),
              ("reject", (6033, "FundingCashShortfall"), b["free"], locks[buyer]), b["withdrawn_at"])
        end = tx[-1]["observed_after"]
        c, k = custody(end, e_c), custody(end, c_c)
        check(f"{buyer}: at the end, tokens held, locked, entry; dollars held",
              (c["counted"], balance(end, e_t), c["locked"], Fraction(c["basis"], c["counted"]), k["counted"]),
              (b["tokens_after"], b["tokens_after"], 0, ENTRY, b["cash_after"]))
        mine = [o for o in ORDERS if o[1] == buyer]
        check(f"{buyer}: tokens after = in - withdrawn + deposit - sold - shares", b["tokens_in"] - b["free"] + b["deposit"]
              - sum(o[9] + o[12] for o in mine), b["tokens_after"])
        check(f"{buyer}: dollars after = before + what the sales brought - what the sellers were paid",
              b["cash_before"] + sum(o[11] - o[3] for o in mine), b["cash_after"])
    check("Dexter's earning account at the end", balance(tx[-1]["observed_after"], DEXTER_EARNING), DEXTER_TOTAL)
    check("Dexter's total = the six shares; worth at the value (cash base units)",
          (sum(o[12] for o in ORDERS), str(Fraction(DEXTER_TOTAL * RISEN, SCALE))), (DEXTER_TOTAL, str(DEXTER_WORTH)))

    setup_and_steps(tx)
    where_the_gain_went(tx)
    published_value_writes(trace, tx)

    print("\n8. Declared writes, counts and refusals")
    refused = [t for t in tx if t["expected"] == "reject"]
    check("transactions, accepted, refused, assertions", (len(tx), len(tx) - len(refused), len(refused), len(trace["assertions"])), COUNTS)
    check("every transaction as expected and every assertion passed",
          all(t["passed"] for t in tx) and all(a["passed"] for a in trace["assertions"]), True)
    tally = Counter("%d %s" % logged_error(t) for t in refused)
    for key in sorted(set(tally) | set(REFUSALS)):
        check(f"refusals, error {key}", tally[key], REFUSALS.get(key, 0))

    print(f"\n{'ALL FIGURES MATCH' if not failures else str(failures) + ' FIGURE(S) DIFFER'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
