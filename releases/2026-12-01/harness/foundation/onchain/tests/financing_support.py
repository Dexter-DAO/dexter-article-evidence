"""Native-v1 test infrastructure for newly reconstructed financing programs.

This uses generated current IDLs and real SBF/SPL programs. No account data,
lookup-table state, token balances or program processors are patched.
"""
from __future__ import annotations
import base64
import hashlib
import json
import struct
import sys
from pathlib import Path

from solders.clock import Clock
from solders.compute_budget import ComputeBudget
from solders.instruction import AccountMeta, Instruction
from solders.message import MessageV1, TransactionConfig
from solders.pubkey import Pubkey
from solders.system_program import create_account, CreateAccountParams
from solders.transaction import VersionedTransaction
from solders.transaction_metadata import FailedTransactionMetadata

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "foundation/money"))
from svm_common import Harness, M, key, TOKEN, ATA, SYSTEM, u64

OUT = ROOT / ".local/anchor"
REGISTRY = Pubkey.from_string("DEXregFGwJM4LsVAPeWf7pQm4JBNbZxijTRQzrxk1SQS")
CORE = Pubkey.from_string("DEXcor9xYbiaSyvdEjKprMZuJFwe3MdgwW5kVzUiHdtu")
POOL = Pubkey.from_string("DEXissgoPzcY4bDsGfyKjy1bMxh3VFZ8yDChjjLrLg6x")
SWIG = Pubkey.from_string("swigypWHEksbC64pWKwah1WTeh9JXwx8H1rJHLdbQMB")
SYSVAR_INSTRUCTIONS = Pubkey.from_string("Sysvar1nstructions1111111111111111111111111")
PROGRAMS = {"principal_registry": REGISTRY, "claims_core": CORE, "pool_issuer": POOL}
NOW = 1_790_000_000
SWIG_SHA256 = "bb744d9811c392e3f343952d1a99bef9c97aa1936248a23b9d7efc1adb8939c1"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ident(label):
    return hashlib.sha256(label.encode()).digest()


def pda(program, *seeds):
    return Pubkey.find_program_address([bytes(seed) for seed in seeds], program)[0]


def u32(value):
    return struct.pack("<I", value)


# Change 5: ClaimsCore records history as self-CPI events. Every emitting
# instruction carries ClaimsCore's event authority and ClaimsCore itself; the
# fixtures fill both by name when a suite does not name them.
EVENT_IX_TAG = bytes.fromhex("e445a52e51cb9a1d")
EVENT_AUTHORITY = Pubkey.find_program_address([b"__event_authority"], CORE)[0]
CHANGE5_DEFAULT_ACCOUNTS = {"core_event_authority": EVENT_AUTHORITY, "core_program": CORE}


def tab_address(mandate, order):
    """A Tab lives at ["tab", mandate, order]."""
    return pda(CORE, b"tab", mandate, u64(order))


def hold_address(mandate, order):
    """Its Registry budget hold at ["hold", mandate, order]."""
    return pda(REGISTRY, b"hold", mandate, u64(order))


def run_address(tab, run_id):
    return pda(CORE, b"run", tab, run_id)


def bill_address(tab):
    return pda(CORE, b"evidence-bill", tab)


def repayment_record_address(run, payer_source, creditor):
    return pda(CORE, b"repayment", run, payer_source, creditor)


def approval_address(principal, number):
    return pda(REGISTRY, b"approval", principal, u64(number))


def receipt_key(principal, operation_id):
    """Pre-Change-5 receipt address of an operation. Change 5 writes no receipt;
    the fixtures index the operation's event under this key."""
    return pda(CORE, b"finance-operation", principal, operation_id)


def json_value(value):
    if isinstance(value, Pubkey):
        return str(value)
    if isinstance(value, bytes):
        return value.hex()
    raise TypeError(type(value).__name__)


