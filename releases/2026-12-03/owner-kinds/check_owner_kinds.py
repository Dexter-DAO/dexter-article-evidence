#!/usr/bin/env python3
"""Check the owner-kind record from its published traces, with the Python standard library only.

    python3 check_owner_kinds.py [FOLDER]

FOLDER holds the published files (default: this file's folder). The checker
1. verifies every file named in SHA256SUMS;
2. for each change of an Account's owner, reads the Account record (a Principal) before and after from the trace's
   recorded account bytes: same address, same identity bytes, the owner's kind before and after, the generation,
   that the new owner is the new key's record, and which observed accounts changed (only the Principal, the new
   key's record and the change's receipt) and which stayed byte for byte (token accounts, orders, credit lines,
   books, custody, mandates, budgets);
3. the new owner's first accepted action and the operator it creates, at the new generation;
4. orders accepted before a change and served after it (passkey-authority trace);
5. each refusal of an earlier owner's key or proof after the owner changed, with the error the program logged;
6. counts of transactions, accepted, refused and assertions, and refusals by error.

Every figure is compared with the constants below; the exit status is 1 if any differs.
"""
import base64, hashlib, json, lzma, os, struct, sys
from collections import Counter

OWNER_KINDS = {1: "passkey", 2: "P-256 key", 3: "program", 255: "native key (test and transition)"}

# ---- expected figures ----
# (trace, transaction, Account address, kind before, kind after, generation before, after, new owner's record,
#  observed accounts unchanged, of them token accounts, orders)
CHANGES = [
    ("owner-kinds", 64, "B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H", 255, 2, 1, 2,
     "ANMxpVKqjH69aD3T81eWw3Nps3TtnjXohXoAJRCdg8N6", 64, 15, 0),
    ("owner-kinds", 71, "13fAFatGmPGYkimUpHbAfutDR3zDHUarADx432XBZmu5", 255, 1, 1, 2,
     "5RAmNMfMgPcXknLw2zqjAJ25BE1tZnQAvwumy6Dj1bss", 69, 15, 0),
    ("passkey-authority", 76, "B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H", 255, 1, 1, 2,
     "7yf5JLQaKKkMS5GkU4eUVv1zkiaFdKpESMmL48ZL1Pf3", 70, 15, 0),
    ("passkey-authority", 123, "B5JnGdXsEsBAHhuPQZsJywAmz6hRhGDirTAeKchvPb3e", 255, 1, 1, 2,
     "6u5hnJKJci8atrA9F5mLCiHh97KEqswjbAcY51J5Rwdu", 106, 16, 2),
    ("passkey-authority", 134, "B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H", 1, 255, 2, 3,
     "9Hh9h1ATNtRdkNUT3GBwau2RDn9tyjVf1LDCToXDGhcM", 117, 17, 2),
]
# The new owner's first accepted action: (trace, transaction, Account, operator record created, its epoch)
FIRST_ACTIONS = [
    ("owner-kinds", 65, "B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H", "EDkDuWN9UuHijK8uicZMYvxF3VNn3HReXfcJgndvCzwo", 2),
    ("owner-kinds", 73, "13fAFatGmPGYkimUpHbAfutDR3zDHUarADx432XBZmu5", "CkbbkrA8MAitaVKH8A3SpMdJFRQU46d5sSgiCJsrDxCR", 2),
]
# Orders accepted before the change at 123 and served after it (passkey-authority)
ORDERS = ["qY35puhaamNG6f8U85CoCX4Eaz1HoiUBbCyAm2t469z", "6QPTDKFDGfMa2krTBFnFiMu47ciKqjnXsGeZx76aCQoS"]
ORDERS_ACCEPTED_AT = [120, 121]
ORDER_STEPS_AFTER = {128: [0], 145: [0], 146: [1], 147: [1], 150: [0], 151: [1], 152: [0], 159: [0], 162: [1]}
SELLER_ACCOUNT = "E2gknjrPkpqVTBc2D7w33R9CZjtdzCjCsm1ee7sUGiRf"
SELLER_PAID = {152: 400, 159: 500, 162: 30}
AFTER_123 = {126: "6033 FundingCashShortfall", 127: None}      # the new owner: a withdrawal into the orders' money refused, a free one lands
# Refusals of an earlier owner's key or proof after the owner changed (passkey-authority):
# transaction: (Account, the program that refused, error number, error name)
OLD_KEY_REFUSALS = {
    97: ("B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H", "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS", 6047, "PasskeyGeneration"),
    141: ("B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H", "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS", 6001, "OwnerAuthority"),
    142: ("B6QFLw5RcBZdonR6dnGafuZpdyphW6HvAUG2bZc9qY1H", "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS", 6047, "PasskeyGeneration"),
    143: ("13fAFatGmPGYkimUpHbAfutDR3zDHUarADx432XBZmu5", "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS", 6047, "PasskeyGeneration"),
    144: ("6A4Re84bahmB2Q4SrsqaNtPMPWqZtxQi6FmB4hziJ5rP", "DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS", 6047, "PasskeyGeneration"),
}
FIRST_NATIVE_KEY = "3BuW9SR5tG6VFK4MmkQQ3Ak8ny1K1Vv5Uz7is8Aa5pwG"   # the owner before 76; it signs 141
COUNTS = {"owner-kinds": (75, 69, 6, 88), "passkey-authority": (165, 122, 43, 459)}
REFUSALS = {
    "owner-kinds": {"6042 PasskeyDeployment": 2, "6049 PasskeyEnvelope": 2, "8003 Challenge": 1, "8005 Bounds": 1},
    "passkey-authority": {
        "2 (no name or program logged)": 2, "6001 OwnerAuthority": 1, "6031 FundingTerms": 1,
        "6033 FundingCashShortfall": 1, "6036 RecoveryQuorum": 2, "6042 PasskeyDeployment": 2, "6044 PasskeyPrincipal": 1,
        "6045 PasskeyNonce": 2, "6046 PasskeyRole": 1, "6047 PasskeyGeneration": 4, "6048 PasskeyExpired": 1,
        "6049 PasskeyEnvelope": 4, "6050 PasskeyReplayPrefix": 4, "6064 BillingReplay": 1, "6065 BillingDeadline": 1,
        "6092 NumberUsed": 2, "6401 EvidenceSequence": 1, "8002 ClientData": 4, "8003 Challenge": 5, "8004 Authenticator": 3},
}

