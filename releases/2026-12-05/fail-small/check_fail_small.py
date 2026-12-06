#!/usr/bin/env python3
"""Check the fail-small record against Solana devnet.

Standard library only. It reads steps.json beside it, fetches every listed
transaction from a public devnet RPC (these are version 1 transactions, so the
request sets maxSupportedTransactionVersion to 1), and for each one confirms:
  - it is on chain, finalized, version 1;
  - it landed or was refused as listed, and a refusal carries the listed
    program error by name and number, raised by the listed program;
  - the token balances recorded in the transaction's own metadata, before and
    after, for the Account's wallet and for the taker, continue from the
    previous step, and a refused step moved nothing;
  - where an amount is listed as asked for, that amount is in the transaction.
It prints the balances after every step, the waits measured from block times,
and the totals, and exits with an error if anything differs.

  python3 check_fail_small.py            # every run in steps.json
  python3 check_fail_small.py --run compressed
  python3 check_fail_small.py --rpc https://api.devnet.solana.com --calls
"""
import json, sys, time, urllib.request, urllib.error, base64, os

HERE = os.path.dirname(os.path.abspath(__file__))
RPC = "https://api.devnet.solana.com"
ARGS = sys.argv[1:]
if "--rpc" in ARGS: RPC = ARGS[ARGS.index("--rpc") + 1]
ONLY = ARGS[ARGS.index("--run") + 1] if "--run" in ARGS else None
SHOW_CALLS = "--calls" in ARGS
OPENING = 10_000_000_000          # $10,000.000000 in the Account's wallet when the story starts (the shares run states its own)
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
fails = []

def b58decode(s):
    n = 0
    for c in s: n = n * 58 + B58.index(c)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return b"\0" * (len(s) - len(s.lstrip("1"))) + raw

def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for attempt in range(12):
        try:
            req = urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json"})
            out = json.load(urllib.request.urlopen(req, timeout=60))
            if "error" in out and out["error"].get("code") == 429: raise urllib.error.HTTPError(RPC, 429, "", None, None)
            return out
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(1.5 * (attempt + 1))
    raise SystemExit("the RPC kept answering 429; try again or pass --rpc")

def call_line(sig):
    return ("curl -s %s -H 'Content-Type: application/json' -d '{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"getTransaction\","
            "\"params\":[\"%s\",{\"encoding\":\"json\",\"maxSupportedTransactionVersion\":1}]}'" % (RPC, sig))

SHARES = {"on": False, "unit": 1}
def money(units):
    if SHARES["on"]:
        u = SHARES["unit"]; whole, part = units // u, units % u
        return "%s%s shares" % (format(whole, ","), (".%s" % str(part).rjust(len(str(u)) - 1, "0")) if u > 1 and part else "")
    return "$%s.%06d" % (format(units // 1_000_000, ","), units % 1_000_000)

def check(ok, text):
    print(("ok    " if ok else "FAIL  ") + text)
    if not ok: fails.append(text)

def fetch(sig):
    out = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 1, "commitment": "finalized"}])
    time.sleep(0.35)
    return out.get("result")

def token_amounts(meta, keys, wallet, mint):
    """(the wallet's balance, the largest other holder's key and balance) before and after, in base units."""
    def read(rows):
        mine, other = None, {}
        for r in rows:
            if r["mint"] != mint: continue
            amount = int(r["uiTokenAmount"]["amount"])
            if r["owner"] == wallet: mine = amount
            else: other[r["owner"]] = amount
        return mine, other
    return read(meta.get("preTokenBalances") or []), read(meta.get("postTokenBalances") or [])

def instruction_bytes(tx):
    msg = tx["transaction"]["message"]
    blob = b""
    for ins in msg["instructions"]: blob += b58decode(ins["data"])
    for group in tx["meta"].get("innerInstructions") or []:
        for ins in group["instructions"]: blob += b58decode(ins["data"])
    return blob

