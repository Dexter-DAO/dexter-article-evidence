#!/usr/bin/env python3
"""Check an every-passkey-forged record of December 9, 2026 against Solana devnet.

Standard library only. It reads record.json in the folder you name, the raw/
files beside it and errors.json beside this script, then asks a public devnet
RPC for every transaction the record lists and for the programs, and confirms:

  the files
  - each file in raw/ has the sha256 the record states, and the record
    differs from them only in its titles and in fields it adds;
  every transaction (version 1 transactions)
  - it is on chain, finalized, version 1, in the slot and at the block time
    the record gives, paid for and signed by the keys the record lists;
  - it landed or was refused as listed; a refusal carries the listed error by
    name in the program's own log, with the number errors.json gives it;
  - on each Account, the token balances in the transactions' own metadata
    continue from step to step and equal the record's; a refused step moved
    nothing; an amount asked for is in the transaction;
  - the seller's custody received each order from the issuer's escrow;
  the guardians and the completion keys
  - Account 1's lock carries the signatures of two of its Ed25519 guardians;
  - each recovery was completed by a transaction whose only signer is a key
    that signs nothing else in the record and is none of the record's named
    keys, funded by the transfer the record lists; it paid that
    transaction's fee and nothing else;
  the waits, from block times
  the end, read from the chain now
  - each Account is at its address under PrincipalRegistry, its record names
    the new owner key, and its wallet holds what the record says;
  the programs
  - the four Account programs have the sha256, upgrade authority and
    last-deployed slot the record states. The wallet program, Swig, belongs
    to another party: its bytes are compared, and a later redeployment is
    reported, not counted as a difference in the record.

It exits with an error if anything differs.

  python3 check_every_passkey_forged.py <folder>
  python3 check_every_passkey_forged.py <folder> --rpc https://api.devnet.solana.com --calls
"""
import json, sys, time, urllib.request, urllib.error, base64, os, hashlib

ARGS = sys.argv[1:]
RPC = "https://api.devnet.solana.com"
if "--rpc" in ARGS:
    i = ARGS.index("--rpc"); RPC = ARGS[i + 1]; del ARGS[i:i + 2]
SHOW_CALLS = "--calls" in ARGS
ARGS = [a for a in ARGS if a != "--calls"]
FOLDER = ARGS[0] if ARGS else "."
HERE = os.path.dirname(os.path.abspath(__file__))
GENESIS = "EtWTRABZaYq6iMfeYKouRu166VU2xqa1wcaWoxPkrZBG"
NAMES = {"principal_registry": "PrincipalRegistry", "claims_core": "ClaimsCore", "pool_issuer": "PoolIssuer", "delivery_rules": "DeliveryRules", "swig": "Swig"}
ADDED = {"slot", "block_time", "fee_payer", "signers", "asked"}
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

def money(u): return "%s.%06d Test USD" % (format(u // 1_000_000, ","), u % 1_000_000)

def fetch(sig):
    out = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 1, "commitment": "finalized"}])
    time.sleep(0.35)
    return out.get("result")

def instruction_bytes(tx):
    blob = b""
    for ins in tx["transaction"]["message"]["instructions"]: blob += b58decode(ins["data"])
    for group in tx["meta"].get("innerInstructions") or []:
        for ins in group["instructions"]: blob += b58decode(ins["data"])
    return blob

def tokens(rows, mint):
    return {r["owner"]: int(r["uiTokenAmount"]["amount"]) for r in rows or [] if r["mint"] == mint}

def files(rec):
    print("\n  the files")
    prov = rec["provenance"]
    raw = {}
    for name, e in prov["raw"].items():
        path = os.path.join(FOLDER, e["file"])
        check(hashlib.sha256(open(path, "rb").read()).hexdigest() == e["sha256"], "%s has the sha256 the record states" % e["file"])
        raw[name] = json.load(open(path))
    same = raw["chain-before.json"] == rec["programs_before"] and raw["chain-after.json"] == rec["programs_after"]
    for name, key in (("record-market.json", "market"), ("record-account-1.json", "account-1"), ("record-account-2.json", "account-2")):
        a, b = raw[name], rec[key]
        same = same and set(b) - set(a) <= {"completion_cost"} and set(a) <= set(b)
        for k in a:
            if k not in ("setup", "steps"): same = same and a[k] == b[k]; continue
            same = same and len(a[k]) == len(b[k])
            for x, y in zip(a[k], b[k]):
                same = same and set(y) - set(x) <= ADDED and all(x[j] == y[j] for j in x if j != "title")
    check(same, "the record differs from the raw files only in its titles and in fields it adds")
    errors = {}
    listed = json.load(open(os.path.join(HERE, "errors.json")))["errors"]
    for e in listed: errors.setdefault(e["program"], {})[e["name"]] = e["number"]
    print("      errors.json lists %d errors; the programs' full interface files are not in this release" % len(listed))
    return errors

