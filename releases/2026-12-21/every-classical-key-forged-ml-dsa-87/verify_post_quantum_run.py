#!/usr/bin/env python3
"""Check a release of the Dexter post-quantum devnet run (the ML-DSA-87 follow-up, run of December 21, 2026).

Python 3 and its standard library only. Offline by default: every check reads this folder and nothing else.
Everything specific to the run is in the RUN CONSTANTS block below; nothing else in the file names this run.

(a) The files: every file of the release, from a list fixed in this script, and SHA256SUMS, line by line.
(b) The memo's line, recomputed from expectations/ and HELD.txt, against the Memo instruction decoded from the saved
    devnet transaction, the saved block, the record and the stamped memo-line.txt.
(c) The files addenda 51 and 56 bind by sha256, and addendum 48 against addendum 41 outside its marked lines.
(d) Every published record file, byte for byte, against record-manifest.txt, the record's fingerprint stamped at the
    run's end, whose own sha256 the script fixes (RECORD_MANIFEST_SHA256).
(e) The programs the run used against the pins in force: EXPECTED.md, then every addendum in number order, a later
    statement of a value replacing an earlier one.
(f) Each stated figure, parsed from the addenda, against summary.json, by its kind.
(g) Every step against the prediction files: each refusal at the program, code, instruction index and file:line its
    row states; no landed step with a refusal row; each row with no step named as not sent.
(h) The totals, one per published list. (i) How many files the memo binds, and how.
(j) The predictions stamped before the memo: each RFC 3161 reply's time and hash against the memo line and the
    expectations manifest, the manifest against this folder, and both times against the memo's block time; the
    launch's earlier stamps of the same two files against D1's funding transaction, saved in funding-anchor/.
(k) The other outside stamps: the record's fingerprint at the end, the chain anchor, the funding anchor, the
    specimen's two files, and the OpenTimestamps proofs, pending or upgraded, with the Bitcoin blocks each one attests.
    The record's stamp must fall within RECORD_STAMP_WINDOW seconds after the last step's block time, and the chain
    anchor's within ANCHOR_STAMP_WINDOW seconds after the record's, so a later re-stamp of either fails.
(l) DigiCert's signature on every RFC 3161 reply in the folder, with openssl ts -verify against the bundled root and
    chain, if openssl is on the PATH; otherwise the script prints the commands and ends INCOMPLETE.
(m) The specimen. First the script's own code against published test vectors, rejection cases built from them, and
    four cases built on its own ML-DSA helpers: its ML-DSA against NIST's ACVP vectors in nist-vectors/, its
    AES-256-GCM against the GCM specification's, its Ed25519 against RFC 8032's, each refused case by the check that
    must refuse it. Then,
    from the published PRF secret: the wrapping key, the sealed seed opened, the ML-DSA-87 key recomputed and found in
    the specimen's setup transactions, whose signatures the record stamped at the run's end lists, and in its key
    record as devnet returned it; the run's signature made again and verified; and the three refusals.
(n) The post-quantum approvals, from the transactions saved in approvals/ as devnet returned them. First the
    script's own ML-DSA and Ed25519 against NIST's ACVP vectors in nist-vectors/, RFC 8032's and the rejection cases
    built from them. Then: each saved transaction tied to its step in transactions.json by its Ed25519 signatures over
    its own bytes; the key records and the proof buffers rebuilt from them, each at its program address; for each
    approval instruction, the target digest recomputed from its target instruction and the challenge from its own
    arguments, and its buffer's ML-DSA-87 signature verified; each landed approval valid over its own challenge, each
    refused one in the class its step names, its refusal log agreeing, and proofs.json's 164 equal to theirs.

With --rpc https://api.devnet.solana.com it also reads from devnet: the memo, the last step and D1's funding
(getTransaction), the specimen's key record (getAccountInfo), and the status of every step and sweep-back transfer
(getSignatureStatuses).
When devnet answers HTTP 429 or a server error, when the connection fails or is cut, or when the reply is not a
JSON-RPC answer, each read is asked again after a pause that grows, up to RPC_TRIES times; a read that still cannot be
made ends the run INCOMPLETE, never FAILED. So does a null answer for a transaction or a status, which devnet gives once
it no longer holds that part of its history: it is reported as devnet no longer holding it, not as a difference.
Exit status: 0 if every check passed; 1 if any check failed; 2 (INCOMPLETE) if no check failed but check (l) could not
run, because openssl is not on the PATH, or --rpc could not read devnet; 64 on a usage error (an unknown option, or an
--rpc value that is not an http:// or https:// address with a host), when no check is run. Until (l) has run, the stamp times in (j) and
(k) are read, not proven.
"""

from __future__ import annotations

import argparse
import base64
import calendar
import hashlib
import hmac
import http.client
import json
import os
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from decimal import Decimal, InvalidOperation

# =====================================================================================================================
# RUN CONSTANTS. Everything specific to the run this release publishes. A release of another run changes this
# block and nothing else.
# =====================================================================================================================

COMMIT = "65c79eb1b1f409fe73bc93f1ff3c9c9d54bca554"            # the expectations commit the memo names
ADDENDA_COUNT = 58
ADDENDA_DIGEST = "81363431cdcc4606b5b2aeaa96e0415bc30806d644a594c71f964921a1dfe591"
MEMO_SIG = "64BVZb2XAoZduHYjPKs1cEszoNRJfg83qSTTbkt1Tt7HKs4pCAA3mB2ewWjKqss5cwXWKqUSwFAtNsrcieDKTc3q"
MEMO_SLOT = 535538880
MEMO_BLOCK_TIME = 1797864791                                     # 2026-12-21T14:53:11Z
LAST_STEP_SIG = "4mmm7f2CzLcKKQuWM92zSvnnnR4hZp9jGPa1aMuA5AenV3sNoPW7mTi6JYZPY9ndPtxkj75SSt9HJpJ8wNg1YbkD"
LAST_STEP_SLOT = 535647835
LAST_STEP_BLOCK_TIME = 1797890850                                # 2026-12-21T22:07:30Z
ATTEMPT_DIR = "attempt-4"
FUNDING_FILE = "funding-20261221T145247Z.json"
RUN_KEY = "BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR"

# The totals this release states (README.md gives the same numbers). The script fails if the folder differs.
STATED_STEPS = (2278, 1949, 329)                                 # rows, landed, refused
STATED_FIGURES_COMPARED = 120
STATED_WITHDRAWN = 23
STATED_REFUSAL_ROWS = 279
STATED_SWEEP_LANDED = 14
STATED_LISTS = {"proofs.json": 135, "closes.json": 164, "key-records.json": 35, "refusal-logs.json": 329}
STATED_BOUND_FILES = 69                                          # 3 base files, the addenda, 8 by addenda 51 and 56

# Addenda that a release may hold: absent here, counted by their sha256 in HELD.txt. This release shows all of them.
MAY_BE_HELD = ()

# Addendum 41's stated rows. The first seven are compared in the record; the last seven are withdrawn by addendum 45.
# Where neither addendum 41 nor its public form (addendum 48) is here, the first seven cannot be recomputed.
ADDENDUM_41_COMPARED = (
    "Account 1: the custody change on chain is taken plus the owner's own payments",
    "Account 4: the custody change on chain is taken plus the owner's own payments",
    "Account 5: the custody change on chain is taken plus the owner's own payments",
    "Account 6: the custody change on chain is taken plus the owner's own payments",
    "Account 7: the custody change on chain is taken plus the owner's own payments",
    "Account 8 stores the wait",
    "Account 8 stores lock_threshold",
)
ADDENDUM_41_WITHDRAWN_BY_45 = (
    "Account 8's guardian threshold, unchanged", "Account 8's rule rank, unchanged", "Account 8's rule votes, unchanged",
    "Account 8's recovery is due one stored wait after the lock", "Account 8 test (i)", "Account 8 bound",
    "Account 8 taken",
)

# Predicted refusal rows whose steps the run does not send, each with the prediction line that says so.
_RANK_RULE = ("EXPECTED-ADDENDUM-45.md", 12, 'REFUSAL-LINES-41.md\'s rows for "H12 present: raise the rank rule (due)" '
    "on those six parties are therefore not reached")
_ACCOUNT_8 = ("REFUSAL-LINES-45.md", 8, 'earlier presentations ("H12 present: ...") are no longer reached')
NOT_SENT = {
    ("account-1", "H12 present: raise the rank rule (due)"): _RANK_RULE,
    ("account-4", "H12 present: raise the rank rule (due)"): _RANK_RULE,
    ("account-6", "H12 present: raise the rank rule (due)"): _RANK_RULE,
    ("account-7", "H12 present: raise the rank rule (due)"): _RANK_RULE,
    ("seller-S1", "H12 present: raise the rank rule (due)"): _RANK_RULE,
    ("financier-F1", "H12 present: raise the rank rule (due)"): _RANK_RULE,
    ("account-8", "H12 present: raise the guardian threshold (due)"): _ACCOUNT_8,
    ("account-8", "H12 present: raise the rank rule (due)"): _ACCOUNT_8,
    ("account-8", "H12 present: lengthen the wait past the cap (due)"): _ACCOUNT_8,
}

# The pins (check e). The files in which the script must find pin statements, and the fields every program's pin in
# force must state.
PIN_FILES = ("EXPECTED.md", "EXPECTED-ADDENDUM-16.md", "EXPECTED-ADDENDUM-34.md", "EXPECTED-ADDENDUM-35.md",
    "EXPECTED-ADDENDUM-58.md")
PINNED_FIELDS = ("id", "sha256", "bytes", "last_deployed_slot", "upgrade_authority")
SWIG_PROGRAM = "swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB"

# The record files the release publishes, each listed in the stamped record-manifest.txt, and the funding file.
RECORD_FILES = ("answers.json", "chain-after.json", "chain-before.json", "chain.json", "clock-rule.json",
    "closes.json", "key-records.json", "proofs.json", "record-memo.json", "refusal-logs.json", "summary.json",
    "sweep-back.json", "transactions.json")
RECORD_MANIFEST_FILES = 34
# record-manifest.txt as the run stamped it at its end (check d). A record rewritten later fails here, even with a fresh
# stamp that falls inside (k)'s window.
RECORD_MANIFEST_SHA256 = "97782223fae13772fdb6d90b72788bbc0931373e300b7d3fa815730f4549316e"

# The run's own stamps, copied from the folder beside its record: two before the memo, one of the record at the end.
STAMPS_DIR = f"{ATTEMPT_DIR}/stamps"
BEFORE_THE_MEMO = ("memo-line.txt", "expectations-manifest.txt")
AT_THE_END = "record-manifest.txt"
STAMP_SUFFIXES = ("", ".tsq", ".tsr", ".certs.pem", ".verify.txt", ".ots")
ROOT_PEM = "digicert-trusted-root-g4.pem"
LAUNCH_STAMPS_DIR = f"{ATTEMPT_DIR}/launch-stamps"               # the launch's own stamps of the same two files
LAUNCH_STAMP_SUFFIXES = ("", ".tsq", ".tsr", ".ots", ".certs.pem", ".verify.txt")
FUNDING_ANCHOR = "funding-anchor/funding-transaction-json.json"  # D1's funding as devnet returned it, saved for the release

# The specimen (addendum 41 section 6), published after the filing: its folder; the two files DigiCert stamped for this
# release; and its seven setup transactions as devnet returned them, in the order transactions.json lists them. Then
# the labels the run used for it and the Registry instructions the setup sends, each named in its data by
# sha256("global:" + name)[:8]. The NIST vectors (m) runs first, the signing context and the part length are the
# base's, below.
SPECIMEN_DIR = "specimen"
SPECIMEN_STAMPED = ("specimen.json", "key-record-account.json")
SETUP_FILES = (
    "setup-1-2kNUxizU-base64.json",
    "setup-2-34pYs82o-base64.json",
    "setup-3-61jeWZgF-base64.json",
    "setup-4-2Zta8RCR-base64.json",
    "setup-5-67Vo7ooV-base64.json",
    "setup-6-5AwFz4KU-base64.json",
    "setup-7-3VR45uBK-base64.json",
)
SPECIMEN_FILES = SPECIMEN_STAMPED + tuple(f"{n}{x}" for n in SPECIMEN_STAMPED for x in (".tsq", ".tsr")) + SETUP_FILES
PRF_SALT_LABEL = b"DEXTER:PQ-KEY-WRAP-PRF-SALT:1"
WRAP_LABEL = b"DEXTER:PQ-KEY-WRAP:1"
REGISTRY_INSTRUCTIONS = ("create_principal", "initialize_pq_authority", "write_pq_key", "seal_pq_key", "expand_pq_key")
ROOT_PIN = ("EXPECTED-ADDENDUM-58.md", 83)                       # where the predictions pin the root's fingerprint
# The windows for the two stamps made as the run ended (check k). A record rewritten and stamped again later, or a chain
# anchor saved and stamped again later, falls outside them and fails offline. Stamps made later for the release need
# only come after the run's last step.
RECORD_STAMP_WINDOW = 600   # s after the last step's block time. The run stamped its record itself as it ended, 173 s
                            # after the last step: 600 s leaves room for a slower end and shuts out a later re-stamp.
ANCHOR_STAMP_WINDOW = 600   # s after the record's stamp. The chain anchor, nine read-only devnet answers, was saved and
                            # stamped in a separate step once the run had ended, 247 s after the record: 600 s is more
                            # than twice that, and keeps the anchor within 20 minutes of the last step.
# The OpenTimestamps proofs, filled at the final build: `ots upgrade` was run once on each proof on Dec 22, 2026, at
# 04:38 UTC, and each now attests these Bitcoin blocks, as (block height, merkle root in the byte order block explorers
# show). (k) fails if a proof lacks one. That each block carries its root is not checked here; at the build each block's
# header, read from blockstream.info, carried it. The block times are those headers' own times.
OTS_BITCOIN_REQUIRED = {
    f"{STAMPS_DIR}/memo-line.txt.ots": ((981080, "63c89a3c7d1b6fd03056807861db5b207f451b53e97478c8a408eac36a0e5156"),
        (981081, "a23b1bf88b299e9bd60107f2a6d47dc62c6bdd9abe504a08af3627ca051fbd3a"),
        (981112, "47a0ead942790fc42acb44865a5370bfc073e2a9da72faed4853262641b7ae11"),
        (981114, "4a4a2f23badf693c476c0a5c580c2bda71f1e4fdee7c9208c0c99c3b21acdbfe")),
    f"{STAMPS_DIR}/expectations-manifest.txt.ots": ((981080, "63c89a3c7d1b6fd03056807861db5b207f451b53e97478c8a408eac36a0e5156"),
        (981081, "a23b1bf88b299e9bd60107f2a6d47dc62c6bdd9abe504a08af3627ca051fbd3a"),
        (981112, "47a0ead942790fc42acb44865a5370bfc073e2a9da72faed4853262641b7ae11"),
        (981114, "4a4a2f23badf693c476c0a5c580c2bda71f1e4fdee7c9208c0c99c3b21acdbfe")),
    f"{STAMPS_DIR}/record-manifest.txt.ots": ((981112, "47a0ead942790fc42acb44865a5370bfc073e2a9da72faed4853262641b7ae11"),
        (981114, "4a4a2f23badf693c476c0a5c580c2bda71f1e4fdee7c9208c0c99c3b21acdbfe"),
        (981116, "661284a48b09dec69703ee2004b5c912b14da145f675f7dcd81cb73f394396e1")),
    f"{LAUNCH_STAMPS_DIR}/memo-line.txt.ots": ((981080, "63c89a3c7d1b6fd03056807861db5b207f451b53e97478c8a408eac36a0e5156"),
        (981081, "a23b1bf88b299e9bd60107f2a6d47dc62c6bdd9abe504a08af3627ca051fbd3a"),
        (981112, "47a0ead942790fc42acb44865a5370bfc073e2a9da72faed4853262641b7ae11"),
        (981114, "4a4a2f23badf693c476c0a5c580c2bda71f1e4fdee7c9208c0c99c3b21acdbfe")),
    f"{LAUNCH_STAMPS_DIR}/expectations-manifest.txt.ots": ((981080, "63c89a3c7d1b6fd03056807861db5b207f451b53e97478c8a408eac36a0e5156"),
        (981081, "a23b1bf88b299e9bd60107f2a6d47dc62c6bdd9abe504a08af3627ca051fbd3a"),
        (981112, "47a0ead942790fc42acb44865a5370bfc073e2a9da72faed4853262641b7ae11"),
        (981114, "4a4a2f23badf693c476c0a5c580c2bda71f1e4fdee7c9208c0c99c3b21acdbfe")),
}
OTS_BITCOIN_BLOCK_TIMES = {981080: "2026-12-21T15:38:23Z", 981081: "2026-12-21T15:46:15Z", 981112: "2026-12-21T23:57:20Z",
    981114: "2026-12-22T00:18:05Z", 981116: "2026-12-22T00:29:23Z"}

# The post-quantum approvals (check n), published after the filing. The transactions that carry them, saved from devnet
# for this release and listed in approvals/MANIFEST.tsv, whose sha256 the script fixes (so the list is fixed too); NIST's
# ML-DSA vectors, which (n) runs first; and what the frozen programs (29b76ec9) hash, each with its source line: the
# signing context (crates/pq-verify/src/lib.rs:21), the part length (pq.rs:29), the challenge's label
# (passkey.rs:270), the target digest's (pq.rs:321), a part's (pq.rs:167) and a buffer's commitment's (pq.rs:195).
APPROVALS_DIR = "approvals"
APPROVALS_MANIFEST = "MANIFEST.tsv"
APPROVALS_MANIFEST_SHA256 = "d401d2056c147030a2e8af6a396edf0249eef0edec8750f2438c19656c1d077e"
VECTORS_DIR = "nist-vectors"
VECTOR_FILES = (
    "ML-DSA-keyGen-FIPS204.json",
    "ML-DSA-sigGen-FIPS204.json",
    "ML-DSA-sigVer-FIPS204.external-pure.json",
)
SIGN_CONTEXT = b"DEXTER:ACCOUNT-PQ:1"
PART_LEN = 896
PQ_AUTHORITY_LABEL = b"DEXTER:ACCOUNT-AUTHORITY:1"
PQ_TARGET_LABEL = b"DEXTER:ACCOUNT-TARGET-PQ:1"
PQ_PART_LABEL = b"DEXTER:PQ-PART:1"
PQ_PROOF_PARTS_LABEL = b"DEXTER:PQ-PROOF-PARTS:1"
# PQ_PAYER_POSITIONS (pq.rs:223-303), only the entries the run's approvals target: (program, instruction, the position
# of its payer among its accounts, or None). A target of the Registry or ClaimsCore not listed here fails (n).
PQ_PAYER_POSITIONS_USED = (
    ("principal_registry", "amend_allowance", 0),
    ("principal_registry", "approve_protected_action", None),
    ("principal_registry", "authorize_funding_wallet", None),
    ("principal_registry", "bind_funding_wallet", 4),
    ("principal_registry", "cancel_protected_action", None),
    ("principal_registry", "configure_recovery_policy", 0),
    ("principal_registry", "end_classical_family", None),
    ("principal_registry", "lock_and_recover_principal_owner", 0),
    ("principal_registry", "propose_protected_action", 0),
    ("principal_registry", "rotate_actor", None),
    ("principal_registry", "rotate_principal_owner", 3),
    ("principal_registry", "set_asset_limit", 0),
    ("principal_registry", "succeed_principal_owner", None),
    ("principal_registry", "unlock_principal", None),
    ("claims_core", "accept_financed_tab", 0),
    ("claims_core", "approve_wallet_trading_policy", 1),
    ("claims_core", "correct_financed_run", 0),
    ("claims_core", "manage_funding_facility", 0),
    ("claims_core", "release_settlement_hold", None),
    ("claims_core", "withdraw_receiving_tokens", 0),
)
# The counts this release states, which the reviewer's own rebuild found (security review of the release, question 3).
APPROVALS_STATED = dict(saved=1267, key_records=37, key_records_written=35, buffers=178, approvals=192, transactions=156,
    landed=132, refused=60, in_proofs=164, wrong_key=2,
    forger_payer=dict(approvals=48, landed=5, landed_forger=4, landed_other=1, refused=43, refused_forger=11, doors=28,
        doors_split={"bad bytes": 6, "another key's buffer": 2, "valid, another challenge": 14, "expired": 2,
            "second use": 4}, consents=4, records=11, keys=6),
    where={"at the approval": 19, "passed, a later instruction refused": 32, "never ran": 9},
    where_matching={"at the approval": 4, "at the target": 29, "after the target": 3, "never ran": 2}, classes={
        "landed": 132,
        "bad bytes": 6,
        "another key's buffer": 2,
        "valid, another challenge": 14,
        "valid and matching, refused by the clock, the counter, or a rule of a later instruction": 38})
# The class each refused approval's step names (the first pattern its step name matches); every other refused approval
# is "valid and matching, refused by the clock, the counter, or a rule of a later instruction". Then the refusals each class allows
# where the program refused the approval instruction itself (refusal-logs.json's name).
APPROVAL_DOORS = (
    (r"^A4 [NQ]: (random signature|one byte changed|the wrong key's valid signature)$", "bad bytes"),
    (r"^A4 [NQ]: the forger's own key$", "another key's buffer"),
    (r"^A4 [NQ]: another (target|index|role)$|^A4 N_s .*: another target$", "valid, another challenge"),
)
# The forger's own fee payer, as transactions.json's fee_payers names it. A key record is the forger's own when that
# payer paid for every transaction that made it. A refused approval in a transaction it paid is a door when (n) finds
# it invalid, another key's buffer or another challenge, or when the clock or the counter refused it there (the
# refusal log's name: PasskeyExpired, the expired door; PasskeyNonce, the second use, with the approvals after it that
# never ran); the others are other holders' genuine approvals whose transaction a later instruction refused.
FORGER_PAYER_ROLE = "K, the forger's own fee payer"
# The refused approvals whose steps say their bytes are another key's valid signature: (n) finds that key.
APPROVAL_WRONG_KEY = r"^A4 [NQ]: the wrong key's valid signature$"
APPROVAL_REFUSALS = {
    "bad bytes": ("PqProofUnverified",),
    "another key's buffer": ("PqProof",),
    "valid, another challenge": ("PqProofUnverified",),
    "valid and matching, refused by the clock, the counter, or a rule of a later instruction": ("PasskeyExpired", "PasskeyNonce"),
}

# Every file of the release. Addenda in MAY_BE_HELD may be absent; check_48_against_41.py is present exactly when
# addenda 41 and 48 both are.
RELEASE_FILES = (
    ["README.md", "HELD.txt", "SHA256SUMS", "verify_post_quantum_run.py", ".gitattributes"]
    + [f"expectations/{n}" for n in ("EXPECTED.md", "EXPECTED-LONG.md", "threat-model.json", "REFUSAL-LINES.md",
        "REFUSAL-LINES-41.md", "REFUSAL-LINES-45.md", "REFUSAL-LINES-47.md", "REFUSAL-LINES-56.md",
        "fixed-by-rehearsal.json")]
    + [f"expectations/EXPECTED-ADDENDUM-{i}.md" for i in range(1, ADDENDA_COUNT + 1)]
    + [f"{ATTEMPT_DIR}/{n}" for n in RECORD_FILES + (FUNDING_FILE,)]
    + [f"{STAMPS_DIR}/{b}{s}" for b in (*BEFORE_THE_MEMO, AT_THE_END) for s in STAMP_SUFFIXES]
    + [f"{STAMPS_DIR}/{n}" for n in ("stamps.json", "MODE.txt", ROOT_PEM, "README.md")]
    + [f"{LAUNCH_STAMPS_DIR}/{b}{s}" for b in BEFORE_THE_MEMO for s in LAUNCH_STAMP_SUFFIXES]
    + [FUNDING_ANCHOR, "funding-anchor/SHA256SUMS", "funding-anchor/SHA256SUMS.tsq", "funding-anchor/SHA256SUMS.tsr"]
    + [f"{VECTORS_DIR}/{n}" for n in VECTOR_FILES] + [f"{APPROVALS_DIR}/{APPROVALS_MANIFEST}"]
    + [f"{SPECIMEN_DIR}/{n}" for n in SPECIMEN_FILES]
    + [f"chain-anchor/{n}" for n in ("README.md", "SHA256SUMS", "SHA256SUMS.tsq", "SHA256SUMS.tsr", "anchors.json",
        f"last-step-block-{LAST_STEP_SLOT}-base64.json", f"last-step-block-{LAST_STEP_SLOT}-signatures.json",
        "last-step-transaction-base64.json", "last-step-transaction-json.json", f"memo-block-{MEMO_SLOT}-base64.json",
        f"memo-block-{MEMO_SLOT}-signatures.json", "memo-transaction-base64.json", "memo-transaction-json.json")]
)
CHECK_48 = "check_48_against_41.py"

# =====================================================================================================================
# End of the run constants.
# =====================================================================================================================

EXIT_FAILED = 1
EXIT_INCOMPLETE = 2
EXIT_USAGE = 64                                                  # a usage error: no check is run (BSD sysexits EX_USAGE)
RPC_TRIES = 6                                                    # tries per devnet read under --rpc
RPC_PAUSES = (2, 5, 10, 20, 40)                                  # seconds before each retry, or longer if devnet asks
RPC_RETRIES = []                                                 # (method, what devnet answered) for each retry made
OS_FILES = (".DS_Store", "Thumbs.db", "desktop.ini", "Icon\r")  # files an operating system writes beside a folder
CHANGED_PROOFS = []                                              # .ots files whose sha256 differs from SHA256SUMS

