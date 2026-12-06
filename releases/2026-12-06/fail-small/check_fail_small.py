#!/usr/bin/env python3
"""Check a fail-small record of December 6, 2026 against Solana devnet.

Standard library only. It reads record.json in the folder you name, the
record.raw.json beside it and errors.json beside this script, then asks a public devnet RPC for
every transaction the record lists and for the four programs, and confirms:

  the files
  - record.raw.json has the sha256 the record states;
  - the record differs from the raw record only in its titles and added fields;
  the programs
  - each program's bytes on chain have the sha256, length, upgrade authority
    and last-deployed slot the record states, and that slot is before the
    run's first transaction: the programs the run used are the ones there now;
  every transaction (these are version 1 transactions)
  - it is on chain, finalized, version 1, in the slot and at the block time
    the record gives, paid for and signed by the keys the record lists;
  - it landed or was refused as listed; a refusal carries the listed error by
    name in the program's own log, and the number in the transaction equals
    the number errors.json gives that name for that program;
  - the token balances in the transaction's own metadata continue from the
    previous step and equal the record's; a refused step moved nothing;
  - where an amount was asked for, that amount is in the transaction;
  the waits, from block times
  - the refill, the wait on the key change, and the wait on the recovery;
  the end
  - the Account is at the same address under PrincipalRegistry, its record
    names the new owner key and not the old one, and its wallet holds what
    the record says.

It exits with an error if anything differs.

  python3 check_fail_small.py <folder>
  python3 check_fail_small.py <folder> --rpc https://api.devnet.solana.com --calls
"""
import json, sys, time, urllib.request, urllib.error, base64, os, hashlib

ARGS = sys.argv[1:]
RPC = "https://api.devnet.solana.com"
if "--rpc" in ARGS:
    i = ARGS.index("--rpc"); RPC = ARGS[i + 1]; del ARGS[i:i + 2]
SHOW_CALLS = "--calls" in ARGS
ARGS = [a for a in ARGS if a != "--calls"]
FOLDER = ARGS[0] if ARGS else "."
GENESIS = "EtWTRABZaYq6iMfeYKouRu166VU2xqa1wcaWoxPkrZBG"
LOADER = "BPFLoaderUpgradeab1e11111111111111111111111"
NAMES = {"principal_registry": "PrincipalRegistry", "claims_core": "ClaimsCore", "pool_issuer": "PoolIssuer", "delivery_rules": "DeliveryRules"}
# Amounts asked for, in base units (six decimals), by story step.
ASKS = {1: 200_000_000, 2: 9_800_000_000, 3: 9_800_000_000, 6: 8_333_334, 7: 8_000_000, 12: 1_000_000}
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
fails = []

def b58decode(s):
    n = 0
    for c in s: n = n * 58 + B58.index(c)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return b"\0" * (len(s) - len(s.lstrip("1"))) + raw

def b58encode(b):
    n = int.from_bytes(b, "big"); out = ""
    while n: n, r = divmod(n, 58); out = B58[r] + out
    return "1" * (len(b) - len(b.lstrip(b"\0"))) + out

def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for attempt in range(12):
        try:
            req = urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json"})
            out = json.load(urllib.request.urlopen(req, timeout=120))
            if "error" in out and out["error"].get("code") == 429: raise urllib.error.HTTPError(RPC, 429, "", None, None)
            return out
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(1.5 * (attempt + 1))
    raise SystemExit("the RPC kept answering 429; try again or pass --rpc")

def call_line(sig):
    return ("curl -s %s -H 'Content-Type: application/json' -d '{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"getTransaction\","
            "\"params\":[\"%s\",{\"encoding\":\"json\",\"maxSupportedTransactionVersion\":1}]}'" % (RPC, sig))

def check(ok, text):
    print(("ok    " if ok else "FAIL  ") + text)
    if not ok: fails.append(text)

def units(text):
    whole, _, part = str(text).partition(".")
    return int(whole) * 1_000_000 + int((part + "000000")[:6])

def fetch(sig):
    out = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 1, "commitment": "finalized"}])
    time.sleep(0.35)
    return out.get("result")

def sha_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def instruction_bytes(tx):
    blob = b""
    for ins in tx["transaction"]["message"]["instructions"]: blob += b58decode(ins["data"])
    for group in tx["meta"].get("innerInstructions") or []:
        for ins in group["instructions"]: blob += b58decode(ins["data"])
    return blob

def files(rec, label):
    print("\n  the files")
    prov = rec["provenance"]
    raw_path = os.path.join(FOLDER, prov["raw"]["file"])
    check(sha_file(raw_path) == prov["raw"]["sha256"], "%s has the sha256 the record states" % prov["raw"]["file"])
    raw = json.load(open(raw_path))
    same = True
    for part in ("setup", "steps"):
        same = same and len(raw[part]) == len(rec[part])
        for a, b in zip(raw[part], rec[part]):
            for k in a:
                if k != "title" and a[k] != b.get(k): same = False
    for k in raw:
        if k in ("setup", "steps"): continue
        if k == "settings": same = same and all(rec[k].get(j) == v for j, v in raw[k].items())
        else: same = same and raw[k] == rec.get(k)
    check(same, "the record differs from the raw record only in its titles and in fields it adds")
    errors = {}
    listed = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "errors.json")))["errors"]
    for e in listed: errors.setdefault(e["program"], {})[e["name"]] = e["number"]
    print("      errors.json lists %d errors; the programs' full interface files are not in this release" % len(listed))
    return errors