class Idl:
    """IDL-driven Borsh encoder/reader; unsupported shapes fail explicitly."""
    FORMATS = {"u8": "B", "u16": "H", "u32": "I", "u64": "Q",
               "i8": "b", "i16": "h", "i32": "i", "i64": "q"}

    def __init__(self, path):
        self.path = Path(path)
        self.value = json.loads(self.path.read_text())
        self.program = Pubkey.from_string(self.value["address"])
        self.types = {t["name"]: t["type"] for t in self.value["types"]}
        self.instructions = {i["name"]: i for i in self.value["instructions"]}
        self.accounts = {a["name"]: a for a in self.value["accounts"]}
        self.events = {bytes(e["discriminator"]): e["name"] for e in self.value.get("events", [])}

    def decode_event(self, data):
        """One self-CPI event: EVENT_IX_TAG, discriminator, Borsh body."""
        data = bytes(data)
        if data[:8] != EVENT_IX_TAG or data[8:16] not in self.events:
            return None
        name = self.events[data[8:16]]
        value, used = self.decode({"defined": {"name": name}}, data, 16)
        assert used == len(data), (name, used, len(data))
        return name, value, data[8:]

    def encode(self, kind, value):
        if isinstance(kind, str):
            if kind in self.FORMATS:
                return struct.pack("<" + self.FORMATS[kind], value)
            if kind in ("u128", "i128"):
                return value.to_bytes(16, "little", signed=kind == "i128")
            if kind == "bool":
                assert type(value) is bool
                return bytes([value])
            if kind in ("pubkey", "publicKey"):
                return bytes(value)
            if kind == "bytes":
                value = bytes(value)
                assert len(value) <= 10_240, "Instruction byte-vector bound"
                return struct.pack("<I", len(value)) + value
            raise ValueError("Unsupported primitive " + kind)
        if "array" in kind:
            item, length = kind["array"]
            assert len(value) == length
            return b"".join(self.encode(item, x) for x in value)
        if "option" in kind:
            return b"\0" if value is None else b"\1" + self.encode(kind["option"], value)
        if "vec" in kind:
            assert len(value) <= 256, "Fixture vector bound"
            return struct.pack("<I", len(value)) + b"".join(self.encode(kind["vec"], x) for x in value)
        if "defined" in kind:
            name = kind["defined"]
            name = name["name"] if isinstance(name, dict) else name
            body = self.types[name]
            if body["kind"] == "enum":
                tag = value if isinstance(value, str) else value["__kind"]
                selected = next((i, v) for i, v in enumerate(body["variants"]) if v["name"] == tag)
                index, variant = selected
                assert not variant.get("fields"), "Data enum needs explicit encoder"
                return bytes([index])
            assert body["kind"] == "struct"
            assert set(value) == {f["name"] for f in body["fields"]}, (name, value.keys())
            return b"".join(self.encode(f["type"], value[f["name"]]) for f in body["fields"])
        raise ValueError("Unsupported IDL type " + str(kind))

    def decode(self, kind, data, offset=0):
        if isinstance(kind, str):
            if kind in self.FORMATS:
                fmt = "<" + self.FORMATS[kind]
                return struct.unpack_from(fmt, data, offset)[0], offset + struct.calcsize(fmt)
            if kind in ("u128", "i128"):
                assert offset + 16 <= len(data)
                return int.from_bytes(data[offset:offset + 16], "little", signed=kind == "i128"), offset + 16
            if kind == "bool":
                assert data[offset] in (0, 1)
                return bool(data[offset]), offset + 1
            if kind in ("pubkey", "publicKey"):
                return Pubkey.from_bytes(data[offset:offset + 32]), offset + 32
            if kind == "bytes":
                assert offset + 4 <= len(data)
                length = struct.unpack_from("<I", data, offset)[0]
                assert length <= 10_240 and offset + 4 + length <= len(data)
                return data[offset + 4:offset + 4 + length], offset + 4 + length
            raise ValueError("Unsupported primitive " + kind)
        if "array" in kind:
            item, length = kind["array"]
            values = []
            for _ in range(length):
                value, offset = self.decode(item, data, offset)
                values.append(value)
            return (bytes(values) if item == "u8" else values), offset
        if "option" in kind:
            tag = data[offset]
            assert tag in (0, 1), "Noncanonical option"
            return (None, offset + 1) if tag == 0 else self.decode(kind["option"], data, offset + 1)
        if "vec" in kind:
            length = struct.unpack_from("<I", data, offset)[0]
            assert length <= 256, "Fixture decoder vector bound"
            offset += 4
            values = []
            for _ in range(length):
                value, offset = self.decode(kind["vec"], data, offset)
                values.append(value)
            return values, offset
        if "defined" in kind:
            name = kind["defined"]
            name = name["name"] if isinstance(name, dict) else name
            body = self.types[name]
            if body["kind"] == "enum":
                index = data[offset]
                assert index < len(body["variants"])
                variant = body["variants"][index]
                assert not variant.get("fields"), "Data enum needs explicit decoder"
                return variant["name"], offset + 1
            assert body["kind"] == "struct"
            result = {}
            for field in body["fields"]:
                result[field["name"]], offset = self.decode(field["type"], data, offset)
            return result, offset
        raise ValueError("Unsupported IDL type " + str(kind))

    def instruction(self, name, accounts, *, remaining=(), **args):
        info = self.instructions[name]
        assert set(args) == {a["name"] for a in info["args"]}, (name, args.keys())
        data = bytes(info["discriminator"]) + b"".join(
            self.encode(a["type"], args[a["name"]]) for a in info["args"])
        metas = []
        names = set()
        def append_accounts(fields):
            for account in fields:
                if "accounts" in account:
                    append_accounts(account["accounts"])
                    continue
                name = account["name"]
                assert name not in names, "Ambiguous grouped fixture account " + name
                names.add(name)
                public = accounts[name] if name in accounts else CHANGE5_DEFAULT_ACCOUNTS[name]
                if public is None:
                    assert account.get("optional", False), name
                    metas.append(M(self.program))
                else:
                    metas.append(M(public, account.get("signer", False), account.get("writable", False)))
        append_accounts(info["accounts"])
        return Instruction(self.program, data, [*metas, *remaining])

    def read(self, svm, address, account_name):
        account = svm.get_account(address)
        assert account is not None and account.owner == self.program and not account.executable, account_name
        definition = self.accounts[account_name]
        assert account.data[:8] == bytes(definition["discriminator"])
        result, used = self.decode({"defined": {"name": account_name}}, account.data, 8)
        assert used == len(account.data), (account_name, used, len(account.data))
        return result


