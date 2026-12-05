#!/usr/bin/env python3
"""Check the productive-backing record from its published traces, with the Python standard library only.

    python3 check_worked_case.py [FOLDER]

FOLDER holds the published files (default: this file's folder). The worked case is backing-worked-trace.json.xz: a
fresh owner whose every earning token came in at 1.10, and at each published value a fresh $1,000 order ($400 in
dollars, $600 in earning tokens at a 4% cushion) committed at a published 1.15. Every amount is an integer of the
mints' base units (six decimals: 1,000,000 = $1.000000 or 1.000000 token); values are millionths.

0. CHECKSUMS: every file named in SHA256SUMS.
1. FIGURES AGAINST BALANCES: each reported figure recomputed from the token-account balances read before and after
   each transaction (the owner's earning token and dollar accounts, the pool's two vaults, Dexter's earning token
   account, the seller's dollar account), with the order's lock read from its record; then, printed separately, the
   convert's own event as a second cross-check.
2. SIX DECIMALS: both mints have 6 decimals (read from the mint accounts); every reported figure, printed to six
   places from the integers, equals the reported text; nothing is rounded to hundredths.
3. NOTHING LOST, per case, to the unit:
   (a) tokens out of the owner's account = tokens into Dexter's account + tokens into the pool's token vault;
   (b) tokens into the pool's token vault = tokens into the curve + the pool's fee, where the fee is
       ceil(sold x fee rate / 1,000,000) at the fee rate read from the pool account, and the fee is exactly the rise in
       the pool's protocol fee owed plus the liquidity providers' fee, which is exactly what the pool's fee growth
       rose by ((LP fee << 64) // liquidity);
   (c) dollars out of the pool's dollar vault = liquidity x (sqrt price before - sqrt price after) >> 64, the pool's
       own arithmetic on its recorded state, with the sqrt price after exactly the one the curve gives for the
       tokens into the curve, and the liquidity unchanged;
   (d) dollars out of the pool's dollar vault = dollars into the owner's dollar account at the convert;
   (e) dollars into the seller's account over the collection(s) = dollars that left the owner's dollar account
       between before the convert and after the last collection + dollars out of the pool's dollar vault.
4. DECLARED WRITES: the trace's `published_value_writes` has the expected count; each declared write is followed at
   once by its memo transaction (same text, logged by the memo program); the feed account and its impostor read in
   that transaction and every one up to the next write carry exactly the declared value and time; and the published
   value never changes between transactions, or inside one, without a declared write.
5. The owner's entry, exactly 1.100000, from the earning custody record.
6. Earning while it waits: the order paid at 1.20 against the one paid at 1.15.
7. The protective trigger: the refusal one millionth above it, and where the pool stood at the sale.
8. Counts (transactions, accepted, refused, assertions) and refusals by error, for every trace.
9. CARRY (carry-trace.json.xz, the idle-dollar carry suite, amounts in base units read as cents and hundredths of a
   token): one accepted move of idle dollars into the earning token and one move back, each recomputed from the
   token-account balances, closed to the unit through the pool (its fee split and its curve), and cross-checked
   against the program's CarryMoved event; then the first refusal of each kind, with its index, its error and the
   token balances it observed left unchanged.

Every figure is compared with the constants below; the exit status is 1 if any check fails.
"""
import base64, hashlib, json, lzma, os, struct, sys
from collections import Counter