def programs(rec, first_slot):
    print("\n  the programs")
    build = rec["provenance"]["build"]
    for name, p in build["programs"].items():
        info = rpc("getAccountInfo", [p["address"], {"encoding": "base64", "commitment": "finalized"}])["result"]["value"]
        head = base64.b64decode(info["data"][0])
        data_address = b58encode(head[4:36])
        got = rpc("getAccountInfo", [data_address, {"encoding": "base64", "commitment": "finalized"}])["result"]["value"]
        blob = base64.b64decode(got["data"][0])
        slot = int.from_bytes(blob[4:12], "little")
        authority = b58encode(blob[13:45]) if blob[12] == 1 else None
        code = blob[45:]
        digest = hashlib.sha256(code).hexdigest()
        check(info["owner"] == LOADER and digest == p["sha256"],
              "%s %s: %s bytes on chain, sha256 %s, as the record states" % (NAMES[name], p["address"], format(len(code), ","), digest))
        check(slot == p["last_deployed_slot"] and slot < first_slot,
              "        last deployed in slot %d, before the run's first transaction (slot %d), and not replaced since" % (slot, first_slot))
        check(authority == build["upgrade_authority"], "        upgrade authority %s" % authority)
        time.sleep(0.5)

def run(rec, errors):
    wallet, mint = rec["account"]["wallet"], rec["account"]["mint"]
    names = {v: k for k, v in rec["programs"].items()}
    label = rec["settings"]["asset_name"]
    def money(u): return "%s.%06d %s" % (format(u // 1_000_000, ","), u % 1_000_000, label)
    def common(s, tx, head):
        msg = tx["transaction"]["message"]; keys = msg["accountKeys"]
        signers = keys[:msg["header"]["numRequiredSignatures"]]
        stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(tx["blockTime"]))
        check(tx.get("version") == 1 and tx["slot"] == s["slot"] and tx["blockTime"] == s["block_time"] and stamp == s["at"],
              head + ": finalized, version 1, slot %d, block time %s" % (tx["slot"], stamp))
        check(signers[0] == s["fee_payer"] and signers == s["signers"], "        fee payer and %d signer(s) as the record lists" % len(signers))
    print("\n  setup")
    setup_slots = []
    for s in rec["setup"]:
        tx = fetch(s["signature"])
        if tx is None: check(False, "setup %2d is on chain" % s["n"]); continue
        setup_slots.append(tx["slot"])
        common(s, tx, "setup %2d %s" % (s["n"], s["title"]))
        check(tx["meta"]["err"] is None and s["outcome"] == "landed", "        landed")
        if SHOW_CALLS: print("        " + call_line(s["signature"]))
    print("\n  the story")
    account, taker_key, taker = units(rec["setup"][-1]["account_balance_after"]), None, 0
    opening = account
    times, landed, refused, wallet_token = {}, 0, 0, None
    for s in rec["steps"]:
        tx = fetch(s["signature"])
        if tx is None: check(False, "step %2d is on chain" % s["n"]); continue
        meta, keys = tx["meta"], tx["transaction"]["message"]["accountKeys"]
        times[s["n"]] = tx["blockTime"]
        common(s, tx, "step %2d %s" % (s["n"], s["title"]))
        logs = meta.get("logMessages") or []
        if s["outcome"] == "landed":
            landed += 1; check(meta["err"] is None and s["error"] is None, "        landed")
        else:
            refused += 1
            try: number = meta["err"]["InstructionError"][1]["Custom"]
            except Exception: number = None
            failed = next((l.split()[1] for l in logs if l.startswith("Program ") and " failed: " in l), None)
            line = next((l for l in logs if "Error Code: %s." % s["error"] in l and "Error Number: %s." % number in l), None)
            program = names.get(failed)
            check(number is not None and line is not None, "        refused: %s, error %s, named in the program's own log" % (s["error"], number))
            check(program is not None and errors.get(program, {}).get(s["error"]) == number,
                  "        raised by %s (%s); errors.json gives %s the number %s" % (NAMES.get(program, "?"), failed, s["error"], number))
        pre = {(r["owner"]): int(r["uiTokenAmount"]["amount"]) for r in meta.get("preTokenBalances") or [] if r["mint"] == mint}
        post = {(r["owner"]): int(r["uiTokenAmount"]["amount"]) for r in meta.get("postTokenBalances") or [] if r["mint"] == mint}
        if wallet in pre:
            if wallet_token is None:
                wallet_token = keys[next(r["accountIndex"] for r in meta["postTokenBalances"] if r["owner"] == wallet and r["mint"] == mint)]
            if taker_key is None: taker_key = next((k for k, v in post.items() if k != wallet and v > 0), None)
            check(pre[wallet] == account, "        the Account's wallet held %s before, continuing from the last step" % money(pre[wallet]))
            if taker_key in pre: check(pre[taker_key] == taker, "        the taker held %s before" % money(pre[taker_key]))
            moved = pre[wallet] - post[wallet]
            gained = post.get(taker_key, taker) - pre.get(taker_key, taker) if taker_key else 0
            if s["outcome"] == "refused": check(moved == 0 and gained == 0 and s["moved"] is None, "        nothing moved")
            else: check(moved == gained == (units(s["moved"]) if s["moved"] else 0), "        moved %s from the Account's wallet to the taker" % money(moved))
            account, taker = post[wallet], post.get(taker_key, taker) if taker_key else taker
        else:
            check(s["moved"] is None, "        no token account is touched")
        check(units(s["account_balance_after"]) == account and units(s["attacker_balance_after"]) == taker,
              "        after: the Account holds %s and the taker %s, as the record says" % (money(account), money(taker)))
        if s["actor"] == "guardians":
            check(len(s["signers"]) == 1 + rec["settings"]["lock_threshold"], "        signed by the fee payer and %d guardians" % rec["settings"]["lock_threshold"])
        if s["n"] in ASKS:
            check(ASKS[s["n"]].to_bytes(8, "little") in instruction_bytes(tx), "        the amount asked for, %s, is in the transaction" % money(ASKS[s["n"]]))
        if SHOW_CALLS: print("        " + call_line(s["signature"]))
    print("\n  totals")
    c = rec["counts"]
    check((len(rec["setup"]), landed + refused, landed, refused) == (c["setup"], c["steps"], c["landed"], c["refused"]),
          "        %d story transactions: %d landed, %d refused" % (landed + refused, landed, refused))
    check(account + taker == opening, "        nothing is lost: %s + %s = %s" % (money(account), money(taker), money(opening)))
    r = rec["result"]
    check(account == units(r["account_balance"]) and taker == units(r["attacker_took"]), "        the Account ends with %s and the taker with %s" % (money(account), money(taker)))
    w, st = rec["waits"], rec["settings"]
    print("\n  the waits, from block times")
    gap = times[7] - times[1]
    check(gap >= w["refill_seconds"], "        %s seconds between the first take and the take after the refill (at least %s)" % (format(gap, ","), format(w["refill_seconds"], ",")))
    early = times[6] - times[1]
    refilled = early * units(st["allowance_per_day"]) // st["allowance_period_seconds"]
    check(refilled < ASKS[6], "        at step 6, %s seconds in, the allowance had refilled %s: less than the %s asked for" % (format(early, ","), money(refilled), money(ASKS[6])))
    gap = times[14] - times[4]
    check(gap >= w["owner_wait_seconds"], "        %s seconds between the request to replace the owner's key and the refused attempt to finish it (at least %s)" % (format(gap, ","), format(w["owner_wait_seconds"], ",")))
    gap = times[15] - times[8]
    check(gap >= w["owner_wait_seconds"], "        %s seconds between the guardians' lock and the completed recovery (at least %s)" % (format(gap, ","), format(w["owner_wait_seconds"], ",")))
    print("\n  the end, read from the chain now")
    info = rpc("getAccountInfo", [rec["account"]["address"], {"encoding": "base64", "commitment": "finalized"}])["result"]["value"]
    raw = base64.b64decode(info["data"][0])
    check(info["owner"] == rec["programs"]["principal_registry"], "        the Account is still at %s, held by PrincipalRegistry" % rec["account"]["address"])
    check(b58decode(r["owner_key_after"]) in raw and b58decode(r["owner_key_before"]) not in raw,
          "        its record names the new owner key %s and no longer the old one %s" % (r["owner_key_after"], r["owner_key_before"]))
    bal = rpc("getTokenAccountBalance", [wallet_token, {"commitment": "finalized"}])["result"]["value"]["amount"]
    check(int(bal) == account, "        the Account's wallet holds %s" % money(int(bal)))
    return min(setup_slots)

def main():
    rec = json.load(open(os.path.join(FOLDER, "record.json")))
    version = rpc("getVersion", [])["result"]["solana-core"]
    genesis = rpc("getGenesisHash", [])["result"]
    print("RPC %s, node %s, genesis %s" % (RPC, version, genesis))
    check(genesis == GENESIS and rec["network"] == "devnet", "this is Solana devnet")
    print("\n=== %s run: Account %s ===" % (rec["mode"], rec["account"]["address"]))
    print("    %s" % rec["settings"]["scale"])
    errors = files(rec, rec["mode"])
    first_slot = run(rec, errors)
    programs(rec, first_slot)
    print()
    if fails:
        print("RESULT: %d check(s) failed" % len(fails)); sys.exit(1)
    print("RESULT: every file, program, transaction, balance and wait as the record states")

if __name__ == "__main__":
    main()