class V1Harness(Harness):
    """Actual SVM execution with signed native-v1 envelopes and no lookup tables."""
    def __init__(self, name):
        super().__init__(name)
        self.transport = {"version": 1, "packet_limit": 4096,
            "compute_unit_limit": 1_400_000, "loaded_accounts_data_size_limit": 64 * 1024**2,
            "priority_fee": 0, "heap_size": None,
            "litesvm_compute_budget_override": 1_400_000,
            "override_reason": "Pinned LiteSVM ignores native-v1 inline resource settings; these local executions do not qualify customer RPC resource admission or priority-fee charging"}
        budget = ComputeBudget(False)
        budget.compute_unit_limit = 1_400_000
        assert budget.heap_size == 32 * 1024
        self.svm = self.svm.with_compute_budget(budget)
        self.svm.set_clock(Clock(100, NOW, 0, 0, NOW))

    def make_mint(self, mint_key, initial=10_000_000):
        """Synthetic six-decimal token with a disposable explicit freeze owner.

        The real freeze/thaw instructions let servicing test an unavailable fee
        route without modifying token accounts or replacing the token program.
        """
        mint = mint_key.pubkey()
        create = create_account(CreateAccountParams(from_pubkey=self.payer.pubkey(), to_pubkey=mint,
            lamports=self.svm.minimum_balance_for_rent_exemption(82), space=82, owner=TOKEN))
        initialize = Instruction(TOKEN, bytes([20, 6]) + bytes(self.payer.pubkey())
            + bytes([1]) + bytes(self.payer.pubkey()), [M(mint, w=True)])
        source = self.ata(self.payer.pubkey(), mint)
        mint_to = Instruction(TOKEN, bytes([7]) + u64(initial),
            [M(mint, w=True), M(source, w=True), M(self.payer.pubkey(), True)])
        self.send("initialize synthetic SPL token and disposable freeze authority",
            [create, initialize, self.ata_ix(self.payer.pubkey(), mint), mint_to], [mint_key])
        return mint, source

    def transaction(self, instructions, signers=()):
        self.svm.expire_blockhash()
        config = TransactionConfig(priority_fee=0, compute_unit_limit=1_400_000,
            loaded_accounts_data_size_limit=64 * 1024**2)
        message = MessageV1.try_compile(self.payer.pubkey(), instructions, self.svm.latest_blockhash(), config)
        keys = {str(k.pubkey()): k for k in (self.payer, *signers)}
        tx = VersionedTransaction(message, list(keys.values()))
        assert bytes(tx)[0] == 0x81 and len(bytes(tx)) <= 4096
        assert all(tx.verify_with_results())
        return tx

    def account_states(self, keys):
        """Per account key: [lamports, owner, data length, first 8 data bytes] or None.
        Lets a record measure accounts a flow creates and the lamports they keep."""
        states = {}
        for key in keys:
            account = self.svm.get_account(key)
            states[str(key)] = None if account is None else [account.lamports, str(account.owner),
                len(account.data), bytes(account.data[:8]).hex()]
        return states

    def send(self, name, instructions, signers=(), fail=None, unchanged=(), transaction=None):
        tx = transaction or self.transaction(instructions, signers)
        assert isinstance(tx.message, MessageV1), "New financial native fixture requires v1"
        before = self.snapshot(unchanged)
        observed_before = self.snapshot(self.observe)
        ledger = getattr(self, "ledger", None)
        prior = ledger.before(self.svm, tx.message.account_keys) if ledger else None
        lamports_before = self.account_states(tx.message.account_keys)
        result = self.svm.send_transaction(tx)
        raw = json.loads(result.to_json())
        failed = isinstance(result, FailedTransactionMetadata)
        if ledger is not None and not failed:
            ledger.record(self.svm, name, raw, [str(k) for k in tx.message.account_keys], prior)
        row = {"name": name, "expected": "reject" if fail else "success", "passed": False,
            "transaction_base64": base64.b64encode(bytes(tx)).decode(),
            "wire_bytes": len(bytes(tx)), "version": 1,
            "config": json.loads(tx.message.config.to_json()),
            "account_keys": [str(k) for k in tx.message.account_keys],
            "signature_verified": all(tx.verify_with_results()), "result": raw,
            "instructions": [{"program_id": str(ix.program_id), "data_hex": bytes(ix.data).hex(),
                "ordered_metas": [{"index": i, "pubkey": str(m.pubkey),
                    "is_signer": m.is_signer, "is_writable": m.is_writable}
                    for i, m in enumerate(ix.accounts)]} for ix in instructions],
            "observed_before": observed_before, "observed_after": self.snapshot(self.observe),
            "rollback_accounts": [str(k) for k in unchanged],
            "account_lamports": {key: [lamports_before[key], state] for key, state in
                self.account_states(tx.message.account_keys).items()}}
        self.cases.append(row)
        if fail is None:
            assert not failed, (name, raw)
        else:
            assert failed, (name, "unexpected success")
            if fail != "any":
                assert str(fail) in json.dumps(raw), (name, fail, raw)
            assert self.snapshot(unchanged) == before, (name, "failed operation changed protected state")
        row["passed"] = True
        return result