# ---- expected figures (base units, six decimals) ----
ORDER = 1_000_000_000            # $1,000.000000
TOKEN_PART = 600_000_000         # $600.000000 of the order backed by tokens
LOCK = (543_478_261, 2_362_949)  # seller's part, reserve: 600 / (1.15 x 0.96) rounded up, and 10% of the gain on it
COMMITTED_AT = 1_150_000
ENTRY = 1_100_000
FLOOR_BPS = 200
DECIMALS = 6
# (label, commit, convert, {collection: seller's rise}, published value, regime (0 floor, 1 line, 2 loss),
#  tokens sold, least, brought, Dexter's share in tokens, Dexter's share in dollars, tokens back to the owner,
#  dollars beyond $600, the owner's other dollars, pool price before the convert)
ROWS = [
    ("1.200000", 100, 104, {105: 1_000_000_000}, 1_200_000, 0,
     510_204_082, 600_000_002, 610_238_143, 4_251_701, 5_102_041, 33_274_179, 10_238_143, 0, 1_199_999),
    ("1.150000", 112, 115, {116: 1_000_000_000}, 1_150_000, 0,
     532_386_868, 600_000_002, 610_234_487, 2_314_726, 2_661_934, 11_139_616, 10_234_487, 0, 1_150_000),
    ("1.120000", 127, 131, {132: 1_000_000_000}, 1_120_000, 1,
     543_478_261, 600_000_000, 606_696_065, 970_497, 1_086_956, 1_392_452, 6_696_065, 0, 1_120_000),
    ("1.113464, the 85 bps protective trigger", 139, 145, {147: 400_000_000, 148: 600_000_000}, 1_113_464, 1,
     543_478_261, 600_000_000, 603_156_782, 657_174, 731_739, 1_705_775, 3_156_782, 0, 1_113_466),
    ("1.050000, the loss order", 155, 159, {160: 1_000_000_000}, 1_050_000, 2,
     545_841_210, 561_670_606, 571_256_817, 0, 0, 0, 0, 28_743_183, 1_050_004),
]
# The reported figures as text, to compare the six-place printing with (section 2).
REPORTED = {
    104: ("510.204082", "600.000002", "610.238143", "4.251701", "5.102041", "33.274179", "10.238143", "0.000000"),
    115: ("532.386868", "600.000002", "610.234487", "2.314726", "2.661934", "11.139616", "10.234487", "0.000000"),
    131: ("543.478261", "600.000000", "606.696065", "0.970497", "1.086956", "1.392452", "6.696065", "0.000000"),
    145: ("543.478261", "600.000000", "603.156782", "0.657174", "0.731739", "1.705775", "3.156782", "0.000000"),
    159: ("545.841210", "561.670606", "571.256817", "0.000000", "0.000000", "0.000000", "0.000000", "28.743183"),
}
SELLER_REPORTED = "1000.000000"
ENTRY_AT = [85, 100, 104, 112, 115, 121, 127, 131, 139, 145, 155, 159]   # custody record read after each
# Earning while it waits: (paid at 1.20, paid at 1.15, tokens back in each, net to the owner's free tokens in each,
#  the net difference, the lock's value at the commit and at the 1.20 convert, rounded down)
WAITING = (104, 115, 33_274_179, 11_139_616, 31_385_427, 11_139_616, 20_245_811, 627_717_391, 655_009_452)
TRIGGER = (143, 1_113_465, "7360 BackingConvertNotDue", 85)   # refused convert, its published value, error, bps
WRITES = 21                       # declared published-value writes
COUNTS = {                        # transactions, accepted, refused, assertions
    "backing-worked": (163, 162, 1, 276),
    "backing-loss-pieces": (145, 144, 1, 214),
    "backing-carry": (758, 702, 56, 2_733),
    "backing-trigger": (254, 240, 14, 471),
    "backing-paths": (125, 115, 10, 395),
    "backing-repayment": (131, 121, 10, 314),
    "backing-free-under-share": (118, 118, 0, 166),
    "carry": (482, 367, 115, 1_084),
}
JUP = "6001 (no name logged; program JUP6LkbZbjS1jKKwapdHNy74zcZ3tLUZoi5QNyVTaV4)"
REFUSALS = {
    "backing-worked": {"7360 BackingConvertNotDue": 1},
    "backing-loss-pieces": {"6033 FundingCashShortfall": 1},
    "backing-carry": {
        "6001 OwnerAuthority": 2, JUP: 2, "6023 WalletEnvelope": 2, "6024 FundingCustody": 1, "6030 FundingAction": 1,
        "6031 FundingTerms": 2, "6033 FundingCashShortfall": 6, "7100 CarryEntryInvalid": 1, "7101 CarryFeed": 5,
        "7103 CarryCustody": 1, "7107 CarryTooSoon": 1, "7110 CarryTerms": 2, "7112 CarryNothingHeld": 2,
        "7115 BackingSplit": 2, "7116 BackingTerms": 2, "7117 BackingCushion": 1, "7118 BackingCustody": 3,
        "7119 BackingUnmarked": 1, "7120 BackingCarryOff": 2, "7121 BackingShort": 1, "7122 BackingLender": 2,
        "7123 BackingTokenPart": 4, "7125 BackingCushionAboveOwner": 3, "7360 BackingConvertNotDue": 2,
        "7361 BackingInKind": 1, "7363 BackingLenderShare": 1, "7364 BackingLenderCushion": 1,
        "7365 BackingFloorUnderCost": 2},
    "backing-trigger": {
        JUP: 3, "7100 CarryEntryInvalid": 2, "7360 BackingConvertNotDue": 4, "7366 BackingTriggerUnderCost": 2,
        "7368 EarningPoolPair": 3},
    "backing-paths": {
        "6011 PerOperationLimit": 1, "6042 PasskeyDeployment": 2, "6049 PasskeyEnvelope": 2, "6051 TermsRequired": 1,
        "6053 TermsNotPermitted": 1, "7118 BackingCustody": 3},
    "backing-repayment": {
        "2015 ConstraintTokenOwner": 2, "3010 AccountNotSigner": 1, "6030 FundingAction": 2,
        "6033 FundingCashShortfall": 5},
    "backing-free-under-share": {},
    "carry": {
        "6001 OwnerAuthority": 6, "6020 WalletGeneration": 6, "6023 FundingOwner": 1, "6024 FundingCustody": 6,
        "6030 FundingAction": 2, "6040 FundingAdmission": 1, "7100 CarryEntryInvalid": 10, "7101 CarryFeed": 19,
        "7102 CarryAmount": 9, "7103 CarryCustody": 15, "7104 CarrySwapPath": 4, "7105 CarryOff": 3,
        "7106 CarryNotDue": 3, "7107 CarryTooSoon": 6, "7108 CarryBelowFloor": 4, "7109 CarryRoute": 2,
        "7110 CarryTerms": 3, "7112 CarryNothingHeld": 4, "7114 CarryNeedsOwner": 8, "7124 CarryTermsInUse": 3},
}
# The carry suite's two moves: (transaction, kind (1 into the earning token, 2 back), published value,
#  owner's dollars change, owner's tokens change, the pool's dollar vault change, the pool's token vault change,
#  Dexter's share struck, whether it is held in the custody, the custody's share held after)
CARRY_MOVES = [
    (85, 1, 1_000_000, -250_000, 248_630, 250_000, -248_630, 0, False, 0),
    (98, 2, 1_010_000, 249_124, -247_525, -249_124, 247_525, 237, True, 237),
]
# The first refusal of each kind in the carry suite: error -> transaction index.
CARRY_FIRST_REFUSALS = {
    "7110 CarryTerms": 78, "7107 CarryTooSoon": 86, "7102 CarryAmount": 87, "7101 CarryFeed": 88,
    "7109 CarryRoute": 92, "7108 CarryBelowFloor": 93, "7106 CarryNotDue": 96, "7112 CarryNothingHeld": 99,
    "7105 CarryOff": 107, "7104 CarrySwapPath": 113, "6024 FundingCustody": 121, "7114 CarryNeedsOwner": 124,
    "7103 CarryCustody": 165, "6040 FundingAdmission": 229, "6001 OwnerAuthority": 232, "6020 WalletGeneration": 236,
    "6030 FundingAction": 240, "7100 CarryEntryInvalid": 284, "7124 CarryTermsInUse": 433, "6023 FundingOwner": 441,
}
CARRY_MOVED = bytes.fromhex("7db3848b9a9d8896")      # CarryMoved
CARRY_MOVED_LAYOUT = "<32sB32s32s32sQQQQ?QQ"
CARRY_MOVED_FIELDS = ("operation", "kind", "principal", "cash_custody", "earning_custody", "cash", "tokens", "value",
                      "share", "share_held", "cash_accounted", "earning_accounted")