def run(name, data):
    print("\n=== %s run: Account %s ===" % (name, data["account"]))
    print("    programs: PrincipalRegistry %s, ClaimsCore %s" % (data["programs"]["principal_registry"], data["programs"]["claims_core"]))
    wallet, mint = data["wallet"], data["mint"]
    SHARES["on"] = data.get("asset") == "share"; SHARES["unit"] = 10 ** data.get("decimals", 0)
    opening = data.get("opening", OPENING)
    names = {v: k for k, v in data["programs"].items()}
    print("\n  setup")
    setup_times = {}
    for s in data["setup"]:
        tx = fetch(s["signature"])
        if tx: setup_times[s["n"]] = tx.get("blockTime")
        check(tx is not None and tx.get("version") == 1 and tx["meta"]["err"] is None, "setup %2d landed, version 1: %s" % (s["n"], s["what"]))
        if SHOW_CALLS: print("        " + call_line(s["signature"]))
    print("\n  the story")
    account, taker_key, taker = opening, None, 0
    times, landed, refused = {}, 0, 0
    for s in data["steps"]:
        tx = fetch(s["signature"])
        if tx is None:
            check(False, "step %2d is on chain" % s["n"]); continue
        meta, keys = tx["meta"], tx["transaction"]["message"]["accountKeys"]
        times[s["n"]] = tx.get("blockTime")
        head = "step %2d %s" % (s["n"], s["what"])
        check(tx.get("version") == 1, head + ": on chain, finalized, version 1 (slot %s)" % tx["slot"])
        logs = meta.get("logMessages") or []
        if s["outcome"] == "landed":
            landed += 1
            check(meta["err"] is None, "        landed")
        else:
            refused += 1
            err = meta["err"]
            number = None
            try: number = err["InstructionError"][1]["Custom"]
            except Exception: pass
            line = next((l for l in logs if "Error Code: %s." % s["error"] in l and "Error Number: %s." % number in l), None)
            failed = next((l.split()[1] for l in logs if l.startswith("Program ") and " failed: " in l), None)
            check(err is not None and number == s["error_number"] and line is not None,
                  "        refused: %s, error %s (the program's own log names it)" % (s["error"], number))
            check(names.get(failed) == s["error_program"], "        raised by %s (%s)" % (s["error_program"], failed))
        (pre_mine, pre_other), (post_mine, post_other) = token_amounts(meta, keys, wallet, mint)
        if pre_mine is not None:
            check(pre_mine == account, "        the Account's wallet held %s before, continuing from the last step" % money(pre_mine))
            for k, v in post_other.items():
                if taker_key is None and v > 0: taker_key = k
            if taker_key is not None and taker_key in pre_other:
                check(pre_other[taker_key] == taker, "        the taker held %s before" % money(pre_other[taker_key]))
            moved = pre_mine - post_mine
            gained = post_other.get(taker_key, taker) - pre_other.get(taker_key, taker) if taker_key else 0
            if s["outcome"] == "refused":
                check(moved == 0 and gained == 0, "        nothing moved")
            else:
                check(moved == gained and moved == s.get("moves", 0), "        moved %s from the Account's wallet to the taker" % money(moved))
            account, taker = post_mine, post_other.get(taker_key, taker) if taker_key else taker
        else:
            check(s.get("moves", 0) == 0, "        no token account is touched")
        if "signatures" in s:
            got = tx["transaction"]["message"]["header"]["numRequiredSignatures"]
            check(got == s["signatures"] == 3, "        three signatures: the fee payer and two guardians")
        if "asks" in s:
            check(int(s["asks"]).to_bytes(8, "little") in instruction_bytes(tx), "        the amount asked for, %s, is in the transaction" % money(s["asks"]))
        print("        after: the Account holds %s, the taker holds %s" % (money(account), money(taker)))
        if SHOW_CALLS: print("        " + call_line(s["signature"]))
    print("\n  totals")
    print("        %d story transactions: %d landed, %d refused" % (landed + refused, landed, refused))
    check(account + taker == opening, "        nothing is lost: %s + %s = %s" % (money(account), money(taker), money(opening)))
    ex = data.get("expect", {})
    if "account_after" in ex:
        check(account == ex["account_after"] and taker == ex["taker_after"], "        the Account ends with %s and the taker with %s" % (money(account), money(taker)))
    w = data.get("waits", {})
    if w.get("first_take") in times and w.get("refill_take") in times:
        gap = times[w["refill_take"]] - times[w["first_take"]]
        if "allowance_set_in_setup" in w:
            since_set = times[w["refill_take"]] - setup_times[w["allowance_set_in_setup"]]
            print("        %d seconds passed between the first take and the take after the refill" % gap)
            check(since_set >= w["refill_seconds"], "        %d seconds passed between the setting of the allowance and the take after the refill (at least %d, one whole unit's refill)" % (since_set, w["refill_seconds"]))
        else:
            check(gap >= w["refill_seconds"], "        %d seconds passed between the first take and the take after the refill (at least %d)" % (gap, w["refill_seconds"]))
    if w.get("key_asked") in times and w.get("key_change_refused") in times:
        gap = times[w["key_change_refused"]] - times[w["key_asked"]]
        check(gap >= w["owner_wait_seconds"], "        %d seconds passed between the forged key's request to replace the owner's key and its refused attempt to finish it (at least %d)" % (gap, w["owner_wait_seconds"]))
    if w.get("lock") in times and w.get("completion") in times:
        gap = times[w["completion"]] - times[w["lock"]]
        check(gap >= w["owner_wait_seconds"], "        %d seconds passed between the guardians' lock and the completed recovery (at least %d)" % (gap, w["owner_wait_seconds"]))
    if "new_owner_key" in ex:
        info = rpc("getAccountInfo", [data["account"], {"encoding": "base64", "commitment": "finalized"}])["result"]["value"]
        raw = base64.b64decode(info["data"][0])
        check(info["owner"] == data["programs"]["principal_registry"], "        the Account is still at %s, held by PrincipalRegistry" % data["account"])
        check(b58decode(ex["new_owner_key"]) in raw and b58decode(ex["old_owner_key"]) not in raw,
              "        its record now names the new key %s and no longer the old one %s" % (ex["new_owner_key"], ex["old_owner_key"]))
        bal = rpc("getTokenAccountBalance", [data["wallet_token_account"], {"commitment": "finalized"}])["result"]["value"]["amount"]
        check(int(bal) == account, "        read from the chain now, the Account's wallet holds %s" % money(int(bal)))

def main():
    data = json.load(open(os.path.join(HERE, "steps.json")))
    version = rpc("getVersion", [])["result"]["solana-core"]
    genesis = rpc("getGenesisHash", [])["result"]
    print("RPC %s, node %s, genesis %s" % (RPC, version, genesis))
    check(genesis == data["devnet_genesis"], "this is Solana devnet")
    for name in data["runs"]:
        if ONLY and ONLY != name: continue
        run(name, data["runs"][name])
    print()
    if fails:
        print("RESULT: %d check(s) failed" % len(fails)); sys.exit(1)
    print("RESULT: every transaction and every balance as listed")

if __name__ == "__main__":
    main()