class Run:
    def __init__(self, rec, errors):
        self.rec, self.errors = rec, errors
        self.names = {v["program"]: k for k, v in rec["programs_before"].items() if isinstance(v, dict)}
        self.signed = {}      # key -> number of transactions it signs in the record
        self.first_slot = None
        self.landed = self.refused = self.count = 0

    def common(self, s, head):
        tx = fetch(s["signature"])
        if tx is None:
            check(False, head + ": on chain"); return None
        self.count += 1
        msg = tx["transaction"]["message"]
        signers = msg["accountKeys"][:msg["header"]["numRequiredSignatures"]]
        for k in signers: self.signed[k] = self.signed.get(k, 0) + 1
        if self.first_slot is None or tx["slot"] < self.first_slot: self.first_slot = tx["slot"]
        stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(tx["blockTime"]))
        check(tx.get("version") == 1 and tx["slot"] == s["slot"] and tx["blockTime"] == s["block_time"] and stamp == s.get("at", stamp),
              head + ": finalized, version 1, slot %d, block time %s" % (tx["slot"], stamp))
        if "signers" in s:
            check(signers[0] == s["fee_payer"] and signers == s["signers"], "        fee payer and %d signer(s) as the record lists" % len(signers))
        logs = tx["meta"].get("logMessages") or []
        if s["outcome"] == "landed":
            self.landed += 1; check(tx["meta"]["err"] is None and s.get("error") is None, "        landed")
        else:
            self.refused += 1
            try: number = tx["meta"]["err"]["InstructionError"][1]["Custom"]
            except Exception: number = None
            failed = next((l.split()[1] for l in logs if l.startswith("Program ") and " failed: " in l), None)
            line = next((l for l in logs if "Error Code: %s." % s["error"] in l and "Error Number: %s." % number in l), None)
            program = self.names.get(failed)
            check(number is not None and line is not None, "        refused: %s, error %s, named in the program's own log" % (s["error"], number))
            check(program is not None and self.errors.get(program, {}).get(s["error"]) == number,
                  "        raised by %s (%s); errors.json gives %s the number %s" % (NAMES.get(program, "?"), failed, s["error"], number))
        if SHOW_CALLS: print("        " + call_line(s["signature"]))
        return tx

    def market(self):
        print("\n  the market: the token, the issuer, the seller")
        for s in self.rec["market"]["steps"]:
            self.common(s, "market %d %s" % (s["n"], s["title"]))

    def account(self, key, label, seller_state):
        a = self.rec[key]; wallet, mint = a["account"]["wallet"], a["account"]["mint"]
        print("\n=== %s: %s ===" % (label, a["account"]["address"]))
        print("    %s; guardians: %s" % (a["account"]["kind"], a["settings"]["guardian_family"]))
        print("\n  setup")
        for s in a["setup"]:
            self.common(s, "setup %2d %s" % (s["n"], s["title"]))
        print("\n  the steps")
        held = units(a["result"]["held"]); account, taker_key, taker = held, None, 0
        times, signers = {}, {}
        for s in a["steps"]:
            tx = self.common(s, "step %2d %s" % (s["n"], s["title"]))
            if tx is None: continue
            meta = tx["meta"]; times[s["n"]] = tx["blockTime"]; signers[s["n"]] = s["signers"]
            pre, post = tokens(meta.get("preTokenBalances"), mint), tokens(meta.get("postTokenBalances"), mint)
            if wallet in pre:
                if taker_key is None: taker_key = next((k for k, v in post.items() if k != wallet and v > pre.get(k, 0)), None)
                check(pre[wallet] == account, "        the Account's wallet held %s before, continuing from the last step" % money(pre[wallet]))
                if taker_key in pre: check(pre[taker_key] == taker, "        the taker held %s before" % money(pre[taker_key]))
                moved = pre[wallet] - post[wallet]
                gained = post.get(taker_key, taker) - pre.get(taker_key, taker) if taker_key else 0
                if s["outcome"] == "refused": check(moved == 0 and gained == 0 and s["moved"] is None, "        nothing moved")
                else: check(moved == gained == (units(s["moved"]) if s["moved"] else 0), "        moved %s from the Account's wallet to the taker" % money(moved))
                account, taker = post[wallet], post.get(taker_key, taker) if taker_key else taker
            elif s["actor"] == "a collector with no role":
                gains = {k: post[k] - pre.get(k, 0) for k in post if post[k] != pre.get(k, 0)}
                up = [k for k, v in gains.items() if v > 0]; down = [k for k, v in gains.items() if v < 0]
                ok = len(up) == 1 and len(down) == 1 and gains[up[0]] == -gains[down[0]] == units(s["moved"])
                if ok:
                    seller_state.setdefault("custody", up[0]); seller_state.setdefault("escrow", down[0])
                    ok = up[0] == seller_state["custody"] and down[0] == seller_state["escrow"] and pre.get(up[0], 0) == seller_state["held"]
                    seller_state["held"] = post[up[0]]; seller_state["mint"] = mint
                    seller_state["token_account"] = tx["transaction"]["message"]["accountKeys"][next(r["accountIndex"] for r in meta["postTokenBalances"] if r["owner"] == up[0] and r["mint"] == mint)]
                check(ok, "        %s moved from the issuer's escrow to the seller's custody, which now holds %s" % (money(units(s["moved"])), money(seller_state["held"])))
                check(wallet not in pre and wallet not in post, "        the Account's wallet is not touched")
            else:
                check(s["moved"] is None, "        no token account is touched")
            if s["actor"] != "a collector with no role" or True:
                check(units(s["account_balance_after"]) == account and units(s["attacker_balance_after"]) == taker,
                      "        after: the Account holds %s and the taker %s, as the record says" % (money(account), money(taker)))
            if "asked" in s:
                check(units(s["asked"]).to_bytes(8, "little") in instruction_bytes(tx), "        the amount asked for, %s, is in the transaction" % money(units(s["asked"])))
        print("\n  totals")
        c = a["counts"]; n_land = sum(1 for s in a["steps"] if s["outcome"] == "landed"); n_ref = len(a["steps"]) - n_land
        check((len(a["setup"]), len(a["steps"]), n_land, n_ref) == (c["setup"], c["steps"], c["landed"], c["refused"]),
              "        %d setup transactions; %d steps: %d landed, %d refused" % (len(a["setup"]), len(a["steps"]), n_land, n_ref))
        r = a["result"]
        check(account + taker == held, "        nothing is lost: %s + %s = %s" % (money(account), money(taker), money(held)))
        check(account == units(r["account_balance"]) and taker == units(r["forger_took"]), "        the Account ends with %s and the taker with %s" % (money(account), money(taker)))
        share = "%.2f%%" % (100 * taker / held)
        check(share == r["forger_took_share"], "        the taker's share of what the Account held: %s" % share)
        step = {s["n"]: s for s in a["steps"]}
        find = lambda text: next((s["n"] for s in a["steps"] if text in s["title"]), None)
        lock, done = find("lock the Account and start a recovery"), find("completes the recovery")
        st, w = a["settings"], a["waits"]
        print("\n  the guardians and the completion key")
        gset = set(a["account"]["guardians"])
        if st["guardian_family"] == "Ed25519":
            n = len(gset & set(signers[lock]))
            check(n >= st["lock_threshold"], "        the lock carries the signatures of %d of the Account's three Ed25519 guardians" % n)
        else:
            check(not (gset & set(signers[lock])), "        the lock carries no guardian's Ed25519 signature: this Account's guardians are passkeys")
        rv = a["recovery"]; completer = rv["completed_by"]
        named = set(a["account"]["guardians"]) | {a["account"]["address"], a["account"]["wallet"], a["account"]["budget"], rv["owner_before"], rv["owner_after"], self.rec["payer"], self.rec["market"]["issuer"], self.rec["market"]["seller"]}
        check(signers[done] == [completer], "        the recovery was completed by a transaction whose only signer is %s" % completer)
        check(completer not in named, "        that key is none of the keys the record names for this Account, the market or the fee payer")
        self.completers = getattr(self, "completers", []) + [completer]
        fund = next((f for f in self.rec["funding"] if f["to"] == completer), None)
        check(fund is not None and fund["from"] == self.rec["payer"] and fund["lamports"] == rv["completer_funding"]["lamports"] and fund["to_balance_before"] == 0 and fund["slot"] < step[done]["slot"],
              "        it held nothing until the run's fee payer sent it %s lamports, before the completion" % format(rv["completer_funding"]["lamports"], ","))
        cc = a["completion_cost"]; ctx = fetch(step[done]["signature"]); cm = ctx["meta"]; ck = ctx["transaction"]["message"]["accountKeys"]
        change = {ck[i]: cm["postBalances"][i] - cm["preBalances"][i] for i in range(len(ck)) if cm["postBalances"][i] != cm["preBalances"][i]}
        check(cm["fee"] == cc["fee_lamports"] and change.get(completer) == -cm["fee"] == cc["completion_key_balance_change"],
              "        it paid its transaction's fee, %s lamports, and nothing else" % format(cm["fee"], ","))
        check(change.get(cc["closed_record_rent_returned_to"]) == cc["closed_record_rent_lamports"] and cc["closed_record_rent_returned_to"] == self.rec["payer"] and len(change) == 3 and sum(change.values()) == -cm["fee"],
              "        the closed request record's rent, %s lamports, went back to the run's fee payer" % format(cc["closed_record_rent_lamports"], ","))
        print("\n  the waits, from block times")
        take, refill, over = find("withdraws 200"), find("the allowance has refilled"), find("one unit more than")
        if refill:
            gap = times[refill] - times[take]
            check(gap >= w["refill_seconds"], "        %s seconds between the first take and the take after the refill (at least %s)" % (format(gap, ","), format(w["refill_seconds"], ",")))
            early = times[over] - times[take]; grown = early * units(st["allowance_per_day"]) // st["allowance_period_seconds"]
            check(grown < units(step[over]["asked"]), "        at step %d, %s seconds in, the allowance had refilled %s: less than the %s asked for" % (over, format(early, ","), money(grown), money(units(step[over]["asked"]))))
        asked, finish = find("asks to replace the owner's key"), find("tries to finish replacing")
        if asked and finish:
            gap = times[finish] - times[asked]
            check(gap >= w["owner_wait_seconds"], "        %s seconds between the request to replace the owner's key and the refused attempt to finish it (at least %s)" % (format(gap, ","), format(w["owner_wait_seconds"], ",")))
        gap = times[done] - times[lock]
        check(gap >= w["owner_wait_seconds"], "        %s seconds between the guardians' lock and the completed recovery (at least %s)" % (format(gap, ","), format(w["owner_wait_seconds"], ",")))
        print("\n  the end, read from the chain now")
        info = rpc("getAccountInfo", [a["account"]["address"], {"encoding": "base64", "commitment": "finalized"}])["result"]["value"]
        data = base64.b64decode(info["data"][0])
        check(info["owner"] == a["programs"]["principal_registry"], "        the Account is still at %s, held by PrincipalRegistry" % a["account"]["address"])
        check(b58decode(rv["owner_after"]) in data and rv["address_unchanged"] is True, "        its record names the new owner key %s" % rv["owner_after"])
        held_now = rpc("getTokenAccountsByOwner", [wallet, {"mint": mint}, {"encoding": "jsonParsed", "commitment": "finalized"}])["result"]["value"]
        total = sum(int(x["account"]["data"]["parsed"]["info"]["tokenAmount"]["amount"]) for x in held_now)
        check(total == account, "        the Account's wallet holds %s" % money(total))

    def funding(self):
        print("\n  the fee payer's transfers of SOL")
        for f in self.rec["funding"]:
            tx = fetch(f["signature"])
            if tx is None: check(False, "transfer on chain"); continue
            keys = tx["transaction"]["message"]["accountKeys"]; meta = tx["meta"]
            ok = (tx.get("version") == 1 and meta["err"] is None and tx["slot"] == f["slot"] and tx["blockTime"] == f["block_time"] and keys[0] == f["from"] and keys[1] == f["to"]
                  and meta["postBalances"][1] - meta["preBalances"][1] == f["lamports"] and meta["preBalances"][1] == f["to_balance_before"])
            check(ok, "%s: %s lamports from %s to %s, slot %d" % (f["what"], format(f["lamports"], ","), f["from"], f["to"], tx["slot"]))
            self.count += 1
            if SHOW_CALLS: print("        " + call_line(f["signature"]))

    def seller(self, state):
        print("\n  the seller")
        owed = sum(units(self.rec[k]["result"]["orders_owed"]) for k in ("account-1", "account-2"))
        got = sum(units(self.rec[k]["result"]["orders_collected"]) for k in ("account-1", "account-2"))
        check(state["held"] == owed == got == units(self.rec["summary"]["seller_receiving_balance"]), "        owed %s across the two Accounts and paid %s" % (money(owed), money(state["held"])))
        bal = rpc("getTokenAccountBalance", [state["token_account"], {"commitment": "finalized"}])["result"]["value"]["amount"]
        check(int(bal) == state["held"], "        read from the chain now, the seller's custody holds %s" % money(int(bal)))
        for c in getattr(self, "completers", []):
            check(self.signed.get(c) == 1, "        completion key %s signs one transaction in the whole record" % c)

    def programs(self):
        print("\n  the programs")
        before, after = self.rec["programs_before"], self.rec["programs_after"]
        for name in ("principal_registry", "claims_core", "pool_issuer", "delivery_rules", "swig"):
            p = before[name]
            check(all(after[name][k] == p[k] for k in ("sha256", "bytes", "last_deployed_slot", "upgrade_authority")), "%s %s: the run's reads before (slot %d) and after (slot %d) agree" % (NAMES[name], p["program"], before["slot"], after["slot"]))
            info = rpc("getAccountInfo", [p["program"], {"encoding": "base64", "commitment": "finalized"}])["result"]["value"]
            head = base64.b64decode(info["data"][0])
            got = rpc("getAccountInfo", [b58encode(head[4:36]), {"encoding": "base64", "commitment": "finalized"}])["result"]["value"]
            blob = base64.b64decode(got["data"][0]); slot = int.from_bytes(blob[4:12], "little")
            authority = b58encode(blob[13:45]) if blob[12] == 1 else None
            digest = hashlib.sha256(blob[45:]).hexdigest()
            same = digest == p["sha256"] and slot == p["last_deployed_slot"] and len(blob) - 45 == p["bytes"]
            if name == "swig" and not same:
                print("note          Swig has been redeployed by its own upgrade authority since the run: now %s bytes, sha256 %s, slot %d. The record's figures are the run's reads." % (format(len(blob) - 45, ","), digest, slot))
            else:
                check(same, "        on chain now: %s bytes, sha256 %s, last deployed in slot %d, as the record states" % (format(len(blob) - 45, ","), digest, slot))
                check(slot < self.first_slot, "        deployed before the run's first transaction (slot %d) and not replaced since" % self.first_slot)
            check(authority == p["upgrade_authority"], "        upgrade authority %s" % authority)
            time.sleep(0.5)

def main():
    rec = json.load(open(os.path.join(FOLDER, "record.json")))
    version = rpc("getVersion", [])["result"]["solana-core"]
    genesis = rpc("getGenesisHash", [])["result"]
    print("RPC %s, node %s, genesis %s" % (RPC, version, genesis))
    check(genesis == GENESIS and rec["network"] == "devnet", "this is Solana devnet")
    print("\nrun %s: %s" % (rec["run"], rec["scale"]))
    errors = files(rec)
    run = Run(rec, errors)
    run.market()
    seller = {"held": 0}
    run.account("account-1", "Account 1", seller)
    run.account("account-2", "Account 2, the control", seller)
    run.funding()
    run.seller(seller)
    run.programs()
    print("\n%d transactions read" % run.count)
    if fails:
        print("RESULT: %d check(s) failed" % len(fails)); sys.exit(1)
    print("RESULT: every file, program, transaction, balance and wait as the record states")

if __name__ == "__main__":
    main()