# ---- the accounts read, as the trace names them ----
OWNER_DOLLARS = "2hfaqUkKA9cpEB2GQGzTbVE71iX47mjsQ6s19775TRuS"     # the owner's dollar (cash custody) token account
OWNER_TOKENS = "E1aRqmsVmrzv76QK9Us4omKSzg2cBWKaik121ECmxeqk"     # the owner's earning token account
EARNING_CUSTODY = "9xvSwf8bYpyPkdKJyCnwprHTnriRqexqda41JuTwyMcZ"  # the owner's earning custody record
DEXTER_TOKENS = "DwzU59YuzvHWtktK82iHL7iGzYvC4D64QiGg5rcSrMxd"    # Dexter's earning token account
POOL = "GPwbPpwBr8Du2Q2MmK5paHJbAhn2NmquDExNq2gmnqYR"             # the pinned Whirlpool (earning token A / dollar B)
POOL_TOKENS = "Eg3TuCXMUdBuAxHFy9FDGYw6R6ezGnRhZjpmi99dFhwA"      # its earning token vault (A)
POOL_DOLLARS = "Fjsh31pnta2kiyZu9N1s81PAaxnfzERa6Kd19ydZ4ZEz"     # its dollar vault (B)
SELLER_DOLLARS = "pZQ3qDdXgJ2bHDhJGurFTc4FYfPiqaRNDLYUC6xCcgv"    # the seller's dollar account
MINTS = {"earning token": "9LjUznpnTAuvJg2UC2jmNTsd7pDgfopfrjAHMaTnyswx",
         "dollar": "AB3FQHskSYuWVw4M9EpGdxNzrAjBNiYGpbH4CVzLFene"}