def assert_core_refusal(row, error_code, *, anchor_error=None, token_transfers=()):
    """Check a direct Core refusal and its exact reached SPL transfer stage.

    This supplements the native harness's signed submission and rollback checks;
    it does not classify arbitrary transaction formats or infer financial intent.
    Each expected transfer supplies its prepared source, destination and amount.
    """
    row["passed"] = False
    assert row["expected"] == "reject" and row["signature_verified"], row["name"]
    assert len(row["instructions"]) == 1 and row["instructions"][0]["program_id"] == str(CORE)
    raw = row["result"]
    assert raw["err"] == {"InstructionError": [0, {"Custom": error_code}]}, (row["name"], raw["err"])
    logs = raw["meta"]["logs"]
    core_failure = f"Program {CORE} failed: custom program error: {error_code:#x}"
    assert logs[0] == f"Program {CORE} invoke [1]" and logs[-1] == core_failure
    failures = [line for line in logs if line.startswith("Program ") and " failed: " in line]
    token_failed = bool(token_transfers and token_transfers[-1]["outcome"] == "failed")
    expected_failures = ([f"Program {TOKEN} failed: custom program error: {error_code:#x}"]
        if token_failed else []) + [core_failure]
    assert failures == expected_failures, (row["name"], "wrong failing program", failures)
    if anchor_error is not None:
        marker = f"Error Code: {anchor_error}. Error Number: {error_code}."
        assert sum(marker in line for line in logs) == 1, (row["name"], marker)

    actual_stages = [line for line in logs if line.startswith(f"Program {TOKEN} ")
        and (" invoke [" in line or line.endswith(" success") or " failed: " in line)]
    expected_stages = []
    for transfer in token_transfers:
        assert transfer["outcome"] in ("success", "failed")
        expected_stages.append(f"Program {TOKEN} invoke [2]")
        expected_stages.append(f"Program {TOKEN} success" if transfer["outcome"] == "success"
            else f"Program {TOKEN} failed: custom program error: {error_code:#x}")
    assert actual_stages == expected_stages, (row["name"], "wrong transfer stage", actual_stages)

    actual_transfers = []
    keys = row["account_keys"]
    for group in raw["meta"]["inner_instructions"]:
        for inner in group:
            instruction = inner["instruction"]
            if keys[instruction["programIdIndex"]] != str(TOKEN):
                continue
            assert inner["stackHeight"] == 2
            # Solders serializes short vectors as [length-prefix, elements...].
            data, accounts = instruction["data"], instruction["accounts"]
            assert data[0] == [len(data)-1] and accounts[0] == [len(accounts)-1]
            actual_transfers.append((bytes(data[1:]), [keys[i] for i in accounts[1:]]))
    expected_transfers = [(bytes([12]) + u64(t["amount"]) + bytes([6]),
        [str(t[field]) for field in ("source", "mint", "destination", "authority")])
        for t in token_transfers]
    assert actual_transfers == expected_transfers, (row["name"], "wrong transfer instruction", actual_transfers)
    before, after = row["observed_before"], row["observed_after"]
    assert set(row["rollback_accounts"]) == set(before) == set(after)
    assert after == before, (row["name"], "refusal changed protected state")
    row["refusal"] = dict(instruction_index=0, error_code=error_code,
        error_program=str(TOKEN if token_failed else CORE), anchor_error=anchor_error,
        token_transfers=[{k: str(v) if isinstance(v, Pubkey) else v for k, v in t.items()}
            for t in token_transfers])
    row["passed"] = True