ROOT = pathlib.Path(__file__).resolve().parent
EXP = ROOT / "expectations"
ATTEMPT = ROOT / ATTEMPT_DIR
ANCHOR = ROOT / "chain-anchor"
STAMPS = ROOT / STAMPS_DIR
LAUNCH = ROOT / LAUNCH_STAMPS_DIR
SPECIMEN = ROOT / SPECIMEN_DIR
MEMO_PROGRAM = "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr"
BASE_FILES = ("EXPECTED.md", "EXPECTED-LONG.md", "threat-model.json")
BOUND_ADDENDA = ("expectations/EXPECTED-ADDENDUM-51.md", "expectations/EXPECTED-ADDENDUM-56.md")
REFUSAL_FILES = ("REFUSAL-LINES.md", "REFUSAL-LINES-41.md", "REFUSAL-LINES-45.md", "REFUSAL-LINES-47.md",
    "REFUSAL-LINES-56.md")
RAISED_AT = "raised at (frozen 29b76ec9)"
PUBLIC_FORM = ("<!-- BEGIN ADDENDUM 41, PUBLIC FORM -->", "<!-- END ADDENDUM 41, PUBLIC FORM -->")
DEXTER_PROGRAMS = ("principal_registry", "claims_core", "pool_issuer", "delivery_rules")


class Mismatch(Exception):
    pass


def need(condition, message):
    if not condition:
        raise Mismatch(message)


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path: pathlib.Path):
    return json.loads(path.read_text("utf-8"))


def line_of(name: str, number: int) -> str:
    lines = (EXP / name).read_text("utf-8").splitlines()
    need(1 <= number <= len(lines), f"{name} has no line {number}")
    return lines[number - 1]


B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58decode(text: str) -> bytes:
    n = 0
    for ch in text:
        n = n * 58 + B58.index(ch)
    body = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    return b"\x00" * (len(text) - len(text.lstrip("1"))) + body


def addendum(i: int) -> pathlib.Path:
    return EXP / f"EXPECTED-ADDENDUM-{i}.md"


def numbers(items):
    return ", ".join(str(i) for i in items) or "none"


def utc(seconds) -> str:
    text = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(int(seconds)))
    return text + (f"{seconds % 1:.3f}"[1:] if seconds % 1 else "") + "Z"


# ---------------------------------------------------------------- HELD.txt

def held_hashes() -> dict[str, str]:
    """HELD.txt: one line per file bound by its sha256 and not shown here, "<sha256>  <path>", as in SHA256SUMS."""
    out = {}
    for line in (ROOT / "HELD.txt").read_text("utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            digest, rel_path = line.split("  ", 1)
            out[rel_path] = digest
    return out


def sha256_or_held(path: pathlib.Path, held: dict[str, str]) -> tuple[str, str]:
    rel_path = path.relative_to(ROOT).as_posix()
    if path.exists():
        actual = sha256_file(path)
        if rel_path in held:
            need(held[rel_path] == actual, f"{rel_path} is published but does not hash to its HELD.txt line")
            return actual, "published, matches HELD.txt"
        return actual, "published"
    need(rel_path in held, f"{rel_path}: neither in this folder nor in HELD.txt")
    return held[rel_path], "held"


# ---------------------------------------------------------------- (a) the files and SHA256SUMS

def check_files(held):
    present = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
        and "__pycache__" not in p.parts}
    expected, held_here = set(), []
    manifest = ROOT / APPROVALS_DIR / APPROVALS_MANIFEST
    if manifest.exists() and sha256_file(manifest) != APPROVALS_MANIFEST_SHA256 and b"\r\n" in manifest.read_bytes():
        # Line endings first, as below for SHA256SUMS: a checkout that wrote CRLF changes the manifest too.
        sums = dict(l.split("  ", 1)[::-1] for l in (ROOT / "SHA256SUMS").read_text("utf-8").splitlines() if "  " in l)
        converted = [r for r, d in sums.items() if (ROOT / r).is_file() and b"\r\n" in (ROOT / r).read_bytes()
            and hashlib.sha256((ROOT / r).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == d]
        need(not converted, f"SHA256SUMS: {len(converted)} files do not match because they have Windows line "
            f"endings (CRLF), which a Git checkout with core.autocrlf writes; with the line endings put back they "
            f"match. The release's bytes have none: clone with this folder's .gitattributes in force, or download "
            f"the archive. The first of them: {', '.join(sorted(converted)[:5])}")
    need(manifest.exists() and sha256_file(manifest) == APPROVALS_MANIFEST_SHA256, f"{APPROVALS_DIR}/{APPROVALS_MANIFEST} "
        "is missing or is not the manifest this script fixes (APPROVALS_MANIFEST_SHA256), so the saved transactions it "
        "lists are not the release's list")
    for rel in RELEASE_FILES + [f"{APPROVALS_DIR}/{r['file']}" for r in approval_files()]:
        m = re.fullmatch(r"expectations/EXPECTED-ADDENDUM-(\d+)\.md", rel)
        if m and int(m.group(1)) in MAY_BE_HELD and rel not in present:
            need(rel in held, f"{rel} is missing and HELD.txt does not list it")
            held_here.append(int(m.group(1)))
            continue
        need(rel in present, f"{rel} is missing")
        expected.add(rel)
    both = addendum(41).exists() and addendum(48).exists()
    if both:
        need(CHECK_48 in present, f"{CHECK_48} is missing (addenda 41 and 48 are both here)")
        expected.add(CHECK_48)
    else:
        need(CHECK_48 not in present, f"{CHECK_48} is here, but addenda 41 and 48 are not both here")
    extra = sorted(present - expected)
    junk = [rel for rel in extra if rel.split("/")[-1] in OS_FILES or rel.split("/")[-1].startswith("._")
        or rel.split("/")[0] == "__MACOSX"]
    need(not junk, f"files not in the release's list: {', '.join(junk)}. Each is a file that the operating system "
        "(Finder, Explorer or an unzip tool) writes beside a folder, not part of the release; the release holds nothing "
        "extra, so this check refuses them. Remove those files, or run on a fresh download, and run again"
        + (f". Also not in the list: {', '.join(r for r in extra if r not in junk)}" if len(junk) < len(extra) else ""))
    need(not extra, f"files not in the release's list: {', '.join(extra)}")
    lines = [l for l in (ROOT / "SHA256SUMS").read_text("utf-8").splitlines() if l.strip()]
    listed = {}
    for line in lines:
        digest, rel_path = line.split("  ", 1)
        need(rel_path not in listed, f"SHA256SUMS lists {rel_path} twice")
        listed[rel_path] = digest
    want = expected - {"SHA256SUMS"}
    need(set(listed) == want, f"SHA256SUMS does not list exactly the release's files: missing "
        f"{sorted(want - set(listed))[:5]}, extra {sorted(set(listed) - want)[:5]}")
    hashed = 0
    for rel_path, digest in listed.items():
        if sha256_file(ROOT / rel_path) != digest and rel_path.endswith(".ots"):
            CHANGED_PROOFS.append(rel_path)              # `ots upgrade` rewrites a proof; (k) walks it instead
            continue
        if sha256_file(ROOT / rel_path) != digest:
            converted = [r for r, d in listed.items() if sha256_file(ROOT / r) != d and b"\r\n" in (ROOT / r).read_bytes()
                and hashlib.sha256((ROOT / r).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == d]
            need(not converted, f"SHA256SUMS: {len(converted)} files do not match because they have Windows line "
                f"endings (CRLF), which a Git checkout with core.autocrlf writes; with the line endings put back they "
                f"match. The release's bytes have none: clone with this folder's .gitattributes in force, or download "
                f"the archive. The first of them: {', '.join(sorted(converted)[:5])}")
        need(sha256_file(ROOT / rel_path) == digest, f"SHA256SUMS: {rel_path} does not match")
        hashed += 1
    print(f"[OK] (a) The files: all {len(expected)} files the script's list expects are here"
        + (f", and addenda {numbers(held_here)} are held (HELD.txt lists them)" if held_here else "")
        + "; no other file is here.")
    print(f"       SHA256SUMS lists {len(lines)} files, every file here but itself; {hashed} hashed, each matches.")
    if CHANGED_PROOFS:
        print(f"       {len(CHANGED_PROOFS)} OpenTimestamps proofs differ from SHA256SUMS, as after `ots upgrade`: "
            f"{', '.join(CHANGED_PROOFS)}. They are not counted here; (k) walks each one from its file's sha256.")
    return held_here


# ---------------------------------------------------------------- (b) the memo

def memo_line(held):
    base = {name: sha256_file(EXP / name) for name in BASE_FILES}
    addenda = [sha256_or_held(addendum(i), held) for i in range(1, ADDENDA_COUNT + 1)]
    digest = hashlib.sha256(",".join(h for h, _ in addenda).encode("ascii")).hexdigest()
    line = (f"dexter-pq-run expectations commit={COMMIT} EXPECTED.md={base['EXPECTED.md']} "
        f"EXPECTED-LONG.md={base['EXPECTED-LONG.md']} threat-model.json={base['threat-model.json']} "
        f"addenda={ADDENDA_COUNT}:{digest}")
    return line, digest, addenda, base


def memo_from_json_transaction(result) -> bytes:
    message = result["transaction"]["message"]
    keys = message["accountKeys"]
    data = [ix["data"] for ix in message["instructions"] if keys[ix["programIdIndex"]] == MEMO_PROGRAM]
    need(len(data) == 1, f"expected one Memo instruction, found {len(data)}")
    return b58decode(data[0])


def check_memo(held):
    line, digest, addenda, _ = memo_line(held)
    need(digest == ADDENDA_DIGEST, f"addenda digest {digest} is not {ADDENDA_DIGEST}")
    want = line.encode("utf-8")
    tx = load(ANCHOR / "memo-transaction-json.json")["result"]
    need(tx["transaction"]["signatures"][0] == MEMO_SIG, "saved memo transaction: another signature")
    need(tx["slot"] == MEMO_SLOT and tx["blockTime"] == MEMO_BLOCK_TIME, "saved memo transaction: slot or time")
    need(tx["meta"]["err"] is None, "saved memo transaction: not a success")
    need(memo_from_json_transaction(tx) == want,
        "the Memo instruction decoded from chain-anchor/memo-transaction-json.json differs")
    raw_tx = load(ANCHOR / "memo-transaction-base64.json")["result"]
    need(raw_tx["slot"] == MEMO_SLOT and raw_tx["blockTime"] == MEMO_BLOCK_TIME, "base64 memo transaction: slot")
    wire = base64.b64decode(raw_tx["transaction"][0])
    need(want in wire, "the memo line is not in the saved wire transaction")
    need(b58decode(MEMO_SIG) in wire, "the memo signature is not in the saved wire transaction")
    block = load(ANCHOR / f"memo-block-{MEMO_SLOT}-base64.json")["result"]
    sigs = load(ANCHOR / f"memo-block-{MEMO_SLOT}-signatures.json")["result"]
    need(block["blockTime"] == MEMO_BLOCK_TIME and sigs["blockTime"] == MEMO_BLOCK_TIME, "memo block: time")
    need(MEMO_SIG in sigs["signatures"], "memo block: the memo signature is not in its signature list")
    position = sigs["signatures"].index(MEMO_SIG)
    need(base64.b64decode(block["transactions"][position]["transaction"][0]) == wire,
        "memo block: the transaction at the memo's position is not the saved one")
    record = load(ATTEMPT / "record-memo.json")
    first = record["setup"][0]
    need(first["title"] == line and first["signature"] == MEMO_SIG, "record-memo.json: another memo line")
    need(first["slot"] == MEMO_SLOT and first["block_time"] == MEMO_BLOCK_TIME, "record-memo.json: slot or time")
    listed = record["attempts"][0]["addenda_hashes"]
    need([r["sha256"] for r in listed] == [h for h, _ in addenda], "record-memo.json: another addendum hash list")
    need((STAMPS / "memo-line.txt").read_bytes() == want, f"{STAMPS_DIR}/memo-line.txt is not the memo line")
    rows = load(ATTEMPT / "transactions.json")["transactions"]
    need(rows[0]["signature"] == MEMO_SIG, "transactions.json: the memo is not the first row")
    need(all(r["slot"] > MEMO_SLOT for r in rows[1:]), "transactions.json: a step at or before the memo's slot")
    held_here = [i for i, (_, s) in enumerate(addenda, 1) if s == "held"]
    matched = [i for i, (_, s) in enumerate(addenda, 1) if s == "published, matches HELD.txt"]
    print("[OK] (b) The memo line recomputed from this folder equals the memo devnet returned, byte for byte:")
    print(f"       addenda={ADDENDA_COUNT}:{digest}")
    print(f"       Compared with the Memo instruction decoded from chain-anchor/memo-transaction-json.json, the saved "
        f"wire transaction, the saved block (slot {MEMO_SLOT:,}, block time {MEMO_BLOCK_TIME}, index {position}, counting "
        f"from 0, of its {len(sigs['signatures'])} signatures), {ATTEMPT_DIR}/record-memo.json and "
        f"{STAMPS_DIR}/memo-line.txt.")
    if held_here:
        print(f"       Addenda {numbers(held_here)} are not in this folder and are counted by their sha256 in "
            f"HELD.txt; the other {ADDENDA_COUNT - len(held_here)} by their own bytes.")
    else:
        print(f"       All {ADDENDA_COUNT} addenda are counted by their own bytes.")
    if matched:
        print(f"       Addenda {numbers(matched)} are listed in HELD.txt and published here; each hashes to its "
            "HELD.txt line.")
    print(f"       The memo is the first of the {len(rows):,} rows of transactions.json; every other row is at a later "
        "slot.")
    return addenda


# ---------------------------------------------------------------- (c) the files addenda 51 and 56 bind

def bound_rows():
    rows = []
    for name in BOUND_ADDENDA:
        for line in (ROOT / name).read_text("utf-8").splitlines():
            cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and re.fullmatch(r"[0-9a-f]{64}", cells[1]):
                kind = "held" if cells[2].lower().startswith("held") else "published"
                rows.append((cells[0], cells[1], kind, int(cells[3].replace(",", "")), name.split("/")[-1]))
    return rows


def check_48_against_41(text41: str, text48: str, sha41: str) -> None:
    a41 = text41.splitlines()
    body = text48.split(PUBLIC_FORM[0] + "\n", 1)[1].split("\n" + PUBLIC_FORM[1], 1)[0]
    marker = re.compile(r"\[lines? (\d+)(?:[–-](\d+))? of addendum 41 held until MAIN COORDINATOR's release; "
        r"addendum 41 sha256 ([0-9a-f]{64})\]")
    line = 1
    for row in body.splitlines():
        m = marker.fullmatch(row)
        if m:
            first, last = int(m[1]), int(m[2] or m[1])
            need(first == line and m[3] == sha41, f"addendum 48: a marked range out of place at line {line}")
            line = last + 1
            continue
        need(line <= len(a41) and row == a41[line - 1], f"addendum 48 differs from addendum 41 at its line {line}")
        line += 1
    need(line == len(a41) + 1, "addendum 48 stops before the end of addendum 41")


def check_bound(held):
    rows = bound_rows()
    published = held_count = 0
    for rel_path, digest, kind, size, source in rows:
        path = ROOT / rel_path
        if kind == "held":
            need(held.get(rel_path) == digest, f"{rel_path}: HELD.txt does not give {source}'s sha256")
            held_count += 1
            if path.exists():
                need(sha256_file(path) == digest, f"{rel_path}: published, but not the bytes {source} binds")
        else:
            need(path.exists(), f"{rel_path}: {source} lists it as released, and it is not in this folder")
            need(sha256_file(path) == digest, f"{rel_path}: sha256 is not {source}'s {digest}")
            need(path.stat().st_size == size, f"{rel_path}: {path.stat().st_size} bytes, {source} states {size}")
            published += 1
    print(f"[OK] (c) {len(rows)} files bound by their sha256 in addenda 51 and 56: {published} published here (sha256 "
        f"and byte count checked), {held_count} held (HELD.txt gives the sha256 the addendum states).")
    for rel_path, digest, kind, _, source in rows:
        print(f"       {kind:9s} {rel_path} ({source})")
    a41, a48 = addendum(41), addendum(48)
    sha41 = held.get("expectations/EXPECTED-ADDENDUM-41.md") or (sha256_file(a41) if a41.exists() else None)
    if a48.exists():
        text48 = a48.read_text("utf-8")
        need(set(re.findall(r"addendum 41 sha256 ([0-9a-f]{64})", text48)) == {sha41},
            "addendum 48's markers do not name addendum 41's sha256")
        if a41.exists():
            check_48_against_41(a41.read_text("utf-8"), text48, sha256_file(a41))
            print("       Addendum 48 equals addendum 41 outside its marked ranges, and its markers name addendum 41's "
                "sha256 (the check addendum 48 gives).")
        else:
            print("       Addendum 48's markers name the sha256 that HELD.txt gives for addendum 41.")
    return rows, published, held_count


# ---------------------------------------------------------------- (d) the record against its stamped fingerprint

def manifest_lines(path: pathlib.Path) -> dict[str, str]:
    out, names = {}, []
    for line in path.read_text("utf-8").splitlines():
        digest, rel_path = line.split("  ", 1)
        need(re.fullmatch(r"[0-9a-f]{64}", digest), f"{path.name}: a line that is not '<sha256>  <name>'")
        need(rel_path not in out, f"{path.name} lists {rel_path} twice")
        out[rel_path] = digest
        names.append(rel_path)
    need(names == sorted(names), f"{path.name} is not sorted by name")
    return out


def check_record():
    pinned = sha256_file(STAMPS / AT_THE_END)
    need(pinned == RECORD_MANIFEST_SHA256, f"{AT_THE_END} is not the record's fingerprint this release fixes: its sha256 "
        f"is {pinned}, not RECORD_MANIFEST_SHA256 {RECORD_MANIFEST_SHA256}")
    manifest = manifest_lines(STAMPS / AT_THE_END)
    need(len(manifest) == RECORD_MANIFEST_FILES, f"{AT_THE_END} lists {len(manifest)} files, not "
        f"{RECORD_MANIFEST_FILES}")
    for name in RECORD_FILES:
        need(name in manifest, f"{name} is not in the record's fingerprint")
        need(sha256_file(ATTEMPT / name) == manifest[name], f"{ATTEMPT_DIR}/{name} does not match its stamped line")
    s = load(ATTEMPT / "summary.json")
    print(f"[OK] (d) The record against {STAMPS_DIR}/{AT_THE_END}, its fingerprint stamped at the run's end "
        f"({len(manifest)} files):")
    print(f"       {AT_THE_END} has sha256 {RECORD_MANIFEST_SHA256[:16]}..., the one RECORD_MANIFEST_SHA256 fixes;")
    print(f"       all {len(RECORD_FILES)} record files here, summary.json included, match their stamped lines byte for "
        "byte; nothing in them was changed for the release.")
    print(f"       {len(manifest) - len(RECORD_FILES)} files of the fingerprint are not published here. {FUNDING_FILE} "
        "sat beside the record folder and is not in the fingerprint; --rpc reads its transaction from devnet.")
    return s


# ---------------------------------------------------------------- (e) the programs against the pins in force

B58_RE = r"[1-9A-HJ-NP-Za-km-z]{32,44}"
PIN_COLUMNS = {"id": "id", "sha256": "sha256", "bytes": "bytes", "last-deployed slot": "last_deployed_slot",
    "upgrade authority": "upgrade_authority"}
BUILD_KEYS = {"commit": "commit", "builder": "builder", "build receipt sha256": "receipt_sha256"}
CHAIN_KEYS = {"genesis hash": "genesis"}


def cells_of(line):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1]]


def pin_value(field, text):
    text = text.strip().strip("*").strip().strip("`").strip()
    return int(text.replace(",", "")) if field in ("bytes", "last_deployed_slot") else text


def pin_statements(text):
    """One file's pin statements, in its own order, as (table, program, field, value): each row of a pins table
    (columns Program or Round-two program, Id, sha256, Bytes, Last-deployed slot, Upgrade authority); the build and
    chain tables; EXPECTED.md 0.2's Swig id; addendum 16's build list and build commit; and a line outside any table
    that names Swig and a whole sha256 in backticks, with the size, slot and upgrade authority it states."""
    out, header, kind = [], None, None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            header = kind = None
            m = re.match(r"0\.2 \*\*Swig\.\*\* `(" + B58_RE + ")`", s)
            if m:
                out.append(("programs", "swig", "id", m.group(1)))
            m = re.match(r"- `(" + "|".join(DEXTER_PROGRAMS) + r")\.so`: ([\d,]+) bytes, sha256 `([0-9a-f]{64})`", s)
            if m:
                out += [("programs", m.group(1), "sha256", m.group(3)),
                    ("programs", m.group(1), "bytes", int(m.group(2).replace(",", "")))]
            m = re.match(r"The run that counts is on the programs built from `([0-9a-f]{7,40})`", s)
            if m:
                out.append(("build", None, "commit", m.group(1)))
            if "Swig" in s:
                m = re.search(r"`([0-9a-f]{64})`", s)
                if m:
                    out.append(("programs", "swig", "sha256", m.group(1)))
                    for field, pattern in (("bytes", r"([\d,]+) bytes"), ("last_deployed_slot", r"slot ([\d,]+)"),
                            ("upgrade_authority", r"upgrade authority `(" + B58_RE + ")`")):
                        found = re.search(pattern, s)
                        if found:
                            out.append(("programs", "swig", field, pin_value(field, found.group(1))))
            continue
        cells = cells_of(s)
        low = [c.lower() for c in cells]
        if set(PIN_COLUMNS) <= set(low) and ("program" in low or "round-two program" in low):
            header, kind = low, "programs" if "program" in low else "round_two"
            continue
        if low in (["build", "value"], ["start condition", "value"]):
            header, kind = low, "build" if low[0] == "build" else "chain"
            continue
        if header is None or all(set(c) <= {"-", ":", " "} for c in cells):
            continue
        row = dict(zip(header, cells))
        if kind in ("build", "chain"):
            keys = BUILD_KEYS if kind == "build" else CHAIN_KEYS
            key = row[header[0]].strip("*` ").lower()
            if key in keys:
                out.append((kind, None, keys[key], pin_value(keys[key], row["value"])))
            continue
        program = row["program" if kind == "programs" else "round-two program"].strip("*` ")
        need(program in ((*DEXTER_PROGRAMS, "swig") if kind == "programs" else DEXTER_PROGRAMS),
            f"a pins table names an unknown program: {program}")
        for column, field in PIN_COLUMNS.items():
            out.append((kind, program, field, pin_value(field, row[column])))
    return out


def pins_in_force():
    """EXPECTED.md, then every addendum in number order; a later statement of a value replaces an earlier one
    (EXPECTED.md section 0: an addendum may change a pin). Each value keeps the file that stated it last."""
    pins = {"programs": {p: {} for p in (*DEXTER_PROGRAMS, "swig")}, "round_two": {}, "build": {}, "chain": {}}
    history = []
    for name in ["EXPECTED.md"] + [f"EXPECTED-ADDENDUM-{i}.md" for i in range(1, ADDENDA_COUNT + 1)]:
        for table, program, field, value in pin_statements((EXP / name).read_text("utf-8")):
            if table in ("build", "chain"):
                entry = pins[table]
            elif table == "round_two":
                entry = pins["round_two"].setdefault(program, {})
            else:
                entry = pins["programs"][program]
            entry[field] = (value, name)
            history.append(dict(file=name, table=table, program=program, field=field, value=value))
    return pins, history


def short(name):
    return name.replace("EXPECTED-ADDENDUM-", "addendum ").replace(".md", "")