FEED = "ENTjyrpj3AY5JhfKpkXS4KmSMpT5f6mBFNbFGeRzHXU5"
IMPOSTOR = "FJkZcds12WHBZ8khKZ9tneRA2jsv4hQGSVW5rjs7PAn2"
MEMO = "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr"
ORDER_TAG = bytes.fromhex("947b9c72b03df9b8")        # an order record's first 8 bytes
BACKING_AT = 1_423                                   # token part, earned, seller's part, reserve (4 x u64)
CUSTODY_TAG = bytes.fromhex("f3c67994bc60c0d6")
COUNTED_AT, BASIS_AT, HELD_AT, OWED_AT = 236, 496, 520, 561
EVENT_TAG = bytes.fromhex("e445a52e51cb9a1d")
CONVERTED = bytes.fromhex("9fee6efec1c6b005")        # TokensConverted
CONVERTED_LAYOUT = "<32sI32sBQHQQBQQQQQQQQQQ?Q"
CONVERTED_FIELDS = ("tab", "step", "step_id", "trigger", "value", "floor_bps", "earned", "unused", "regime",
                    "tokens_from_lock", "tokens_from_free", "cash", "converted_earned", "converted_unused",
                    "from_free_dollars", "extra", "short", "share", "owed_to_dexter", "share_held", "released")

failures = Counter()
section = ["0"]


def check(label, actual, expected, index=None):
    ok = actual == expected
    failures[section[0]] += not ok
    where = f"tx {index:>3}  " if index is not None else "        "
    print(f"{'ok  ' if ok else 'FAIL'} {where}{label}: {actual}" + ("" if ok else f" (expected {expected})"))


def six(n):
    return ("-" if n < 0 else "") + "%d.%06d" % divmod(abs(n), 10 ** 6)


def raw(account):
    return base64.b64decode(account["data"]) if account else b""


def key(state, prefix):
    found = [k for k in state if k.startswith(prefix)]
    return found[0] if len(found) == 1 else None


def amount(state, prefix):
    data = raw(state.get(key(state, prefix)))
    return struct.unpack_from("<Q", data, 64)[0] if len(data) >= 72 else 0


def moved(tx, prefix):
    return amount(tx["observed_after"], prefix) - amount(tx["observed_before"], prefix)


def feed(state, name=FEED):
    data = raw(state.get(name))
    if not data:
        return None
    return struct.unpack_from("<q", data, 216)[0], struct.unpack_from("<I", data, 208)[0]


def pool(state):
    d = raw(state.get(POOL))
    g = lambda a, b: int.from_bytes(d[a:b], "little")
    return dict(fee_rate=g(45, 47), protocol_rate=g(47, 49), liquidity=g(49, 65), sqrt=g(65, 81),
                protocol_owed_a=g(85, 93), protocol_owed_b=g(93, 101), growth_a=g(165, 181), growth_b=g(245, 261))


def price(p):
    return p["sqrt"] * p["sqrt"] * 10 ** 6 >> 128


def order_lock(tx):
    for k, before in tx["observed_before"].items():
        data, after = raw(before), raw(tx["observed_after"].get(k))
        if data[:8] == ORDER_TAG and len(data) >= BACKING_AT + 32 and data != after:
            part, _, seller, reserve = struct.unpack_from("<4Q", data, BACKING_AT)
            if part:
                return part, seller, reserve
    return None


def entry_after(tx):
    data = raw(tx["observed_after"].get(EARNING_CUSTODY))
    assert data[:8] == CUSTODY_TAG
    counted, = struct.unpack_from("<Q", data, COUNTED_AT)
    basis = int.from_bytes(data[BASIS_AT:BASIS_AT + 16], "little")
    owner = counted - struct.unpack_from("<Q", data, HELD_AT)[0] - struct.unpack_from("<Q", data, OWED_AT)[0]
    return basis, owner, divmod(basis, owner)


def converted_event(tx):
    for group in tx["result"].get("inner_instructions") or []:
        for inner in group:
            data = bytes(inner["instruction"]["data"][1:])
            if data[:8] == EVENT_TAG and data[8:16] == CONVERTED:
                return dict(zip(CONVERTED_FIELDS, struct.unpack_from(CONVERTED_LAYOUT, data, 16)))
    return None