def verified_artifacts(source_root=ROOT):
    """Select an exact source/artifact pair, including a pinned migration base."""
    source_root = Path(source_root)
    output = source_root / ".local/anchor"
    build = json.loads((output / "build-receipt.json").read_text())
    idl = json.loads((output / "idl-receipt.json").read_text())
    assert build["status"] == idl["status"] == "passed"
    assert build["inputs"] == idl["inputs"], "Programs and generated IDLs have different source"
    for path, checksum in build["inputs"].items():
        assert digest(source_root / path) == checksum, (path, "source changed since build")
    for record in (build, idl):
        for artifact in record["artifacts"].values():
            assert digest(artifact["path"]) == artifact["sha256"]
    return build, idl


def load_programs(harness, source_root=ROOT):
    source_root = Path(source_root)
    build, idl = verified_artifacts(source_root)
    idls = {name: Idl(source_root / ".local/anchor/idl" / (name + ".json")) for name in PROGRAMS}
    for name, program in PROGRAMS.items():
        assert idls[name].program == program
        harness.load(program, build["artifacts"][name + ".so"]["path"])
    swig = ROOT / "foundation/swig/runtime/artifacts/swig-retained.so"
    assert digest(swig) == SWIG_SHA256
    harness.load(SWIG, swig)
    harness.ledger = Change5Ledger(idls["claims_core"])
    return idls, build, idl


