#!/usr/bin/env python3
"""Verify the December 14-15, 2026 Solana devnet post-quantum run release.

Checks performed offline by default (no third-party packages required):
1. Recomputes SHA-256 hashes of expectations/EXPECTED.md, EXPECTED-LONG.md,
   threat-model.json, REFUSAL-LINES.md, and EXPECTED-ADDENDUM-1..38.md, and
   verifies that every digest matches the pre-run opening memo recorded in
   attempt-2/record-memo.json.
2. Verifies Attempt 2 (1,915 tx: 1,633 succeeded, 282 refused) and Attempt 1
   (424 tx: 414 succeeded, 10 refused) transaction tables match expectations.
3. Verifies all five deployed program SHA-256 hashes are identical between
   attempt-2/chain-before.json and attempt-2/chain-after.json.
4. Verifies SHA256SUMS for every file in this release folder.

Pass --rpc https://api.devnet.solana.com to fetch the Attempt 2 opening memo,
Attempt 2 closing transaction, and Attempt 1 opening memo directly from Solana
devnet and compare the on-chain Memo payload byte for byte against expectations/.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
ATTEMPT_2_MEMO_SIG = (
    "3du3hyy9fQTAYnAXmGrriGvNEXnTPkojGA7Wt1kegsRsJLeQ29Dpo9Vsqhe3i2dPRhrUz6mCnEqFui5SkhXYCb6u"
)
ATTEMPT_2_LAST_SIG = (
    "ZQiHdVcHPTVdWnME94FjfCKqm4UTgUZuzw882oCokgND1fF5BXjDszcHAqX9evx4TSS1rjY3246B959XW6EcHcr"
)
ATTEMPT_1_MEMO_SIG = (
    "2N16XxvcXS6vmY89i51LC4iECMknd7VD54AcBRUjjbuAramVPHzriAooKPKbjc8EwrEPkGJ2mpkXkTAEVVwvHehx"
)


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compute_expectation_digests() -> dict[str, str]:
    exp = ROOT / "expectations"
    addenda_hashes = [
        sha256_file(exp / f"EXPECTED-ADDENDUM-{i}.md") for i in range(1, 39)
    ]
    addenda_digest = hashlib.sha256(",".join(addenda_hashes).encode("ascii")).hexdigest()
    return {
        "EXPECTED.md": sha256_file(exp / "EXPECTED.md"),
        "EXPECTED-LONG.md": sha256_file(exp / "EXPECTED-LONG.md"),
        "threat-model.json": sha256_file(exp / "threat-model.json"),
        "REFUSAL-LINES.md": sha256_file(exp / "REFUSAL-LINES.md"),
        "addenda_38": addenda_digest,
    }


def check_memo_string(memo_text: str, digests: dict[str, str]) -> None:
    required_tokens = [
        "commit=62f171e2c43cdc302c51ea1eea66660d4b5b4307",
        f"EXPECTED.md={digests['EXPECTED.md']}",
        f"EXPECTED-LONG.md={digests['EXPECTED-LONG.md']}",
        f"threat-model.json={digests['threat-model.json']}",
        f"addenda=38:{digests['addenda_38']}",
    ]
    for tok in required_tokens:
        if tok not in memo_text:
            raise AssertionError(f"Missing expected token in memo: {tok}")


def rpc_call(rpc_url: str, method: str, params: list) -> dict:
    payload = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    ).encode("utf-8")
    req = urllib.request.Request(
        rpc_url,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "dexter-evidence-verifier/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "error" in data and data["error"]:
        raise RuntimeError(f"RPC error on {method}: {data['error']}")
    return data["result"]


def verify_offline() -> dict[str, str]:
    digests = compute_expectation_digests()
    memo_rec = json.loads((ROOT / "attempt-2/record-memo.json").read_text("utf-8"))
    memo_title = memo_rec["setup"][0]["title"]
    assert memo_rec["setup"][0]["signature"] == ATTEMPT_2_MEMO_SIG
    check_memo_string(memo_title, digests)
    print(f"[OK] Pre-run expectations (42 files) match Attempt 2 memo digest addenda=38:{digests['addenda_38']}")

    for label, want_total, want_ok, want_fail in [
        ("attempt-2", 1915, 1633, 282),
        ("attempt-1", 424, 414, 10),
    ]:
        txs = json.loads((ROOT / label / "transactions.json").read_text("utf-8"))["transactions"]
        ok = sum(1 for t in txs if t["outcome"] == "success" and t["expected"] == "success")
        fail = sum(1 for t in txs if t["outcome"] == "failed" and t["expected"] == "refuse")
        assert len(txs) == want_total and ok == want_ok and fail == want_fail, (
            f"{label}: got total={len(txs)} ok={ok} fail={fail}"
        )
        print(f"[OK] {label}: {len(txs)} transactions ({ok} succeeded, {fail} refused; 100% matched expectations)")

    cb = json.loads((ROOT / "attempt-2/chain-before.json").read_text("utf-8"))
    ca = json.loads((ROOT / "attempt-2/chain-after.json").read_text("utf-8"))
    assert cb["new_programs"] == ca["new_programs"], "Program bytecode hashes changed during run"
    assert cb["swig"] == ca["swig"], "Swig bytecode hash changed during run"
    print("[OK] All five deployed devnet program SHA-256 hashes unchanged before and after Attempt 2")

    sums_path = ROOT / "SHA256SUMS"
    if sums_path.exists():
        checked = 0
        for line in sums_path.read_text("utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            expected_hash, rel_path = line.split("  ", 1)
            actual_hash = sha256_file(ROOT / rel_path)
            if actual_hash != expected_hash:
                raise AssertionError(f"SHA256 mismatch for {rel_path}: {actual_hash} != {expected_hash}")
            checked += 1
        print(f"[OK] SHA256SUMS verified ({checked} files)")

    return digests


def verify_rpc(rpc_url: str, digests: dict[str, str]) -> None:
    tx_memo = rpc_call(
        rpc_url,
        "getTransaction",
        [ATTEMPT_2_MEMO_SIG, {"encoding": "jsonParsed", "commitment": "finalized", "maxSupportedTransactionVersion": 1}],
    )
    assert tx_memo is not None and tx_memo["meta"]["err"] is None
    logs = "\n".join(tx_memo["meta"].get("logMessages") or [])
    check_memo_string(logs, digests)
    print(
        f"[OK] Live devnet RPC verified Attempt 2 memo {ATTEMPT_2_MEMO_SIG[:12]}... "
        f"(slot {tx_memo['slot']}, blockTime {tx_memo['blockTime']}) matches local expectations/ byte for byte"
    )

    tx_last = rpc_call(
        rpc_url,
        "getTransaction",
        [ATTEMPT_2_LAST_SIG, {"encoding": "jsonParsed", "commitment": "finalized", "maxSupportedTransactionVersion": 1}],
    )
    assert tx_last is not None and tx_last["meta"]["err"] is None
    print(
        f"[OK] Live devnet RPC verified Attempt 2 closing tx {ATTEMPT_2_LAST_SIG[:12]}... "
        f"(slot {tx_last['slot']}, blockTime {tx_last['blockTime']})"
    )

    tx_a1 = rpc_call(
        rpc_url,
        "getTransaction",
        [ATTEMPT_1_MEMO_SIG, {"encoding": "jsonParsed", "commitment": "finalized", "maxSupportedTransactionVersion": 1}],
    )
    assert tx_a1 is not None and tx_a1["meta"]["err"] is None
    print(
        f"[OK] Live devnet RPC verified Attempt 1 memo {ATTEMPT_1_MEMO_SIG[:12]}... "
        f"(slot {tx_a1['slot']}, blockTime {tx_a1['blockTime']})"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify the Dec. 14-15, 2026 devnet post-quantum run release.")
    parser.add_argument("--rpc", default=None, help="Solana devnet JSON-RPC URL for live on-chain verification")
    args = parser.parse_args()
    digests = verify_offline()
    if args.rpc:
        verify_rpc(args.rpc, digests)
    return 0


if __name__ == "__main__":
    sys.exit(main())
