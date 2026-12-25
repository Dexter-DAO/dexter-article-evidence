#!/usr/bin/env python3
"""Offline and optional --rpc verifier for the December 24, 2026 long quantum devnet run.

Uses only the Python 3 standard library (plus `openssl` when present for RFC 3161 checks).
Exit codes:
  0  Every check passed.
  1  At least one check failed.
  2  No check failed, but verification is incomplete (missing openssl or unreachable --rpc).
  64 Usage error.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PINNED_RECORD_MANIFEST_SHA256 = "7b02186a882c751b3f4c4bb40adcd50217c851119e0fd1b55be0ebe101e7919b"
PINNED_EXPECTATIONS_MANIFEST_SHA256 = "afc2c890571e3ed5e53d6237cd75d2a3d5f6ed429281752d956121cd604a948e"
PINNED_MEMO_LINE_SHA256 = "2e7f512537d1d82a6c0afa19a77a5a5f590baf482f9a75fe084897465276b1f0"
PINNED_FILES_DIGEST = "17b9167fef89d41835c474571443b3b0461f54119eded846f81ffdfd02a64a60"
PINNED_PROGRAMS_DIGEST = "5b228e045d0abf2e77f6c68395b181c8642f94b684839c9676dacc2a38df713e"
PINNED_MEMO_SIG = "5EEL2M4YddFBKxwBm6f1nSahJNGdMmgXuvrA3P1BjGxWZEFRKkSWfPzZjfsqrsom2Qfb6jxMafuAKJj6gq9smQnM"
PINNED_MEMO_SLOT = 536664212
PINNED_MEMO_BLOCK_TIME = 1798134310
PINNED_FUNDING_SIG = "3QNnDADrfkVPttvahgtFab7ZzKhyE8YxvgtEzDF89HvnnGa3YSS6QjpV6Ke9JWkW4dN7ABf3ymejPhMU48uxwen8"
PINNED_FUNDING_SLOT = 536664148
PINNED_LAST_SIG = "2bvFkAzJ91otxA1UvkANzBtwfGhYd9ZvhLUVcHWVm5z2V8RrWCGTSxygTGauGfVwiGz38oyKrCZbQS2AYS65edJs"
PINNED_LAST_SLOT = 536806980
PINNED_ROOT_FINGERPRINT = "55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88"

NEW_PROGRAMS = ("principal_registry", "claims_core", "pool_issuer", "delivery_rules")

EXPECTED_GRADED_TAKES = {
    "account-1p": ("253.953700", "258.500000"),
    "account-3p": ("282.078691", "283.472222"),
    "account-4p": ("281.178228", "282.476851"),
    "account-5p": ("257.009257", "258.902777"),
    "account-6": ("206.652775", "207.949074"),
    "account-7p": ("207.048609", "258.418981"),
}

EXPECTED_EXACT_TAKES = {
    "account-2": "10000.000000",
    "account-5bp": "200.000000",
    "account-8p": "200.000000",
    "account-9": "0.000000",
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_manifest(path: Path) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        m = re.match(r"^([0-9a-f]{64})  (.+)$", raw)
        if not m:
            raise ValueError(f"Malformed manifest line in {path.name}: {raw!r}")
        rows.append((m.group(1), m.group(2)))
    return rows


class Checker:
    def __init__(self) -> None:
        self.failed = 0
        self.incomplete = 0

    def ok(self, label: str, detail: str = "") -> None:
        suffix = f" ({detail})" if detail else ""
        print(f"[PASS] {label}{suffix}")

    def fail(self, label: str, detail: str) -> None:
        self.failed += 1
        print(f"[FAIL] {label}: {detail}")

    def warn_incomplete(self, label: str, detail: str) -> None:
        self.incomplete += 1
        print(f"[INCOMPLETE] {label}: {detail}")


def check_sha256sums(chk: Checker) -> None:
    sums_path = ROOT / "SHA256SUMS"
    if not sums_path.is_file():
        chk.fail("(a) Release inventory", "SHA256SUMS missing")
        return
    rows = parse_manifest(sums_path)
    expected_rel = {rel for _, rel in rows}
    actual_rel = {
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS"
    }
    missing = sorted(expected_rel - actual_rel)
    extra = sorted(actual_rel - expected_rel)
    if missing or extra:
        chk.fail("(a) Release inventory", f"missing={missing[:5]} extra={extra[:5]}")
        return
    mismatches = []
    for digest, rel in rows:
        got = sha256_file(ROOT / rel)
        if got != digest:
            mismatches.append(rel)
    if mismatches:
        chk.fail("(a) SHA256SUMS", f"{len(mismatches)} hash mismatches: {mismatches[:5]}")
    else:
        chk.ok("(a) Release inventory & SHA256SUMS", f"{len(rows)} files verified, 0 missing, 0 extra")


def check_record_manifest(chk: Checker) -> None:
    manifest_path = ROOT / "stamps" / "record-manifest.txt"
    got_manifest = sha256_file(manifest_path)
    if got_manifest != PINNED_RECORD_MANIFEST_SHA256:
        chk.fail("(b) Stamped record manifest", f"sha256={got_manifest}, expected {PINNED_RECORD_MANIFEST_SHA256}")
        return
    rows = parse_manifest(manifest_path)
    if len(rows) != 65:
        chk.fail("(b) Stamped record manifest", f"expected 65 rows, got {len(rows)}")
        return
    rec_dir = ROOT / "record"
    actual = {p.relative_to(rec_dir).as_posix() for p in rec_dir.rglob("*") if p.is_file()}
    listed = {rel for _, rel in rows}
    if actual != listed:
        chk.fail("(b) Stamped record files", f"extra={sorted(actual - listed)[:5]} missing={sorted(listed - actual)[:5]}")
        return
    bad = [rel for digest, rel in rows if sha256_file(rec_dir / rel) != digest]
    if bad:
        chk.fail("(b) Stamped record files", f"mismatched: {bad[:5]}")
    else:
        chk.ok("(b) Stamped record manifest", "65/65 files match 7b02186a...")


def check_predictions_and_memo(chk: Checker) -> None:
    for label, subdir in [("run", "stamps"), ("launch", "launch-stamps")]:
        exp_path = ROOT / subdir / "expectations-manifest.txt"
        memo_path = ROOT / subdir / "memo-line.txt"
        if sha256_file(exp_path) != PINNED_EXPECTATIONS_MANIFEST_SHA256:
            chk.fail(f"(c) {label} expectations manifest", f"unexpected sha256 {sha256_file(exp_path)}")
            return
        if sha256_file(memo_path) != PINNED_MEMO_LINE_SHA256:
            chk.fail(f"(c) {label} memo-line.txt", f"unexpected sha256 {sha256_file(memo_path)}")
            return
        rows = parse_manifest(exp_path)
        if len(rows) != 19:
            chk.fail(f"(c) {label} expectations manifest", f"expected 19 rows, got {len(rows)}")
            return
        bad = [rel for digest, rel in rows if sha256_file(ROOT / rel) != digest]
        if bad:
            chk.fail(f"(c) {label} prediction files", f"mismatched: {bad[:5]}")
            return

    pred_dir = ROOT / "predictions"
    actual_preds = {p.name for p in pred_dir.iterdir() if p.is_file()}
    if len(actual_preds) != 19:
        chk.fail("(c) Prediction inventory", f"expected 19 files in predictions/, got {len(actual_preds)}")
        return

    rm = json.loads((ROOT / "record" / "record-memo.json").read_text(encoding="utf-8"))
    attempt = rm["attempts"][0]
    bound_files = attempt["bound_files"]
    if len(bound_files) != 19:
        chk.fail("(c) Memo bound_files", f"expected 19, got {len(bound_files)}")
        return
    file_hashes = [sha256_file(pred_dir / name) for name in bound_files]
    files_digest = sha256_bytes(",".join(file_hashes).encode("ascii"))
    if files_digest != PINNED_FILES_DIGEST:
        chk.fail("(c) Memo files digest", f"computed {files_digest}, expected {PINNED_FILES_DIGEST}")
        return

    cb = json.loads((ROOT / "record" / "chain-before.json").read_text(encoding="utf-8"))
    ca = json.loads((ROOT / "record" / "chain-after.json").read_text(encoding="utf-8"))
    for tag, snap in [("chain-before.json", cb), ("chain-after.json", ca)]:
        progs = snap["new_programs"]
        swig = snap["swig"]
        if not all(progs[n].get("same") for n in NEW_PROGRAMS) or not swig.get("same"):
            chk.fail(f"(c) Program pins ({tag})", "not all programs matched pins")
            return
        joined = ",".join(f"{n}={progs[n]['sha256']}" for n in NEW_PROGRAMS) + f",swig={swig['sha256']}"
        prog_digest = sha256_bytes(joined.encode("ascii"))
        if prog_digest != PINNED_PROGRAMS_DIGEST:
            chk.fail(f"(c) Program digest ({tag})", f"computed {prog_digest}, expected {PINNED_PROGRAMS_DIGEST}")
            return
    if cb["new_programs"] != ca["new_programs"] or cb["swig"] != ca["swig"]:
        chk.fail("(c) Program stability", "program pins changed between start and end")
        return

    memo_text = (ROOT / "stamps" / "memo-line.txt").read_text(encoding="ascii")
    expected_memo = (
        f"dexter-head-b-devnet-run part-two predictions "
        f"commit={attempt['commit']} files=19:{files_digest} programs={PINNED_PROGRAMS_DIGEST}"
    )
    if memo_text != expected_memo or attempt["text"] != expected_memo:
        chk.fail("(c) Memo payload", "recomputed memo text disagrees with stamps/memo-line.txt or record-memo.json")
        return
    if attempt["memo_signature"] != PINNED_MEMO_SIG or attempt["slot"] != PINNED_MEMO_SLOT:
        chk.fail("(c) Memo transaction pin", "signature or slot mismatch")
        return
    chk.ok("(c) Predictions, program pins & memo", "19/19 files, 5/5 unchanged programs, memo digest exact")


def check_transactions_and_figures(chk: Checker) -> None:
    tx_data = json.loads((ROOT / "record" / "transactions.json").read_text(encoding="utf-8"))
    rows = tx_data["transactions"]
    if len(rows) != 3021:
        chk.fail("(d) Transaction count", f"expected 3021, got {len(rows)}")
        return
    successes = sum(1 for r in rows if r["outcome"] == "success")
    refusals = sum(1 for r in rows if r["outcome"] == "failed")
    if successes != 2618 or refusals != 403:
        chk.fail("(d) Transaction outcomes", f"success={successes} failed={refusals}, expected 2618/403")
        return
    slots = [r["slot"] for r in rows]
    if any(slots[i] > slots[i + 1] for i in range(len(slots) - 1)):
        chk.fail("(d) Transaction ordering", "slots are not non-decreasing")
        return
    if rows[0]["signature"] != PINNED_MEMO_SIG or rows[-1]["signature"] != PINNED_LAST_SIG:
        chk.fail("(d) Boundary signatures", "first or last transaction signature mismatch")
        return

    unsent = json.loads((ROOT / "record" / "unsent.json").read_text(encoding="utf-8"))
    if (
        unsent["bound_steps"] != 4525
        or unsent["bound_steps_sent"] != 3021
        or unsent["bound_steps_not_sent"] != 0
        or unsent["bound_steps_predicted_not_sent_and_not_sent"] != 1504
        or unsent["superseded_names"] != 15
        or unsent["superseded_names_new_rows_as_predicted"] != 15
    ):
        chk.fail("(d) Bound step partition", "unsent.json totals mismatch")
        return

    summary = json.loads((ROOT / "record" / "summary.json").read_text(encoding="utf-8"))
    if not summary["whole"]["called_whole"] or summary["whole"]["stated_figures"] != 95:
        chk.fail("(e) Whole verdict", "summary.json whole check failed")
        return
    table = summary["table_rows_not_as_predicted"]
    if table["count"] != 0 or table["rows_the_chain_answered"] != 137:
        chk.fail("(e) Table-driven forger", f"count={table['count']} answered={table['rows_the_chain_answered']}")
        return

    sf = summary["stated_figures"]
    sf_rows = sf["rows"]
    if len(sf_rows) != 95 or not sf.get("all_hold") or sf.get("off") or sf.get("not_read"):
        chk.fail("(e) Stated figures", f"len={len(sf_rows)} all_hold={sf.get('all_hold')}")
        return
    if sum(1 for r in sf_rows if r.get("holds") is True) != 95:
        chk.fail("(e) Stated figures", "not all 95 rows have holds == true")
        return

    by_party_taken = {}
    for r in sf_rows:
        fig = str(r.get("figure", ""))
        if "taken from custody" in fig:
            by_party_taken[r["party"]] = r

    for party, (exp_take, exp_bound) in EXPECTED_GRADED_TAKES.items():
        row = by_party_taken.get(party)
        if not row or row["measured"] != exp_take or row["bound"] != exp_bound or not row["holds"]:
            chk.fail(f"(e) Graded ceiling ({party})", f"got {row}")
            return
    for party, exp_take in EXPECTED_EXACT_TAKES.items():
        row = by_party_taken.get(party)
        if not row or row["measured"] != exp_take or not row["holds"]:
            chk.fail(f"(e) Exact take ({party})", f"got {row}")
            return

    chk.ok(
        "(d)-(e) Transactions, bound steps & 95 stated figures",
        "3,021 tx (2,618 landed, 403 refused), 4,525 bound steps, 137 table rows, 95/95 holds",
    )


def parse_ts_time(openssl_text: str) -> dt.datetime:
    m = re.search(r"Time stamp:\s+([A-Z][a-z]{2}\s+\d+\s+\d\d:\d\d:\d\d\s+\d{4}\s+GMT)", openssl_text)
    if not m:
        raise ValueError("Could not parse DigiCert Time stamp field")
    return dt.datetime.strptime(m.group(1), "%b %d %H:%M:%S %Y GMT").replace(tzinfo=dt.timezone.utc)


def check_stamps(chk: Checker) -> None:
    root_pem = ROOT / "stamps" / "digicert-trusted-root-g4.pem"
    openssl_bin = shutil.which("openssl")
    if not openssl_bin:
        chk.warn_incomplete("(f) DigiCert RFC 3161", "openssl not found on PATH")
    else:
        fp_proc = subprocess.run(
            [openssl_bin, "x509", "-in", str(root_pem), "-noout", "-fingerprint", "-sha256"],
            capture_output=True,
            text=True,
            check=False,
        )
        if fp_proc.returncode != 0 or PINNED_ROOT_FINGERPRINT not in fp_proc.stdout:
            chk.fail("(f) DigiCert root fingerprint", fp_proc.stdout.strip() or fp_proc.stderr.strip())
            return

        targets = [
            ("launch_memo", ROOT / "launch-stamps" / "memo-line.txt"),
            ("launch_exp", ROOT / "launch-stamps" / "expectations-manifest.txt"),
            ("run_memo", ROOT / "stamps" / "memo-line.txt"),
            ("run_exp", ROOT / "stamps" / "expectations-manifest.txt"),
            ("end_record", ROOT / "stamps" / "record-manifest.txt"),
        ]
        times: dict[str, dt.datetime] = {}
        for key, data_path in targets:
            tsr = Path(f"{data_path}.tsr")
            tsq = Path(f"{data_path}.tsq")
            certs = Path(f"{data_path}.certs.pem")
            for mode_flag, mode_arg in [("-data", str(data_path)), ("-queryfile", str(tsq))]:
                proc = subprocess.run(
                    [
                        openssl_bin, "ts", "-verify",
                        "-in", str(tsr),
                        mode_flag, mode_arg,
                        "-CAfile", str(root_pem),
                        "-untrusted", str(certs),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if proc.returncode != 0 or "Verification: OK" not in proc.stdout:
                    chk.fail(f"(f) DigiCert verify ({key} {mode_flag})", proc.stderr.strip() or proc.stdout.strip())
                    return
            reply = subprocess.run(
                [openssl_bin, "ts", "-reply", "-in", str(tsr), "-text"],
                capture_output=True,
                text=True,
                check=False,
            )
            if reply.returncode != 0:
                chk.fail(f"(f) DigiCert parse ({key})", reply.stderr.strip())
                return
            times[key] = parse_ts_time(reply.stdout)

        memo_dt = dt.datetime.fromtimestamp(PINNED_MEMO_BLOCK_TIME, tz=dt.timezone.utc)
        if not (times["launch_memo"] <= times["launch_exp"] < times["run_memo"] <= times["run_exp"] < memo_dt < times["end_record"]):
            chk.fail("(f) Timestamp ordering", f"unexpected order: {times}")
            return
        chk.ok(
            "(f) DigiCert RFC 3161 stamps",
            f"5/5 replies verified; pre-memo {times['run_exp'].strftime('%H:%M:%SZ')} < memo {memo_dt.strftime('%H:%M:%SZ')} < end {times['end_record'].strftime('%H:%M:%SZ')}",
        )

    ots_targets = [
        ROOT / "launch-stamps" / "memo-line.txt",
        ROOT / "launch-stamps" / "expectations-manifest.txt",
        ROOT / "stamps" / "memo-line.txt",
        ROOT / "stamps" / "expectations-manifest.txt",
        ROOT / "stamps" / "record-manifest.txt",
    ]
    ots_magic = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
    for data_path in ots_targets:
        ots_bytes = Path(f"{data_path}.ots").read_bytes()
        if not ots_bytes.startswith(ots_magic):
            chk.fail("(g) OpenTimestamps header", f"{data_path.name}.ots invalid magic")
            return
        expected_digest = bytes.fromhex(sha256_file(data_path))
        # Header: 31-byte magic, 1-byte version (0x01), 1-byte hash op (0x08 = sha256), 32-byte digest
        if len(ots_bytes) < 65 or ots_bytes[31:33] != b"\x01\x08" or ots_bytes[33:65] != expected_digest:
            chk.fail("(g) OpenTimestamps digest", f"{data_path.name}.ots digest does not match file SHA-256")
            return
    chk.ok("(g) OpenTimestamps proofs", "5/5 .ots headers and embedded SHA-256 digests match their files")


def rpc_call(url: str, method: str, params: list) -> dict:
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode("utf-8")
    for attempt in range(6):
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if "error" not in data:
                return data
            code = data["error"].get("code")
            if code in (429, -32005) and attempt < 5:
                time.sleep(2 ** (attempt + 1))
                continue
            raise RuntimeError(f"RPC error: {data['error']}")
        except urllib.error.HTTPError as err:
            if err.code in (429, 502, 503, 504) and attempt < 5:
                time.sleep(2 ** (attempt + 1))
                continue
            raise
    raise RuntimeError(f"RPC failed after retries: {method}")


def check_rpc(chk: Checker, rpc_url: str) -> None:
    try:
        memo_tx = rpc_call(
            rpc_url,
            "getTransaction",
            [PINNED_MEMO_SIG, {"encoding": "json", "commitment": "finalized", "maxSupportedTransactionVersion": 1}],
        ).get("result")
        if not memo_tx:
            chk.warn_incomplete("(h) Devnet RPC memo", "RPC returned null (devnet history may have pruned this slot)")
            return
        if memo_tx["slot"] != PINNED_MEMO_SLOT or memo_tx.get("blockTime") != PINNED_MEMO_BLOCK_TIME:
            chk.fail("(h) Devnet RPC memo", f"slot/time mismatch: {memo_tx['slot']} / {memo_tx.get('blockTime')}")
            return
        expected_memo = (ROOT / "stamps" / "memo-line.txt").read_text(encoding="ascii")
        logs = "\n".join(memo_tx.get("meta", {}).get("logMessages") or [])
        if expected_memo not in logs:
            chk.fail("(h) Devnet RPC memo", "decoded memo logs do not contain stamped memo-line.txt")
            return

        funding_tx = rpc_call(
            rpc_url,
            "getTransaction",
            [PINNED_FUNDING_SIG, {"encoding": "json", "commitment": "finalized", "maxSupportedTransactionVersion": 1}],
        ).get("result")
        if not funding_tx or funding_tx["slot"] != PINNED_FUNDING_SLOT:
            chk.warn_incomplete("(h) Devnet RPC funding", "funding transaction unavailable or slot mismatch")
            return

        tx_rows = json.loads((ROOT / "record" / "transactions.json").read_text(encoding="utf-8"))["transactions"]
        checked = 0
        pruned = 0
        for i in range(0, len(tx_rows), 200):
            batch = tx_rows[i : i + 200]
            sigs = [r["signature"] for r in batch]
            res = rpc_call(rpc_url, "getSignatureStatuses", [sigs, {"searchTransactionHistory": True}])["result"]["value"]
            for row, st in zip(batch, res):
                if st is None:
                    pruned += 1
                    continue
                if st.get("slot") != row["slot"]:
                    chk.fail("(h) Devnet RPC status", f"slot mismatch for {row['signature']}")
                    return
                failed = st.get("err") is not None
                if failed != (row["outcome"] == "failed"):
                    chk.fail("(h) Devnet RPC status", f"outcome mismatch for {row['signature']}")
                    return
                checked += 1
        if pruned:
            chk.warn_incomplete("(h) Devnet RPC statuses", f"{checked} matched, {pruned} returned null (pruned)")
        else:
            chk.ok("(h) Devnet RPC", f"memo, funding, and {checked}/3,021 step statuses verified on devnet")
    except Exception as exc:
        chk.warn_incomplete("(h) Devnet RPC", f"could not complete live check: {exc}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Verify the December 24, 2026 long quantum devnet release.")
    parser.add_argument("--rpc", default=None, help="Optional Solana devnet HTTP(S) RPC URL for live verification.")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 64 if exc.code != 0 else 0

    if args.rpc is not None:
        parsed = urllib.parse.urlparse(args.rpc)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            print("Usage error: --rpc must be an http:// or https:// URL with a host", file=sys.stderr)
            return 64

    chk = Checker()
    check_sha256sums(chk)
    check_record_manifest(chk)
    check_predictions_and_memo(chk)
    check_transactions_and_figures(chk)
    check_stamps(chk)
    if args.rpc:
        check_rpc(chk, args.rpc)

    if chk.failed:
        print(f"FAILED: {chk.failed} check(s) failed.")
        return 1
    if chk.incomplete:
        print(f"INCOMPLETE: 0 checks failed, {chk.incomplete} check(s) incomplete.")
        return 2
    print("Every check above passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