def compact_sign(config, wallet, inner):
    metas = [M(config, w=True), M(wallet, w=True), M(SYSVAR_INSTRUCTIONS)]
    indexes = {str(m.pubkey): i for i, m in enumerate(metas)}
    program_index = len(metas)
    indexes[str(inner.program_id)] = program_index
    metas.append(M(inner.program_id))
    selected = []
    for meta in inner.accounts:
        signer = meta.is_signer and meta.pubkey != wallet
        index = indexes.get(str(meta.pubkey))
        if index is None:
            index = len(metas)
            indexes[str(meta.pubkey)] = index
            metas.append(M(meta.pubkey, signer, meta.is_writable))
        else:
            old = metas[index]
            metas[index] = M(old.pubkey, old.is_signer or signer, old.is_writable or meta.is_writable)
        selected.append(index)
    assert len(metas) <= 256 and len(selected) <= 255 and len(inner.data) <= 65535
    compact = bytes([1, program_index, len(selected)]) + bytes(selected) + struct.pack("<H", len(inner.data)) + bytes(inner.data)
    return Instruction(SWIG, struct.pack("<HHI", 11, len(compact), 0) + compact + bytes([2]), metas)


def canonical_instruction(instruction, envelope, fee_payer):
    flags = {str(fee_payer): [True, True]}
    for ix in envelope:
        for meta in ix.accounts:
            old = flags.setdefault(str(meta.pubkey), [False, False])
            old[0] |= meta.is_signer
            old[1] |= meta.is_writable
    raw = struct.pack("<H", len(instruction.accounts))
    for meta in instruction.accounts:
        signer, writable = flags[str(meta.pubkey)]
        raw += bytes([int(signer) | int(writable) << 1]) + bytes(meta.pubkey)
    return raw + bytes(instruction.program_id) + struct.pack("<H", len(instruction.data)) + bytes(instruction.data)


def check_receipt(idl, svm, address, ledger=None):
    """Change 5: no receipt account. The operation's event, replayed by the
    fixture's ledger (book effects hashed independently), stands in for it."""
    assert svm.get_account(address) is None, "Change 5 writes no receipt account"
    assert ledger is not None, "check_receipt needs the fixture's event ledger"
    return ledger.receipt(address)


TAB_DISCRIMINATOR = hashlib.sha256(b"account:FundedClaim").digest()[:8]
BOOK_DISCRIMINATOR = hashlib.sha256(b"account:FinanceBook").digest()[:8]
TAB_EVENTS = {"TabCommitted", "RunEarned", "ReportAdmitted", "ClaimAdmitted", "BillFinalized", "Collected",
    "UnusedReleased", "Repaid", "RunAssigned", "FeeCredited", "RunCorrected", "InterestRefunded",
    "RepaymentRecordClosed", "RunClosed", "TabClosed", "HoldSet", "HoldReleased"}


def inner_instructions(raw, account_keys):
    """(program id, data bytes) of every inner instruction of a successful transaction."""
    result = []
    meta = raw.get("meta", raw)
    for group in meta.get("inner_instructions") or []:
        for inner in group:
            instruction = inner["instruction"]
            data = instruction["data"]
            # Solders writes a short vector as [compact-u16 length bytes, elements...].
            length, shift = 0, 0
            for byte in data[0]:
                length |= (byte & 0x7f) << shift
                shift += 7
            assert length == len(data) - 1
            result.append((account_keys[instruction["programIdIndex"]], bytes(data[1:])))
    return result