def least_of(regime, sold, value):
    """The sale's least: at the order's line the $600 token part; otherwise the floor's worth of the tokens sold,
    ceil(ceil(sold x value) x (10,000 - floor) / 10,000)."""
    if regime == 1:
        return TOKEN_PART
    worth = -(-sold * value // 10 ** 6)
    return -(-worth * (10_000 - FLOOR_BPS) // 10_000)


def carry_moved(tx):
    for group in tx["result"].get("inner_instructions") or []:
        for inner in group:
            data = bytes(inner["instruction"]["data"][1:])
            if data[:8] == EVENT_TAG and data[8:16] == CARRY_MOVED:
                return dict(zip(CARRY_MOVED_FIELDS, struct.unpack_from(CARRY_MOVED_LAYOUT, data, 16)))
    return None


def token_balances(state):
    """Every SPL token account in an observed state: address -> amount."""
    out = {}
    for k, a in state.items():
        data = raw(a)
        if a and a.get("owner") == "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA" and len(data) == 165:
            out[k] = struct.unpack_from("<Q", data, 64)[0]
    return out


def carry_section(trace):
    tx = trace["transactions"]
    for (at, kind, value, owner_dollars, owner_tokens, pool_dollars, pool_tokens, share, held, held_after) in CARRY_MOVES:
        t = tx[at]
        print(f"-- tx {at}: {t['name']}")
        check("accepted, and the published value it ran at", (t["expected"], t["passed"], feed(t["observed_before"])[0]),
              ("success", True, value), at)
        got = (moved(t, OWNER_DOLLARS), moved(t, OWNER_TOKENS), moved(t, POOL_DOLLARS), moved(t, POOL_TOKENS),
               moved(t, DEXTER_TOKENS))
        check("balances: owner's dollars, owner's tokens, pool's dollar vault, pool's token vault, Dexter's tokens",
              got, (owner_dollars, owner_tokens, pool_dollars, pool_tokens, 0), at)
        check("nothing lost: what left one side entered the other (owner's dollars + pool's dollars, owner's tokens + "
              "pool's tokens)", (got[0] + got[2], got[1] + got[3]), (0, 0), at)
        pb, pa = pool(t["observed_before"]), pool(t["observed_after"])
        side = "b" if kind == 1 else "a"
        into = pool_dollars if kind == 1 else pool_tokens
        fee = -(-into * pb["fee_rate"] // 1_000_000)
        protocol = pa["protocol_owed_" + side] - pb["protocol_owed_" + side]
        check(f"the pool's fee {fee} on the {into} in (fee rate {pb['fee_rate']} per million) = protocol "
              f"{protocol} + LP fee, which is exactly the fee growth's rise",
              (protocol, (fee - protocol << 64) // pb["liquidity"]),
              (fee * pb["protocol_rate"] // 10_000, pa["growth_" + side] - pb["growth_" + side]), at)
        L, s0, s1, net = pb["liquidity"], pb["sqrt"], pa["sqrt"], into - fee
        if kind == 1:   # dollars in: the price rises; tokens out = (L << 64)(s1 - s0) / (s1 s0), rounded down
            curve = (s0 + (net << 64) // L, (L << 64) * (s1 - s0) // (s1 * s0))
            out = -pool_tokens
        else:           # tokens in: the price falls; dollars out = L (s0 - s1) >> 64
            curve = (-(-L * s0 * (1 << 64) // (L * (1 << 64) + net * s0)), L * (s0 - s1) >> 64)
            out = -pool_dollars
        check("the pool's curve: sqrt price after, and what it paid out, from its liquidity and the net in",
              (s1, out), curve, at)
        check("the pool's liquidity unchanged", pa["liquidity"], L, at)
        ev = carry_moved(t)
        check("second, separate cross-check: the CarryMoved event (kind, dollars, tokens, value, share, held)",
              (ev["kind"], ev["cash"], ev["tokens"], ev["value"], ev["share"], ev["share_held"]),
              (kind, abs(owner_dollars), abs(owner_tokens), value, share, held), at)
        data = raw(t["observed_after"].get(EARNING_CUSTODY))
        check("Dexter's share held in the earning custody record after", struct.unpack_from("<Q", data, HELD_AT)[0],
              held_after, at)
    print("-- the first refusal of each kind")
    seen = {}
    for i, t in enumerate(tx):
        if t["expected"] != "reject":
            continue
        r = t["result"]
        logs = (r.get("meta") or {}).get("logs") or r.get("logs") or []
        named = [l.split("Error Code: ")[1].split(".")[0] for l in logs if "Error Code: " in l]
        failed = [l.split()[1] for l in logs if " failed: " in l]
        k = f"{r['err']['InstructionError'][1]['Custom']} " + (named[-1] if named else "(none)")
        if k in seen:
            continue
        seen[k] = i
        b, a = token_balances(t["observed_before"]), token_balances(t["observed_after"])
        check(f"{k} ({failed[0][:6]}…): {t['name'][:90]}; token balances observed ({len(b)}) unchanged",
              (t["passed"], a == b), (True, True), i)
    check("the first refusal of each kind, by index", seen, CARRY_FIRST_REFUSALS)


def load(folder, name):
    with lzma.open(os.path.join(folder, name + "-trace.json.xz"), "rt") as f:
        return json.load(f)


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    print("0. CHECKSUMS")
    with open(os.path.join(folder, "SHA256SUMS")) as f:
        for line in f:
            digest, name = line.split()
            path = os.path.join(folder, name)
            actual = hashlib.sha256(open(path, "rb").read()).hexdigest() if os.path.exists(path) else "missing"
            check(name, actual, digest)

    worked = load(folder, "backing-worked")
    tx = worked["transactions"]
    figures = {}

    section[0] = "1"
    print("\n1. FIGURES AGAINST BALANCES (token-account balances before and after; the order's lock from its record)")
    for (label, commit, at, collections, value, regime, sold, least, brought, share, share_dollars, back, beyond,
         other, _) in ROWS:
        t = tx[at]
        print(f"-- {label}: commit {commit}, convert {at}, collection {list(collections)}")
        check("published value at the commit", feed(tx[commit]["observed_before"])[0], COMMITTED_AT, commit)
        check("published value at the convert", feed(t["observed_before"])[0], value, at)
        part, seller, reserve = order_lock(t)
        check("the order's token part, seller's part and reserve before the convert", (part, seller, reserve),
              (TOKEN_PART,) + LOCK, at)
        lock = seller + reserve
        got_sold = moved(t, POOL_TOKENS)
        got_brought = -moved(t, POOL_DOLLARS)
        got_share = moved(t, DEXTER_TOKENS)
        from_reserve = min(got_share, reserve)
        got = dict(sold=got_sold, least=least_of(regime, got_sold, value), brought=got_brought, share=got_share,
                   share_dollars=got_share * value // 10 ** 6, back=lock - got_sold - from_reserve,
                   beyond=max(0, moved(t, OWNER_DOLLARS) - TOKEN_PART),
                   other=max(0, TOKEN_PART - moved(t, OWNER_DOLLARS)))
        check("tokens sold (into the pool's token vault)", six(got["sold"]), six(sold), at)
        check("the sale's least (from the tokens sold and the value; floor 2%)", six(got["least"]), six(least), at)
        check("dollars the sale brought (out of the pool's dollar vault)", six(got["brought"]), six(brought), at)
        check("the sale brought at least its least", got["brought"] >= got["least"], True, at)
        check("Dexter's share in tokens (into Dexter's account)", six(got["share"]), six(share), at)
        check("Dexter's share in dollars at the published value, rounded down", six(got["share_dollars"]),
              six(share_dollars), at)
        check("tokens back to the owner (lock - sold - the share's part from the reserve)", six(got["back"]), six(back),
              at)
        check("dollars beyond $600 (into the owner's dollar account, less $600)", six(got["beyond"]), six(beyond), at)
        check("the owner's other dollars ($600 less what the owner's dollar account got)", six(got["other"]), six(other),
              at)
        paid = 0
        for c, rise in collections.items():
            step = moved(tx[c], SELLER_DOLLARS)
            paid += step
            check(f"the seller's dollar account at the collection ({tx[c]['name'][10:]})", six(step), six(rise), c)
        check("the seller received in all", six(paid), six(ORDER))
        got["paid"] = paid
        figures[at] = got
    print("-- second, separate cross-check: the convert's own event (TokensConverted)")
    for (label, commit, at, collections, value, regime, sold, least, brought, share, share_dollars, back, beyond,
         other, _) in ROWS:
        ev = converted_event(tx[at])
        check(f"{label}: event (value, regime, sold from the lock, sold from free, brought, share, released, extra, "
              "from free dollars, short, owed to Dexter)",
              (ev["value"], ev["regime"], ev["tokens_from_lock"], ev["tokens_from_free"], ev["cash"], ev["share"],
               ev["released"], ev["extra"], ev["from_free_dollars"], ev["short"], ev["owed_to_dexter"]),
              (value, regime, sold, 0, brought, share, back, beyond, other, 0, 0), at)

    section[0] = "2"
    print("\n2. SIX DECIMALS")
    for name, mint in MINTS.items():
        data = raw(tx[ROWS[0][2]]["observed_before"].get(mint))
        check(f"the {name} mint's decimals (mint account byte 44)", data[44] if len(data) == 82 else None, DECIMALS)
    for (label, _, at, *_r) in ROWS:
        g = figures[at]
        printed = tuple(six(g[k]) for k in ("sold", "least", "brought", "share", "share_dollars", "back", "beyond",
                                           "other"))
        check(f"{label}: printed to six places from the integers, equal to the reported text", printed, REPORTED[at], at)
        check(f"{label}: the seller's $1,000 to six places", six(g["paid"]), SELLER_REPORTED, at)

    section[0] = "3"
    print("\n3. NOTHING LOST, per case, to the unit")
    for (label, commit, at, collections, value, *_r) in ROWS:
        t = tx[at]
        print(f"-- {label}")
        owner_out = -moved(t, OWNER_TOKENS)
        dexter_in, pool_in = moved(t, DEXTER_TOKENS), moved(t, POOL_TOKENS)
        check("(a) tokens out of the owner = into Dexter + into the pool's token vault",
              (six(owner_out), six(dexter_in + pool_in)), (six(dexter_in + pool_in), six(owner_out)), at)
        pb, pa = pool(t["observed_before"]), pool(t["observed_after"])
        fee = -(-pool_in * pb["fee_rate"] // 1_000_000)
        curve_in = pool_in - fee
        protocol = pa["protocol_owed_a"] - pb["protocol_owed_a"]
        lp = fee - protocol
        check(f"(b) into the pool's token vault = into its curve {six(curve_in)} + its fee {six(fee)} "
              f"(fee rate {pb['fee_rate']} per million)", six(curve_in + fee), six(pool_in), at)
        check(f"(b) the fee = protocol fee owed {six(protocol)} + LP fee {six(lp)}; protocol part at "
              f"{pb['protocol_rate']} per 10,000", (protocol, (lp << 64) // pb["liquidity"]),
              (fee * pb["protocol_rate"] // 10_000, pa["growth_a"] - pb["growth_a"]), at)
        L, s0, s1 = pb["liquidity"], pb["sqrt"], pa["sqrt"]
        check("(c) the pool's liquidity is unchanged (one range)", pa["liquidity"], L, at)
        check("(c) sqrt price after = the curve's for the tokens into it (rounded up)", s1,
              -(-L * s0 * (1 << 64) // (L * (1 << 64) + curve_in * s0)), at)
        pool_out = -moved(t, POOL_DOLLARS)
        check("(c) out of the pool's dollar vault = liquidity x (sqrt before - sqrt after) >> 64",
              six(pool_out), six(L * (s0 - s1) >> 64), at)
        check("(d) out of the pool's dollar vault = into the owner's dollar account at the convert",
              six(pool_out), six(moved(t, OWNER_DOLLARS)), at)
        last = max(collections)
        owner_left = amount(t["observed_before"], OWNER_DOLLARS) - amount(tx[last]["observed_after"], OWNER_DOLLARS)
        seller_in = sum(moved(tx[c], SELLER_DOLLARS) for c in collections)
        check("(e) into the seller = left the owner's dollar account (convert to last collection) + out of the pool",
              six(seller_in), six(owner_left + pool_out), at)
        between = [i for i in range(at + 1, last + 1) if i not in collections]
        check("(e) nothing else touched the owner's dollar account between the convert and the last collection",
              [i for i in between if moved(tx[i], OWNER_DOLLARS)], [], at)

    section[0] = "4"
    print("\n4. DECLARED WRITES of the published value")
    writes = worked["published_value_writes"]
    check("declared writes", len(writes), WRITES)
    check("the trace's harness_writes declare each write (feed and impostor)",
          sorted(worked["harness_writes"]), sorted(w["declared_before"] for w in writes))
    def memo_text(t):
        """The text a transaction's memo program logged, if its only program is the memo program."""
        logs = t["result"].get("logs") or []
        programs = {l.split()[1] for l in logs if l.startswith("Program ") and " invoke " in l}
        said = [l.split('): "', 1)[1][:-1] for l in logs if l.startswith("Program log: Memo (len ")]
        return said[0] if programs == {MEMO} and len(said) == 1 else None
    declared = [w["declared_before"] for w in writes]
    memos = [i for i, t in enumerate(tx) if memo_text(t) in declared]
    check("memo-only transactions logging a declared write, one per write, in order",
          [memo_text(tx[i]) for i in memos], declared)
    for w, m in zip(writes, memos):
        t = tx[m]
        ok = (t["name"] == w["declared_before"] and memo_text(t) == w["declared_before"]
              and t["passed"] and t["expected"] == "success")
        nxt = memos[memos.index(m) + 1] if m != memos[-1] else len(tx)
        held = {(feed(tx[i][s])[0], feed(tx[i][s])[1], feed(tx[i][s], IMPOSTOR)[0])
                for i in range(m, nxt) for s in ("observed_before", "observed_after")}
        check(f"write {w['write']}: value {six(w['value'])}: memo at tx {m} with the same text; feed and impostor read "
              f"{six(w['value'])} at time {w['at']} in tx {m}..{nxt - 1}", (ok, held), (True, {(w["value"], w["at"],
              w["value"])}), m)
    changes, undeclared = 0, []
    for i in range(len(tx)):
        for name in (FEED, IMPOSTOR):
            b, a = tx[i]["observed_before"].get(name), tx[i]["observed_after"].get(name)
            if raw(b) != raw(a):
                undeclared.append((i, name, "inside"))
            if i and raw(tx[i - 1]["observed_after"].get(name)) != raw(b):
                changes += 1
                if i not in memos:
                    undeclared.append((i, name, "between"))
    check("changes of the feed or impostor bytes between transactions (all at declared writes)", changes,
          sum(1 for i in memos for name in (FEED, IMPOSTOR)
              if raw(tx[i - 1]["observed_after"].get(name)) != raw(tx[i]["observed_before"].get(name))))
    check("published value changes without a declared write (between or inside transactions)", undeclared, [])

    section[0] = "5"
    print("\n5. The owner's entry, from the earning custody record (basis over counted tokens less Dexter's share)")
    for i in ENTRY_AT:
        basis, owner, (entry, rest) = entry_after(tx[i])
        check(f"after: {tx[i]['name'][:70]}: entry (over {six(owner)} tokens)", (six(entry), rest), (six(ENTRY), 0), i)

    section[0] = "6"
    print("\n6. Earning while it waits: committed at 1.15 and paid at 1.20, against committed and paid at 1.15")
    later, earlier, back_l, back_e, net_l, net_e, more, at_commit, at_convert = WAITING
    net = {}
    lock = sum(LOCK)
    for at in (later, earlier):
        net[at] = lock - (-moved(tx[at], OWNER_TOKENS))
    check("tokens back to the owner: paid at 1.20 / paid at 1.15", (six(figures[later]["back"]),
          six(figures[earlier]["back"])), (six(back_l), six(back_e)))
    check("net to the owner's free tokens (lock - what left the owner's account): 1.20 / 1.15",
          (six(net[later]), six(net[earlier])), (six(net_l), six(net_e)))
    check("more for the owner because the locked tokens rose while the order waited", six(net[later] - net[earlier]),
          six(more))
    commit = [r[1] for r in ROWS if r[2] == later][0]
    check("the lock's dollar value at the commit (1.15) and at the convert (1.20), rounded down",
          (six(lock * feed(tx[commit]["observed_before"])[0] // 10 ** 6),
           six(lock * feed(tx[later]["observed_before"])[0] // 10 ** 6)), (six(at_commit), six(at_convert)))

    section[0] = "7"
    print("\n7. The protective trigger")
    refused, above, error, bps = TRIGGER
    row = [r for r in ROWS if r[5] == 1 and "trigger" in r[0]][0]
    value = TOKEN_PART * 10_000 * 10 ** 6 // (LOCK[0] * (10_000 - bps))
    check("the trigger value: 600 x 10,000 / (seller's part x (10,000 - 85)), rounded down", value, row[4])
    t = tx[refused]
    r = t["result"]
    logs = (r.get("meta") or {}).get("logs") or r.get("logs") or []
    named = [l.split("Error Code: ")[1].split(".")[0] for l in logs if "Error Code: " in l]
    check("one millionth above it the protective sale is refused, with its error",
          (t["expected"], feed(t["observed_before"])[0], f"{r['err']['InstructionError'][1]['Custom']} {named[-1]}"),
          ("reject", above, error), refused)
    check("the pool's price before each convert (millionths, rounded down)",
          [price(pool(tx[r[2]]["observed_before"])) for r in ROWS], [r[14] for r in ROWS])

    section[0] = "8"
    print("\n8. Counts (transactions, accepted, refused, assertions) and refusals by error")
    total = Counter()
    for name, expected in COUNTS.items():
        trace = worked if name == "backing-worked" else load(folder, name)
        txs, asserts = trace["transactions"], trace["assertions"]
        refused = [x for x in txs if x["expected"] == "reject"]
        check(name, (len(txs), len(txs) - len(refused), len(refused), len(asserts)), expected)
        check(name + ": every transaction as expected and every assertion passed",
              all(x["passed"] for x in txs) and all(a["passed"] for a in asserts), True)
        tally = Counter()
        for x in refused:
            r = x["result"]
            code = r["err"]["InstructionError"][1]["Custom"]
            logs = (r.get("meta") or {}).get("logs") or r.get("logs") or []
            named = [l.split("Error Code: ")[1].split(".")[0] for l in logs if "Error Code: " in l]
            failed = [l.split()[1] for l in logs if " failed: " in l]
            tally[f"{code} " + (named[-1] if named else "(no name logged; program " + failed[0] + ")")] += 1
        for k in sorted(set(tally) | set(REFUSALS[name])):
            check(f"{name}: error {k}", tally[k], REFUSALS[name].get(k, 0))
        total.update(tally)
        total["transactions"] += len(txs)
        total["assertions"] += len(asserts)
        del trace
    check("all traces: transactions, refused, assertions",
          (total["transactions"], sum(v for k, v in total.items() if k not in ("transactions", "assertions")),
           total["assertions"]),
          (sum(c[0] for c in COUNTS.values()), sum(c[2] for c in COUNTS.values()), sum(c[3] for c in COUNTS.values())))

    section[0] = "9"
    print("\n9. CARRY: idle dollars into the earning token and back (carry-trace.json.xz)")
    carry_section(load(folder, "carry"))

    names = {"0": "CHECKSUMS", "1": "FIGURES AGAINST BALANCES", "2": "SIX DECIMALS", "3": "NOTHING LOST",
             "4": "DECLARED WRITES", "5": "ENTRY", "6": "EARNING WHILE IT WAITS", "7": "PROTECTIVE TRIGGER",
             "8": "COUNTS", "9": "CARRY"}
    print("\nSummary")
    for k, n in names.items():
        print(f"{'PASS' if not failures[k] else 'FAIL'}  {k}. {n}" + (f": {failures[k]} failed" if failures[k] else ""))
    bad = sum(failures.values())
    print(f"\n{'ALL FIGURES MATCH' if not bad else str(bad) + ' CHECK(S) FAILED'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
