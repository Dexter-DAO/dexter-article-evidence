#!/usr/bin/env python3
"""Checks the devnet record of one order and two running bills (December 29, 2026).

Python's standard library only.

  python3 verify_order_and_bills.py              checks the files in record/
  python3 verify_order_and_bills.py --rpc        also reads all 174 transactions back from Solana devnet
  python3 verify_order_and_bills.py --rpc URL    the same, through a node you choose
  add --steps to print every step with its signature

Exit codes: 0 everything passed; 1 something differs; 2 nothing differs, but not everything could be read; 64 usage.
"""
import argparse, base64, hashlib, json, sys, time, urllib.error, urllib.request
from pathlib import Path

RECORD = Path(__file__).resolve().parent / "record"
DEVNET = "https://api.devnet.solana.com"
GENESIS = "EtWTRABZaYq6iMfeYKouRu166VU2xqa1wcaWoxPkrZBG"
RUNS = {  # file: (landed, refused, assertions)
    "run-1-order.json": (50, 7, 241),
    "run-2-least-tail.json": (53, 2, 36),
    "run-3-the-stop.json": (60, 2, 69),
}
PROGRAMS = {  # name: (address, SHA-256 of the program's bytes on devnet)
    "principal_registry": ("DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS", "a3c5752fcaac380df1c8bc187fafa6d047d02ac81c525efff6661115433cdab9"),
    "claims_core": ("DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu", "1fe0537030c4e2c42a44c3bd65cd4f877f78ff65f7a438d0c513cd73326cd055"),
}
LOADER = "BPFLoaderUpgradeab1e11111111111111111111111"
FEE_WALLET = "8aKxFgspPkmfCX98eGmNRn6F3XZ91GvqSfJ2RxsAXSyQ"
# The steps that carry the result. For a refusal: the program and the name of its refusal. For a payment: what each side's
# token balance did, read from devnet: what the seller received, what Dexter's fee wallet received, what left the lender.
STORY = {
    "run-1-order.json": {
        30: ("refused", "claims_core", "FundingCashShortfall"),
        32: ("refused", "principal_registry", "PerOperationLimit"),
        33: ("refused", "claims_core", "FundingUsage"),
        34: ("landed",),
        38: ("refused", "claims_core", "FundingTokenRouting"),
        39: ("refused", "principal_registry", "WalletEnvelope"),
        40: ("paid", 59400, 600, 60000),
        41: ("refused", "claims_core", "FundingCashShortfall"),
        44: ("refused", "claims_core", "NumberUsed"),
    },
    "run-2-least-tail.json": {
        33: ("refused", "claims_core", "OfferInvalid"),
        36: ("refused", None, None),
        38: ("landed",),
    },
    "run-3-the-stop.json": {
        36: ("landed",), 37: ("landed",), 38: ("landed",), 39: ("landed",),
        40: ("refused", "claims_core", "KeyOverTail"),
        41: ("refused", None, None),
        43: ("paid", None, None, 150),
    },
}

failed = incomplete = passed = 0


def check(ok, what, detail=""):
    global failed, passed
    if ok:
        passed += 1
    else:
        failed += 1
        print(f"  DIFFERS  {what}" + (f": {detail}" if detail else ""))
    return ok


def unread(what, detail):
    global incomplete
    incomplete += 1
    print(f"  NOT READ {what}: {detail}")