class Change5Ledger:
    """Independent Python replay of every ClaimsCore event a fixture produces.

    After each successful transaction it decodes ClaimsCore's self-CPI events and
    checks, against the accounts the programs wrote:
    - each Tab's fingerprint and step count, replayed from h0 over its events;
    - each financial book's sequence, head and positions, replayed from the
      step's changes with the origin-bound effect hash;
    - invariant I1: no transaction raises any Tab's `remaining`.
    It also indexes each operation's detail under its pre-Change-5 receipt key,
    so fixtures read history from events where they once read receipts.
    """

    def __init__(self, core_idl):
        self.idl = core_idl
        self.tabs = {}          # tab -> {"steps", "fingerprint"}
        self.books = {}         # book -> {"sequence", "head", "positions"}
        self.views = {}         # receipt key -> view
        self.events = []        # (case name, event name, value)
        self.counts = {"transactions": 0, "events": 0, "tab_checks": 0, "book_checks": 0,
            "remaining_checks": 0, "closed_tabs": 0}

    def state(self, svm, address):
        account = svm.get_account(address)
        if account is None or account.owner != CORE or len(account.data) < 8:
            return None
        data = bytes(account.data)
        if data[:8] == TAB_DISCRIMINATOR:
            return "tab", self.idl.decode({"defined": {"name": "FundedClaim"}}, data, 8)[0]
        if data[:8] == BOOK_DISCRIMINATOR:
            return "book", self.idl.decode({"defined": {"name": "FinanceBook"}}, data, 8)[0]
        return None

    def before(self, svm, keys):
        return {str(k): self.state(svm, k) for k in keys}

    def positions_bytes(self, positions):
        return self.idl.encode({"defined": {"name": "FinancialPositions"}}, positions)

    def apply_books(self, origin, mint, books, changes, prior, view):
        for step in books:
            principal = step["principal"]
            book = pda(CORE, b"financial-book", principal, mint)
            if str(book) not in self.books:
                assert str(book) in prior, ("book not in transaction", str(book))
                state = prior[str(book)]
                if state is None:
                    # A book created inside this transaction (stock custody setup)
                    # starts empty: sequence 0, zero head, zero positions.
                    data = {"sequence": 0, "head": bytes(32), "positions": {
                        field["name"]: 0 for field in self.idl.types["FinancialPositions"]["fields"]}}
                else:
                    assert state[0] == "book", ("book not in transaction", str(book))
                    data = state[1]["data"]
                self.books[str(book)] = {"sequence": data["sequence"], "head": data["head"],
                    "positions": dict(data["positions"])}
            mirror = self.books[str(book)]
            assert step["sequence"] == mirror["sequence"] + 1, ("book sequence", str(book))
            before = dict(mirror["positions"])
            after = dict(before)
            names = list(before.keys())
            for change in changes:
                if change["principal"] != principal:
                    continue
                field = names[change["field"]]
                after[field] = after[field] + change["amount"] if change["increase"] else after[field] - change["amount"]
                assert 0 <= after[field] < 2**64, ("book amount", field)
            values = (bytes(origin) + bytes(mint) + bytes(book) + bytes(principal) + u64(step["sequence"])
                + bytes(mirror["head"]) + self.positions_bytes(before) + self.positions_bytes(after))
            digest_ = hashlib.sha256(b"DEXTER:FINANCE-BOOK-EFFECT:2" + bytes(CORE) + values).digest()
            if view is not None:
                view["effects"].append(dict(book=book, principal=principal, sequence=step["sequence"],
                    previous_hash=mirror["head"], before=before, after=after, hash=digest_))
            mirror.update(sequence=step["sequence"], head=digest_, positions=after)

    def view(self, detail, origin):
        view = dict(detail)
        view.update(version=1, origin=origin, effects=[])
        self.views[str(receipt_key(detail["principal"], detail["operation_id"]))] = view
        return view

    def resume_tab(self, tab, prior):
        """A Tab step on a Tab whose commit this ledger did not see. In-process
        suites see every commit, so this is an error; a ledger that joins a run
        part-way (a resumed JSON-RPC run) starts the Tab's mirror from `prior`."""
        raise KeyError(("Tab step before its commit", tab))

    def record(self, svm, name, raw, account_keys, prior, *, instructions=None):
        """`instructions`: the transaction's inner (program id, data) pairs, when
        they come from somewhere other than a LiteSVM result (JSON-RPC)."""
        self.counts["transactions"] += 1
        touched_tabs = set()
        for program, data in (inner_instructions(raw, account_keys) if instructions is None else instructions):
            if program != str(CORE):
                continue
            decoded = self.idl.decode_event(data)
            if decoded is None:
                continue
            event, value, body = decoded
            self.counts["events"] += 1
            self.events.append((name, event, value))
            if event in TAB_EVENTS:
                header = value["header"]
                tab = str(header["tab"])
                if event == "TabCommitted":
                    assert tab not in self.tabs, ("tab committed twice", tab)
                    h0 = hashlib.sha256(b"DEXTER:TAB:1" + bytes(header["tab"]) + bytes(value["detail"]["operation_id"])
                        + u64(value["slot"])).digest()
                    self.tabs[tab] = {"steps": 0, "fingerprint": h0}
                if tab not in self.tabs:
                    self.tabs[tab] = self.resume_tab(tab, prior)
                track = self.tabs[tab]
                if event == "TabClosed":
                    assert value["prior_fingerprint"] == track["fingerprint"] and value["steps"] == track["steps"], \
                        ("closed tab does not end its replayed history", tab)
                assert header["step"] == track["steps"] + 1, ("step number", tab, event)
                track["steps"] += 1
                track["fingerprint"] = hashlib.sha256(track["fingerprint"] + body).digest()
                if event == "TabClosed":
                    track["closed"] = True
                    self.counts["closed_tabs"] += 1
                touched_tabs.add(tab)
            if event in ("TabCommitted", "RunEarned", "Collected", "UnusedReleased", "Repaid", "RunAssigned",
                    "FeeCredited", "RunCorrected", "InterestRefunded"):
                detail = value["detail"]
                view = self.view(detail, value["header"]["step_id"])
                self.apply_books(value["header"]["step_id"], detail["mint"], value["books"], value["changes"], prior, view)
            elif event == "BillFinalized":
                origin = value["header"]["step_id"]
                if value["earned_books"]:
                    view = self.view(value["earned"], origin)
                    self.apply_books(origin, value["earned"]["mint"], value["earned_books"], value["earned_changes"], prior, view)
                if value["release_books"]:
                    view = self.view(value["release"], origin)
                    self.apply_books(origin, value["release"]["mint"], value["release_books"], value["release_changes"], prior, view)
            elif event in ("RecordOperation", "TokenOperation"):
                detail = value["detail"]
                view = self.view(detail, value["operation"])
                if event == "TokenOperation":
                    view["transfer"] = value["transfer"]
                if value["books"]:
                    self.apply_books(value["operation"], detail["mint"], value["books"], value["changes"], prior, view)
            elif event == "WalletSpent":
                view = self.view(value["input_detail"], value["input_origin"])
                view["result"] = value
                self.apply_books(value["input_origin"], value["request"]["input_mint"], value["input_books"],
                    value["input_changes"], prior, view)
                if value["output_books"]:
                    # The output leg has no detail of its own in the event; index its
                    # book effects under its leg key as well.
                    output = self.view(dict(principal=value["request"]["principal"],
                        operation_id=value["output_origin"], mint=value["request"]["output_mint"]),
                        value["output_origin"])
                    output["result"] = value
                    self.apply_books(value["output_origin"], value["request"]["output_mint"], value["output_books"],
                        value["output_changes"], prior, output)
        # Every replayed Tab and book equals the account the programs wrote.
        for tab in touched_tabs:
            state = self.state(svm, Pubkey.from_string(tab))
            if self.tabs[tab].get("closed"):
                assert state is None, ("closed tab still open", tab)
                continue
            assert state is not None and state[0] == "tab"
            value = state[1]
            assert value["steps"] == self.tabs[tab]["steps"] and value["fingerprint"] == self.tabs[tab]["fingerprint"], \
                ("tab fingerprint does not replay from its events", tab, name)
            self.counts["tab_checks"] += 1
        for book, mirror in self.books.items():
            if book not in prior:
                continue
            state = self.state(svm, Pubkey.from_string(book))
            assert state is not None
            data = state[1]["data"]
            assert (data["sequence"], data["head"], data["positions"]) == (mirror["sequence"], mirror["head"], mirror["positions"]), \
                ("book does not replay from events", book, name)
            self.counts["book_checks"] += 1
        # I1: no transaction raises a Tab's remaining.
        for key, state in prior.items():
            if state is not None and state[0] == "tab":
                after = self.state(svm, Pubkey.from_string(key))
                if after is not None:
                    assert after[1]["remaining"] <= state[1]["remaining"], ("remaining increased", key, name)
                    self.counts["remaining_checks"] += 1

    def receipt(self, address):
        """The event view indexed under a pre-Change-5 receipt key."""
        return self.views[str(address)]

    def sync_unseen_books(self, svm):
        """Books changed outside observed events (none expected) are not silently adopted."""
        return self.books