# ---- record layouts (account bytes, 8-byte type tag first) ----
TAG = {bytes.fromhex(h): n for n, h in {
    "Principal": "0013ef717322a594", "Actor": "2e4d2fcccc362258", "OwnerRotationReceipt": "6433cb84f0df99c8",
    "KeyRecord": "640798cb1fdd83a3", "Reservation": "bceb006fd0fdf7d4", "Mandate": "71d8629fb93f3712",
    "Budget": "23973a41bb9477da", "FundedClaim": "947b9c72b03df9b8", "CustomerCreditLine": "41bd35160504140f",
    "FinanceBook": "0c975c8e0587c2b6", "FinancierCustody": "f3c67994bc60c0d6", "FundingFacility": "f6e8eeb96ff24c4b",
    "EvidenceBill": "02db90c649eba45c"}.items()}
TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
OWNER_AT, KIND_AT, KEY_AT, GENERATION_AT = 172, 204, 205, 273     # Principal: owner, owner kind, owner key, generation
ACTOR_EPOCH_AT = 107

failures = 0
ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58(s):
    n = 0
    for c in s:
        n = n * 58 + ALPHABET.index(c)
    return n.to_bytes(32, "big")


def check(label, actual, expected, index=None):
    global failures
    ok = actual == expected
    failures += not ok
    where = f"tx {index:>3}  " if index is not None else "        "
    print(f"{'ok  ' if ok else 'FAIL'} {where}{label}: {actual}" + ("" if ok else f" (expected {expected})"))


def raw(account):
    return base64.b64decode(account["data"]) if account else b""


def kind_of(account):
    if not account:
        return "absent"
    if account["owner"] == TOKEN_PROGRAM:
        return "token account"
    return TAG.get(raw(account)[:8], "other")


def principal(account):
    d = raw(account)
    return dict(identity=d[:OWNER_AT], owner=d[OWNER_AT:OWNER_AT + 32], kind=d[KIND_AT],
                generation=struct.unpack_from("<Q", d, GENERATION_AT)[0])


def logged_error(t):
    logs = (t["result"].get("meta") or {}).get("logs") or []
    named = [l.split("Error Code: ")[1].split(".")[0] for l in logs if "Error Code: " in l]
    failed = [l.split()[1] for l in logs if " failed: " in l]
    return t["result"]["err"]["InstructionError"][1]["Custom"], (named[-1] if named else None), (failed[0] if failed else None)


def signers(t):
    """The keys the transaction's instructions mark as signers."""
    return {b58(m["pubkey"]) for i in t["instructions"] for m in i["ordered_metas"] if m["is_signer"]}