class Node:
    """A JSON-RPC client that waits when the node asks it to."""

    def __init__(self, url):
        self.url = url

    def call(self, method, params):
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
        why = ""
        for wait in (0, 1, 2, 4, 8, 15, 30):
            time.sleep(wait)
            try:
                req = urllib.request.Request(self.url, body, {"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=90) as r:
                    answer = json.load(r)
                if "error" not in answer:
                    return answer.get("result")
                why = answer["error"].get("message", "error")
            except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:
                why = str(e)
        raise OSError(why)


def check_files():
    listed = {}
    for line in (RECORD / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split(None, 1)
        listed[name.strip().lstrip("*")] = digest
    there = {p.name for p in RECORD.iterdir() if p.is_file() and p.name != "SHA256SUMS"}
    check(there == set(listed), "the files in record/ are the files in SHA256SUMS", str(sorted(there ^ set(listed))))
    for name, digest in listed.items():
        if name in there:
            check(hashlib.sha256((RECORD / name).read_bytes()).hexdigest() == digest, f"fingerprint of {name}")


def check_run(name, run, seen):
    landed, refused, assertions = RUNS[name]
    cases = run["cases"]
    check(sum(c["outcome"] == "success" for c in cases) == landed, f"{name}: {landed} landed")
    check(sum(c["outcome"] == "failed" for c in cases) == refused, f"{name}: {refused} refused")
    check(len(run["assertions"]) == assertions and all(a["passed"] is True and a["actual"] == a["expected"] for a in run["assertions"]),
          f"{name}: all {assertions} recorded figures are the expected ones")
    check(run["cluster"]["genesis_hash"] == GENESIS, f"{name}: the network is Solana devnet")
    for program, (address, digest) in PROGRAMS.items():
        p = run["programs"][program]
        check((p["program_id"], p["sha256_on_chain"]) == (address, digest), f"{name}: {program} is the program named here")
    slots = [c["slot"] for c in cases]
    check(slots == sorted(slots), f"{name}: the steps are in the network's order")
    for i, c in enumerate(cases):
        where = f"{name} step {i}"
        check(c["signature"] not in seen, f"{where}: a transaction of its own")
        seen.add(c["signature"])
        if c["expect"] == "success":
            check(c["outcome"] == "success" and c["err"] is None, f"{where}: was to land, and landed")
        else:
            want, got = c["expected_refusal"], c["error"]
            check(c["outcome"] == "failed" and (want["program_id"], want["name"], want["code"], want["instruction_index"]) ==
                  (got["raising_program_id"], got["error_name"], got["custom_code"], got["instruction_index"]),
                  f"{where}: was to be refused by that rule, and was", f"{want['name']} / {got.get('error_name')}")
    for i, told in STORY[name].items():
        c = cases[i]
        check((c["outcome"] == "failed") == (told[0] == "refused"), f"{name} step {i}: {told[0]}")
        if told[0] == "refused" and told[1]:
            check((c["error"]["raising_program"], c["error"]["error_name"]) == told[1:], f"{name} step {i}: refused by {told[2]}")


def token_moves(meta):
    """What each owner's token balance did in one transaction, from the network's own balances."""
    moves = {}
    for sign, side in ((-1, "preTokenBalances"), (1, "postTokenBalances")):
        for b in meta.get(side) or []:
            moves[b["owner"]] = moves.get(b["owner"], 0) + sign * int(b["uiTokenAmount"]["amount"])
    return {k: v for k, v in moves.items() if v}


def check_chain(node, name, run):
    seller = run["run"]["public_keys"].get("seller_owner")
    for i, c in enumerate(run["cases"]):
        where = f"{name} step {i}"
        try:
            tx = node.call("getTransaction", [c["signature"], {"encoding": "json", "commitment": "finalized", "maxSupportedTransactionVersion": 1}])
        except OSError as e:
            unread(where, str(e))
            continue
        if tx is None:
            unread(where, "this node no longer keeps the transaction; try another node")
            continue
        meta, message = tx["meta"], tx["transaction"]["message"]
        keys = message["accountKeys"]
        signers = keys[: message["header"]["numRequiredSignatures"]]
        check(tx["transaction"]["signatures"][0] == c["signature"], f"{where}: signature")
        check((tx["slot"], tx["blockTime"]) == (c["slot"], c["block_time"]), f"{where}: slot and time")
        check(meta["err"] == c["err"], f"{where}: outcome on devnet", f"{meta['err']} / {c['err']}")
        check((meta["fee"], meta["computeUnitsConsumed"]) == (c["fee_lamports"], c["compute_units"]), f"{where}: fee and compute")
        check(sorted(signers) == sorted(c["signer_keys"]) and keys[0] == c["fee_payer"], f"{where}: who signed")
        check(meta["logMessages"] == c["logs"], f"{where}: the program's own log")
        moves = token_moves(meta)
        if c["outcome"] == "failed":
            check(not moves, f"{where}: refused, so no token moved", str(moves))
            check(any(f"Error Code: {c['error']['error_name']}." in line for line in meta["logMessages"]), f"{where}: devnet names the refusal")
        told = STORY[name].get(i, ("",))
        if told[0] == "paid":
            fee = moves.pop(FEE_WALLET, 0)
            got = sum(v for v in moves.values() if v > 0)
            left = -sum(v for v in moves.values() if v < 0)
            check(left == told[3] and got + fee == left, f"{where}: {told[3]} left the lender, all of it to the seller and the fee", f"{moves}, fee {fee}")
            if told[1] is not None:
                check((moves.get(seller), fee) == (told[1], told[2]), f"{where}: the seller received {told[1]}")
        time.sleep(0.12)
    print(f"  read back {name}")


def check_programs(node, runs):
    recorded = runs["run-1-order.json"]["programs"]
    for program, (address, digest) in PROGRAMS.items():
        try:
            head = node.call("getAccountInfo", [address, {"encoding": "jsonParsed", "commitment": "finalized"}])["value"]
            data_address = head["data"]["parsed"]["info"]["programData"]
            raw = base64.b64decode(node.call("getAccountInfo", [data_address, {"encoding": "base64", "commitment": "finalized"}])["value"]["data"][0])
        except (OSError, KeyError, TypeError) as e:
            unread(f"{program} on devnet", str(e))
            continue
        slot = int.from_bytes(raw[4:12], "little")
        if slot != recorded[program]["last_deployed_slot"]:
            print(f"  note: {program} was upgraded after this record, at slot {slot}. Its present bytes are not the ones tested here.")
            continue
        code = raw[45:45 + recorded[program]["bytes_on_chain"]]
        check(head["owner"] == LOADER and hashlib.sha256(code).hexdigest() == digest, f"{program}: the bytes on devnet are the ones named here")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--rpc", nargs="?", const=DEVNET, metavar="URL")
    parser.add_argument("--steps", action="store_true")
    try:
        args = parser.parse_args()
    except SystemExit as e:
        return 64 if e.code else 0
    if args.rpc and not args.rpc.startswith(("https://", "http://")):
        print("--rpc needs an http or https address", file=sys.stderr)
        return 64
    check_files()
    runs, seen = {}, set()
    for name in RUNS:
        runs[name] = json.loads((RECORD / name).read_text())
        check_run(name, runs[name], seen)
        if args.steps:
            print(name)
            for i, c in enumerate(runs[name]["cases"]):
                rule = "" if c["outcome"] == "success" else f" [{c['error']['error_name']}]"
                print(f"  {i:2} {'landed ' if c['outcome'] == 'success' else 'REFUSED'} {c['name']}{rule}\n     {c['signature']}")
    landed, refused = (sum(r[k] for r in RUNS.values()) for k in (0, 1))
    check(len(seen) == landed + refused, f"{landed + refused} transactions in all")
    if args.rpc:
        node = Node(args.rpc)
        try:
            check(node.call("getGenesisHash", []) == GENESIS, "the node serves Solana devnet")
            check_programs(node, runs)
            for name in RUNS:
                check_chain(node, name, runs[name])
        except OSError as e:
            unread("the node", str(e))
    print(f"{passed} checks passed, {failed} differ, {incomplete} not read.")
    print(f"{landed + refused} transactions: {landed} landed, {refused} refused, each as the run's own plan names it." if not failed else "This record does not check out.")
    if not args.rpc:
        print("Checked against the files here. Add --rpc to read every transaction back from Solana devnet.")
    return 1 if failed else 2 if incomplete else 0


if __name__ == "__main__":
    sys.exit(main())