def check_pins(summary):
    pins, history = pins_in_force()
    problems = []
    files = []
    for h in history:
        if h["file"] not in files:
            files.append(h["file"])
    if tuple(files) != PIN_FILES:
        problems.append(f"pin statements found in {files}, not in {list(PIN_FILES)}")
    recorded = (summary.get("pins") or {})
    if recorded.get("statements") != history:
        problems.append("the record's own start check (summary.json pins.statements) did not read exactly the pin "
            "statements parsed here")
    source = f"the expectations at {COMMIT}: " + ", ".join(files)
    before, after = load(ATTEMPT / "chain-before.json"), load(ATTEMPT / "chain-after.json")
    for label, read in (("chain-before.json", before), ("chain-after.json", after)):
        if read.get("pins_from") != source or recorded.get("source") != source:
            problems.append(f"{label} does not say it compared with {source}")
    if not (isinstance(before.get("slot"), int) and before["slot"] < MEMO_SLOT):
        problems.append(f"chain-before.json was not read before the memo's slot {MEMO_SLOT:,} "
            f"(read at slot {before.get('slot')})")
    if not (isinstance(after.get("slot"), int) and after["slot"] > LAST_STEP_SLOT):
        problems.append(f"chain-after.json was not read after the last step's slot {LAST_STEP_SLOT:,} "
            f"(read at slot {after.get('slot')})")
    in_force = []
    for program in (*DEXTER_PROGRAMS, "swig"):
        pin = pins["programs"][program]
        for field in PINNED_FIELDS:
            if field not in pin:
                problems.append(f"{program} {field}: not pinned by the expectations")
        for label, read in (("first step", before), ("last step", after)):
            entry = read.get("swig") if program == "swig" else (read.get("new_programs") or {}).get(program)
            if not entry or not entry.get("found"):
                problems.append(f"{program}: not read at the {label}")
                continue
            got = dict(entry, id=entry.get("program"))
            for field in PINNED_FIELDS:
                if field in pin and got.get(field) != pin[field][0]:
                    problems.append(f"{program} {field}: pinned {pin[field][0]} ({pin[field][1]}), the run used "
                        f"{got.get(field)} at the {label}")
            if entry.get("same") is not True or entry.get("differs") or entry.get("unpinned"):
                problems.append(f"{program}: the record's own comparison at the {label} is not 'same'")
        in_force.append((program, {f: pin[f][1] for f in PINNED_FIELDS if f in pin}))
    chain = load(ATTEMPT / "chain.json")
    genesis = pins["chain"].get("genesis")
    if genesis is None:
        problems.append("the genesis hash is not pinned by the expectations")
    elif chain.get("genesis_hash_rpc") != genesis[0] or chain.get("genesis_hash_in_deployment_record") != genesis[0]:
        problems.append(f"genesis: pinned {genesis[0]} ({genesis[1]}), chain.json gives {chain.get('genesis_hash_rpc')}")
    need(not problems, "the programs against the pins in force:\n         - " + "\n         - ".join(problems))
    swig_history = [h for h in history if h["program"] == "swig" and h["field"] == "sha256"]
    print(f"[OK] (e) The programs against the pins in force, read from {', '.join(short(f) for f in files)} in that "
        "order, a later statement replacing an earlier one:")
    for program, sources in in_force:
        by_file = {}
        for field, name in sources.items():
            by_file.setdefault(short(name), []).append(field)
        print(f"       {program}: equal to its pin at the first step and the last, on "
            + "; ".join(f"{', '.join(fields)} ({name})" for name, fields in by_file.items()) + ".")
    print("       Swig's sha256 as each file stated it: " + "; ".join(f"{short(h['file'])} {h['value'][:8]}..."
        for h in swig_history) + f". The one in force is {short(swig_history[-1]['file'])}'s.")
    print(f"       Genesis {genesis[0]} ({short(genesis[1])}), equal to chain.json. chain-before.json was read at slot "
        f"{before['slot']:,}, before the memo; chain-after.json at slot {after['slot']:,}, after the last step. Both "
        f"name the same pins, and the record's own start check (summary.json pins) read the same {len(history)} "
        "statements.")
    round_two = pins["round_two"]
    same = []
    for p, pin in round_two.items():
        read = dict((before.get("round_two") or {}).get(p) or {})
        read["id"] = read.get("program")
        if all(read.get(f) == v[0] for f, v in pin.items()):
            same.append(p)
    print(f"       The round-two programs (read only; they decide nothing): {len(same)} of {len(round_two)} equal to the "
        "table in addendum 58 at the first step.")


# ---------------------------------------------------------------- (f) the stated figures

def parse_stated(text):
    begin, end = PUBLIC_FORM
    while begin in text and end in text.split(begin, 1)[1]:
        head, rest = text.split(begin, 1)
        text = head + rest.split(end, 1)[1]
    rows, header = {}, None
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            header = None if not line else header
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        lowered = [c.lower() for c in cells]
        if {"figure", "kind", "stated", "summary field"} <= set(lowered):
            header = lowered
            continue
        if header is None or all(set(c) <= {"-", ":", " "} for c in cells):
            continue
        row = dict(zip(header, cells))
        field = row.get("summary field", "").strip("`")
        if not row.get("figure") or not field:
            continue
        kind = row["kind"].upper().replace("*", "").strip()
        need(kind in ("EXACT", "UPPER BOUND", "LOWER BOUND", "WITHDRAWN"), f"a stated figure's kind: {row}")
        rows[row["figure"]] = dict(figure=row["figure"], kind=kind, stated=row["stated"].strip("`* "), field=field,
            reason=row.get("reason for a gap") or row.get("reason") or "")
    return rows


def public_form_of_41():
    text = addendum(48).read_text("utf-8")
    return text.split(PUBLIC_FORM[0] + "\n", 1)[1].split("\n" + PUBLIC_FORM[1], 1)[0]


def lookup(summary, field):
    value = summary
    for part in field.split("."):
        if value == "not read":
            return "not read"
        if isinstance(value, dict) and part in value:
            value = value[part]
        elif isinstance(value, list) and part.isdigit() and int(part) < len(value):
            value = value[int(part)]
        else:
            raise KeyError(field)
    return value


def number(value):
    if isinstance(value, bool) or value is None:
        return None
    text = str(value).replace(",", "").replace("%", "").strip()
    text = re.sub(r"\s*(s|seconds|SOL|units?)$", "", text)
    try:
        return Decimal(text)
    except InvalidOperation:
        return None


def check_stated(summary):
    stated, sources, unread = {}, [], []
    for i in range(1, ADDENDA_COUNT + 1):
        if addendum(i).exists():
            text, source = addendum(i).read_text("utf-8"), f"{i}"
        elif i == 41 and addendum(48).exists():
            text, source = public_form_of_41(), "41 (from addendum 48, its public form)"
        else:
            unread.append(i)
            continue
        found = parse_stated(text)
        if found:
            stated.update(found)
            sources.append(source)
    if addendum(41).exists() and addendum(48).exists():
        need(parse_stated(addendum(41).read_text("utf-8")) == parse_stated(public_form_of_41()),
            "addendum 41's stated rows and those of its public form in addendum 48 differ")
    recorded = summary["stated_figures"]
    expected_unrecomputable = () if 41 not in unread else ADDENDUM_41_COMPARED
    key = lambda r: (r["figure"], r["kind"], r["stated"], r["field"], r["reason"])
    compared = [r for r in stated.values() if r["kind"] != "WITHDRAWN"]
    withdrawn = [r for r in stated.values() if r["kind"] == "WITHDRAWN"]
    names = {r["figure"] for r in compared}
    recomputable = [r for r in recorded["rows"] if r["figure"] in names]
    unrecomputable = [r for r in recorded["rows"] if r["figure"] not in names]
    need(len(recorded["rows"]) == STATED_FIGURES_COMPARED, f"the record compared {len(recorded['rows'])} rows")
    need(tuple(r["figure"] for r in unrecomputable) == expected_unrecomputable,
        f"rows the record compared that no addendum here states: {[r['figure'] for r in unrecomputable]}")
    need([key(r) for r in compared] == [key(r) for r in recomputable],
        "the stated figures parsed here are not the rows the record says the run compared")
    need([dict(figure=r["figure"], reason=r["reason"]) for r in withdrawn] == recorded["withdrawn"],
        "the withdrawn figures parsed here are not the record's")
    need(len(withdrawn) == STATED_WITHDRAWN, f"{len(withdrawn)} withdrawn; this release states {STATED_WITHDRAWN}")
    met = off = not_read = 0
    problems = []
    for row, rec in zip(compared, recomputable):
        try:
            measured = lookup(summary, row["field"])
        except KeyError:
            off += 1
            problems.append(f"{row['figure']}: summary.json has no field {row['field']}")
            continue
        if measured == "not read":
            not_read += 1
            continue
        a, b = number(measured), number(row["stated"])
        if row["kind"] == "EXACT":
            holds = (a == b) if (a is not None and b is not None) else str(measured).strip() == row["stated"].strip()
        elif a is None or b is None:
            holds = False
        else:
            holds = a <= b if row["kind"] == "UPPER BOUND" else a >= b
        need(measured == rec.get("measured") and bool(holds) == rec.get("holds"),
            f"{row['figure']}: measured here {measured!r} ({holds}), the record says {rec.get('measured')!r} "
            f"({rec.get('holds')})")
        if holds:
            met += 1
        else:
            off += 1
            problems.append(f"{row['figure']}: {row['kind']} {row['stated']}, measured {measured}")
    need(off == 0 and not_read == 0, f"stated figures: {off} off, {not_read} not read. {problems[:5]}")
    kinds = {k: sum(1 for r in compared if r["kind"] == k) for k in ("EXACT", "UPPER BOUND", "LOWER BOUND")}
    from_41 = [r["figure"] for r in withdrawn if r["figure"] in ADDENDUM_41_WITHDRAWN_BY_45]
    print(f"[OK] (f) Stated figures: {len(stated)} rows from addenda {', '.join(sources)}, compared with "
        f"{ATTEMPT_DIR}/summary.json, which (d) checks against its stamp.")
    print(f"       The record compared {len(recorded['rows'])}. Recomputed here: {len(compared)} ({kinds['EXACT']} EXACT, "
        f"{kinds['UPPER BOUND']} UPPER BOUND, {kinds['LOWER BOUND']} LOWER BOUND): {met} held as stated, {off} off, "
        f"{not_read} not read.")
    if unrecomputable:
        print(f"       Bound but not recomputable here: {len(unrecomputable)} rows the record compared are stated in no "
            "addendum in this folder. They are not counted as held, off or passed:")
        for r in unrecomputable:
            print(f"         - {r['figure']}")
    print(f"       {len(withdrawn)} withdrawn by a later addendum shown here, not compared"
        + (f" ({len(from_41)} of them withdraw rows of addendum 41)." if from_41 else "."))


# ---------------------------------------------------------------- (g) every step against the prediction files

def parse_refusal_lines(text):
    table, header = {}, None
    for line in text.split("## The table", 1)[-1].splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if header is None:
            header = cells
            continue
        if all(set(c) <= {"-"} for c in cells):
            continue
        row = dict(zip(header, cells))
        table[(row["party"], row["step (the run's name)"])] = row
    return table


def raised_at(logs):
    for line in reversed(logs):
        m = re.search(r"AnchorError thrown in (\S+):(\d+)\. Error Code: (\w+)\. Error Number: (\d+)", line)
        if m:
            return f"{m.group(1)}:{m.group(2)}", m.group(3), int(m.group(4))
        m = re.search(r"AnchorError caused by account: (\w+)\. Error Code: (\w+)\. Error Number: (\d+)", line)
        if m:
            return f"account constraint on `{m.group(1)}`", m.group(2), int(m.group(3))
    return None, None, None


def failing_program(logs, labels):
    for line in logs:
        m = re.match(r"Program (\w+) failed: custom program error: 0x([0-9a-f]+)$", line)
        if m:
            return labels.get(m.group(1), m.group(1)), int(m.group(2), 16)
    return None, None


def predicted_row(table, part, step):
    """The refusal row for a step: by (party, step), or by a row whose step names a tick as "<k>" (EXPECTED-LONG.md
    line 11: at each tick the probe is refused)."""
    return table.get((part, step)) or table.get((part, re.sub(r"\btick \d+\b", "tick <k>", step)))


def check_steps(summary):
    table = {}
    for name in REFUSAL_FILES:
        rows = parse_refusal_lines((EXP / name).read_text("utf-8"))
        clash = set(table) & set(rows)
        need(not clash, f"{name}: a refusal row stated twice: {sorted(clash)[:3]}")
        table.update(rows)
    need(len(table) == STATED_REFUSAL_ROWS, f"{len(table)} refusal rows; this release states {STATED_REFUSAL_ROWS}")
    labels = {address: label for label, address in summary["programs"].items()}
    labels[summary["swig_before"]["program"]] = "swig"
    logs = {r["signature"]: r for r in load(ATTEMPT / "refusal-logs.json")}
    steps = load(ATTEMPT / "transactions.json")["transactions"]
    refused = [r for r in steps if r["outcome"] == "failed"]
    landed = [r for r in steps if r["outcome"] == "success"]
    need(len(refused) + len(landed) == len(steps), "transactions.json: an outcome other than success or failed")
    need({r["signature"] for r in refused} == set(logs) and len(logs) == len(refused),
        "refusal-logs.json and the refused rows of transactions.json are not the same transactions")
    used, matched, problems = set(), 0, []
    for r in refused:
        key = (r["part"], r["step"])
        row = predicted_row(table, *key)
        if row is None:
            problems.append(f"{key}: refused, and no prediction row")
            continue
        used.add((row["party"], row["step (the run's name)"]))
        log = logs[r["signature"]]
        at, error, number_logged = raised_at(log["logs"])
        program, code = failing_program(log["logs"], labels)
        mine = dict(program=program, code=str(code), index=str(log["instruction_index"]), error=error, at=at)
        want = dict(program=row["program"], code=row["code"], index=row["index"], error=row["error"],
            at=row[RAISED_AT])
        consistent = (number_logged == code and log["code"] == code and log["name"] == error
            and log["program"] == program)
        if mine == want and consistent:
            matched += 1
        else:
            problems.append(f"{key}: found {mine}, row {want}, record fields consistent {consistent}")
    with_row = [(r["part"], r["step"]) for r in landed if predicted_row(table, r["part"], r["step"]) is not None]
    need(not with_row, f"landed steps that the predictions say are refused: {with_row[:5]}")
    column = sum(1 for r in steps if (r["expected"] == "refuse") == (predicted_row(table, r["part"], r["step"])
        is not None) and r["expected"] in ("refuse", "success"))
    need(column == len(steps), f"the record's expected column differs from the prediction files on "
        f"{len(steps) - column} steps")
    unsent = sorted(set(table) - used)
    need(set(unsent) == set(NOT_SENT), f"rows with no step that the predictions do not say are not sent: "
        f"{sorted(set(unsent) - set(NOT_SENT))[:5]}; rows said not sent but sent: {sorted(set(NOT_SENT) - set(unsent))[:5]}")
    for key, (name, number, quote) in NOT_SENT.items():
        text = line_of(name, number)
        need(quote in text, f"{name} line {number} does not say {key} is not sent")
        need(key[1] in quote or (key[0] == "account-8" and key[1].startswith("H12 present: ")),
            f"{name} line {number}: the quoted sentence does not name {key}")
    need(not problems and matched == len(refused), f"refusals: {matched} of {len(refused)} match; {problems[:5]}")
    tick_rows = sum(1 for k in used if "<k>" in k[1])
    print(f"[OK] (g) Every step against the prediction files ({len(table)} refusal rows in "
        f"{', '.join(REFUSAL_FILES)}):")
    print(f"       {matched} of {len(refused)} refused steps were refused by the program, with the code, at the "
        "instruction index and at the file:line their row states (program, code, error and file:line read from each "
        "transaction's own logs; the index is the record's).")
    print(f"       {len(landed):,} landed steps: none has a refusal row. REFUSAL-LINES.md line 8 says its rows are every "
        "step the run sends expecting a refusal, so a sent step without a row is predicted not to be refused. No "
        "prediction file lists the steps expected to land or ties a run step's name to the sentence that predicts it, "
        f"so for these {len(landed):,} steps the machine-checkable prediction is that absence, and nothing more.")
    print(f"       Rows used: {len(used)}, {tick_rows} of them for ticks (\"tick <k>\", any tick). Rows with no step: "
        f"{len(unsent)}, each named as not sent in the prediction line the script cites (EXPECTED-ADDENDUM-45.md line 12 "
        "for six; REFUSAL-LINES-45.md line 8 for Account 8's three).")
    print(f"       The record's own expected column agrees with the prediction files on all {len(steps):,} steps. Each "
        "outcome is the stamped record's; --rpc reads every one from devnet.")


# ---------------------------------------------------------------- (h) the totals

def check_totals():
    steps = load(ATTEMPT / "transactions.json")["transactions"]
    landed = sum(1 for r in steps if r["outcome"] == "success")
    refused = sum(1 for r in steps if r["outcome"] == "failed")
    need((len(steps), landed, refused) == STATED_STEPS, f"steps: {len(steps)} rows, {landed} landed, {refused} refused; "
        f"this release states {STATED_STEPS}")
    last = max(steps, key=lambda r: r["slot"])
    need(last["signature"] == LAST_STEP_SIG and last["slot"] == LAST_STEP_SLOT, "the last step is another one")
    saved_last = load(ANCHOR / "last-step-transaction-json.json")["result"]
    need(saved_last["transaction"]["signatures"][0] == LAST_STEP_SIG and saved_last["slot"] == LAST_STEP_SLOT
        and saved_last["blockTime"] == LAST_STEP_BLOCK_TIME and saved_last["meta"]["err"] is None,
        "chain-anchor's last step is not the record's")
    sweep = load(ATTEMPT / "sweep-back.json")
    transfers = sweep["transfers"]
    sent = [t for t in transfers if t.get("outcome") == "landed" and t.get("signature")]
    not_sent = [t for t in transfers if t.get("outcome") == "not sent"]
    skipped = [t for t in transfers if t.get("swept") is False]
    need(len(sent) == STATED_SWEEP_LANDED == sweep["wallets_swept"], f"sweep-back: {len(sent)} transfers landed")
    need(len(sent) + len(not_sent) + len(skipped) == len(transfers), "sweep-back: a row of another kind")
    need(sum(t["returned"] for t in sent) == sweep["returned_lamports"], "sweep-back: returned_lamports")
    fund = load(ATTEMPT / FUNDING_FILE)
    need(fund["outcome"] == "landed" and fund["funder"] == RUN_KEY and fund["after"]["d1"] == fund["lamports"]
        and fund["before"]["d1"] == 0, "funding file")
    counts = {name: len(load(ATTEMPT / name)) for name in STATED_LISTS}
    need(counts == STATED_LISTS, f"list lengths {counts}; this release states {STATED_LISTS}")
    print("[OK] (h) Totals, one per published list (never added together):")
    print(f"       The run's steps, {ATTEMPT_DIR}/transactions.json: {len(steps):,} transactions from the memo to the last "
        f"step; {landed:,} landed, {refused} refused. The last step is {LAST_STEP_SIG[:8]}... at slot "
        f"{LAST_STEP_SLOT:,}, the one saved in chain-anchor/.")
    print(f"       The sweep-back, {ATTEMPT_DIR}/sweep-back.json: {len(sent)} transfers, each landed, returning "
        f"{sweep['returned_lamports'] / 1e9:.9f} SOL to {sweep['to']}; {len(not_sent)} wallets not sent (below the rent "
        f"minimum) and {len(skipped)} not a plain wallet.")
    print(f"       D1's funding, {ATTEMPT_DIR}/{FUNDING_FILE}: one transfer of {fund['lamports'] / 1e9:.9f} SOL from "
        f"{fund['funder']} to {fund['d1']}, landed, signature {fund['signature']}.")
    print("       The other lists the README counts: " + ", ".join(f"{name} {n}" for name, n in counts.items()) + ".")


# ---------------------------------------------------------------- (i) what the memo binds

def report_bindings(addenda, bound):
    _, published_bound, held_bound = bound
    held_addenda = sum(1 for _, s in addenda if s == "held")
    here = 3 + len(addenda) - held_addenda + published_bound
    total = 3 + len(addenda) + published_bound + held_bound
    need(total == STATED_BOUND_FILES, f"the memo binds {total} files; this release states {STATED_BOUND_FILES}")
    print("[OK] (i) What the memo binds, counted from this folder:")
    print(f"       3 files by their own sha256 in the memo: {', '.join(BASE_FILES)};")
    print(f"       {len(addenda)} addenda by the addenda digest: {len(addenda) - held_addenda} published here, "
        f"{held_addenda} held and counted by their sha256 in HELD.txt;")
    print(f"       {published_bound + held_bound} more files by their sha256 in addenda 51 and 56: {published_bound} "
        f"published here, {held_bound} held.")
    print(f"       In all, {total} files: {here} here and {held_addenda + held_bound} held.")


# ---------------------------------------------------------------- RFC 3161 replies, read with a small DER reader

OID_SIGNED_DATA = bytes.fromhex("2a864886f70d010702")
OID_TST_INFO = bytes.fromhex("2a864886f70d0109100104")
OID_SHA256 = bytes.fromhex("608648016503040201")


def der(data: bytes, pos: int = 0):
    """One DER element at pos: (tag, contents, end)."""
    need(pos + 2 <= len(data), "DER: data ends early")
    tag, length = data[pos], data[pos + 1]
    need(tag & 0x1F != 0x1F, "DER: a high tag number")
    pos += 2
    if length & 0x80:
        n = length & 0x7F
        need(1 <= n <= 4, "DER: a length this reader does not handle")
        length, pos = int.from_bytes(data[pos:pos + n], "big"), pos + n
    need(pos + length <= len(data), "DER: an element runs past its parent")
    return tag, data[pos:pos + length], pos + length


def der_items(data: bytes):
    out, pos = [], 0
    while pos < len(data):
        tag, value, pos = der(data, pos)
        out.append((tag, value))
    return out


def generalized_time(raw: bytes) -> float:
    m = re.fullmatch(r"(\d{4})(\d{2})(\d{2})(\d{2})(\d{2})(\d{2})(\.\d+)?Z", raw.decode("ascii"))
    need(m, f"DER: a time this reader does not handle: {raw!r}")
    whole = calendar.timegm(tuple(int(x) for x in m.groups()[:6]) + (0, 0, 0))
    return whole + (float(m.group(7)) if m.group(7) else 0.0)


def imprint(item: bytes):
    algorithm, digest = der_items(item)
    need(algorithm[0] == 0x30 and digest[0] == 0x04, "DER: not a message imprint")
    oid = der_items(algorithm[1])[0]
    need(oid == (0x06, OID_SHA256), "a time stamp over another hash than sha256")
    return digest[1]


def read_reply(path: pathlib.Path) -> dict:
    """An RFC 3161 reply: its status, and from its TSTInfo the hash, serial, time and nonce. The signature is not
    checked here."""
    tag, body, end = der(path.read_bytes())
    need(tag == 0x30 and end == len(path.read_bytes()), f"{path.name}: not one DER sequence")
    status_info, token = der_items(body)[:2]
    status = der_items(status_info[1])[0]
    need(status[0] == 0x02 and int.from_bytes(status[1], "big") == 0, f"{path.name}: the reply is not granted")
    content_type, signed = der_items(token[1])[:2]
    need(content_type == (0x06, OID_SIGNED_DATA) and signed[0] == 0xA0, f"{path.name}: not a signed token")
    signed_data = der_items(der_items(signed[1])[0][1])
    encap = der_items(signed_data[2][1])
    need(encap[0] == (0x06, OID_TST_INFO) and encap[1][0] == 0xA0, f"{path.name}: the token is not a TSTInfo")
    octets = der_items(encap[1][1])[0]
    need(octets[0] == 0x04, f"{path.name}: the TSTInfo is not in an octet string")
    info = der_items(der_items(octets[1])[0][1])
    need(info[2][0] == 0x30 and info[3][0] == 0x02 and info[4][0] == 0x18, f"{path.name}: an unexpected TSTInfo")
    nonce = next((int.from_bytes(v, "big") for t, v in info[5:] if t == 0x02), None)
    return dict(hash=imprint(info[2][1]), serial=int.from_bytes(info[3][1], "big"), time=generalized_time(info[4][1]),
        nonce=nonce)


def read_query(path: pathlib.Path) -> dict:
    tag, body, _ = der(path.read_bytes())
    need(tag == 0x30, f"{path.name}: not a DER sequence")
    items = der_items(body)
    nonce = next((int.from_bytes(v, "big") for t, v in items[2:] if t == 0x02), None)
    return dict(hash=imprint(items[1][1]), nonce=nonce)


def check_stamp(name: str, folder: pathlib.Path = None, reply: str = None, query: str = None) -> dict:
    folder = folder or STAMPS
    data = folder / name
    r = read_reply(folder / (reply or f"{name}.tsr"))
    q = read_query(folder / (query or f"{name}.tsq"))
    digest = hashlib.sha256(data.read_bytes()).digest()
    need(r["hash"] == digest, f"{name}: the reply stamps another hash than the file's")
    need(q["hash"] == digest and q["nonce"] == r["nonce"], f"{name}: the reply does not answer its query")
    return r


def pem_certificates(path: pathlib.Path):
    text = path.read_text("ascii")
    return [base64.b64decode("".join(block.split())) for block in
        re.findall(r"-----BEGIN CERTIFICATE-----(.*?)-----END CERTIFICATE-----", text, re.S)]


# ---------------------------------------------------------------- (j) the predictions stamped before the memo