def load(folder, name):
    with lzma.open(os.path.join(folder, name + "-trace.json.xz"), "rt") as f:
        return json.load(f)


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    print("1. Checksums")
    with open(os.path.join(folder, "SHA256SUMS")) as f:
        for line in f:
            digest, name = line.split()
            path = os.path.join(folder, name)
            actual = hashlib.sha256(open(path, "rb").read()).hexdigest() if os.path.exists(path) else "missing"
            check(name, actual, digest)
    traces = {n: load(folder, n) for n in COUNTS}

    print("\n2. Each change of an Account's owner")
    for name, at, address, k0, k1, g0, g1, new_record, unchanged, tokens, orders in CHANGES:
        t = traces[name]["transactions"][at]
        print(f"-- {name}: {t['name']}")
        b, a = t["observed_before"], t["observed_after"]
        p0, p1 = principal(b[address]), principal(a[address])
        check("the Account is at the same address before and after", (address in b, address in a), (True, True), at)
        check("its identity bytes (id, domain, kind, policy, seed owner) are unchanged", p0["identity"] == p1["identity"], True, at)
        check(f"owner kind before -> after ({OWNER_KINDS[k0]} -> {OWNER_KINDS[k1]})", (p0["kind"], p1["kind"]), (k0, k1), at)
        check("owner generation before -> after", (p0["generation"], p1["generation"]), (g0, g1), at)
        check("the new owner is the new key's address", p1["owner"] == b58(new_record), True, at)
        check("the earlier owner signed the change", p0["owner"] in signers(t) or p0["kind"] != 255, True, at)
        changed = sorted(kind_of(b.get(k)) + "->" + kind_of(a.get(k)) for k in set(b) | set(a) if b.get(k) != a.get(k))
        expected = sorted(["Principal->Principal", "absent->OwnerRotationReceipt"]
                          + (["KeyRecord->KeyRecord"] if any(kind_of(b.get(k)) == "KeyRecord" and b.get(k) != a.get(k) for k in b) else []))
        check("only these observed accounts changed", changed, expected, at)
        same = Counter(kind_of(b[k]) for k in b if b[k] == a.get(k) and b[k] is not None)
        check("observed accounts byte for byte unchanged (all, token accounts, orders)",
              (sum(1 for k in b if b[k] is not None and b[k] == a.get(k)) + sum(1 for k in b if b[k] is None and a.get(k) is None),
               same["token account"], same["FundedClaim"]), (unchanged, tokens, orders), at)
        print("        unchanged by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(same.items())))

    print("\n3. The new owner's first accepted action")
    for name, at, address, actor, epoch in FIRST_ACTIONS:
        t = traces[name]["transactions"][at]
        a = t["observed_after"]
        check(f"{t['name']}: accepted, operator created at the new generation",
              (t["expected"], t["passed"], kind_of(t["observed_before"].get(actor)), kind_of(a.get(actor)),
               struct.unpack_from("<Q", raw(a[actor]), ACTOR_EPOCH_AT)[0], principal(a[address])["generation"]),
              ("success", True, "absent", "Actor", epoch, epoch), at)

    print("\n4. Orders accepted before a change of owner, served after it (passkey-authority)")
    tx = traces["passkey-authority"]["transactions"]
    for order, at in zip(ORDERS, ORDERS_ACCEPTED_AT):
        check("order created", (kind_of(tx[at]["observed_before"].get(order)), kind_of(tx[at]["observed_after"].get(order))),
              ("absent", "FundedClaim"), at)
    check("both orders byte for byte unchanged across the change of owner",
          all(tx[123]["observed_before"][o] == tx[123]["observed_after"][o] for o in ORDERS), True, 123)
    for at, error in AFTER_123.items():
        t = tx[at]
        got = None if t["expected"] == "success" else "%d %s" % logged_error(t)[:2]
        check(t["name"], got, error, at)
    for at, which in ORDER_STEPS_AFTER.items():
        t = tx[at]
        moved = [i for i, o in enumerate(ORDERS) if t["observed_before"].get(o) != t["observed_after"].get(o)]
        check(f"{t['name']} (order {'/'.join(str(i + 1) for i in moved)})", (t["expected"], moved), ("success", which), at)
    for at, amount in SELLER_PAID.items():
        t = tx[at]
        rise = struct.unpack_from("<Q", raw(t["observed_after"][SELLER_ACCOUNT]), 64)[0] - \
            struct.unpack_from("<Q", raw(t["observed_before"][SELLER_ACCOUNT]), 64)[0]
        check("the accepted seller's account rises", rise, amount, at)

    print("\n5. An earlier owner's key or proof, after the owner changed (passkey-authority)")
    for at, (address, program, number, name) in OLD_KEY_REFUSALS.items():
        t = tx[at]
        named = any(m["pubkey"] == address for i in t["instructions"] for m in i["ordered_metas"])
        check(f"{t['name']}", (t["expected"], named, *logged_error(t)), ("reject", True, number, name, program), at)
    check("the first native key, retired at 76, signed 141", b58(FIRST_NATIVE_KEY) in signers(tx[141]), True, 141)

    print("\n6. Counts (transactions, accepted, refused, assertions) and refusals by error")
    for name, expected in COUNTS.items():
        txs, asserts = traces[name]["transactions"], traces[name]["assertions"]
        refused = [t for t in txs if t["expected"] == "reject"]
        check(name, (len(txs), len(txs) - len(refused), len(refused), len(asserts)), expected)
        check(name + ": every transaction as expected and every assertion passed",
              all(t["passed"] for t in txs) and all(a["passed"] for a in asserts), True)
        tally = Counter()
        for t in refused:
            number, err, program = logged_error(t)
            tally[f"{number} " + (err or ("(no name logged; program " + program + ")" if program else "(no name or program logged)"))] += 1
        for key in sorted(set(tally) | set(REFUSALS[name])):
            check(f"{name} refusals, error {key}", tally[key], REFUSALS[name].get(key, 0))

    print(f"\n{'ALL FIGURES MATCH' if not failures else str(failures) + ' FIGURE(S) DIFFER'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