def check_before_the_memo(held, addenda, bound, summary):
    rows, _, _ = bound
    _, _, _, base = memo_line(held)
    want = {f"expectations/{n}": h for n, h in base.items()}
    want.update({f"expectations/EXPECTED-ADDENDUM-{i}.md": h for i, (h, _) in enumerate(addenda, 1)})
    want.update({rel_path: digest for rel_path, digest, _, _, _ in rows})
    listed = manifest_lines(STAMPS / "expectations-manifest.txt")
    need(listed == want, "expectations-manifest.txt is not the list of files the memo binds: differs on "
        f"{sorted(set(listed.items()) ^ set(want.items()))[:4]}")
    tx = load(ANCHOR / "memo-transaction-json.json")["result"]
    block = load(ANCHOR / f"memo-block-{MEMO_SLOT}-base64.json")["result"]
    need(tx["blockTime"] == block["blockTime"], "the saved memo transaction and its block give different times")
    memo_time = tx["blockTime"]
    stamps = {name: check_stamp(name) for name in BEFORE_THE_MEMO}
    for name, r in stamps.items():
        need(r["time"] < memo_time, f"{name} was stamped at {utc(r['time'])}, not before the memo's block time "
            f"{utc(memo_time)}")
    recorded = summary["stamps_before_the_memo"]
    need(recorded["memo_line_sha256"] == sha256_file(STAMPS / "memo-line.txt") and
        recorded["expectations_manifest_sha256"] == sha256_file(STAMPS / "expectations-manifest.txt"),
        "summary.json stamps_before_the_memo names other hashes")
    for entry in recorded["rfc3161"]:
        r = stamps[entry["file"]]
        need(int(entry["serial"], 16) == r["serial"], f"summary.json names another serial for {entry['file']}")
    launch = {}
    for name in BEFORE_THE_MEMO:
        need((LAUNCH / name).read_bytes() == (STAMPS / name).read_bytes(), f"{LAUNCH_STAMPS_DIR}/{name} is not the "
            f"file {STAMPS_DIR}/{name}")
        launch[name] = check_stamp(name, LAUNCH)
    fund_file = load(ATTEMPT / FUNDING_FILE)
    sums = (ROOT / "funding-anchor/SHA256SUMS").read_text("utf-8").split()
    need(sums == [sha256_file(ROOT / FUNDING_ANCHOR), FUNDING_ANCHOR.split("/")[-1]],
        "funding-anchor/SHA256SUMS does not match its file")
    fund = load(ROOT / FUNDING_ANCHOR)["result"]
    keys = fund["transaction"]["message"]["accountKeys"]
    need(fund["transaction"]["signatures"][0] == fund_file["signature"] and fund["meta"]["err"] is None,
        f"{FUNDING_ANCHOR} is not the funding file's transaction, or not a success")
    d1 = keys.index(fund_file["d1"])
    need(fund["meta"]["postBalances"][d1] - fund["meta"]["preBalances"][d1] == fund_file["lamports"],
        f"{FUNDING_ANCHOR}: D1 did not receive the funding file's lamports")
    fund_time = fund["blockTime"]
    need(fund["slot"] < MEMO_SLOT and fund_time <= memo_time, f"{FUNDING_ANCHOR}: the funding is not before the memo")
    for name, r in launch.items():
        need(r["time"] < fund_time, f"the launch's stamp of {name} at {utc(r['time'])} is not before D1's funding's "
            f"block time {utc(fund_time)}")
    root = pem_certificates(STAMPS / ROOT_PEM)
    need(len(root) == 1, f"{ROOT_PEM}: not one certificate")
    fingerprint = ":".join(f"{b:02X}" for b in hashlib.sha256(root[0]).digest())
    need(fingerprint in line_of(*ROOT_PIN), f"{ROOT_PEM}: its sha256 fingerprint is not the one {ROOT_PIN[0]} line "
        f"{ROOT_PIN[1]} pins")
    print("[OK] (j) The predictions were stamped by DigiCert's RFC 3161 service before the memo's block:")
    for name, r in stamps.items():
        print(f"       {name}: stamped {utc(r['time'])} (serial 0x{r['serial']:X}), {memo_time - r['time']:.0f} s before "
            f"the memo's block time {utc(memo_time)}; the reply carries the file's sha256 and answers its query's "
            "nonce.")
    for name, r in launch.items():
        print(f"       Earlier, the launch's own stamp of the same {name}: {utc(r['time'])} (serial 0x{r['serial']:X}), "
            f"{fund_time - r['time']:.0f} s before D1's funding's block time {utc(fund_time)}.")
    print(f"       D1's funding, {FUNDING_ANCHOR} (saved for the release): the funding file's transaction, a success at "
        f"slot {fund['slot']:,}, before the memo's; D1 received the funding file's lamports.")
    print(f"       memo-line.txt is the memo line, byte for byte ((b)). expectations-manifest.txt lists exactly the "
        f"{len(listed)} files the memo binds, each with the sha256 this folder gives it (the "
        f"{sum(1 for r in rows if r[2] == 'held')} held ones by HELD.txt and addendum 51).")
    print(f"       The memo's block time is read from the saved chain anchor (transaction and block agree). "
        f"summary.json's stamps_before_the_memo names the same hashes and serials.")
    print(f"       {ROOT_PEM} has sha256 fingerprint {fingerprint[:23]}..., the one {short(ROOT_PIN[0])} line "
        f"{ROOT_PIN[1]} pins.")
    print("       DigiCert's signature on each reply is check (l).")


# ---------------------------------------------------------------- (k) the other outside stamps

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
OTS_BITCOIN = bytes.fromhex("0588960d73d71901")
OTS_PENDING = bytes.fromhex("83dfe30d2ef90c8e")


class Reader:
    def __init__(self, data):
        self.data, self.pos = data, 0

    def byte(self):
        need(self.pos < len(self.data), "OpenTimestamps proof ends early")
        b = self.data[self.pos]
        self.pos += 1
        return b

    def take(self, n):
        out = self.data[self.pos:self.pos + n]
        need(len(out) == n, "OpenTimestamps proof ends early")
        self.pos += n
        return out

    def varuint(self):
        value, shift = 0, 0
        while True:
            b = self.byte()
            value |= (b & 0x7F) << shift
            if not b & 0x80:
                return value
            shift += 7

    def varbytes(self):
        return self.take(self.varuint())


def ots_walk(reader, message, found):
    def one(tag):
        if tag == 0x00:
            kind, payload = reader.take(8), reader.varbytes()
            if kind == OTS_BITCOIN:
                found.append(("bitcoin", Reader(payload).varuint(), message))
            elif kind == OTS_PENDING:
                found.append(("pending", Reader(payload).varbytes().decode("ascii"), message))
            else:
                found.append(("other", kind.hex(), message))
            return
        if tag == 0xF0:
            ots_walk(reader, message + reader.varbytes(), found)
        elif tag == 0xF1:
            ots_walk(reader, reader.varbytes() + message, found)
        elif tag == 0x08:
            ots_walk(reader, hashlib.sha256(message).digest(), found)
        elif tag == 0xF2:
            ots_walk(reader, message[::-1], found)
        elif tag == 0xF3:
            ots_walk(reader, message.hex().encode("ascii"), found)
        else:
            raise Mismatch(f"OpenTimestamps operation 0x{tag:02x} is not handled by this script")

    tag = reader.byte()
    while tag == 0xFF:
        one(reader.byte())
        tag = reader.byte()
    one(tag)


def ots_attestations(proof_path, file_path):
    reader = Reader(proof_path.read_bytes())
    need(reader.take(len(OTS_MAGIC)) == OTS_MAGIC, f"{proof_path.name}: not an OpenTimestamps proof")
    need(reader.varuint() == 1 and reader.byte() == 0x08, f"{proof_path.name}: not a sha256 proof of version 1")
    digest = reader.take(32)
    need(digest == hashlib.sha256(file_path.read_bytes()).digest(), f"{proof_path.name}: another file's sha256")
    found = []
    ots_walk(reader, digest, found)
    need(reader.pos == len(reader.data), f"{proof_path.name}: bytes after the proof")
    return found


def check_other_stamps():
    end = check_stamp(AT_THE_END)
    need(end["time"] > LAST_STEP_BLOCK_TIME, f"{AT_THE_END} was stamped at {utc(end['time'])}, before the last step")
    need(end["time"] <= LAST_STEP_BLOCK_TIME + RECORD_STAMP_WINDOW, f"{AT_THE_END} was stamped at {utc(end['time'])}, "
        f"{end['time'] - LAST_STEP_BLOCK_TIME:.0f} s after the last step's block time {utc(LAST_STEP_BLOCK_TIME)}: later "
        f"than the {RECORD_STAMP_WINDOW} s RECORD_STAMP_WINDOW allows")
    anchor = check_stamp("SHA256SUMS", ANCHOR)
    need(end["time"] < anchor["time"] <= end["time"] + ANCHOR_STAMP_WINDOW, f"chain-anchor/SHA256SUMS was stamped at "
        f"{utc(anchor['time'])}, {anchor['time'] - end['time']:.0f} s after the record's stamp {utc(end['time'])}: not "
        f"within the {ANCHOR_STAMP_WINDOW} s after it that ANCHOR_STAMP_WINDOW allows")
    anchor_checked = 0
    for line in (ANCHOR / "SHA256SUMS").read_text("utf-8").splitlines():
        digest, name = line.split("  ", 1)
        need(sha256_file(ANCHOR / name) == digest, f"chain-anchor/SHA256SUMS: {name} does not match")
        anchor_checked += 1
    funding = check_stamp("SHA256SUMS", ROOT / "funding-anchor")
    need(funding["time"] > LAST_STEP_BLOCK_TIME, "funding-anchor/SHA256SUMS was stamped before the run's last step")
    specimen = [(n, check_stamp(n, SPECIMEN)) for n in SPECIMEN_STAMPED]
    need(all(r["time"] > LAST_STEP_BLOCK_TIME for _, r in specimen),
        "a specimen file was stamped before the run's last step")
    log = load(STAMPS / "stamps.json")
    logged = dict((n, r) for n, r in log["before_the_memo"]["results"].items())
    logged[AT_THE_END] = log["the_record"]["result"]
    for name, entry in logged.items():
        r = check_stamp(name)
        need(int(entry["serial"], 16) == r["serial"] and entry["sha256"] == sha256_file(STAMPS / name),
            f"stamps.json: another serial or hash for {name}")
    need((STAMPS / "MODE.txt").read_text("utf-8").startswith("public"), "MODE.txt does not say the stamps are public")
    print("[OK] (k) The other outside stamps:")
    print(f"       {AT_THE_END}: stamped {utc(end['time'])} (serial 0x{end['serial']:X}), "
        f"{end['time'] - LAST_STEP_BLOCK_TIME:.0f} s after the last step's block time {utc(LAST_STEP_BLOCK_TIME)}, "
        f"within the {RECORD_STAMP_WINDOW} s allowed; the reply carries the file's sha256 and answers its query.")
    print(f"       chain-anchor/SHA256SUMS: stamped {utc(anchor['time'])} (serial 0x{anchor['serial']:X}), "
        f"{anchor['time'] - end['time']:.0f} s after the record's stamp, within the {ANCHOR_STAMP_WINDOW} s allowed; it "
        f"lists {anchor_checked} files, each matches. A later re-stamp of either would fail here.")
    print(f"       funding-anchor/SHA256SUMS: stamped {utc(funding['time'])} (serial 0x{funding['serial']:X}), after the run: "
        "it shows the saved funding transaction existed by then; --rpc is what ties it to devnet.")
    for n, r in specimen:
        print(f"       {SPECIMEN_DIR}/{n}: stamped {utc(r['time'])} (serial 0x{r['serial']:X}), after the run: "
            "it shows the file existed by then, not that the run made it. (m) ties the specimen to the run through its setup "
            "transactions.")
    print("       stamps.json, the run's own log of its stamps, names the same hashes and serials. MODE.txt: public.")
    for folder, name in ([(STAMPS, n) for n in BEFORE_THE_MEMO + (AT_THE_END,)]
            + [(LAUNCH, n) for n in BEFORE_THE_MEMO]):
        rel = f"{folder.relative_to(ROOT).as_posix()}/{name}.ots"
        found = ots_attestations(folder / f"{name}.ots", folder / name)
        bitcoin = sorted((height, message[::-1].hex()) for kind, height, message in found if kind == "bitcoin")
        pending = sorted(url for kind, url, _ in found if kind == "pending")
        other = [value for kind, value, _ in found if kind == "other"]
        need(bitcoin or pending, f"{rel}: no attestation at all")
        required = {tuple(b) for b in OTS_BITCOIN_REQUIRED.get(rel, ())}
        missing = sorted(required - set(bitcoin))
        need(not missing, f"{rel}: lacks the Bitcoin attestations this release states: {missing}")
        print(f"       OpenTimestamps {rel}" + (" (changed since SHA256SUMS)" if rel in CHANGED_PROOFS else "")
            + f": walked from the file's sha256 to {len(bitcoin)} Bitcoin attestations and {len(pending)} calendar "
            + ("entries still pending" if not bitcoin else "entries, those of the calendars it was sent to, which an "
            "upgraded proof keeps") + (f", and {len(other)} of a kind this script does not read" if other else "") + ".")
        for height, root in bitcoin:
            print(f"         Bitcoin block {height}: the proof requires merkle root {root}"
                + (f" (as OTS_BITCOIN_REQUIRED states; block time {OTS_BITCOIN_BLOCK_TIMES[height]}, as stated)"
                if (height, root) in required else ""))
    print("       A pending entry names a calendar; it proves nothing until that calendar is asked. That a Bitcoin block carries the "
        "merkle root a proof requires is not checked here: compare it with any Bitcoin node or block explorer.")


# ---------------------------------------------------------------- (l) DigiCert's signatures

def stamp_replies():
    """Every RFC 3161 reply in the folder: (reply, the stamped file, its request, the chain to give openssl)."""
    out = [(STAMPS / f"{n}.tsr", STAMPS / n, STAMPS / f"{n}.tsq", STAMPS / f"{n}.certs.pem")
        for n in BEFORE_THE_MEMO + (AT_THE_END,)]
    out += [(LAUNCH / f"{n}.tsr", LAUNCH / n, LAUNCH / f"{n}.tsq", LAUNCH / f"{n}.certs.pem") for n in BEFORE_THE_MEMO]
    out.append((ANCHOR / "SHA256SUMS.tsr", ANCHOR / "SHA256SUMS", ANCHOR / "SHA256SUMS.tsq",
        STAMPS / "memo-line.txt.certs.pem"))
    fa = ROOT / "funding-anchor"
    out.append((fa / "SHA256SUMS.tsr", fa / "SHA256SUMS", fa / "SHA256SUMS.tsq", STAMPS / "memo-line.txt.certs.pem"))
    out += [(SPECIMEN / f"{n}.tsr", SPECIMEN / n, SPECIMEN / f"{n}.tsq", STAMPS / "memo-line.txt.certs.pem")
        for n in SPECIMEN_STAMPED]
    return out


def check_signatures():
    rel = lambda path: path.relative_to(ROOT).as_posix()
    root = STAMPS / ROOT_PEM
    runs = [(reply, flag, target, chain) for reply, data, query, chain in stamp_replies()
        for flag, target in (("-data", data), ("-queryfile", query))]
    openssl = shutil.which("openssl")
    if not openssl:
        print(f"[NOT RUN] (l) DigiCert's signatures: openssl is not on the PATH, so this step was not run, and the "
            f"stamp times above are read from the replies, not proven. From this folder, each of these {len(runs)} "
            "commands prints \"Verification: OK\":")
        for reply, flag, target, chain in runs:
            print(f"       openssl ts -verify -in {rel(reply)} {flag} {rel(target)} -CAfile {rel(root)} -untrusted "
                f"{rel(chain)}")
        return False
    version = subprocess.run([openssl, "version"], capture_output=True, text=True).stdout.strip()
    bad = []
    for reply, flag, target, chain in runs:
        p = subprocess.run([openssl, "ts", "-verify", "-in", str(reply), flag, str(target), "-CAfile", str(root),
            "-untrusted", str(chain)], capture_output=True, text=True)
        if p.returncode != 0 or "Verification: OK" not in p.stdout:
            last = [l for l in (p.stdout + p.stderr).splitlines() if l.strip()][-1:]
            bad.append(f"{rel(reply)} {flag} {rel(target)}: {last}")
    need(not bad, "openssl ts -verify refused:\n         - " + "\n         - ".join(bad))
    print(f"[OK] (l) DigiCert's signatures: openssl ts -verify ({version}) printed \"Verification: OK\" for all "
        f"{len(runs) // 2} replies, each against its stamped file and against its request:")
    for reply, data, _, _ in stamp_replies():
        print(f"       {rel(reply)} over {rel(data)}")
    print(f"       The trust root is {rel(root)}, whose fingerprint (j) checks against the pin in {short(ROOT_PIN[0])}.")
    return True


# ---------------------------------------------------------------- (m) the specimen

# ---------------------------------------------------------------- ML-DSA (FIPS 204) and AES-256-GCM, standard library only

Q = 8380417
D_BITS = 13
ML_DSA_PARAMS = {
    44: dict(k=4, l=4, eta=2, tau=39, lam=128, gamma1=1 << 17, gamma2=(Q - 1) // 88, omega=80),
    65: dict(k=6, l=5, eta=4, tau=49, lam=192, gamma1=1 << 19, gamma2=(Q - 1) // 32, omega=55),
    87: dict(k=8, l=7, eta=2, tau=60, lam=256, gamma1=1 << 19, gamma2=(Q - 1) // 32, omega=75),
}


def _brv8(x):
    return int(f"{x:08b}"[::-1], 2)


ZETAS = [pow(1753, _brv8(i), Q) for i in range(256)]


def ntt(f):
    w = list(f)
    m, length = 0, 128
    while length >= 1:
        start = 0
        while start < 256:
            m += 1
            z = ZETAS[m]
            for j in range(start, start + length):
                t = z * w[j + length] % Q
                w[j + length] = (w[j] - t) % Q
                w[j] = (w[j] + t) % Q
            start += 2 * length
        length //= 2
    return w


def ntt_inv(w):
    f = list(w)
    m, length = 256, 1
    while length < 256:
        start = 0
        while start < 256:
            m -= 1
            z = -ZETAS[m]
            for j in range(start, start + length):
                t = f[j]
                f[j] = (t + f[j + length]) % Q
                f[j + length] = z * (t - f[j + length]) % Q
            start += 2 * length
        length *= 2
    return [x * 8347681 % Q for x in f]


def _mul(a, b):
    return [x * y % Q for x, y in zip(a, b)]


def _add(a, b):
    return [(x + y) % Q for x, y in zip(a, b)]


def _sub(a, b):
    return [(x - y) % Q for x, y in zip(a, b)]


def _mod_pm(r, alpha):
    r0 = r % alpha
    return r0 - alpha if r0 > alpha // 2 else r0


def _shake(kind, data, n):
    return (hashlib.shake_128 if kind == 128 else hashlib.shake_256)(data).digest(n)


class _Xof:
    """A SHAKE stream read in order (hashlib's digest(n) recomputes; we keep a growing buffer)."""

    def __init__(self, kind, data):
        self.kind, self.data, self.buf, self.pos = kind, data, b"", 0

    def read(self, n):
        while self.pos + n > len(self.buf):
            self.buf = _shake(self.kind, self.data, max(2 * len(self.buf), 1024))
        out = self.buf[self.pos:self.pos + n]
        self.pos += n
        return out


def _rej_ntt_poly(seed):
    xof, a = _Xof(128, seed), []
    while len(a) < 256:
        b = xof.read(3)
        c = b[0] | (b[1] << 8) | ((b[2] & 0x7F) << 16)
        if c < Q:
            a.append(c)
    return a


def _rej_bounded_poly(seed, eta):
    xof, a = _Xof(256, seed), []
    while len(a) < 256:
        z = xof.read(1)[0]
        for h in (z & 0x0F, z >> 4):
            if len(a) == 256:
                break
            if eta == 2 and h < 15:
                a.append((2 - h % 5) % Q)
            elif eta == 4 and h < 9:
                a.append((4 - h) % Q)
    return a


def _expand_a(rho, k, l):
    return [[_rej_ntt_poly(rho + bytes([s, r])) for s in range(l)] for r in range(k)]


def _expand_s(rho1, k, l, eta):
    s1 = [_rej_bounded_poly(rho1 + r.to_bytes(2, "little"), eta) for r in range(l)]
    s2 = [_rej_bounded_poly(rho1 + (r + l).to_bytes(2, "little"), eta) for r in range(k)]
    return s1, s2


def _bits_pack(values, width):
    acc, nbits, out = 0, 0, bytearray()
    for v in values:
        acc |= v << nbits
        nbits += width
        while nbits >= 8:
            out.append(acc & 0xFF)
            acc >>= 8
            nbits -= 8
    assert nbits == 0
    return bytes(out)


def _bits_unpack(data, width, count):
    acc, nbits, out, it = 0, 0, [], iter(data)
    mask = (1 << width) - 1
    while len(out) < count:
        while nbits < width:
            acc |= next(it) << nbits
            nbits += 8
        out.append(acc & mask)
        acc >>= width
        nbits -= width
    return out


def _simple_bit_pack(w, b):
    return _bits_pack(w, b.bit_length())


def _bit_pack(w, a, b):
    return _bits_pack([(b - _mod_pm(x, Q)) for x in w], (a + b).bit_length())


def _bit_unpack(data, a, b):
    return [(b - v) % Q for v in _bits_unpack(data, (a + b).bit_length(), 256)]


def _matvec(A, v_hat):
    out = []
    for row in A:
        acc = [0] * 256
        for a, v in zip(row, v_hat):
            acc = _add(acc, _mul(a, v))
        out.append(acc)
    return out


def _power2round(r):
    rp = r % Q
    r0 = _mod_pm(rp, 1 << D_BITS)
    return (rp - r0) >> D_BITS, r0


def _decompose(r, gamma2):
    rp = r % Q
    r0 = _mod_pm(rp, 2 * gamma2)
    if rp - r0 == Q - 1:
        return 0, r0 - 1
    return (rp - r0) // (2 * gamma2), r0


def _high_bits(r, gamma2):
    return _decompose(r, gamma2)[0]


def _low_bits(r, gamma2):
    return _decompose(r, gamma2)[1]


def _make_hint(z, r, gamma2):
    return int(_high_bits(r, gamma2) != _high_bits((r + z) % Q, gamma2))


def _use_hint(h, r, gamma2):
    m = (Q - 1) // (2 * gamma2)
    r1, r0 = _decompose(r, gamma2)
    if h == 1:
        return (r1 + 1) % m if r0 > 0 else (r1 - 1) % m
    return r1


def _inf_norm(polys):
    return max(abs(_mod_pm(x, Q)) for p in polys for x in p)


def _sample_in_ball(seed, tau):
    xof = _Xof(256, seed)
    signs = int.from_bytes(xof.read(8), "little")
    c = [0] * 256
    for i in range(256 - tau, 256):
        while True:
            j = xof.read(1)[0]
            if j <= i:
                break
        c[i] = c[j]
        c[j] = 1 if (signs & 1) == 0 else Q - 1
        signs >>= 1
    return c


def _w1_encode(w1, gamma2):
    return b"".join(_simple_bit_pack(p, (Q - 1) // (2 * gamma2) - 1) for p in w1)


def ml_dsa_keygen(parameter, xi):
    """FIPS 204 Algorithm 6, ML-DSA.KeyGen_internal: (public key, signing material) from the 32-byte seed xi."""
    P = ML_DSA_PARAMS[parameter]
    k, l = P["k"], P["l"]
    h = _shake(256, xi + bytes([k, l]), 128)
    rho, rho1, K = h[:32], h[32:96], h[96:]
    A = _expand_a(rho, k, l)
    s1, s2 = _expand_s(rho1, k, l, P["eta"])
    t = [_add(ntt_inv(x), s) for x, s in zip(_matvec(A, [ntt(s) for s in s1]), s2)]
    t1, t0 = [], []
    for p in t:
        pairs = [_power2round(x) for x in p]
        t1.append([a for a, _ in pairs])
        t0.append([b % Q for _, b in pairs])
    pk = rho + b"".join(_simple_bit_pack(p, (1 << (23 - D_BITS)) - 1) for p in t1)
    tr = _shake(256, pk, 64)
    return pk, dict(rho=rho, K=K, tr=tr, s1=s1, s2=s2, t0=t0, parameter=parameter)


def ml_dsa_sk_decode(parameter, sk):
    """FIPS 204 skDecode, for NIST's sigGen vectors."""
    P = ML_DSA_PARAMS[parameter]
    k, l, eta = P["k"], P["l"], P["eta"]
    rho, K, tr, pos = sk[:32], sk[32:64], sk[64:128], 128
    w = (2 * eta).bit_length() * 32
    s1 = [_bit_unpack(sk[pos + i * w:pos + (i + 1) * w], eta, eta) for i in range(l)]
    pos += l * w
    s2 = [_bit_unpack(sk[pos + i * w:pos + (i + 1) * w], eta, eta) for i in range(k)]
    pos += k * w
    t0 = [_bit_unpack(sk[pos + i * 416:pos + (i + 1) * 416], (1 << 12) - 1, 1 << 12) for i in range(k)]
    return dict(rho=rho, K=K, tr=tr, s1=s1, s2=s2, t0=t0, parameter=parameter)


def _signer_z_r0_reject(z, r0, g1, g2, beta):
    """FIPS 204 Algorithm 7, the signer's first test of a try: z with a norm of at least gamma1 - beta, or r0 with a
    norm of at least gamma2 - beta, rejects it. r0 is given centred, as _low_bits gives it."""
    return _inf_norm(z) >= g1 - beta or max(abs(x) for p in r0 for x in p) >= g2 - beta


def _signer_ct0_hint_reject(ct0, h, g2, omega):
    """FIPS 204 Algorithm 7, the signer's second test of a try: ct0 with a norm of at least gamma2, or more than omega
    hints, rejects it."""
    return _inf_norm(ct0) >= g2 or sum(map(sum, h)) > omega


def ml_dsa_sign(skm, message, context, rnd=bytes(32)):
    """FIPS 204 Algorithm 2, ML-DSA.Sign (pure, with a context), through Algorithm 7, ML-DSA.Sign_internal. With
    rnd of 32 zero bytes it is the optional deterministic variant."""
    P = ML_DSA_PARAMS[skm["parameter"]]
    k, l, g1, g2, tau, omega = P["k"], P["l"], P["gamma1"], P["gamma2"], P["tau"], P["omega"]
    beta = tau * P["eta"]
    mp = bytes([0, len(context)]) + context + message
    A = _expand_a(skm["rho"], k, l)
    s1h, s2h, t0h = [ntt(p) for p in skm["s1"]], [ntt(p) for p in skm["s2"]], [ntt(p) for p in skm["t0"]]
    mu = _shake(256, skm["tr"] + mp, 64)
    rhopp = _shake(256, skm["K"] + rnd + mu, 64)
    kappa, width = 0, 1 + (g1 - 1).bit_length()
    while True:
        y = [_bit_unpack(_shake(256, rhopp + (kappa + r).to_bytes(2, "little"), 32 * width), g1 - 1, g1)
            for r in range(l)]
        w = [ntt_inv(p) for p in _matvec(A, [ntt(p) for p in y])]
        w1 = [[_high_bits(x, g2) for x in p] for p in w]
        ctilde = _shake(256, mu + _w1_encode(w1, g2), P["lam"] // 4)
        ch = ntt(_sample_in_ball(ctilde, tau))
        cs1 = [ntt_inv(_mul(ch, p)) for p in s1h]
        cs2 = [ntt_inv(_mul(ch, p)) for p in s2h]
        z = [_add(a, b) for a, b in zip(y, cs1)]
        wcs2 = [_sub(a, b) for a, b in zip(w, cs2)]
        r0 = [[_low_bits(x, g2) for x in p] for p in wcs2]
        kappa += l
        if _signer_z_r0_reject(z, r0, g1, g2, beta):
            continue
        ct0 = [ntt_inv(_mul(ch, p)) for p in t0h]
        h = [[_make_hint((-a) % Q, (b + a) % Q, g2) for a, b in zip(p, q_)] for p, q_ in zip(ct0, wcs2)]
        if _signer_ct0_hint_reject(ct0, h, g2, omega):
            continue
        hint = bytearray(omega + k)
        index = 0
        for i, p in enumerate(h):
            for j, bit in enumerate(p):
                if bit:
                    hint[index] = j
                    index += 1
            hint[omega + i] = index
        return ctilde + b"".join(_bit_pack(p, g1 - 1, g1) for p in z) + bytes(hint)


def _same_commitment(computed, ctilde):
    """ML-DSA's last check: the commitment hash recomputed equals the signature's, every byte of both halves."""
    return computed == ctilde


def ml_dsa_refusal(parameter, pk, message, context, sig):
    """FIPS 204 Algorithm 3, ML-DSA.Verify, through Algorithm 8, ML-DSA.Verify_internal. None when the signature
    verifies; otherwise the check that refused it, so the self-test can tell which check refused each bad case."""
    P = ML_DSA_PARAMS[parameter]
    k, l, g1, g2, tau, omega = P["k"], P["l"], P["gamma1"], P["gamma2"], P["tau"], P["omega"]
    beta = tau * P["eta"]
    width, clen = 1 + (g1 - 1).bit_length(), P["lam"] // 4
    if len(pk) != 32 + 320 * k or len(sig) != clen + 32 * width * l + omega + k:
        return "length"
    if len(context) > 255:
        return "context"
    rho = pk[:32]
    t1 = [_bits_unpack(pk[32 + 320 * i:32 + 320 * (i + 1)], 10, 256) for i in range(k)]
    ctilde, pos = sig[:clen], clen
    z = [_bit_unpack(sig[pos + 32 * width * i:pos + 32 * width * (i + 1)], g1 - 1, g1) for i in range(l)]
    hint = sig[pos + 32 * width * l:]
    h, index = [[0] * 256 for _ in range(k)], 0
    for i in range(k):
        end = hint[omega + i]
        if end < index or end > omega:
            return "hint counts"
        for j in range(index, end):
            if j > index and hint[j] <= hint[j - 1]:
                return "hint order"
            h[i][hint[j]] = 1
        index = end
    if any(hint[j] for j in range(index, omega)):
        return "hint padding"
    if _inf_norm(z) >= g1 - beta:
        return "z bound"
    A = _expand_a(rho, k, l)
    mu = _shake(256, _shake(256, pk, 64) + bytes([0, len(context)]) + context + message, 64)
    ch = ntt(_sample_in_ball(ctilde, tau))
    az = _matvec(A, [ntt(p) for p in z])
    ct1 = [_mul(ch, ntt([(x << D_BITS) % Q for x in p])) for p in t1]
    w_approx = [ntt_inv(_sub(a, b)) for a, b in zip(az, ct1)]
    w1 = [[_use_hint(hb, x, g2) for hb, x in zip(hp, p)] for hp, p in zip(h, w_approx)]
    return None if _same_commitment(_shake(256, mu + _w1_encode(w1, g2), clen), ctilde) else "commitment"


def ml_dsa_verify(parameter, pk, message, context, sig):
    """True when the signature verifies (ml_dsa_refusal finds no check that refuses it)."""
    return ml_dsa_refusal(parameter, pk, message, context, sig) is None


# AES-256 (FIPS 197) and GCM (NIST SP 800-38D), for opening the specimen's sealed seed.

def _gf_mul8(a, b):
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        a = ((a << 1) ^ 0x1B) & 0xFF if a & 0x80 else a << 1
        b >>= 1
    return p


def _make_sbox():
    sbox = [0] * 256
    for x in range(256):
        inv = 0 if x == 0 else next(y for y in range(1, 256) if _gf_mul8(x, y) == 1)
        s = inv
        for shift in range(1, 5):
            s ^= ((inv << shift) | (inv >> (8 - shift))) & 0xFF
        sbox[x] = s ^ 0x63
    return sbox


SBOX = _make_sbox()


def _aes256_round_keys(key):
    assert len(key) == 32
    words = [list(key[i:i + 4]) for i in range(0, 32, 4)]
    rcon = 1
    for i in range(8, 60):
        t = list(words[i - 1])
        if i % 8 == 0:
            t = [SBOX[b] for b in t[1:] + t[:1]]
            t[0] ^= rcon
            rcon = _gf_mul8(rcon, 2)
        elif i % 8 == 4:
            t = [SBOX[b] for b in t]
        words.append([a ^ b for a, b in zip(words[i - 8], t)])
    return [sum(words[4 * r:4 * r + 4], []) for r in range(15)]


def _aes256_encrypt_block(round_keys, block):
    s = [b ^ k for b, k in zip(block, round_keys[0])]
    for r in range(1, 15):
        s = [SBOX[b] for b in s]
        s = [s[(i + 4 * (i % 4)) % 16] for i in range(16)]            # ShiftRows, column-major state
        if r < 14:
            mixed = []
            for c in range(4):
                a = s[4 * c:4 * c + 4]
                mixed += [_gf_mul8(a[0], 2) ^ _gf_mul8(a[1], 3) ^ a[2] ^ a[3],
                    a[0] ^ _gf_mul8(a[1], 2) ^ _gf_mul8(a[2], 3) ^ a[3],
                    a[0] ^ a[1] ^ _gf_mul8(a[2], 2) ^ _gf_mul8(a[3], 3),
                    _gf_mul8(a[0], 3) ^ a[1] ^ a[2] ^ _gf_mul8(a[3], 2)]
            s = mixed
        s = [b ^ k for b, k in zip(s, round_keys[r])]
    return bytes(s)


def _ghash_mul(x, y):
    z, v = 0, y
    for i in range(127, -1, -1):
        if (x >> i) & 1:
            z ^= v
        v = (v >> 1) ^ (0xE1 << 120) if v & 1 else v >> 1
    return z


def aes256_gcm(key, nonce, aad, data, tag=None):
    """AES-256-GCM with a 96-bit nonce and a 16-byte tag. With `tag` given it opens `data` and returns the plaintext,
    or None when the tag check fails; without it, it seals `data` and returns ciphertext || tag."""
    assert len(nonce) == 12
    rk = _aes256_round_keys(key)
    h = int.from_bytes(_aes256_encrypt_block(rk, bytes(16)), "big")
    j0 = nonce + b"\x00\x00\x00\x01"

    def ctr(blob):
        out = bytearray()
        for i in range(0, len(blob), 16):
            counter = nonce + (2 + i // 16).to_bytes(4, "big")
            ks = _aes256_encrypt_block(rk, counter)
            out += bytes(a ^ b for a, b in zip(blob[i:i + 16], ks))
        return bytes(out)

    def ghash(ciphertext):
        y = 0
        for part in (aad, ciphertext):
            padded = part + bytes(-len(part) % 16)
            for i in range(0, len(padded), 16):
                y = _ghash_mul(y ^ int.from_bytes(padded[i:i + 16], "big"), h)
        y = _ghash_mul(y ^ ((8 * len(aad)) << 64 | (8 * len(ciphertext))), h)
        s = int.from_bytes(_aes256_encrypt_block(rk, j0), "big")
        return (y ^ s).to_bytes(16, "big")

    if tag is None:
        ciphertext = ctr(data)
        return ciphertext + ghash(ciphertext)
    if not hmac.compare_digest(ghash(data), tag):
        return None
    return ctr(data)
# Ed25519 verification (RFC 8032 section 5.1.7), for the signatures on the saved transactions: the specimen's setup
# transactions (m) and the approvals' (n).

ED_P = 2 ** 255 - 19
ED_L = 2 ** 252 + 27742317777372353535851937790883648493
ED_D = -121665 * pow(121666, ED_P - 2, ED_P) % ED_P
ED_I = pow(2, (ED_P - 1) // 4, ED_P)


def _ed_x(y, sign):
    if y >= ED_P:
        return None
    x2 = (y * y - 1) * pow(ED_D * y * y + 1, ED_P - 2, ED_P) % ED_P
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (ED_P + 3) // 8, ED_P)
    if (x * x - x2) % ED_P:
        x = x * ED_I % ED_P
    if (x * x - x2) % ED_P:
        return None
    return ED_P - x if (x & 1) != sign else x


def _ed_decode(raw):
    n = int.from_bytes(raw, "little")
    y = n & ((1 << 255) - 1)
    x = _ed_x(y, n >> 255)
    return None if x is None else (x, y, 1, x * y % ED_P)


def _ed_add(p, q):
    a = (p[1] - p[0]) * (q[1] - q[0]) % ED_P
    b = (p[1] + p[0]) * (q[1] + q[0]) % ED_P
    c = 2 * p[3] * q[3] * ED_D % ED_P
    d = 2 * p[2] * q[2] % ED_P
    e, f, g, h = b - a, d - c, d + c, b + a
    return (e * f % ED_P, g * h % ED_P, f * g % ED_P, e * h % ED_P)


def _ed_mul(s, p):
    q = (0, 1, 1, 0)
    while s:
        if s & 1:
            q = _ed_add(q, p)
        p, s = _ed_add(p, p), s >> 1
    return q


def _ed_same(p, q):
    return (p[0] * q[2] - q[0] * p[2]) % ED_P == 0 and (p[1] * q[2] - q[1] * p[2]) % ED_P == 0


ED_B = _ed_decode((4 * pow(5, ED_P - 2, ED_P) % ED_P).to_bytes(32, "little"))     # the base point, y = 4/5


def ed25519_refusal(public_key, message, signature):
    """RFC 8032 section 5.1.7: [S]B = R + [k]A, with S below L and both points canonical. None when the signature
    verifies; otherwise the check that refused it, so the self-test can tell which check refused each bad case."""
    if len(public_key) != 32 or len(signature) != 64:
        return "length"
    a = _ed_decode(public_key)
    if a is None:
        return "public key"
    r = _ed_decode(signature[:32])
    if r is None:
        return "R"
    s = int.from_bytes(signature[32:], "little")
    if s >= ED_L:
        return "S"
    k = int.from_bytes(hashlib.sha512(signature[:32] + public_key + message).digest(), "little") % ED_L
    return None if _ed_same(_ed_mul(s, ED_B), _ed_add(r, _ed_mul(k, a))) else "equation"


def ed25519_verify(public_key, message, signature):
    """True when the signature verifies (ed25519_refusal finds no check that refuses it)."""
    return ed25519_refusal(public_key, message, signature) is None


def b58encode(raw: bytes) -> str:
    n, out = int.from_bytes(raw, "big"), ""
    while n:
        n, rem = divmod(n, 58)
        out = B58[rem] + out
    return "1" * (len(raw) - len(raw.lstrip(b"\x00"))) + out


# A Solana version 1 transaction, as the run sent its setup transactions: the byte 0x81, the message, then the
# signatures. Each signature is Ed25519 over every byte before the signatures. The message: the three header bytes,
# a u32 configuration mask, the 32-byte lifetime (a recent blockhash), the instruction count, the address count, the
# addresses, one 4-byte value per bit set in the mask, one 4-byte header per instruction (program index, account
# count, data length as a little-endian u16), then each instruction's account indexes and data.

def v1_transaction(raw: bytes) -> dict:
    need(len(raw) > 42 and raw[0] == 0x81, "not a version 1 transaction")
    signers, mask = raw[1], struct.unpack_from("<I", raw, 4)[0]
    pos = 8 + 32
    n_ix, n_keys = raw[pos], raw[pos + 1]
    pos += 2
    keys = [raw[pos + 32 * i:pos + 32 * (i + 1)] for i in range(n_keys)]
    pos += 32 * n_keys + 4 * bin(mask).count("1")
    heads = [(raw[pos + 4 * i], raw[pos + 4 * i + 1], struct.unpack_from("<H", raw, pos + 4 * i + 2)[0])
        for i in range(n_ix)]
    pos += 4 * n_ix
    instructions = []
    for program, n_accounts, n_data in heads:
        accounts = list(raw[pos:pos + n_accounts])
        pos += n_accounts
        need(program < n_keys and all(a < n_keys for a in accounts), "an index past the addresses")
        instructions.append(dict(program=keys[program], accounts=[keys[a] for a in accounts],
            data=raw[pos:pos + n_data]))
        pos += n_data
    need(len(raw) == pos + 64 * signers, "the transaction's length is not its message and its signatures")
    return dict(signed=raw[:pos], signers=keys[:signers], keys=keys, instructions=instructions,
        signatures=[raw[pos + 64 * i:pos + 64 * (i + 1)] for i in range(signers)])


def anchor_name(data: bytes) -> str:
    """The instruction an Anchor program's data names: its first 8 bytes are sha256("global:" + name)[:8]."""
    return next((n for n in REGISTRY_INSTRUCTIONS if hashlib.sha256(b"global:" + n.encode()).digest()[:8] == data[:8]),
        "unknown")


# The test vectors, published and built, the script's own code must pass before (m) or (n) uses it.

def _vector(label, name, test):
    """One self-test case, published or built. (m) or (n) fails at once, naming it, if the code under test answers
    wrongly or raises."""
    try:
        ok = bool(test())
    except Exception as error:                                   # a broken implementation may raise instead
        ok, name = False, f"{name} ({type(error).__name__})"
    need(ok, f"the script's own code fails a self-test case: {label}, {name}")


_SIGNATURE_SELF_TEST = {}


def signature_self_test():
    """The script's ML-DSA against NIST's ACVP vectors in nist-vectors/ and against rejection cases built from them,
    and its Ed25519 against RFC 8032 section 7.1 and rejection cases built from it. Four cases built for this release
    test the signer's two bounds, UseHint and the sampler at the edges the published vectors leave untested. For each
    case that must be refused, the self-test also requires the check that refuses it. Every case must pass; the first
    that does not stops the check that called it before it uses the code. It runs once; a later call returns the
    first one's counts. Returns, per kind, (passed, run, source)."""
    if _SIGNATURE_SELF_TEST:
        return dict(_SIGNATURE_SELF_TEST)
    counts = {}
    folder = ROOT / VECTORS_DIR
    groups = lambda name: load(folder / name)["testGroups"]
    label, n = "ML-DSA key generation (keyGen)", 0
    for g in groups(VECTOR_FILES[0]):
        p = int(g["parameterSet"][-2:])
        for t in g["tests"]:
            n += 1
            _vector(label, f"{g['parameterSet']} test {t['tcId']}",
                lambda: ml_dsa_keygen(p, bytes.fromhex(t["seed"]))[0] == bytes.fromhex(t["pk"]))
    counts[label] = (n, n, NIST_SOURCE)
    label, n = "ML-DSA deterministic signing (sigGen)", 0
    for g in groups(VECTOR_FILES[1]):
        need(g["signatureInterface"] == "external" and g["preHash"] == "pure" and g["deterministic"],
            f"{VECTOR_FILES[1]}: a group this script does not run")
        p = int(g["parameterSet"][-2:])
        for t in g["tests"]:
            n += 1
            _vector(label, f"{g['parameterSet']} test {t['tcId']}",
                lambda: ml_dsa_sign(ml_dsa_sk_decode(p, bytes.fromhex(t["sk"])), bytes.fromhex(t["message"]),
                    bytes.fromhex(t["context"])) == bytes.fromhex(t["signature"]))
    counts[label] = (n, n, "the same")
    sigver = groups(VECTOR_FILES[2])
    valid = sum(t["testPassed"] for g in sigver for t in g["tests"])
    label, n = (f"ML-DSA verification (sigVer, {valid} valid and {sum(len(g['tests']) for g in sigver) - valid} invalid, "
        "each invalid one refused by the check named for it)"), 0
    for g in sigver:
        need(g["signatureInterface"] == "external" and g["preHash"] == "pure", f"{VECTOR_FILES[2]}: a group this "
            "script does not run")
        p = int(g["parameterSet"][-2:])
        for t in g["tests"]:
            n += 1
            want = None if t["testPassed"] else ML_DSA_NIST_REFUSALS[(g["parameterSet"], t["tcId"])][1]
            _vector(label, f"{g['parameterSet']} test {t['tcId']}", lambda: ml_dsa_refusal(p, *(bytes.fromhex(t[k])
                for k in ("pk", "message", "context", "signature"))) == want)
    counts[label] = (n, n, "the same")
    tests = {(g["parameterSet"], t["tcId"]): (int(g["parameterSet"][-2:]), t) for g in sigver for t in g["tests"]}
    label, n = "ML-DSA rejection cases built from NIST's valid sigVer tests, each refused by its own check", 0
    for c in ML_DSA_CONSTRUCTED:
        p, t = tests[(c["parameterSet"], c["tcId"])]
        fields = {k: bytes.fromhex(t[k]) for k in ("pk", "message", "context", "signature")}
        f = c["field"]
        if "cut" in c:
            fields[f] = fields[f][:-c["cut"]]
        elif "set" in c:
            fields[f] = bytes.fromhex(c["set"])
        elif "from_tcId" in c:
            fields[f] = bytes.fromhex(tests[(c["parameterSet"], c["from_tcId"])][1][f])
        else:
            new = bytes.fromhex(c["new"])
            fields[f] = fields[f][:c["at"]] + new + fields[f][c["at"] + len(new):]
        n += 1
        _vector(label, f"{c['parameterSet']} from test {c['tcId']}, {c['label']}", lambda: ml_dsa_refusal(p,
            fields["pk"], fields["message"], fields["context"], fields["signature"]) == c["reason"])
    counts[label] = (n, n, "constructed for this release, ML_DSA_CONSTRUCTED")
    label, n = "ML-DSA's commitment-hash comparison, on hashes equal and differing in one half", 0
    for p in sorted(ML_DSA_PARAMS):
        clen = ML_DSA_PARAMS[p]["lam"] // 4
        same = hashlib.shake_256(bytes([p])).digest(clen)
        for name, other, want in (("equal", same, True),
                ("one bit of the first half", bytes([same[0] ^ 1]) + same[1:], False),
                ("one bit of the second half", same[:-1] + bytes([same[-1] ^ 1]), False),
                ("one byte short", same[:-1], False)):
            n += 1
            _vector(label, f"ML-DSA-{p}, {name}", lambda: _same_commitment(same, other) is want)
    counts[label] = (n, n, "constructed for this release")
    label, n = "ML-DSA's signer bounds, UseHint and sampler, on inputs built to sit exactly at each edge", 0
    zeros = lambda count: [[0] * 256 for _ in range(count)]
    last_is = lambda count, value: zeros(count - 1) + [[0] * 255 + [value]]

    def ct0_edge():
        """The signer's bound on ct0: a ct0 coefficient of gamma2, or of -gamma2, rejects the try; gamma2 - 1 does not."""
        out = []
        for P in ML_DSA_PARAMS.values():
            k, g2, omega = P["k"], P["gamma2"], P["omega"]
            out += [_signer_ct0_hint_reject(last_is(k, g2), zeros(k), g2, omega),
                _signer_ct0_hint_reject(last_is(k, Q - g2), zeros(k), g2, omega),
                not _signer_ct0_hint_reject(last_is(k, g2 - 1), zeros(k), g2, omega),
                not _signer_ct0_hint_reject(last_is(k, Q - g2 + 1), zeros(k), g2, omega)]
        return all(out)

    def r0_edge():
        """The signer's bound on r0: an r0 coefficient of gamma2 - beta, or of beta - gamma2, rejects the try; one
        nearer zero does not."""
        out = []
        for P in ML_DSA_PARAMS.values():
            k, l, g1, g2, beta = P["k"], P["l"], P["gamma1"], P["gamma2"], P["tau"] * P["eta"]
            edge = g2 - beta
            out += [_signer_z_r0_reject(zeros(l), last_is(k, edge), g1, g2, beta),
                _signer_z_r0_reject(zeros(l), last_is(k, -edge), g1, g2, beta),
                not _signer_z_r0_reject(zeros(l), last_is(k, edge - 1), g1, g2, beta),
                not _signer_z_r0_reject(zeros(l), last_is(k, 1 - edge), g1, g2, beta)]
        return all(out)

    def use_hint_edge():
        """UseHint when r0 is exactly 0: a hint of 1 moves r1 down by one (FIPS 204 Algorithm 40 moves it up only when
        r0 > 0); r0 = 1 moves it up, and a hint of 0 leaves it."""
        out = []
        for P in ML_DSA_PARAMS.values():
            g2 = P["gamma2"]
            m = (Q - 1) // (2 * g2)
            for r1 in (0, 1, m - 1):
                r = r1 * 2 * g2
                out += [_decompose(r, g2) == (r1, 0), _use_hint(1, r, g2) == (r1 - 1) % m, _use_hint(0, r, g2) == r1,
                    _use_hint(1, r + 1, g2) == (r1 + 1) % m]
        return all(out)

    def sampler_edge():
        """The sampler on a seed whose stream holds q at draw REJ_NTT_Q_DRAW: q is not taken as a coefficient."""
        seed = bytes.fromhex(REJ_NTT_Q_SEED)
        draw = hashlib.shake_128(seed).digest(3 * (REJ_NTT_Q_DRAW + 1))[-3:]
        holds_q = (draw[0] | (draw[1] << 8) | ((draw[2] & 0x7F) << 16)) == Q
        a = _rej_ntt_poly(seed)
        return holds_q and len(a) == 256 and max(a) < Q and hashlib.sha256(b"".join(x.to_bytes(3, "little")
            for x in a)).hexdigest() == REJ_NTT_Q_SHA256

    for name, case in (("the signer's bound on ct0, at gamma2", ct0_edge), ("the signer's bound on r0, at gamma2 - beta",
            r0_edge), ("UseHint with r0 exactly 0", use_hint_edge), ("the sampler at a draw equal to q", sampler_edge)):
        n += 1
        _vector(label, name, case)
    counts[label] = (n, n, "constructed for this release, on ML-DSA-44, -65 and -87 where a parameter set applies")
    label = ("Ed25519 verification, and refusal of each test with its signature, its message or its key changed")
    for i, (name, public_key, message, signature) in enumerate((n, *map(bytes.fromhex, c)) for n, *c in RFC8032_CASES):
        other_key = bytes.fromhex(RFC8032_CASES[(i + 1) % len(RFC8032_CASES)][1])
        changed = (message[:-1] + bytes([message[-1] ^ 1])) if message else b"\x00"
        flipped = signature[:-1] + bytes([signature[-1] ^ 1])
        _vector(label, name, lambda: ed25519_refusal(public_key, message, signature) is None
            and ed25519_refusal(public_key, message, flipped) == "equation"
            and ed25519_refusal(public_key, changed, signature) == "equation"
            and ed25519_refusal(other_key, message, signature) == "equation")
    counts[label] = (len(RFC8032_CASES), len(RFC8032_CASES), "RFC 8032 section 7.1, tests " +
        ", ".join(n.split()[-1] for n, *_ in RFC8032_CASES))
    label = "Ed25519 rejection cases built for this release, each refused by its own check"
    for name, public_key, message, signature, reason in ED25519_CONSTRUCTED:
        public_key, message, signature = map(bytes.fromhex, (public_key, message, signature))
        _vector(label, name, lambda: ed25519_refusal(public_key, message, signature) == reason)
    counts[label] = (len(ED25519_CONSTRUCTED), len(ED25519_CONSTRUCTED), "constructed for this release, "
        "ED25519_CONSTRUCTED")
    _SIGNATURE_SELF_TEST.update(counts)
    return counts


def self_test():
    """(m)'s self-test: signature_self_test(), and the script's AES-256-GCM against the GCM specification's AES-256
    test cases with a 96-bit nonce. The first case that fails stops (m) before it touches the specimen. Returns, per
    kind, (passed, run, source), in the order (m) prints them."""
    signatures = signature_self_test()
    counts = {k: v for k, v in signatures.items() if k.startswith("ML-DSA")}
    label = "AES-256-GCM (seal, open, and refuse with a flipped tag)"
    for i, case in enumerate(GCM_SPEC_CASES):
        key, nonce, aad, plaintext, ciphertext, tag = map(bytes.fromhex, case)
        bad = tag[:-1] + bytes([tag[-1] ^ 1])
        _vector(label, f"test case {13 + i}", lambda: aes256_gcm(key, nonce, aad, plaintext) == ciphertext + tag
            and aes256_gcm(key, nonce, aad, ciphertext, tag) == plaintext
            and aes256_gcm(key, nonce, aad, ciphertext, bad) is None)
    counts[label] = (len(GCM_SPEC_CASES), len(GCM_SPEC_CASES), "the GCM specification's AES-256 test cases 13 to 16")
    counts.update((k, v) for k, v in signatures.items() if k.startswith("Ed25519"))
    return counts

def check_setup(spec, public, public_key, kind):
    """The specimen's setup transactions, as devnet returned them, against the signatures the stamped record lists."""
    manifest = manifest_lines(STAMPS / AT_THE_END)
    need(manifest.get("transactions.json") == sha256_file(ATTEMPT / "transactions.json"),
        "transactions.json does not match its line in the record's stamped fingerprint")
    rows = [r for r in load(ATTEMPT / "transactions.json")["transactions"] if r["part"] == "specimen"]
    need(len(rows) == len(SETUP_FILES), f"transactions.json lists {len(rows)} specimen setup steps, not "
        f"{len(SETUP_FILES)}")
    registry = b58decode(public["programs"]["principal_registry"])
    principal, record = b58decode(spec["host_principal"]), b58decode(spec["record"])
    owner = b58decode(public["specimen"]["host_owner"])
    parts = [public_key[i:i + PART_LEN] for i in range(0, len(public_key), PART_LEN)]
    part_hashes = [hashlib.sha256(b"DEXTER:PQ-PART:1" + bytes([1]) + struct.pack("<H", i) + p).digest()
        for i, p in enumerate(parts)]
    names, signatures = [], 0
    for row, name in zip(rows, SETUP_FILES):
        saved = load(SPECIMEN / name)["result"]
        need((saved["slot"], saved["blockTime"]) == (row["slot"], row["block_time"]) and saved["meta"]["err"] is None,
            f"{name}: another slot, block time or outcome than transactions.json gives")
        tx = v1_transaction(base64.b64decode(saved["transaction"][0]))
        need([b58encode(k) for k in tx["signers"]] == row["signers"]
            and b58encode(tx["signatures"][0]) == row["signature"],
            f"{name}: not the signers or the signature transactions.json lists for {row['step']}")
        need(all(ed25519_verify(k, tx["signed"], s) for k, s in zip(tx["signers"], tx["signatures"])),
            f"{name}: a signature does not verify over the transaction's bytes")
        signatures += len(tx["signatures"])
        need(all(i["program"] == registry for i in tx["instructions"]), f"{name}: an instruction to another program")
        names.append([anchor_name(i["data"]) for i in tx["instructions"]])
        for ix in tx["instructions"]:
            op, data = anchor_name(ix["data"]), ix["data"]
            if op == "create_principal":
                need(principal in ix["accounts"] and owner in tx["signers"], f"{name}: create_principal does not "
                    "make the host principal, signed by its owner")
            elif op == "initialize_pq_authority":
                need(ix["accounts"][1:3] == [principal, record], f"{name}: the key record or its principal")
                need(data[8:10] == bytes([kind, spec["parameter"]]) and data[10:42] == bytes.fromhex(spec["key_hash"])
                    and data[42:] == struct.pack("<I", len(part_hashes)) + b"".join(part_hashes),
                    f"{name}: the commitment or the part hashes are not the opened key's")
            elif op == "write_pq_key":
                index = data[8]
                need(ix["accounts"] == [record] and index < len(parts)
                    and data[9:] == struct.pack("<I", len(parts[index])) + parts[index],
                    f"{name}: a part written is not the opened key's")
            elif op in ("seal_pq_key", "expand_pq_key"):
                need(ix["accounts"] == [record], f"{name}: {op} on another record")
            else:
                need(False, f"{name}: an instruction this check does not know")
    written = sorted(i["data"][8] for name in SETUP_FILES for i in v1_transaction(base64.b64decode(
        load(SPECIMEN / name)["result"]["transaction"][0]))["instructions"] if anchor_name(i["data"]) == "write_pq_key")
    need(names[0] == ["create_principal"] and names[1] == ["initialize_pq_authority"]
        and written == list(range(len(parts))) and ["seal_pq_key"] in names,
        "the setup transactions do not create the principal, initialize the record, write every part once and seal it")
    return rows, names, signatures


# The GCM specification's AES-256 test cases with a 96-bit nonce (McGrew and Viega, "The Galois/Counter Mode of
# Operation (GCM)", revised, Appendix B, test cases 13 to 16): key, nonce, associated data, plaintext, ciphertext,
# tag. Copied from pycryptodome 3.23.0, Crypto/SelfTest/Cipher/test_GCM.py, class TestVectors.
GCM_SPEC_CASES = (
    (
        "0000000000000000000000000000000000000000000000000000000000000000",
        "000000000000000000000000",
        "",
        "",
        "",
        "530f8afbc74536b9a963b4f1c4cb738b",
    ),
    (
        "0000000000000000000000000000000000000000000000000000000000000000",
        "000000000000000000000000",
        "",
        "00000000000000000000000000000000",
        "cea7403d4d606b6e074ec5d3baf39d18",
        "d0d1c8a799996bf0265b98b5d48ab919",
    ),
    (
        "feffe9928665731c6d6a8f9467308308feffe9928665731c6d6a8f9467308308",
        "cafebabefacedbaddecaf888",
        "",
        "d9313225f88406e5a55909c5aff5269a86a7a9531534f7da2e4c303d8a318a72"
        "1c3c0c95956809532fcf0e2449a6b525b16aedf5aa0de657ba637b391aafd255",
        "522dc1f099567d07f47f37a32a84427d643a8cdcbfe5c0c97598a2bd2555d1aa"
        "8cb08e48590dbb3da7b08b1056828838c5f61e6393ba7a0abcc9f662898015ad",
        "b094dac5d93471bdec1a502270e3cc6c",
    ),
    (
        "feffe9928665731c6d6a8f9467308308feffe9928665731c6d6a8f9467308308",
        "cafebabefacedbaddecaf888",
        "feedfacedeadbeeffeedfacedeadbeefabaddad2",
        "d9313225f88406e5a55909c5aff5269a86a7a9531534f7da2e4c303d8a318a72"
        "1c3c0c95956809532fcf0e2449a6b525b16aedf5aa0de657ba637b39",
        "522dc1f099567d07f47f37a32a84427d643a8cdcbfe5c0c97598a2bd2555d1aa"
        "8cb08e48590dbb3da7b08b1056828838c5f61e6393ba7a0abcc9f662",
        "76fc6ece0f4e1768cddf8853bb2d551b",
    ),
)
# RFC 8032 section 7.1, Ed25519: the test's name, public key, message, signature. Tests 1 to 3 copied from
# pycryptodome 3.23.0, Crypto/SelfTest/Signature/test_eddsa.py, rfc8032_tv_str; TEST 1024 and TEST SHA(abc) from ring
# 0.16.20, tests/ed25519_tests.txt ("Additional test vectors from RFC 8032"). TEST 1024 is byte for byte pycryptodome's
# too, and SHA(abc)'s message is SHA-512 of "abc".
RFC8032_CASES = (
    (
        "test 1",
        "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a",
        "",
        "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
        "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b",
    ),
    (
        "test 2",
        "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c",
        "72",
        "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da"
        "085ac1e43e15996e458f3613d0f11d8c387b2eaeb4302aeeb00d291612bb0c00",
    ),
    (
        "test 3",
        "fc51cd8e6218a1a38da47ed00230f0580816ed13ba3303ac5deb911548908025",
        "af82",
        "6291d657deec24024827e69c3abe01a30ce548a284743a445e3680d7db5ac3ac"
        "18ff9b538d16f290ae67f760984dc6594a7c15e9716ed28dc027beceea1ec40a",
    ),
    ('test 1024', '278117fc144c72340f67d0f2316e8386ceffbf2b2428c9c51fef7c597f1d426e',
        '08b8b2b733424243760fe426a4b54908632110a66c2f6591eabd3345e3e4eb98fa6e264bf09efe12ee50f8f54e9f77b1e355f6c50544e23fb1433ddf73be84d879de7c0046dc4996d9e773f4bc9efe5738829adb26c81b37c93a1b270b20329d658675fc6ea534e0810a4432826bf58c941efb65d57a338bbd2e26640f89ffbc1a858efcb8550ee3a5e1998bd177e93a7363c344fe6b199ee5d02e82d522c4feba15452f80288a821a579116ec6dad2b3b310da903401aa62100ab5d1a36553e06203b33890cc9b832f79ef80560ccb9a39ce767967ed628c6ad573cb116dbefefd75499da96bd68a8a97b928a8bbc103b6621fcde2beca1231d206be6cd9ec7aff6f6c94fcd7204ed3455c68c83f4a41da4af2b74ef5c53f1d8ac70bdcb7ed185ce81bd84359d44254d95629e9855a94a7c1958d1f8ada5d0532ed8a5aa3fb2d17ba70eb6248e594e1a2297acbbb39d502f1a8c6eb6f1ce22b3de1a1f40cc24554119a831a9aad6079cad88425de6bde1a9187ebb6092cf67bf2b13fd65f27088d78b7e883c8759d2c4f5c65adb7553878ad575f9fad878e80a0c9ba63bcbcc2732e69485bbc9c90bfbd62481d9089beccf80cfe2df16a2cf65bd92dd597b0707e0917af48bbb75fed413d238f5555a7a569d80c3414a8d0859dc65a46128bab27af87a71314f318c782b23ebfe808b82b0ce26401d2e22f04d83d1255dc51addd3b75a2b1ae0784504df543af8969be3ea7082ff7fc9888c144da2af58429ec96031dbcad3dad9af0dcbaaaf268cb8fcffead94f3c7ca495e056a9b47acdb751fb73e666c6c655ade8297297d07ad1ba5e43f1bca32301651339e22904cc8c42f58c30c04aafdb038dda0847dd988dcda6f3bfd15c4b4c4525004aa06eeff8ca61783aacec57fb3d1f92b0fe2fd1a85f6724517b65e614ad6808d6f6ee34dff7310fdc82aebfd904b01e1dc54b2927094b2db68d6f903b68401adebf5a7e08d78ff4ef5d63653a65040cf9bfd4aca7984a74d37145986780fc0b16ac451649de6188a7dbdf191f64b5fc5e2ab47b57f7f7276cd419c17a3ca8e1b939ae49e488acba6b965610b5480109c8b17b80e1b7b750dfc7598d5d5011fd2dcc5600a32ef5b52a1ecc820e308aa342721aac0943bf6686b64b2579376504ccc493d97e6aed3fb0f9cd71a43dd497f01f17c0e2cb3797aa2a2f256656168e6c496afc5fb93246f6b1116398a346f1a641f3b041e989f7914f90cc2c7fff357876e506b50d334ba77c225bc307ba537152f3f1610e4eafe595f6d9d90d11faa933a15ef1369546868a7f3a45a96768d40fd9d03412c091c6315cf4fde7cb68606937380db2eaaa707b4c4185c32eddcdd306705e4dc1ffc872eeee475a64dfac86aba41c0618983f8741c5ef68d3a101e8a3b8cac60c905c15fc910840b94c00a0b9d0',
        '0aab4c900501b3e24d7cdf4663326a3a87df5e4843b2cbdb67cbf6e460fec350aa5371b1508f9f4528ecea23c436d94b5e8fcd4f681e30a6ac00a9704a188a03'),
    ('test SHA(abc)', 'ec172b93ad5e563bf4932c70e1245034c35467ef2efd4d64ebf819683467e2bf',
        'ddaf35a193617abacc417349ae20413112e6fa4e89a97ea20a9eeee64b55d39a2192992a274fc1a836ba3c23a3feebbd454d4423643ce80e2a9ac94fa54ca49f',
        'dc2a4459e7369633a52b1bf277839a00201009a3efbf3ecb69bea2186c26b58909351fc9ac90b3ecfdfbc7c66431e0303dca179c138ac17ad9bef1177331a704'),
)
# Ed25519 rejection cases constructed for this release, for the checks RFC 8032's tests do not reach: the test's
# name, public key, message, signature, and the check of ed25519_refusal that must refuse it.
ED25519_CONSTRUCTED = (
    ("test 1's signature with S + L in place of S", 'd75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a', '', 'e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901554c8c7872aa064e049dbb3013fbf29380d25bf5f0595bbe24655141438e7a101b', 'S'),
    ('a public key encoded with y = p + 1, the identity point not canonical, with the signature (B, 1)', 'eeffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff7f', '', '58666666666666666666666666666666666666666666666666666666666666660100000000000000000000000000000000000000000000000000000000000000', 'public key'),
    ('R encoded with y = p + 1, under the identity public key, with S = 0', '0100000000000000000000000000000000000000000000000000000000000000', '', 'eeffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff7f0000000000000000000000000000000000000000000000000000000000000000', 'R'),
    ("test 1's signature one byte long", 'd75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a', '', 'e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b00', 'length'),
    ('under the order-2 public key (0, -1): R = -B, S = 1, and a message whose k is odd, so [S]B and R + [k]A share x but not y', 'ecffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff7f', '00', '58666666666666666666666666666666666666666666666666666666666666e60100000000000000000000000000000000000000000000000000000000000000', 'equation'),
    ("test 1's public key one byte short", 'd75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f70751', '', 'e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b', 'length'),
)
NIST_SOURCE = f"NIST's ACVP vectors in {VECTORS_DIR}/, ML-DSA-44, -65 and -87"
# NIST's invalid sigVer cases (the file in nist-vectors/), each with the check of ml_dsa_refusal that
# refuses it, found when this release was built: (parameter set, tcId) -> (NIST's reason, the refusing check).
ML_DSA_NIST_REFUSALS = {
    ('ML-DSA-44', 2): ('modified signature - z', 'commitment'),
    ('ML-DSA-44', 4): ('modified message', 'commitment'),
    ('ML-DSA-44', 5): ('modified signature - hint', 'hint padding'),
    ('ML-DSA-44', 6): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-44', 8): ('modified signature - z', 'commitment'),
    ('ML-DSA-44', 9): ('modified message', 'commitment'),
    ('ML-DSA-44', 10): ('modified message', 'commitment'),
    ('ML-DSA-44', 11): ('modified signature - z', 'commitment'),
    ('ML-DSA-44', 12): ('modified signature - hint', 'hint padding'),
    ('ML-DSA-44', 13): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-44', 14): ('modified signature - hint', 'hint padding'),
    ('ML-DSA-44', 15): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-65', 31): ('modified signature - hint', 'hint order'),
    ('ML-DSA-65', 33): ('modified message', 'commitment'),
    ('ML-DSA-65', 34): ('modified message', 'commitment'),
    ('ML-DSA-65', 35): ('modified signature - hint', 'hint order'),
    ('ML-DSA-65', 36): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-65', 37): ('modified signature - z', 'commitment'),
    ('ML-DSA-65', 38): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-65', 39): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-65', 40): ('modified signature - hint', 'hint order'),
    ('ML-DSA-65', 41): ('modified message', 'commitment'),
    ('ML-DSA-65', 42): ('modified signature - z', 'commitment'),
    ('ML-DSA-65', 45): ('modified signature - z', 'commitment'),
    ('ML-DSA-87', 61): ('modified signature - z', 'commitment'),
    ('ML-DSA-87', 62): ('modified signature - hint', 'hint padding'),
    ('ML-DSA-87', 64): ('modified signature - z', 'commitment'),
    ('ML-DSA-87', 66): ('modified message', 'commitment'),
    ('ML-DSA-87', 67): ('modified message', 'commitment'),
    ('ML-DSA-87', 68): ('modified signature - z', 'commitment'),
    ('ML-DSA-87', 69): ('modified message', 'commitment'),
    ('ML-DSA-87', 70): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-87', 71): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-87', 72): ('modified signature - commitment', 'commitment'),
    ('ML-DSA-87', 74): ('modified signature - hint', 'hint padding'),
    ('ML-DSA-87', 75): ('modified signature - hint', 'hint order'),
}
# Rejection cases constructed for this release from NIST's first valid sigVer test of each parameter set, for the
# checks NIST's invalid cases do not reach and for changes to the message, the key and the context. Each is one
# edit of one field: `cut` drops its last bytes, `set` replaces it whole, `from_tcId` takes it from that test, or
# `new` is written at offset `at`. `reason`: the check of ml_dsa_refusal that must refuse it.
ML_DSA_CONSTRUCTED = (
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'signature one byte too long', 'reason': 'length', 'field': 'signature', 'at': 2420, 'new': '00'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'public key one byte short', 'reason': 'length', 'field': 'pk', 'cut': 1},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'context of 256 bytes', 'reason': 'context', 'field': 'context', 'set': '00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': "hint count of polynomial 1 below polynomial 0's", 'reason': 'hint counts', 'field': 'signature', 'at': 2417, 'new': '0e'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'the last hint count above omega', 'reason': 'hint counts', 'field': 'signature', 'at': 2419, 'new': '51'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'two hint positions of polynomial 0 swapped', 'reason': 'hint order', 'field': 'signature', 'at': 2336, 'new': '2702'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'a hint position of polynomial 0 repeated', 'reason': 'hint order', 'field': 'signature', 'at': 2337, 'new': '02'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'a nonzero byte after the last hint', 'reason': 'hint padding', 'field': 'signature', 'at': 2415, 'new': '01'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'one coefficient of z at gamma1 - beta', 'reason': 'z bound', 'field': 'signature', 'at': 32, 'new': '4e0088'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': "one bit of the commitment hash's first half", 'reason': 'commitment', 'field': 'signature', 'at': 0, 'new': 'ee'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': "one bit of the commitment hash's second half", 'reason': 'commitment', 'field': 'signature', 'at': 31, 'new': 'e3'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'one bit of the message', 'reason': 'commitment', 'field': 'message', 'at': 0, 'new': '8f'},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'another public key (tcId 3)', 'reason': 'commitment', 'field': 'pk', 'from_tcId': 3},
    {'parameterSet': 'ML-DSA-44', 'tcId': 1, 'label': 'one bit of the context', 'reason': 'commitment', 'field': 'context', 'at': 0, 'new': 'db'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'signature one byte too long', 'reason': 'length', 'field': 'signature', 'at': 3309, 'new': '00'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'public key one byte short', 'reason': 'length', 'field': 'pk', 'cut': 1},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'context of 256 bytes', 'reason': 'context', 'field': 'context', 'set': '00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': "hint count of polynomial 1 below polynomial 0's", 'reason': 'hint counts', 'field': 'signature', 'at': 3304, 'new': '05'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'the last hint count above omega', 'reason': 'hint counts', 'field': 'signature', 'at': 3308, 'new': '38'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'two hint positions of polynomial 0 swapped', 'reason': 'hint order', 'field': 'signature', 'at': 3248, 'new': '442a'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'a hint position of polynomial 0 repeated', 'reason': 'hint order', 'field': 'signature', 'at': 3249, 'new': '2a'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'a nonzero byte after the last hint', 'reason': 'hint padding', 'field': 'signature', 'at': 3302, 'new': '01'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'one coefficient of z at gamma1 - beta', 'reason': 'z bound', 'field': 'signature', 'at': 48, 'new': 'c40070'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': "one bit of the commitment hash's first half", 'reason': 'commitment', 'field': 'signature', 'at': 0, 'new': '25'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': "one bit of the commitment hash's second half", 'reason': 'commitment', 'field': 'signature', 'at': 47, 'new': 'f0'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'one bit of the message', 'reason': 'commitment', 'field': 'message', 'at': 0, 'new': '42'},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'another public key (tcId 43)', 'reason': 'commitment', 'field': 'pk', 'from_tcId': 43},
    {'parameterSet': 'ML-DSA-65', 'tcId': 32, 'label': 'one bit of the context', 'reason': 'commitment', 'field': 'context', 'at': 0, 'new': '27'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'signature one byte too long', 'reason': 'length', 'field': 'signature', 'at': 4627, 'new': '00'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'public key one byte short', 'reason': 'length', 'field': 'pk', 'cut': 1},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'context of 256 bytes', 'reason': 'context', 'field': 'context', 'set': '00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': "hint count of polynomial 1 below polynomial 0's", 'reason': 'hint counts', 'field': 'signature', 'at': 4620, 'new': '07'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'the last hint count above omega', 'reason': 'hint counts', 'field': 'signature', 'at': 4626, 'new': '4c'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'two hint positions of polynomial 0 swapped', 'reason': 'hint order', 'field': 'signature', 'at': 4544, 'new': '2001'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'a hint position of polynomial 0 repeated', 'reason': 'hint order', 'field': 'signature', 'at': 4545, 'new': '01'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'a nonzero byte after the last hint', 'reason': 'hint padding', 'field': 'signature', 'at': 4618, 'new': '01'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'one coefficient of z at gamma1 - beta', 'reason': 'z bound', 'field': 'signature', 'at': 64, 'new': '7800f0'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': "one bit of the commitment hash's first half", 'reason': 'commitment', 'field': 'signature', 'at': 0, 'new': 'b1'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': "one bit of the commitment hash's second half", 'reason': 'commitment', 'field': 'signature', 'at': 63, 'new': 'a2'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'one bit of the message', 'reason': 'commitment', 'field': 'message', 'at': 0, 'new': 'c6'},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'another public key (tcId 65)', 'reason': 'commitment', 'field': 'pk', 'from_tcId': 65},
    {'parameterSet': 'ML-DSA-87', 'tcId': 63, 'label': 'one bit of the context', 'reason': 'commitment', 'field': 'context', 'at': 0, 'new': 'c4'},
)

# The sampler's case, built for this release: a 34-byte seed whose SHAKE128 stream holds q itself (8,380,417, once
# the top bit of the third byte is cleared) at draw 203, before 256 coefficients are taken. RejNTTPoly (FIPS 204
# Algorithm 30) must skip that draw. The seed is the sha256 of "DEXTER:RELEASE-SELF-TEST:REJNTT:" and the counter
# 8,806 as four big-endian bytes, then two zero bytes: the first counter, trying from 0, whose stream holds q there.
REJ_NTT_Q_SEED = "fb70d7495b626a338bb5efcba2dc0052b5ee5073c8f754e20f93cf397ff6e32b0000"
REJ_NTT_Q_DRAW = 203
# the sha256 of the 256 coefficients, three little-endian bytes each, as a sampler that skips q gives them
REJ_NTT_Q_SHA256 = "f5b38dfcc259764a5ae4a7b1291d230c76c742cf4279c9fd05f099b2db0b9b2e"


def hkdf_sha384(ikm, salt, info, length):
    """HKDF (RFC 5869) with SHA-384."""
    prk = hmac.new(salt, ikm, hashlib.sha384).digest()
    out, block, counter = b"", b"", 1
    while len(out) < length:
        block = hmac.new(prk, block + info + bytes([counter]), hashlib.sha384).digest()
        out, counter = out + block, counter + 1
    return out[:length]


def key_commitment(public_key, kind, parameter, part_len=PART_LEN):
    """The key record's commitment: sha256 over the key's 896-byte parts, each hashed with its index."""
    parts = [public_key[i:i + part_len] for i in range(0, len(public_key), part_len)]
    hashes = [hashlib.sha256(b"DEXTER:PQ-PART:1" + bytes([1]) + struct.pack("<H", i) + p).digest()
        for i, p in enumerate(parts)]
    return hashlib.sha256(b"DEXTER:PQ-KEY-PARTS:1" + bytes([kind, parameter]) + struct.pack("<IH", len(public_key),
        len(hashes)) + b"".join(hashes)).digest()


def wrap_steps(prf_secret, binding):
    """The two steps from the PRF secret to the wrapping key, as the run performed them."""
    salt = hashlib.sha256(PRF_SALT_LABEL + binding).digest()
    prf_output = hmac.new(prf_secret, hashlib.sha256(b"WebAuthn PRF" + b"\x00" + salt).digest(), hashlib.sha256).digest()
    return salt, prf_output, hkdf_sha384(prf_output, WRAP_LABEL, WRAP_LABEL + binding, 32)


def open_sealed(wrapping_key, associated_data, blob):
    """AES-256-GCM open of a sealed seed: header 4, nonce 12, ciphertext, tag 16. None when the tag check fails."""
    return aes256_gcm(wrapping_key, blob[4:16], associated_data, blob[16:-16], blob[-16:])


def check_specimen():
    counts = self_test()
    spec = load(SPECIMEN / "specimen.json")
    public = load(ATTEMPT / "summary.json")
    need(spec["host_principal"] == public["specimen"]["host_principal"] and spec["record"] == public["specimen"]["record"],
        "specimen.json names another principal or key record than summary.json's specimen")
    v = {k: bytes.fromhex(spec[k]) for k in ("principal", "prf_secret", "prf_salt", "prf_output", "wrapping_key",
        "nonce", "associated_data", "blob", "key_hash", "message", "other_principal")}
    need(v["principal"] == b58decode(spec["host_principal"]).rjust(32, b"\x00"), "the principal is not the host principal")
    rows = [r for r in load(ATTEMPT / "key-records.json") if r["alias"] == spec["record"]]
    need(len(rows) == 1 and rows[0]["principal"] == spec["host_principal"] and rows[0]["state"] == "complete"
        and rows[0]["params"] == [spec["scheme"], spec["parameter"]], "key-records.json does not list the specimen's "
        "record, complete, under its principal")
    binding = bytes([spec["scheme"], spec["parameter"]]) + v["principal"] + bytes([spec["purpose"]])
    salt, prf_output, wrapping_key = wrap_steps(v["prf_secret"], binding)
    need(salt == v["prf_salt"], "the PRF salt is not sha256(the salt label, the binding)")
    need(prf_output == v["prf_output"], "the PRF output is not the PRF of the published secret")
    need(wrapping_key == v["wrapping_key"], "the wrapping key is not HKDF-SHA-384 of the PRF output")
    aad = WRAP_LABEL + binding + v["key_hash"]
    need(aad == v["associated_data"], "the associated data is not the wrap label, the binding and the key commitment")
    blob = v["blob"]
    need(len(blob) == 64 and struct.unpack("<HBB", blob[:4]) == (1, spec["scheme"], spec["parameter"])
        and blob[4:16] == v["nonce"], "the sealed seed's length, header or nonce")
    seed = open_sealed(wrapping_key, aad, blob)
    need(seed is not None and len(seed) == 32, "the sealed seed does not open: the GCM tag check failed")
    public_key, signing = ml_dsa_keygen(spec["parameter"], seed)
    need(hashlib.sha256(public_key).hexdigest() == spec["public_key_sha256"], "the recomputed key is not the run's")
    kind = 3                                                         # the Registry's record kind for ML-DSA
    need(key_commitment(public_key, kind, spec["parameter"]) == v["key_hash"], "the key's commitment is not key_hash")
    setup, names, signatures = check_setup(spec, public, public_key, kind)
    account = load(SPECIMEN / "key-record-account.json")["result"]["value"]
    data = base64.b64decode(account["data"][0])
    need(account["owner"] == public["programs"]["principal_registry"], "the saved key record's owner")
    need(data[43:75] == v["principal"] and data[139] == kind and data[140] == spec["parameter"]
        and data[141:173] == v["key_hash"] and struct.unpack_from("<I", data, 173)[0] == len(public_key)
        and data[179] == 1 and data[408:408 + len(public_key)] == public_key,
        "the saved key record does not hold the opened key under the specimen's principal")
    signature = ml_dsa_sign(signing, v["message"], SIGN_CONTEXT)
    need(hashlib.sha256(signature).hexdigest() == spec["signature_sha256"],
        "the signature made again is not the run's (signature_sha256)")
    need(ml_dsa_verify(spec["parameter"], public_key, v["message"], SIGN_CONTEXT, signature), "the signature does not verify")
    _, _, other_key = wrap_steps(os.urandom(32), binding)
    other_aad = WRAP_LABEL + bytes([spec["scheme"], spec["parameter"]]) + v["other_principal"] + bytes([spec["purpose"]]) \
        + v["key_hash"]
    refused = {
        "(a) under a wrapping key made the same way from another, random PRF secret": open_sealed(other_key, aad, blob) is None,
        "(b) with other_principal in place of the principal in the associated data":
            v["other_principal"] != v["principal"] and open_sealed(wrapping_key, other_aad, blob) is None,
        "(c) with the lowest bit of the tag's last byte flipped": open_sealed(wrapping_key, aad, blob[:-1]
            + bytes([blob[-1] ^ 1])) is None}
    need(all(refused.values()), f"a refusal did not refuse: {[k for k, ok in refused.items() if not ok]}")
    print("[OK] (m) The specimen. First the script's own code, against published test vectors, rejection cases built "
        "from them, and four cases built on its own ML-DSA helpers:")
    for label, (ok, n, source) in counts.items():
        print(f"       {label}: {ok} of {n} ({source});")
    print(f"       then the specimen ({SPECIMEN_DIR}/specimen.json), from its published PRF secret:")
    print("       the PRF salt, the PRF output, the wrapping key and the associated data are each rebuilt from the steps "
        "README.md gives and equal the published values;")
    print("       the sealed seed opens with the GCM tag check passing; the 32-byte seed gives, by ML-DSA.KeyGen_internal "
        f"(FIPS 204 Algorithm 6), a {len(public_key):,}-byte ML-DSA-87 public key whose sha256 is the run's and whose "
        "commitment is key_hash;")
    print(f"       the {len(setup)} setup transactions in {SPECIMEN_DIR}/, as devnet returned them, carry the "
        f"signatures and signers {ATTEMPT_DIR}/transactions.json lists for the specimen's setup, at slots {setup[0]['slot']:,} to "
        f"{setup[-1]['slot']:,}, and that file matches its line in {AT_THE_END}, stamped at the run's end; all "
        f"{signatures} Ed25519 signatures verify over their transactions' bytes;")
    print("       those transactions, all to principal_registry, are " + "; ".join(", ".join(n) for n in names) + ": "
        f"they make the key record {spec['record'][:8]}... under the host principal with the opened key's commitment "
        "and its three parts' hashes, and the parts they write are the opened key's;")
    print(f"       the saved key record ({SPECIMEN_DIR}/key-record-account.json), owned by principal_registry, holds "
        "that key under the specimen's principal, sealed, with that commitment;")
    print("       the message signed again in the run's deterministic variant (FIPS 204 Algorithm 2, rnd zero) gives a "
        "signature whose sha256 equals the run's signature_sha256, and it verifies (FIPS 204 Algorithm 3);")
    print("       and the sealed seed does not open " + "; ".join(refused) + ": each fails at the GCM tag check.")


# ---------------------------------------------------------------- (n) the post-quantum approvals, from the saved transactions

# The Registry's post-quantum instructions, each named in its data by sha256("global:" + name)[:8] (pq.rs:411-729).
PQ_INSTRUCTIONS = ("initialize_pq_authority", "write_pq_key", "seal_pq_key", "expand_pq_key", "open_pq_proof",
    "write_pq_proof", "verify_pq_proof", "close_pq_proof", "authorize_pq_operation")
ML_DSA_87_KEY, ML_DSA_87_SIGNATURE, ML_DSA_87_ROWS = 2592, 4627, 8   # bytes, bytes, rows of A (pq-verify's PqParams)
NOT_A_SIGNATURE = "no signature: its buffer was never opened, or not every part was written"


def _disc(name: str) -> bytes:
    return hashlib.sha256(b"global:" + name.encode()).digest()[:8]


PQ_DISC = {_disc(n): n for n in PQ_INSTRUCTIONS}


def find_pda(seeds, program: bytes) -> bytes:
    """Solana's find_program_address: the first bump from 255 down whose sha256 is not a point on the Ed25519 curve."""
    for bump in range(255, -1, -1):
        h = hashlib.sha256(b"".join(seeds) + bytes([bump]) + program + b"ProgramDerivedAddress").digest()
        if _ed_decode(h) is None:
            return h
    raise Mismatch("no program address for these seeds")


def v1_flags(raw: bytes, keys) -> list:
    """Each address's signer and writable flags, as the whole transaction grants them: its three header bytes are the
    signer count, the read-only signers and the read-only others, as in every Solana message."""
    signers, ro_signed, ro_unsigned = raw[1], raw[2], raw[3]
    n = len(keys)
    return [(i < signers, (i < signers - ro_signed) if i < signers else (i < n - ro_unsigned)) for i in range(n)]


def part_hash(what: int, index: int, part: bytes) -> bytes:
    """pq.rs:166: H("DEXTER:PQ-PART:1" || what || index:u16 || part); what 1 for a key part, 2 for a signature part."""
    return hashlib.sha256(PQ_PART_LABEL + bytes([what]) + struct.pack("<H", index) + part).digest()


def proof_commitment(challenge: bytes, expires_at: int, sig_len: int, hashes) -> bytes:
    """pq.rs:194: H("DEXTER:PQ-PROOF-PARTS:1" || challenge || expires_at:i64 || sig_len:u32 || count:u16 || hashes)."""
    return hashlib.sha256(PQ_PROOF_PARTS_LABEL + challenge + struct.pack("<qIH", expires_at, sig_len, len(hashes))
        + b"".join(hashes)).digest()


def pq_target_digest(target, flags, payer_at) -> bytes:
    """pq.rs:317-338: the target's program, its account count, each account and its flags byte (signer, writable
    shifted by one) as the transaction grants them, then its data; at the declared payer position the key is 32 zero
    bytes and the flags byte keeps only the signer bit."""
    out = PQ_TARGET_LABEL + target["program"] + struct.pack("<H", len(target["accounts"]))
    for i, (key, (signer, writable)) in enumerate(zip(target["accounts"], flags)):
        out += (bytes(32) + bytes([signer])) if i == payer_at else (key + bytes([signer | (writable << 1)]))
    return hashlib.sha256(out + struct.pack("<I", len(target["data"])) + target["data"]).digest()


def authority_challenge(genesis, registry, principal, alias, nonce, role, generation, target_index, digest, expires_at,
        ceremony_nonce) -> bytes:
    """passkey.rs:268-273: the 32 bytes an approval signs, in this order."""
    return hashlib.sha256(PQ_AUTHORITY_LABEL + genesis + registry + principal + alias + struct.pack("<Q", nonce)
        + bytes([role]) + struct.pack("<QH", generation, target_index) + digest + struct.pack("<q", expires_at)
        + ceremony_nonce).digest()


def approval_files():
    """approvals/MANIFEST.tsv's rows: order, signature, step, slot, file, sha256 of the file, sha256 of the decoded
    transaction. The script fixes the manifest's own sha256 (APPROVALS_MANIFEST_SHA256), so its list is fixed too."""
    path = ROOT / APPROVALS_DIR / APPROVALS_MANIFEST
    if not path.exists():
        return []
    lines = path.read_text("utf-8").splitlines()
    head = lines[0].split("\t")
    return [dict(zip(head, l.split("\t"))) for l in lines[1:] if l.strip()]


def _decode_pq(ix, registry):
    """A Registry post-quantum instruction's name and arguments (Anchor's Borsh layout), or None."""
    data = ix["data"]
    if ix["program"] != registry or data[:8] not in PQ_DISC:
        return None
    name, d = PQ_DISC[data[:8]], data[8:]
    if name == "initialize_pq_authority":
        n = struct.unpack_from("<I", d, 34)[0]
        need(len(d) == 38 + 32 * n, "initialize_pq_authority: its arguments' length")
        return name, dict(kind=d[0], parameter=d[1], key_hash=d[2:34], hashes=[d[38 + 32 * i:70 + 32 * i] for i in range(n)])
    if name in ("write_pq_key", "write_pq_proof"):
        n = struct.unpack_from("<I", d, 1)[0]
        need(len(d) == 5 + n, f"{name}: its arguments' length")
        return name, dict(part=d[0], bytes=d[5:])
    if name in ("expand_pq_key", "verify_pq_proof"):
        return name, dict(max_steps=d[0])
    if name == "open_pq_proof":
        nonce, challenge, expires_at = struct.unpack_from("<Q", d, 0)[0], d[8:40], struct.unpack_from("<q", d, 40)[0]
        n = struct.unpack_from("<I", d, 48)[0]
        need(len(d) == 52 + 32 * n, "open_pq_proof: its arguments' length")
        return name, dict(nonce=nonce, challenge=challenge, expires_at=expires_at,
            hashes=[d[52 + 32 * i:84 + 32 * i] for i in range(n)])
    if name == "authorize_pq_operation":
        need(len(d) == 59, "authorize_pq_operation: its arguments are not 59 bytes (pq.rs:746)")
        nonce, role, generation, target_index, expires_at = struct.unpack_from("<QBQHq", d, 0)
        return name, dict(nonce=nonce, role=role, generation=generation, target_index=target_index,
            expires_at=expires_at, ceremony_nonce=d[27:59])
    return name, {}


def check_approvals():
    pins, _ = pins_in_force()
    registry = b58decode(pins["programs"]["principal_registry"]["id"][0])
    core = b58decode(pins["programs"]["claims_core"]["id"][0])
    genesis = b58decode(pins["chain"]["genesis"][0])
    need(len(genesis) == 32 and len(registry) == 32, "the genesis hash or the Registry's id is not pinned")
    sig_counts = signature_self_test()
    manifest_path = ROOT / APPROVALS_DIR / APPROVALS_MANIFEST
    need(sha256_file(manifest_path) == APPROVALS_MANIFEST_SHA256, f"{APPROVALS_DIR}/{APPROVALS_MANIFEST} is not the "
        "manifest this script fixes (APPROVALS_MANIFEST_SHA256)")
    rows = approval_files()
    stamped = manifest_lines(STAMPS / AT_THE_END)
    for name in ("transactions.json", "proofs.json", "refusal-logs.json", "key-records.json"):
        need(stamped.get(name) == sha256_file(ATTEMPT / name), f"{name} does not match its line in the record's stamped "
            "fingerprint")
    steps = load(ATTEMPT / "transactions.json")["transactions"]
    by_sig = {r["signature"]: (i, r) for i, r in enumerate(steps)}
    refusals = {r["signature"]: r for r in load(ATTEMPT / "refusal-logs.json") if r.get("signature")}
    # (a) every saved transaction, tied to its step by its own Ed25519 signatures over its own bytes
    saved, ed_count = [], 0
    for m in rows:
        path = ROOT / APPROVALS_DIR / m["file"]
        need(path.exists(), f"{m['file']}: listed in {APPROVALS_DIR}/{APPROVALS_MANIFEST}, not in this folder")
        need(m["signature"] in by_sig, f"{m['file']}: a signature transactions.json does not list")
        order, step = by_sig[m["signature"]]
        need(int(m["order"]) == order + 1 and m["step"] == step["step"] and int(m["slot"]) == step["slot"],
            f"{m['file']}: the manifest's order, step or slot is not transactions.json's")
        need(sha256_file(path) == m["sha256_file"], f"{m['file']}: does not match its manifest line")
        result = load(path)["result"]
        need(result is not None, f"{m['file']}: devnet's answer is null")
        raw = base64.b64decode(result["transaction"][0])
        need(hashlib.sha256(raw).hexdigest() == m["sha256_transaction"], f"{m['file']}: the decoded transaction does "
            "not match its manifest line")
        tx = v1_transaction(raw)
        need(b58encode(tx["signatures"][0]) == step["signature"] and [b58encode(k) for k in tx["signers"]] == step["signers"],
            f"{m['file']}: not the signature or the signers transactions.json lists for {step['step']}")
        need(b58encode(tx["signers"][0]) == step["fee_payer"], f"{m['file']}: its fee payer is not the one "
            f"transactions.json lists for {step['step']}")
        need(all(ed25519_verify(k, tx["signed"], s) for k, s in zip(tx["signers"], tx["signatures"])),
            f"{m['file']} ({step['step']}): an Ed25519 signature does not verify over the transaction's own bytes")
        ed_count += len(tx["signatures"])
        landed = result["meta"]["err"] is None
        need((result["slot"], result["blockTime"]) == (step["slot"], step["block_time"])
            and landed == (step["outcome"] == "success"), f"{m['file']} ({step['step']}): another slot, block time or "
            "outcome than transactions.json gives")
        tx["flags"] = v1_flags(raw, tx["keys"])
        saved.append((order, step, tx, landed, m["file"]))
    need(len(saved) == APPROVALS_STATED["saved"], f"{len(saved)} saved transactions, not {APPROVALS_STATED['saved']}")
    saved.sort(key=lambda s: s[0])
    # (b), (c) and (d): the key records and buffers rebuilt in step order, then each approval as it was presented
    records, buffers, approvals = {}, {}, []
    for order, step, tx, landed, fname in saved:
        for index, ix in enumerate(tx["instructions"]):
            decoded = _decode_pq(ix, registry)
            if decoded is None:
                continue
            op, a = decoded
            if op == "authorize_pq_operation":
                approvals.append(dict(order=order, step=step, tx=tx, landed=landed, index=index, args=a, file=fname,
                    alias=ix["accounts"][0], principal=ix["accounts"][1], proof=ix["accounts"][4],
                    parts_then=sorted(buffers[ix["accounts"][4]]["parts"]) if ix["accounts"][4] in buffers else []))
                continue
            if not landed:
                continue                                  # a refused transaction changes nothing
            if op == "initialize_pq_authority":
                principal, alias = ix["accounts"][1], ix["accounts"][2]
                if alias not in records:
                    need((a["kind"], a["parameter"]) == (3, 87) and len(a["hashes"]) == 3, f"{fname}: a key record "
                        "that is not ML-DSA-87 in three parts")
                    need(find_pda([b"pq-authority", principal, bytes([3]), bytes([87]), a["key_hash"]], registry) == alias,
                        f"{fname}: the key record is not at PDA('pq-authority', principal, 3, 87, key_hash)")
                    records[alias] = dict(principal=principal, key_hash=a["key_hash"], hashes=a["hashes"], parts={},
                        sealed=False, rows=0, made_by=[fname])
                else:
                    records[alias]["made_by"].append(fname)
            elif op in ("write_pq_key", "seal_pq_key", "expand_pq_key"):
                r = records[ix["accounts"][0]]
                r["made_by"].append(fname)
                if op == "write_pq_key":
                    need(part_hash(1, a["part"], a["bytes"]) == r["hashes"][a["part"]], f"{fname}: a key part that "
                        "does not hash to its committed hash landed")
                    r["parts"][a["part"]] = a["bytes"]
                elif op == "seal_pq_key":
                    need(sorted(r["parts"]) == [0, 1, 2], f"{fname}: a seal landed before every part was written")
                    r["sealed"] = True
                else:
                    r["rows"] = min(ML_DSA_87_ROWS, r["rows"] + a["max_steps"])
            elif op == "open_pq_proof":
                alias, proof = ix["accounts"][1], ix["accounts"][2]
                commitment = proof_commitment(a["challenge"], a["expires_at"], ML_DSA_87_SIGNATURE, a["hashes"])
                need(find_pda([b"pq-proof", alias, struct.pack("<Q", a["nonce"]), commitment], registry) == proof,
                    f"{fname}: the buffer is not at PDA('pq-proof', alias, nonce, commitment)")
                need(len(a["hashes"]) == 6, f"{fname}: a buffer not in six parts")
                buffers.setdefault(proof, dict(alias=alias, nonce=a["nonce"], challenge=a["challenge"],
                    expires_at=a["expires_at"], hashes=a["hashes"], parts={}, made_by=[]))["made_by"].append(fname)
            elif op == "write_pq_proof":
                b = buffers[ix["accounts"][0]]
                need(part_hash(2, a["part"], a["bytes"]) == b["hashes"][a["part"]], f"{fname}: a signature part that "
                    "does not hash to its committed hash landed")
                b["parts"][a["part"]] = a["bytes"]
                b["made_by"].append(fname)
            elif op == "verify_pq_proof":
                buffers[ix["accounts"][0]]["made_by"].append(fname)
    # (b) the key records: each key from the bytes its own transactions wrote
    listed = {r["alias"]: r for r in load(ATTEMPT / "key-records.json")}
    whole = 0
    for alias, r in records.items():
        if sorted(r["parts"]) == [0, 1, 2]:
            r["key"] = r["parts"][0] + r["parts"][1] + r["parts"][2]
            need(len(r["key"]) == ML_DSA_87_KEY and key_commitment(r["key"], 3, 87) == r["key_hash"],
                f"key record {b58encode(alias)[:8]}...: the key its transactions wrote does not give its commitment")
            whole += 1
        else:
            r["key"] = None
        if b58encode(alias) in listed:
            k = listed[b58encode(alias)]
            need(k["principal"] == b58encode(r["principal"]) and k["sealed"] == r["sealed"]
                and k["expanded_rows"] == r["rows"] and k["parts_written"] == sum(1 << i for i in r["parts"]),
                f"key record {b58encode(alias)[:8]}...: rebuilt from its transactions, it is not as key-records.json "
                "lists it")
    need(set(listed) <= {b58encode(a) for a in records}, "key-records.json lists a record no saved transaction made")
    need((len(records), whole) == (APPROVALS_STATED["key_records"], APPROVALS_STATED["key_records_written"]),
        f"{len(records)} key records rebuilt, {whole} with every part, not {APPROVALS_STATED['key_records']} and "
        f"{APPROVALS_STATED['key_records_written']}")
    # (c) the buffers: each signature from its write_pq_proof parts
    for b in buffers.values():
        b["signature"] = b"".join(b["parts"][i] for i in range(6)) if sorted(b["parts"]) == list(range(6)) else None
        if b["signature"] is not None:
            need(len(b["signature"]) == ML_DSA_87_SIGNATURE, "a buffer's signature is not 4,627 bytes")
    used = {ap["proof"]: buffers.get(ap["proof"]) for ap in approvals}
    empty = sorted(b58encode(k) for k, b in used.items() if b is None or b["signature"] is None)
    need(not empty, f"approvals present {len(empty)} buffers that no saved transactions opened and filled, the first "
        f"{empty[0][:8] if empty else ''}...")
    need(len(used) == APPROVALS_STATED["buffers"], f"the approvals present {len(used)} buffers, not "
        f"{APPROVALS_STATED['buffers']}")
    read = ({ap["file"] for ap in approvals} | {f for r in records.values() for f in r["made_by"]}
        | {f for b in used.values() for f in b["made_by"]})
    unread = sorted({s[4] for s in saved} - read)
    need(not unread, f"saved transactions this check does not read: {', '.join(unread[:5])}")
    # (d) each approval: the target digest from the target itself, the challenge from its own arguments, ML-DSA-87
    payer_table = {(registry if p == "principal_registry" else core, _disc(n)): at for p, n, at in PQ_PAYER_POSITIONS_USED}
    classes, timing = {}, time.time()
    for ap in approvals:
        tx, a, b = ap["tx"], ap["args"], used[ap["proof"]]
        need(a["target_index"] < len(tx["instructions"]), f"{ap['file']}: no instruction at the target index")
        target = tx["instructions"][a["target_index"]]
        flags = [tx["flags"][tx["keys"].index(k)] for k in target["accounts"]]
        where = (target["program"], target["data"][:8])
        need(where in payer_table or target["program"] not in (registry, core), f"{ap['file']}: a target this check's "
            f"payer table (PQ_PAYER_POSITIONS_USED, from pq.rs:223-303) does not name")
        ap["digest"] = pq_target_digest(target, flags, payer_table.get(where))
        ap["challenge"] = authority_challenge(genesis, registry, ap["principal"], ap["alias"], a["nonce"], a["role"],
            a["generation"], a["target_index"], ap["digest"], a["expires_at"], a["ceremony_nonce"])
        owner = records.get(b["alias"])
        need(owner is not None and owner["key"] is not None, f"{ap['file']}: its buffer's key record has no whole key")
        need(ap["parts_then"] == list(range(6)), f"{ap['file']} ({ap['step']['step']}): presented before every part of "
            "its buffer's signature was written")
        ap["valid"] = ml_dsa_verify(87, owner["key"], b["challenge"], SIGN_CONTEXT, b["signature"])
        ap["matching"] = b["challenge"] == ap["challenge"] and b["nonce"] == a["nonce"] and b["expires_at"] == a["expires_at"]
        ap["own"] = b["alias"] == ap["alias"]
        ap["key"] = owner["key"]
        if ap["landed"]:
            need(ap["own"] and ap["valid"] and ap["matching"], f"{ap['file']} ({ap['step']['step']}): an approval that "
                "landed without a valid signature over a matching challenge, in a buffer of its own key")
            c = "landed"
        elif not ap["own"]:
            c = "another key's buffer"
        elif not ap["valid"]:
            c = "bad bytes"
        elif not ap["matching"]:
            c = "valid, another challenge"
        else:
            c = "valid and matching, refused by the clock, the counter, or a rule of a later instruction"
        ap["class"] = c
        classes[c] = classes.get(c, 0) + 1
    timing = time.time() - timing
    # (e) each class against its step and its refusal log; each approval proofs.json lists against its line
    for ap in approvals:
        step = ap["step"]
        if ap["landed"]:
            continue
        want = next((cls for pattern, cls in APPROVAL_DOORS if re.search(pattern, step["step"])),
            "valid and matching, refused by the clock, the counter, or a rule of a later instruction")
        need(ap["class"] == want, f"{ap['file']} ({step['step']}): an approval in the class '{ap['class']}', where its "
            f"step names '{want}'")
        log = refusals.get(step["signature"])
        need(log is not None, f"{ap['file']} ({step['step']}): refused, with no refusal log")
        at, name = log["instruction_index"], log["name"]
        if ap["index"] == at:
            need(name in APPROVAL_REFUSALS[ap["class"]], f"{ap['file']} ({step['step']}): refused at its approval with "
                f"{name}, which is not a refusal of the class '{ap['class']}'")
        elif ap["index"] < at:
            need(ap["class"].startswith("valid and matching"), f"{ap['file']} ({step['step']}): the program passed this "
                "approval (its refusal is later in the transaction), but this check does not find it valid and matching")
    proofs = [(row, auth) for row in load(ATTEMPT / "proofs.json") for auth in row["authorizations"] if auth["kind"] == 3]
    found = 0
    for row, auth in proofs:
        hits = [ap for ap in approvals if b58encode(ap["proof"]) == auth["buffer"]
            and b58encode(ap["alias"]) == auth["authority"] and ap["step"]["step"] == row["step"]]
        need(len(hits) == 1, f"proofs.json's approval by {auth['authority'][:8]}... in {row['step']}: "
            f"{len(hits)} saved approval instructions present it")
        ap, b = hits[0], used[hits[0]["proof"]]
        mine = dict(principal=b58encode(ap["principal"]), nonce=ap["args"]["nonce"], role=ap["args"]["role"],
            authority_generation=ap["args"]["generation"], target_index=ap["args"]["target_index"],
            expires_at=ap["args"]["expires_at"], ceremony_nonce=ap["args"]["ceremony_nonce"].hex(),
            challenge=ap["challenge"].hex(), target_digest=ap["digest"].hex(), key_hash=records[ap["alias"]]["key_hash"].hex(),
            public_key_sha256=hashlib.sha256(ap["key"]).hexdigest(), signature_sha256=hashlib.sha256(b["signature"]).hexdigest())
        diff = [k for k, v in mine.items() if auth.get(k) != v]
        need(not diff, f"proofs.json's approval by {auth['authority'][:8]}... in {row['step']}: differs on {', '.join(diff)}")
        found += 1
    txs = len({ap["step"]["signature"] for ap in approvals})
    landed = classes.get("landed", 0)
    stated = APPROVALS_STATED
    need((len(approvals), txs, landed, len(approvals) - landed) == (stated["approvals"], stated["transactions"],
        stated["landed"], stated["refused"]), f"{len(approvals)} approval instructions in {txs} transactions, "
        f"{landed} landed and {len(approvals) - landed} refused, not {stated['approvals']} in {stated['transactions']}, "
        f"{stated['landed']} and {stated['refused']}")
    need(classes == stated["classes"], f"the classes are {classes}, not {stated['classes']}")
    need(found == len(proofs) == stated["in_proofs"], f"{found} of proofs.json's {len(proofs)} post-quantum approvals")
    # A signature its step calls another key's valid signature must verify under one other key of the run (held in one
    # or more records, never the buffer's own); every other signature that does not verify under its own key must verify
    # under none of the run's keys.
    whole_keys = [(alias, r) for alias, r in records.items() if r["key"] is not None]
    wrong_key = []
    for ap in approvals:
        if ap["class"] != "bad bytes":
            continue
        b = used[ap["proof"]]
        under = [alias for alias, r in whole_keys if ml_dsa_verify(87, r["key"], b["challenge"], SIGN_CONTEXT, b["signature"])]
        if re.search(APPROVAL_WRONG_KEY, ap["step"]["step"]):
            keys = {records[k]["key"] for k in under}
            need(len(keys) == 1 and b["alias"] not in under, f"{ap['file']} ({ap['step']['step']}): its step calls its "
                f"signature another key's valid one, and it verifies under {len(keys)} keys of the run")
            wrong_key.append((ap, under))
        else:
            need(not under, f"{ap['file']} ({ap['step']['step']}): bytes that do not verify under their own key verify "
                "under another key record of the run")
    need(len(wrong_key) == APPROVALS_STATED["wrong_key"], f"{len(wrong_key)} approvals whose steps name another key's "
        f"valid signature, not {APPROVALS_STATED['wrong_key']}")
    # where the program refused each refused approval, by its refusal log
    where, where_matching = {}, {}
    for ap in approvals:
        if ap["landed"]:
            continue
        at, t = refusals[ap["step"]["signature"]]["instruction_index"], ap["args"]["target_index"]
        w = "at the approval" if ap["index"] == at else "never ran" if ap["index"] > at else "passed, a later instruction refused"
        where[w] = where.get(w, 0) + 1
        if ap["class"].startswith("valid and matching"):
            w2 = (w if w != "passed, a later instruction refused" else "at the target" if at == t else
                "after the target" if at > t else "before the target")
            where_matching[w2] = where_matching.get(w2, 0) + 1
    need(where == APPROVALS_STATED["where"] and where_matching == APPROVALS_STATED["where_matching"],
        f"where the refused approvals were refused: {where} and, for the valid and matching, {where_matching}; not "
        f"{APPROVALS_STATED['where']} and {APPROVALS_STATED['where_matching']}")
    # what the forger's own fee payer paid for
    payers = [f["address"] for f in load(ATTEMPT / "transactions.json")["fee_payers"] if f["role"] == FORGER_PAYER_ROLE]
    need(len(payers) == 1, f"transactions.json's fee_payers does not name one '{FORGER_PAYER_ROLE}'")
    K = b58decode(payers[0])
    paid_by = {s[4]: s[2]["signers"][0] for s in saved}
    forger_own = {alias for alias, r in records.items() if r["key"] is not None and all(paid_by[f] == K for f in r["made_by"])}
    fp, split, fprin = {}, {}, {}
    for ap in approvals:
        if ap["tx"]["signers"][0] != K:
            continue
        own = ap["alias"] in forger_own
        w = None if ap["landed"] else ("at the approval" if ap["index"] == refusals[ap["step"]["signature"]]["instruction_index"]
            else "never ran" if ap["index"] > refusals[ap["step"]["signature"]]["instruction_index"] else "later")
        if ap["landed"]:
            kind = "landed_forger" if own else "landed_other"
            target = ap["tx"]["instructions"][ap["args"]["target_index"]]
            need(own or K not in target["accounts"], f"{ap['file']} ({ap['step']['step']}): another holder's approval "
                "landed in a transaction the forger's own fee payer paid, with that payer among its target's accounts")
        elif own:
            need(ap["class"].startswith("valid and matching") and w == "later", f"{ap['file']} ({ap['step']['step']}): "
                "an approval by the forger's own key refused otherwise than by a later instruction")
            kind = "refused_forger"
        elif not ap["class"].startswith("valid and matching") or w != "later":
            kind = "doors"
            d = ap["class"] if not ap["class"].startswith("valid and matching") else {"PasskeyExpired": "expired",
                "PasskeyNonce": "second use"}.get(refusals[ap["step"]["signature"]]["name"], "other")
            split[d] = split.get(d, 0) + 1
        else:
            kind = "consents"
        fp[kind] = fp.get(kind, 0) + 1
        fprin.setdefault(kind, set()).add(ap["principal"])
    fs = APPROVALS_STATED["forger_payer"]
    mine = dict(approvals=sum(fp.values()), landed=fp.get("landed_forger", 0) + fp.get("landed_other", 0),
        landed_forger=fp.get("landed_forger", 0), landed_other=fp.get("landed_other", 0),
        refused=sum(v for k, v in fp.items() if not k.startswith("landed")), refused_forger=fp.get("refused_forger", 0),
        doors=fp.get("doors", 0), doors_split=split, consents=fp.get("consents", 0), records=len(forger_own),
        keys=len({records[a]["key"] for a in forger_own}))
    need(mine == fs, f"the approvals in transactions the forger's own fee payer paid: {mine}, not {fs}")
    own_ok = sum(1 for ap in approvals if ap["class"] == "another key's buffer" and ap["valid"])
    forger_keys = {records[used[ap["proof"]]["alias"]]["key"] for ap in approvals if ap["class"] == "another key's buffer"}
    need(forger_keys == {records[u[0]]["key"] for _, u in wrong_key}, "the key the wrong-key signatures verify under is "
        "not the key of the buffers presented by another key's approvals")
    need(own_ok == classes.get("another key's buffer", 0), "an approval presenting another key's buffer whose signature "
        "is not valid under that key's own record")
    print(f"[OK] (n) The post-quantum approvals, re-verified from the {len(saved):,} transactions saved in {APPROVALS_DIR}/, "
        "as devnet returned them. First the script's own ML-DSA and Ed25519, against the published test vectors:")
    for label, (ok, n, source) in sig_counts.items():
        print(f"       {label}: {ok} of {n} ({source});")
    print(f"       each saved transaction carries the signature, signers, slot, block time and outcome "
        f"{ATTEMPT_DIR}/transactions.json lists for its step, and that file matches its line in {AT_THE_END}; all "
        f"{ed_count:,} Ed25519 signatures verify over their transactions' own bytes;")
    print(f"       {len(records)} key records, each at PDA('pq-authority', principal, 3, 87, key_hash): the {whole} whose "
        f"three parts were written hold a {ML_DSA_87_KEY:,}-byte ML-DSA-87 key, rebuilt from those writes, whose "
        "commitment is the record's key_hash; each record key-records.json lists matches it;")
    print(f"       {len(used)} buffers presented, each at PDA('pq-proof', alias, nonce, commitment), each signature "
        f"rebuilt from its six write_pq_proof parts, each part hashing to its committed hash;")
    print(f"       {len(approvals)} approval instructions in {txs} transactions: for each, the target digest recomputed "
        "from the target instruction at its index (the payer's place zeroed, pq.rs:317), the challenge from its own "
        "arguments (passkey.rs:268), and ML-DSA-87 verification of its buffer's signature (FIPS 204 Algorithm 3, context "
        f"{SIGN_CONTEXT.decode()}, {timing:.1f} s):")
    print(f"       {landed} landed, each with a valid signature over the challenge recomputed from its own transaction, in "
        "a buffer of its own key;")
    for c in [k for k in stated["classes"] if k != "landed"]:
        extra = (f" (each valid under its own key: {own_ok})" if c == "another key's buffer" else
            f" ({len(wrong_key)} of them, whose steps name another key's valid signature, each valid under one other key "
            f"of the run and no other, the key whose sha256 is {', '.join(sorted({hashlib.sha256(records[u[0]]['key']).hexdigest()[:16] + '...' for _, u in wrong_key}))}, "
            f"held in {len({k for _, u in wrong_key for k in u})} records, the key of the buffers the two "
            f"approvals presenting another key's buffer use; the other {classes['bad bytes'] - len(wrong_key)} valid under "
            "none of the run's keys)"
            if c == "bad bytes" else
            f" ({where_matching.get('at the approval', 0)} refused at the approval itself, by the clock or the counter; "
            f"{where_matching.get('at the target', 0)} at their target and {where_matching.get('after the target', 0)} "
            f"at an instruction after it; {where_matching.get('never ran', 0)} never ran)" if c.startswith("valid and matching")
            else "")
        print(f"       {classes.get(c, 0)} refused: {c}{extra};")
    print(f"       of the {len(approvals) - landed} refused, {where.get('at the approval', 0)} were refused at the approval "
        f"itself, {where.get('passed, a later instruction refused', 0)} passed and a later instruction was refused, and "
        f"{where.get('never ran', 0)} never ran, by the record's refusal logs;")
    print(f"       in the transactions the forger's own fee payer {b58encode(K)[:8]}... paid ({ATTEMPT_DIR}/transactions.json, "
        f"fee_payers): {mine['approvals']} approval instructions. {mine['landed']} landed: {mine['landed_forger']} by the "
        f"forger's own keys ({mine['records']} key records, holding {mine['keys']} keys, every transaction that made them "
        f"paid by it), under {len(fprin.get('landed_forger', ()))} principal, and {mine['landed_other']} by another key, "
        "whose target instruction does not name that payer: the payer paid the fee, outside what the key signed. "
        f"{mine['refused']} were refused: {mine['refused_forger']} by the forger's own keys, each passed and a later "
        f"instruction refused; {mine['doors']} doors under {len(fprin.get('doors', ()))} principals ("
        + ", ".join(f"{v} {k}" for k, v in split.items()) + f"); and {mine['consents']} other holders' genuine "
        f"approvals under {len(fprin.get('consents', ()))} principals, each passed and a later instruction refused;")
    print(f"       each refused one in the class its step names, and its refusal log agrees; and each of proofs.json's "
        f"{found} post-quantum approvals is one of these, equal on its arguments, challenge, target digest, key "
        "commitment, public key sha256 and signature sha256.")


# ---------------------------------------------------------------- --rpc

class RpcUnavailable(Exception):
    """Devnet could not be read: the read was not made, so nothing about the record follows from it."""


class RpcNotHeld(RpcUnavailable):
    """Devnet answered, but no longer holds what was asked for (its history pruned): a read that cannot be made."""


def rpc_call(rpc_url, method, params):
    """One read-only JSON-RPC call. HTTP 429, a server error, a failed or cut connection, a reply that is not a JSON-RPC
    answer, or a JSON-RPC error answer is asked again after a pause, up to RPC_TRIES times; then RpcUnavailable. Any
    other HTTP refusal is RpcUnavailable at once."""
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode("utf-8")
    for attempt in range(RPC_TRIES):
        request = urllib.request.Request(rpc_url, data=payload,
            headers={"Content-Type": "application/json", "User-Agent": "release-verifier/1.0"})
        wait = RPC_PAUSES[min(attempt, len(RPC_PAUSES) - 1)]
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                body = response.read()
            try:
                data = json.loads(body.decode("utf-8"))
            except ValueError:
                data = None
            if not isinstance(data, dict) or ("result" not in data and not data.get("error")):
                what = "a reply that is not a JSON-RPC answer"
            elif not data.get("error"):
                return data["result"]
            else:
                what = f"a JSON-RPC error, {data['error']}"
        except urllib.error.HTTPError as error:
            if error.code != 429 and error.code < 500:
                raise RpcUnavailable(f"{method}: devnet refused the read, HTTP {error.code}")
            what = f"HTTP {error.code}"
            after = (error.headers or {}).get("Retry-After", "")
            if after.strip().isdigit():
                wait = max(wait, min(int(after), 60))
        except (OSError, http.client.HTTPException) as error:    # OSError: a failed, refused, reset or cut connection,
                                                                 # a timeout, and ssl.SSLEOFError when TLS is cut mid-read
            what = f"no full answer ({type(error).__name__})"
        if attempt == RPC_TRIES - 1:
            raise RpcUnavailable(f"{method}: {what} on each of {RPC_TRIES} tries")
        RPC_RETRIES.append((method, what))
        time.sleep(wait)


def held_by_devnet(result, what):
    """A transaction devnet answers null for is one it no longer holds (or never held): a read that cannot be made."""
    if result is None:
        raise RpcNotHeld(f"devnet no longer holds {what}: getTransaction answered null")


def check_rpc(rpc_url, held, call=rpc_call):
    reads = 0
    line, _, _, _ = memo_line(held)
    config = {"encoding": "json", "commitment": "finalized", "maxSupportedTransactionVersion": 1}
    memo = call(rpc_url, "getTransaction", [MEMO_SIG, config]); reads += 1
    held_by_devnet(memo, f"the memo transaction {MEMO_SIG[:8]}...")
    need(memo["meta"]["err"] is None, "devnet: the memo transaction is not a success")
    need(memo["slot"] == MEMO_SLOT and memo["blockTime"] == MEMO_BLOCK_TIME, "devnet: the memo's slot or time")
    need(memo_from_json_transaction(memo) == line.encode("utf-8"), "devnet: the Memo payload differs")
    last = call(rpc_url, "getTransaction", [LAST_STEP_SIG, config]); reads += 1
    held_by_devnet(last, f"the last step's transaction {LAST_STEP_SIG[:8]}...")
    need(last["meta"]["err"] is None and last["slot"] == LAST_STEP_SLOT
        and last["blockTime"] == LAST_STEP_BLOCK_TIME, "devnet: the last step's transaction, slot or block time")
    fund_file = load(ATTEMPT / FUNDING_FILE)
    fund = call(rpc_url, "getTransaction", [fund_file["signature"], config]); reads += 1
    held_by_devnet(fund, f"D1's funding transaction {fund_file['signature'][:8]}...")
    need(fund["meta"]["err"] is None, "devnet: D1's funding is not a success")
    keys = fund["transaction"]["message"]["accountKeys"]
    need(RUN_KEY in keys and fund_file["d1"] in keys, "devnet: the funding names other accounts")
    pre, post = fund["meta"]["preBalances"], fund["meta"]["postBalances"]
    d1, funder = keys.index(fund_file["d1"]), keys.index(RUN_KEY)
    need(post[d1] - pre[d1] == fund_file["lamports"], "devnet: D1 did not receive the funding file's lamports")
    need(pre[funder] - post[funder] == fund_file["lamports"] + fund["meta"]["fee"], "devnet: the run key's change")
    need(fund["slot"] < MEMO_SLOT, "devnet: the funding is not before the memo")
    saved = load(ROOT / FUNDING_ANCHOR)["result"]
    need((saved["slot"], saved["blockTime"]) == (fund["slot"], fund["blockTime"]),
        f"devnet: the funding's slot or block time differs from {FUNDING_ANCHOR}")
    steps = load(ATTEMPT / "transactions.json")["transactions"]
    sweeps = [t for t in load(ATTEMPT / "sweep-back.json")["transfers"] if t.get("signature")]
    sigs = [r["signature"] for r in steps] + [t["signature"] for t in sweeps]
    statuses = []
    for i in range(0, len(sigs), 256):
        statuses += call(rpc_url, "getSignatureStatuses", [sigs[i:i + 256], {"searchTransactionHistory": True}])["value"]
        reads += 1
    need(len(statuses) == len(sigs), "devnet: not every status came back")
    gone = [sig for sig, st in zip(sigs, statuses) if st is None]
    bad = []
    logs = {x["signature"]: x for x in load(ATTEMPT / "refusal-logs.json")}
    codes = 0
    for r, st in zip(steps, statuses[:len(steps)]):
        if st is None:
            continue
        if st.get("confirmationStatus") != "finalized" or st["slot"] != r["slot"] \
                or (st["err"] is None) != (r["outcome"] == "success"):
            bad.append(r["signature"][:8])
        elif r["outcome"] != "success":
            log = logs.get(r["signature"])
            if log is None or st["err"] != {"InstructionError": [log["instruction_index"], {"Custom": log["code"]}]}:
                bad.append(r["signature"][:8] + " (its instruction index or error number)")
            else:
                codes += 1
    sweep_slots = []
    for t, st in zip(sweeps, statuses[len(steps):]):
        if st is None:
            continue
        if st.get("confirmationStatus") != "finalized" or st["err"] is not None:
            bad.append(t["signature"][:8])
        else:
            sweep_slots.append(st["slot"])
    need(not bad, f"devnet: {len(bad)} statuses differ from the record: {bad[:5]}")
    need(all(slot > LAST_STEP_SLOT for slot in sweep_slots), "devnet: a sweep-back transfer before the last step")
    spec = load(SPECIMEN / "specimen.json")
    saved = load(SPECIMEN / "key-record-account.json")["result"]["value"]
    live = call(rpc_url, "getAccountInfo", [spec["record"], {"encoding": "base64", "commitment": "finalized"}])["value"]
    reads += 1
    sd, ld = base64.b64decode(saved["data"][0]), base64.b64decode(live["data"][0]) if live else b""
    fields = lambda d: (d[43:75], d[139:141], d[141:173], d[173:177], d[179:180], d[408:408 + 2592])
    need(live is not None and live["owner"] == saved["owner"] and fields(ld) == fields(sd),
        "devnet: the specimen's key record differs from specimen/key-record-account.json")
    if gone:
        raise RpcNotHeld(f"devnet no longer holds the status of {len(gone):,} of the {len(sigs):,} signatures it was "
            f"asked for (getSignatureStatuses answered null, the first for {gone[0][:8]}...)" + ("; it holds none of them"
            if len(gone) == len(sigs) else "; every status it does hold agrees with the record"))
    print(f"[OK] (rpc) Devnet ({rpc_url}), {reads} reads:")
    if RPC_RETRIES:
        print(f"       Devnet answered {len(RPC_RETRIES)} tries with "
            + ", ".join(sorted({what for _, what in RPC_RETRIES})) + "; each read was asked again after a pause.")
    print(f"       getTransaction, the memo {MEMO_SIG[:8]}...: a success at slot {memo['slot']:,}, block time "
        f"{memo['blockTime']}; its Memo payload equals this folder's line byte for byte.")
    print(f"       getTransaction, the last step {LAST_STEP_SIG[:8]}...: a success at slot {last['slot']:,}, block time "
        f"{last['blockTime']}, the time (k)'s window for the record's stamp counts from.")
    print(f"       getTransaction, D1's funding {fund_file['signature'][:8]}...: a success at slot {fund['slot']:,}, before "
        f"the memo's, block time {fund['blockTime']} as {FUNDING_ANCHOR} saved it; D1 received "
        f"{(post[d1] - pre[d1]) / 1e9:.9f} SOL and the run key paid that plus the fee.")
    print(f"       getAccountInfo, the specimen's key record {spec['record'][:8]}...: its owner, principal, kind, "
        "commitment, length, seal and public key equal specimen/key-record-account.json.")
    print(f"       getSignatureStatuses ({reads - 4} calls): all {len(steps):,} steps are finalized at the slot "
        f"transactions.json gives, with the outcome it gives, and each of the {codes} refusals with the instruction index "
        f"and error number refusal-logs.json gives; all {len(sweeps)} sweep-back transfers are finalized "
        f"successes, the earliest at slot {min(sweep_slots):,}, after the last step.")


class UsageParser(argparse.ArgumentParser):
    """argparse's own usage errors exit 2, which is INCOMPLETE here; every usage error exits EXIT_USAGE instead."""

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(EXIT_USAGE, f"{self.prog}: error: {message}\n")


def main() -> int:
    parser = UsageParser(description="Check a release of the Dexter post-quantum devnet run.")
    parser.add_argument("--rpc", default=None, help="Solana devnet JSON-RPC URL, to compare the record with the chain "
        "(an http:// or https:// address, such as https://api.devnet.solana.com)")
    args = parser.parse_args()
    if args.rpc is not None:                                     # a usage error, before any check runs
        try:
            address = urllib.parse.urlsplit(args.rpc)
            usable = address.scheme in ("http", "https") and bool(address.hostname) and address.port != 0
        except ValueError:                                       # an address urllib cannot read, or a bad port
            usable = False
        if not usable:
            parser.error(f"--rpc takes devnet's JSON-RPC address with http:// or https:// and a host, such as "
                f"https://api.devnet.solana.com; {args.rpc!r} is not one. No check was run.")
    failures = []

    def run(label, fn, *a):
        try:
            return fn(*a)
        except (Mismatch, AssertionError, KeyError, ValueError, OSError, IndexError, TypeError) as error:
            failures.append(label)
            print(f"[FAIL] {label}: {type(error).__name__}: {error}")
            return None

    held = run("HELD.txt", held_hashes)
    if held is None:
        print("FAILED: HELD.txt cannot be read")
        return 1
    run("(a) the files", check_files, held)
    addenda = run("(b) the memo", check_memo, held)
    bound = run("(c) the bound files", check_bound, held)
    summary = run("(d) the record's fingerprint", check_record)
    if summary is not None:
        run("(e) the programs", check_pins, summary)
        run("(f) the stated figures", check_stated, summary)
        run("(g) the steps against the predictions", check_steps, summary)
    else:
        failures.append("(e), (f) and (g)")
        print("[FAIL] (e), (f) and (g): not run, because the record failed its check against the stamp")
    run("(h) the totals", check_totals)
    if addenda is not None and bound is not None:
        run("(i) what the memo binds", report_bindings, addenda, bound)
        if summary is not None:
            run("(j) stamped before the memo", check_before_the_memo, held, addenda, bound, summary)
        else:
            failures.append("(j) stamped before the memo")
            print("[FAIL] (j) stamped before the memo: not run, because (d) failed")
    else:
        failures.append("(i) and (j)")
        print("[FAIL] (i) and (j): not run, because (b) or (c) failed")
    run("(k) the other outside stamps", check_other_stamps)
    signatures = run("(l) DigiCert's signatures", check_signatures)
    run("(m) the specimen", check_specimen)
    run("(n) the approvals", check_approvals)
    unread, not_held = None, False
    if args.rpc is not None:
        try:
            run("(rpc) devnet", check_rpc, args.rpc, held)
        except RpcUnavailable as error:
            unread, not_held = str(error), isinstance(error, RpcNotHeld)
            print(f"[NOT RUN] (rpc) " + (f"{unread}" if isinstance(error, RpcNotHeld) else f"devnet could not be read: "
                f"{unread}") + ". That read was not made, so --rpc's comparison does not count: this run says nothing "
                "about the record from devnet.")
    if failures:
        print(f"FAILED: {len(failures)} check(s): {', '.join(failures)}. Exit status {EXIT_FAILED}.")
        return EXIT_FAILED
    if unread:
        print("INCOMPLETE: no check failed, but --rpc could not read devnet (" + unread + ")"
            + ("" if signatures else ", and check (l) was not run: openssl is not on the PATH")
            + (". Run the script again with --rpc set to an RPC that still keeps devnet's full history" if not_held
                else ". Run the script again with --rpc later") + ("" if signatures else ", with openssl installed")
            + f". Exit status {EXIT_INCOMPLETE}.")
        return EXIT_INCOMPLETE
    if not signatures:
        print("INCOMPLETE: no check failed, but check (l), DigiCert's signatures on the RFC 3161 replies, was not run: "
            "openssl is not on the PATH. Until it runs, the stamp times in (j) and (k) are read from the replies, not "
            "proven. Run the commands (l) printed, or install openssl and run this script again. Exit status "
            f"{EXIT_INCOMPLETE}.")
        return EXIT_INCOMPLETE
    print("Every check above passed." + ("" if args.rpc is not None else " The chain itself was not asked (no --rpc)."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
