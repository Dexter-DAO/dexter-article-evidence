#!/usr/bin/env python3
"""Native-v1 authenticated billing and independent collection qualification.

Uses generated current IDLs and compiled Registry/Core/Pool/Swig artifacts.
No account state, token balance, signature result or program processor is patched.
The source keys and provider facts are synthetic; this is not provider qualification.
"""
from __future__ import annotations

import copy
import hashlib
import struct
from contextlib import contextmanager
from fractions import Fraction

from financing_fixture import *
from svm_common import ED25519, ed25519_ix
from tab_closes import lamports, close_tab_instruction, close_settled_order, before_close, verify_close, tab_from_events, unobserve_payers

ZERO = bytes(32)
# Anchor framework errors a refusal may name; they are not in a program's IDL.
ANCHOR_FRAMEWORK_ERRORS = {"AccountNotInitialized": 3012}
MAX_U64 = (1 << 64) - 1
BILLING_NAMESPACE = hashlib.sha256(b"DEXTER:EVIDENCE-BILLING-NAMESPACE:1").digest()
BILLING_SETTLEMENT_UNIT = hashlib.sha256(b"DEXTER:EVIDENCE-BILLING-FINANCIAL-ATOMS:1").digest()
POLICY_DOMAIN = b"DEXTER:BILLING-POLICY:1"
REPORT_DOMAIN = b"DEXTER:BILLING-SOURCE-REPORT:1"
CLAIM_DOMAIN = b"DEXTER:BILLING-SELLER-CLAIM:1"


def fixed32(value):
    value = bytes(value)
    assert len(value) == 32
    return value


def u64s(values):
    assert len(values) == 8
    return struct.pack("<8Q", *values)


def policy_bytes(policy):
    """Independent fixed-width Borsh encoding, without a discriminator."""
    raw = bytes([policy["schema_version"]]) + bytes(policy["source"])
    raw += b"".join(fixed32(policy[field])
        for field in ("source_identity", "work_id", "request_hash"))
    raw += struct.pack("<qqqB", policy["work_until"], policy["evidence_deadline"],
        policy["claim_deadline"], policy["metric_count"])
    assert len(policy["metric_ids"]) == 8
    raw += b"".join(fixed32(metric) for metric in policy["metric_ids"])
    raw += b"".join(u64s(policy[field])
        for field in ("price_numerators", "price_denominators", "max_units"))
    assert len(raw) == 602
    return raw


def report_bytes(report):
    raw = fixed32(report["record_id"]) + fixed32(report["request_hash"])
    raw += struct.pack("<qq", report["started_at"], report["completed_at"])
    raw += u64s(report["units"]) + fixed32(report["result_hash"])
    raw += bytes([report["finality"], report["outcome"]])
    assert len(raw) == 178
    return raw


def seller_claim_bytes(claim):
    raw = fixed32(claim["claim_id"]) + u64(claim["amount"])
    assert len(raw) == 40
    return raw


def phase_digest(label, domain, bill, claim, body, policy_hash=None):
    raw = label + fixed32(domain) + bytes(CORE) + bytes(bill) + bytes(claim)
    if policy_hash is not None:
        raw += fixed32(policy_hash)
    return hashlib.sha256(raw + body).digest()


def supported_amount(policy, units):
    """Independent exact-rational oracle, with one ceiling per component."""
    assert len(units) == 8
    result = 0
    for index in range(policy["metric_count"]):
        amount = Fraction(units[index] * policy["price_numerators"][index],
            policy["price_denominators"][index])
        result += -(-amount.numerator // amount.denominator)
    return result


def encoding_vectors():
    policy = dict(schema_version=1, source=Pubkey.from_bytes(bytes([2]) * 32),
        source_identity=bytes([5]) * 32, work_id=bytes([6]) * 32,
        request_hash=bytes([7]) * 32, work_until=200, evidence_deadline=300,
        claim_deadline=350, metric_count=3,
        metric_ids=[bytes([n]) * 32 for n in (11, 12, 13)] + [ZERO] * 5,
        price_numerators=[1, 3, 0] + [0] * 5,
        price_denominators=[3, 2, 1] + [0] * 5,
        max_units=[10, 100, 5] + [0] * 5)
    domain, bill, claim = bytes([1]) * 32, Pubkey.from_bytes(bytes([3]) * 32), Pubkey.from_bytes(bytes([4]) * 32)
    policy_hash = phase_digest(POLICY_DOMAIN, domain, bill, claim, policy_bytes(policy))
    assert policy_hash.hex() == "f04e772ed07571e8c18cc73f73671faeab26824dbfd628d0bc5df2dbb1afd88b"
    report = dict(record_id=bytes([21]) * 32, request_hash=bytes([7]) * 32,
        started_at=110, completed_at=180, units=[2, 3, 4] + [0] * 5,
        result_hash=bytes([22]) * 32, finality=1, outcome=1)
    digest = phase_digest(REPORT_DOMAIN, domain, bill, claim, report_bytes(report), policy_hash)
    assert digest.hex() == "2afc1604790fc991369fb4df0c9034cf8b8784cb10c4e91e5edf084fa8d5039c"
    monetary_claim = dict(claim_id=bytes([23]) * 32, amount=5)
    digest = phase_digest(CLAIM_DOMAIN, domain, bill, claim, seller_claim_bytes(monetary_claim), policy_hash)
    assert digest.hex() == "a5d60559955856d4d3f02e5060e12d4125a4fce68108cdd69c95d2e168aba5ae"
    assert supported_amount(policy, report["units"]) == 6
    assert BILLING_NAMESPACE.hex() == "0479fa9178e8bf9b6c5aec0066dbd3c587d1e59c644338664ecf93f7e866f18a"
    assert BILLING_SETTLEMENT_UNIT.hex() == "219f8a2981fceeb9c6765d7c0a6e5e2661bae89e8303576acdd1cc3660c77860"


class EvidenceBillingFixture(FinancingFixture):
    def __init__(self):
        super().__init__()
        self.meter = key(71)
        self.other_meter = key(72)
        self.submitter = key(73)
        self.finalizer = key(74)
        self.collector = key(75)
        self.replacement_collector = key(76)
        for payer in (self.submitter, self.finalizer, self.collector, self.replacement_collector):
            self.h.svm.airdrop(payer.pubkey(), 100_000_000_000)
        for name in ("accept_evidence_financed_tab", "submit_bill_evidence",
                "submit_bill_claim", "finalize_evidence_bill"):
            assert name in self.core.instructions, ("Current billing IDL required", name)
        for name in ("BillingPolicy", "SourceReport", "SellerClaim"):
            assert name in self.core.types, ("Current billing type required", name)

    @contextmanager
    def fee_payer(self, payer):
        original = self.h.payer
        self.h.payer = payer
        try:
            yield
        finally:
            self.h.payer = original

    def at(self, seconds):
        assert NOW + seconds >= self.now, "Test clock must not go backwards"
        self.now = NOW + seconds
        self.h.svm.set_clock(Clock(100 + seconds, NOW, 0, 0, self.now))

    def bill_state(self, tab):
        account = self.h.svm.get_account(tab["bill"])
        assert account is not None and account.owner == CORE and not account.executable
        assert account.data[:8] == bytes(self.core.accounts["EvidenceBill"]["discriminator"])
        state, used = self.core.decode({"defined": {"name": "EvidenceBill"}}, account.data, 8)
        # The accepted account allocates space for both optional final records.
        # Empty option capacity must be zero; it is not a second wire format.
        assert not any(account.data[used:]), "Noncanonical EvidenceBill trailing allocation"
        # Change 5: a bill lives under its Tab, so neither it nor its
        # DeliveryRules case is ever reused (spec section 3.9).
        expected, bump = Pubkey.find_program_address([b"evidence-bill", bytes(tab["claim"])], CORE)
        assert expected == tab["bill"] and state["bump"] == bump and state["version"] == 1
        assert state["financial_claim"] == tab["claim"] and state["principal"] == self.company
        return state

    def policy(self, name, *, rates=((3, 1, 4_000),), overrides=None):
        assert 1 <= len(rates) <= 8
        count = len(rates)
        policy = dict(schema_version=1, source=self.meter.pubkey(),
            source_identity=ident("synthetic-source-control-disclosure"),
            work_id=ident("evidence-work-" + name), request_hash=ident("request-" + name),
            work_until=NOW + 20, evidence_deadline=NOW + 40, claim_deadline=NOW + 45,
            metric_count=count, metric_ids=[ident("metric-" + str(i)) for i in range(count)] + [ZERO] * (8-count),
            price_numerators=[rate[0] for rate in rates] + [0] * (8-count),
            price_denominators=[rate[1] for rate in rates] + [0] * (8-count),
            max_units=[rate[2] for rate in rates] + [0] * (8-count))
        if overrides:
            policy.update(copy.deepcopy(overrides))
        self.h.check("policy canonical bytes match generated IDL",
            self.core.encode({"defined": {"name": "BillingPolicy"}}, policy), policy_bytes(policy))
        return policy

    def evidence_tab(self, name, *, cap=2_000, maximum_interest=0,
            rates=((3, 1, 4_000),), policy_overrides=None, mandate=None):
        # Change 5: the Tab, its hold, bill and run all derive from the mandate
        # and its order number, so a caller's mandate is fixed here.
        # Passed only when given, so a subclass's acceptance default still applies.
        tab = self.acceptance(name, cap=cap, maximum_interest=maximum_interest, fees=False,
            **({} if mandate is None else dict(mandate=mandate)))
        policy = self.policy(name, rates=rates, overrides=policy_overrides)
        bill = bill_address(tab["claim"])
        policy_hash = phase_digest(POLICY_DOMAIN, self.domain, bill, tab["claim"], policy_bytes(policy))
        tab.update(bill=bill, billing_policy=policy, policy_hash=policy_hash,
            namespace=BILLING_NAMESPACE, service_unit=BILLING_SETTLEMENT_UNIT,
            unit_price=1, external_contract_hash=policy_hash)
        tab["terms"].update(expires_at=policy["work_until"],
            external_terms_hash=hashlib.sha256(b"DEXTER:COMPLETED-RUN-POLICY:1"
                + BILLING_NAMESPACE + BILLING_SETTLEMENT_UNIT + u64(1) + policy_hash).digest())
        # Keep the original instruction's full args for direct legacy-bypass tests.
        tab["args"].update(namespace=BILLING_NAMESPACE, service_unit=BILLING_SETTLEMENT_UNIT,
            unit_price=1, external_contract_hash=policy_hash)
        tab["evidence_args"] = {field: tab["args"][field] for field in (
            "request_id", "terms", "maximum_interest", "seller_fee_terms", "assignment_policy_hash")}
        tab["evidence_args"]["policy"] = policy
        tab["evidence_accounts"] = {**tab["accounts"], "bill": bill}
        run_id = policy["work_id"]
        operation_id = hashlib.sha256(b"DEXTER:COMPLETED-RUN-OPERATION:1"
            + bytes(tab["supplier_principal"]) + BILLING_NAMESPACE + run_id).digest()
        payment_id = hashlib.sha256(b"DEXTER:BILL-PAYMENT:1" + bytes(CORE) + bytes(bill)).digest()
        release_id = hashlib.sha256(b"DEXTER:BILL-RELEASE:1" + bytes(CORE) + bytes(bill)).digest()
        # Change 5: the run lives under the Tab; no payment alias, Registry
        # operation record or receipt account exists. The earn and release
        # events are read under their former receipt keys.
        tab["settlement"] = dict(
            run=run_address(tab["claim"], run_id),
            operation_id=operation_id, payment_id=payment_id,
            earn_receipt=self.receipt(self.company, operation_id),
            release_id=release_id, release_receipt=self.receipt(self.company, release_id))
        self.observe(bill, tab["settlement"]["run"])
        return tab

    def accepted_terms_digest(self, tab):
        """The Registry hold's digest of the authorized terms: the accepted terms
        with the cap raised by the order's maximum interest."""
        terms = dict(tab["terms"], cap=tab["terms"]["cap"] + tab["args"]["maximum_interest"])
        return hashlib.sha256(b"DEXTER:TAB:1" + bytes(CORE) + bytes(REGISTRY)
            + self.core.encode({"defined": {"name": "TabTerms"}}, terms)).digest()

    def admission_event(self, tab, kind):
        """The bill's latest ReportAdmitted or ClaimAdmitted event."""
        events = [value for _, event, value in self.h.ledger.events if event == kind and value["bill"] == tab["bill"]]
        assert events, (kind, "no admission event for this bill")
        return events[-1]

    def check_admission_authority(self, tab, kind, label, *, signer, generation=0, authorization=ZERO):
        """An admission event's authority: an ordinary order's record carries the
        accepted key with zero generation and authorization; a recoverable order's
        carries the principal's current owner, its generation and the canonical
        authorization digest it stored on the binding."""
        event = self.admission_event(tab, kind)
        self.h.check(label + ": the admission event names its signer, generation and authorization",
            (event["signer"], event["authority_generation"], event["authorization"]), (signer, generation, authorization))
        return event

    def finalized_event(self, tab):
        """The bill's BillFinalized event (each bill finalizes once)."""
        events = [value for _, event, value in self.h.ledger.events
            if event == "BillFinalized" and value["bill"] == tab["bill"]]
        assert len(events) == 1, ("one BillFinalized event per bill", len(events))
        return events[0]

    def require_refusal(self, label, instructions, error_name, signers=(), *, program="claims_core", index=None):
        instructions = list(instructions) if isinstance(instructions, (tuple, list)) else [instructions]
        code = next(error["code"] for error in self.idls[program].value["errors"] if error["name"] == error_name)
        self.send(label, instructions, signers, reject=True, error=error_name)
        row = self.h.cases[-1]
        index = len(instructions)-1 if index is None else index
        assert row["result"]["err"] == {"InstructionError": [index, {"Custom": code}]}, (label, row["result"])
        logs = row["result"]["meta"]["logs"]
        assert any(f"Error Code: {error_name}. Error Number: {code}." in line for line in logs)
        assert f"Program {self.idls[program].program} failed: custom program error: {code:#x}" in logs
        assert logs[-1] == f"Program {instructions[index].program_id} failed: custom program error: {code:#x}"
        row["refusal"] = dict(instruction_index=index, error_code=code, anchor_error=error_name,
            error_program=str(self.idls[program].program))
        return row

    def accept_evidence(self, tab, *, error=None, label=None):
        instruction = self.ix("claims_core", "accept_evidence_financed_tab", tab["evidence_accounts"],
            remaining=self.remaining(["company", "issuer", "supplier", tab["financier"]]),
            **tab["evidence_args"])
        if error:
            self.require_refusal(label or "refuse unsupported accepted billing policy", instruction, error, tab["signers"])
        else:
            self.send(label or "accept bounded authenticated work " + tab["name"], instruction,
                tab["signers"], receipt=tab["receipt"])
            claim = self.state("FundedClaim", tab["claim"])
            self.h.check("conditional admission creates no bill", claim["payable"], 0)
            self.h.check("conditional admission creates no buyer principal", claim["debt"], 0)
            self.h.check("conditional cap remains unearned", claim["remaining"], tab["terms"]["cap"])
            bill = self.bill_state(tab)
            self.h.check("native bill retains exact accepted policy", bill["policy"], tab["billing_policy"])
            self.h.check("native bill policy digest matches independent encoding", bill["policy_hash"], tab["policy_hash"])
            self.h.check("native bill records actual admission Clock", bill["admitted_at"], self.now)
            self.h.check("native bill retains accepted claimant", bill["supplier_claimant"], tab["terms"]["supplier"])
            # Change 5: the bill keeps no receipt link (spec section 3.8); the
            # commit's event, under the former receipt key, names this Tab.
            self.h.check("commit event names the accepted evidence Tab", self.view(tab["receipt"])["claim"], tab["claim"])
            self.h.check("native bill records the commit's rent payer", bill["deposit_payer"], self.h.payer.pubkey())
            self.h.check("native bill binds actual accepted financing terms", bill["acceptance_digest"], claim["acceptance_hash"])
        return instruction

    def report(self, tab, *, units=(300,), overrides=None):
        assert len(units) <= 8
        result = dict(record_id=ident("source-record-" + tab["name"]),
            request_hash=tab["billing_policy"]["request_hash"], started_at=NOW,
            completed_at=NOW, units=list(units) + [0] * (8-len(units)),
            result_hash=ident("retained-result-" + tab["name"]), finality=1, outcome=1)
        if overrides:
            result.update(copy.deepcopy(overrides))
        self.h.check("source record canonical bytes match generated IDL",
            self.core.encode({"defined": {"name": "SourceReport"}}, result), report_bytes(result))
        return result

    def monetary_claim(self, tab, amount=1_400, *, overrides=None):
        claim = dict(claim_id=ident("supplier-claim-" + tab["name"]), amount=amount)
        if overrides:
            claim.update(copy.deepcopy(overrides))
        self.h.check("seller claim canonical bytes match generated IDL",
            self.core.encode({"defined": {"name": "SellerClaim"}}, claim), seller_claim_bytes(claim))
        return claim

    def financial_snapshot(self, tab):
        financier = self.parties[tab["financier"]]
        # Change 5 (spec section 10 item 16): admitting a report or a seller
        # claim is a Tab step. It advances the Tab's step count and fingerprint
        # (not its money steps) and changes nothing else on the Tab.
        claim = dict(self.state("FundedClaim", tab["claim"]))
        step_book = {field: claim.pop(field) for field in ("steps", "fingerprint")}
        return dict(tab=claim, accounts=self.h.snapshot([tab["reservation"], self.budget, tab["line"],
            tab["facility"], financier["custody"], financier["custody_token"]])), step_book

    def check_admission_step(self, label, before, after, replay):
        """A first admission is one Tab step; an exact replay of an admitted
        record is a no-op and records no step."""
        (_, prior), (_, current) = before, after
        self.h.check(label + (" replay records no Tab step" if replay else " is one Tab step"),
            current["steps"], prior["steps"] + (0 if replay else 1))
        self.h.check(label + (" replay keeps the Tab's fingerprint" if replay else " changes the Tab's fingerprint"),
            current["fingerprint"] != prior["fingerprint"], not replay)

    def only_fee_payer_signed(self, label, payer):
        row = self.h.cases[-1]
        tx = VersionedTransaction.from_bytes(base64.b64decode(row["transaction_base64"]))
        self.h.check(label + " has only the independent transaction payer signature", len(tx.signatures), 1)
        self.h.check(label + " exact transaction payer", row["account_keys"][0], str(payer.pubkey()))

    def submit_report(self, tab, report, *, payer=None, source=None, digest_override=None,
            signature_ix_index=0, proof=None, error=None, label=None):
        payer, source = payer or self.submitter, source or self.meter
        message = phase_digest(REPORT_DOMAIN, self.domain, tab["bill"], tab["claim"],
            report_bytes(report), tab["policy_hash"])
        proof = proof or ed25519_ix(source, digest_override or message)
        before = self.financial_snapshot(tab)
        prior_bill = self.bill_state(tab)
        with self.fee_payer(payer):
            instruction = self.ix("claims_core", "submit_bill_evidence",
                dict(bill=tab["bill"], claim=tab["claim"], instructions=SYSVAR_INSTRUCTIONS),
                report=report, signature_ix_index=signature_ix_index)
            bundle = [proof, instruction]
            if error:
                self.require_refusal(label or "refuse invalid final source evidence", bundle, error)
            else:
                self.send(label or "independent holder submits final source evidence", bundle)
                self.only_fee_payer_signed("source evidence admission", payer)
                after = self.financial_snapshot(tab)
                self.h.check("source evidence does not itself invent debt or transfer tokens",
                    after[0], before[0])
                self.check_admission_step("source evidence admission", before, after, prior_bill["source_report"] is not None)
                bill = self.bill_state(tab)
                self.h.check("native bill retains exact final facts", bill["source_report"], report)
                self.h.check("native bill authenticates exact source digest", bill["source_digest"], message)
                if prior_bill["source_report"] is None:
                    self.check_admission_authority(tab, "ReportAdmitted", "source evidence admission",
                        signer=tab["billing_policy"]["source"])
                self.h.check("native bill retains actual evidence admission time", bill["evidence_admitted_at"],
                    prior_bill["evidence_admitted_at"] if prior_bill["source_report"] is not None else self.now)
                self.h.check("native amount matches independent rational arithmetic", bill["supported_amount"],
                    supported_amount(tab["billing_policy"], report["units"]))
        return bundle

    def submit_claim(self, tab, seller_claim, *, payer=None, source=None, digest_override=None,
            signature_ix_index=0, proof=None, error=None, label=None):
        payer = payer or self.submitter
        source = source or self.parties["supplier"]["owner"]
        message = phase_digest(CLAIM_DOMAIN, self.domain, tab["bill"], tab["claim"],
            seller_claim_bytes(seller_claim), tab["policy_hash"])
        proof = proof or ed25519_ix(source, digest_override or message)
        before = self.financial_snapshot(tab)
        prior_bill = self.bill_state(tab)
        with self.fee_payer(payer):
            instruction = self.ix("claims_core", "submit_bill_claim",
                dict(bill=tab["bill"], claim=tab["claim"], supplier_principal=tab["supplier_principal"], instructions=SYSVAR_INSTRUCTIONS),
                seller_claim=seller_claim, signature_ix_index=signature_ix_index)
            bundle = [proof, instruction]
            if error:
                self.require_refusal(label or "refuse invalid supplier monetary claim", bundle, error)
            else:
                self.send(label or "independent holder submits supplier final claim", bundle)
                self.only_fee_payer_signed("seller claim admission", payer)
                after = self.financial_snapshot(tab)
                self.h.check("supplier claim without deterministic finalization changes no finances",
                    after[0], before[0])
                self.check_admission_step("seller claim admission", before, after, prior_bill["seller_claim"] is not None)
                bill = self.bill_state(tab)
                self.h.check("native bill retains exact seller claim", bill["seller_claim"], seller_claim)
                self.h.check("native bill authenticates exact claimant digest", bill["seller_digest"], message)
                if prior_bill["seller_claim"] is None:
                    self.check_admission_authority(tab, "ClaimAdmitted", "seller claim admission",
                        signer=bill["supplier_claimant"])
                self.h.check("native bill retains actual claim admission time", bill["claim_admitted_at"],
                    prior_bill["claim_admitted_at"] if prior_bill["seller_claim"] is not None else self.now)
        return bundle

    def finalization(self, tab, *, expected_revision=None, outage=False, missing_books=False):
        financier, data = self.parties[tab["financier"]], tab["settlement"]
        accounts = dict(bill=tab["bill"], principal=self.company, budget=self.budget,
            reservation=tab["reservation"], line=tab["line"],
            claim=tab["claim"], facility=tab["facility"], custody=financier["custody"],
            custody_token=financier["custody_token"], run=data["run"])
        args = dict(expected_steps=self.steps(tab["claim"])
            if expected_revision is None else expected_revision, service_without_pool=outage)
        remaining = self.remaining(["company", "issuer", "supplier", tab["financier"]], outage)
        if missing_books:
            remaining = remaining[:-1] if outage else remaining[:-2]
        instruction = self.ix("claims_core", "finalize_evidence_bill", accounts, remaining=remaining, **args)
        return dict(instruction=instruction, accounts=accounts, args=args, remaining=remaining)

    def record_finalization_receipts(self, tab):
        # Earning and residual release can journal two effects in one native
        # transaction. The earlier receipt's book sequence is intentionally not
        # today's final book sequence; verify both hashes and the final frontier.
        frontier = {}
        # Change 5: the bill keeps no receipt links; its one BillFinalized
        # event carries the earning and release entries (spec section 3.8).
        event = self.finalized_event(tab)
        for detail, books, address in (
                (event["earned"], event["earned_books"], tab["settlement"]["earn_receipt"]),
                (event["release"], event["release_books"], tab["settlement"]["release_receipt"])):
            if not books:
                continue
            assert self.receipt(detail["principal"], detail["operation_id"]) == address
            data = check_receipt(self.core, self.h.svm, address, self.h.ledger)
            if str(address) not in [entry["address"] for entry in self.receipts]:
                self.receipts.append(dict(address=str(address), data=copy.deepcopy(data)))
                for effect in data["effects"]:
                    frontier[effect["book"]] = effect
        for book_address, effect in frontier.items():
            book = self.state("FinanceBook", book_address)["data"]
            self.h.check("bill finalization complete book frontier", book["sequence"], effect["sequence"])
            self.h.check("bill finalization complete book amounts", book["positions"], effect["after"])
            self.h.check("bill finalization complete book hash", book["head"], effect["hash"])

    def finalize(self, tab, *, payer=None, request=None, error=None, label=None, **options):
        payer = payer or self.finalizer
        with self.fee_payer(payer):
            if request is None:
                request = self.finalization(tab, **options)
            else:
                request = dict(request)
                request["instruction"] = self.ix("claims_core", "finalize_evidence_bill",
                    request["accounts"], remaining=request["remaining"], **request["args"])
            if error:
                self.require_refusal(label or "refuse premature or invalid billing finalization",
                    request["instruction"], error)
            else:
                self.send(label or "independent finalizer establishes supported bill before release",
                    request["instruction"])
                self.only_fee_payer_signed("deterministic bill finalization", payer)
                self.record_finalization_receipts(tab)
        return request

    def assert_final_amount(self, tab, amount, *, early=False):
        claim = self.state("FundedClaim", tab["claim"])
        bill = self.bill_state(tab)
        self.h.check("bill is finalized", bill["finalized"], True)
        self.h.check("native bill exact established amount", bill["established_amount"], amount)
        self.h.check("native bill exact residual release", bill["released_amount"], tab["terms"]["cap"]-amount)
        if early:  # Both records in: finalized at once, before either window closes.
            self.h.check("bill finalized at the clock of its finalization", bill["finalized_at"], self.now)
            self.h.check("bill finalized before the evidence window closes",
                bill["finalized_at"] <= tab["billing_policy"]["evidence_deadline"], True)
        else:
            assert bill["finalized_at"] > max(tab["billing_policy"]["evidence_deadline"], tab["billing_policy"]["claim_deadline"])
        for field, expected in (("remaining", 0), ("payable", amount), ("debt", amount),
                ("paid", 0), ("released", tab["terms"]["cap"]-amount)):
            self.h.check(tab["name"] + " exact final " + field, claim[field], expected)
        event = self.finalized_event(tab)
        if amount:
            # Change 5: Tab-wide facts live on the Tab, the earning's units and
            # identity in its BillFinalized event, the run keeps its amounts.
            run = self.state("FundedRun", tab["settlement"]["run"])
            facts = dict(gross_earned=run["gross_earned"], gross_paid=run["gross_paid"],
                units=event["earn"]["units"], unit_price=event["earn"]["unit_price"],
                namespace=claim["usage_namespace"], service_unit=claim["service_unit"],
                run_id=run["run_id"], operation_id=event["earned"]["operation_id"],
                supplier=claim["terms"]["supplier"], supplier_principal=claim["supplier_principal"])
            self.h.check(tab["name"] + " run belongs to its Tab", run["claim"], tab["claim"])
            self.h.check(tab["name"] + " event names the same run id", event["earn"]["run_id"], run["run_id"])
            for field, expected in (("gross_earned", amount), ("gross_paid", 0),
                    ("units", amount), ("unit_price", 1), ("namespace", BILLING_NAMESPACE),
                    ("service_unit", BILLING_SETTLEMENT_UNIT),
                    ("run_id", tab["billing_policy"]["work_id"]),
                    ("operation_id", tab["settlement"]["operation_id"]),
                    ("supplier", tab["terms"]["supplier"]),
                    ("supplier_principal", tab["supplier_principal"])):
                self.h.check(tab["name"] + " immutable financial run " + field, facts[field], expected)
            self.h.check("run amount is financed once", run["principal"]["originated"], amount)
            self.h.check("native bill identifies original earning receipt",
                self.receipt(event["earned"]["principal"], event["earned"]["operation_id"]), tab["settlement"]["earn_receipt"])
            self.h.check("earning receipt records exact amount",
                check_receipt(self.core, self.h.svm, tab["settlement"]["earn_receipt"], self.h.ledger)["amount"], amount)
        else:
            # Change 5: finalization closes the run account Anchor allocated for
            # it when nothing is established, so no empty run keeps a deposit.
            self.h.check("zero bill initializes no payable run",
                self.h.svm.get_account(tab["settlement"]["run"]) is None, True)
            self.h.check("zero bill originates no gross earning", event["established"], 0)
            self.h.check("zero bill originates no run principal", len(event["earned_books"]), 0)
            self.h.check("zero bill has no earning receipt", event["earned"]["operation_id"], ZERO)
            # The same work id on another Tab shares this operation id (spec
            # section 10 items 6-7), so look for an earning event of this Tab.
            earned = self.h.ledger.views.get(str(tab["settlement"]["earn_receipt"]))
            self.h.check("zero bill placeholder is not a valid financial receipt",
                earned is not None and earned["claim"] == tab["claim"], False)
        if tab["terms"]["cap"] > amount:
            self.h.check("native bill identifies original release receipt",
                self.receipt(event["release"]["principal"], event["release"]["operation_id"]), tab["settlement"]["release_receipt"])
            self.h.check("release receipt records only unused amount",
                check_receipt(self.core, self.h.svm, tab["settlement"]["release_receipt"], self.h.ledger)["amount"], tab["terms"]["cap"]-amount)

    def error_code(self, name, program="claims_core"):
        if name in ANCHOR_FRAMEWORK_ERRORS:
            return ANCHOR_FRAMEWORK_ERRORS[name]
        return next(item["code"] for item in self.idls[program].value["errors"] if item["name"] == name)

    def collect_from(self, tab, amount, *, payer=None, request=None, error=None, missing_books=False, label=None):
        payer = payer or self.collector
        with self.fee_payer(payer):
            if request is None:
                # Change 5: a zero bill leaves no run account; a payout naming it
                # is refused before ClaimsCore's handler (AccountNotInitialized).
                exists = self.h.svm.get_account(tab["settlement"]["run"]) is not None
                request = self.collection(tab, tab["settlement"], amount, paid_before=None if exists else 0)
            else:
                request = dict(request)
                request["instruction"] = self.ix("claims_core", "collect_financier",
                    request["accounts"], remaining=self.remaining(request["roles"]), **request["args"])
            if missing_books:
                request = copy.copy(request)
                request["instruction"] = self.ix("claims_core", "collect_financier", request["accounts"],
                    remaining=self.remaining(request["roles"])[:-2], **request["args"])
            instructions = request["instruction"]
            if self.parties[request["financier"]]["profile"] == 1:
                instructions = self.wallet_bundle(instructions, action=1, caller=payer,
                    generation=0, role=request["financier"])
            if error:
                # Wallet-backed collection wraps Core, so the exact direct Core
                # instruction index differs. The protected-state rollback and
                # explicit Core error marker remain checked by the shared harness.
                self.send(label or "collection refuses invalid money or accounting",
                    instructions, request["signers"], reject=True, error=error)
                code = self.error_code(error)
                logs = self.h.cases[-1]["result"]["meta"]["logs"]
                assert sum(f"Error Code: {error}. Error Number: {code}." in line for line in logs) == 1
                assert f"Program {CORE} failed: custom program error: {code:#x}" in logs
                self.h.cases[-1]["refusal"] = dict(error_code=code, anchor_error=error,
                    error_program=str(CORE), wrapped=self.parties[request["financier"]]["profile"] == 1)
            else:
                self.send(label or "replacement collector pays the recorded accepted supplier",
                    instructions, request["signers"], receipt=request["receipt"])
                self.only_fee_payer_signed("earned supplier collection", payer)
        return request



def unsupported_policies(f):
    variants = [
        ("schema", dict(schema_version=2), ((3, 1, 4_000),)),
        ("empty-source", dict(source=Pubkey.default()), ((3, 1, 4_000),)),
        ("off-curve-source", dict(source=pda(CORE, b"not-an-ed25519-meter")), ((3, 1, 4_000),)),
        ("empty-disclosure", dict(source_identity=ZERO), ((3, 1, 4_000),)),
        ("empty-work", dict(work_id=ZERO), ((3, 1, 4_000),)),
        ("empty-request", dict(request_hash=ZERO), ((3, 1, 4_000),)),
        ("no-work-window", dict(work_until=NOW), ((3, 1, 4_000),)),
        ("evidence-before-work", dict(evidence_deadline=NOW+19), ((3, 1, 4_000),)),
        ("claim-before-work", dict(claim_deadline=NOW+19), ((3, 1, 4_000),)),
        ("unfinishable-deadline", dict(claim_deadline=(1 << 63)-1), ((3, 1, 4_000),)),
        ("zero-metrics", dict(metric_count=0), ((3, 1, 4_000),)),
        ("nine-metrics", dict(metric_count=9), ((3, 1, 4_000),)),
        ("empty-metric", dict(metric_ids=[ZERO]*8), ((3, 1, 4_000),)),
        ("duplicate-metrics", dict(metric_ids=[ident("same-metric")]*2 + [ZERO]*6),
            ((3, 1, 4_000), (1, 1, 100))),
        ("nonzero-padding", dict(price_numerators=[3, 1] + [0]*6), ((3, 1, 4_000),)),
        ("zero-denominator", None, ((3, 0, 4_000),)),
        ("zero-quantity-bound", None, ((3, 1, 0),)),
        ("all-zero-prices", None, ((0, 1, 4_000),)),
        ("overflowing-admitted-tariff", None, ((MAX_U64, 1, MAX_U64),)*8),
    ]
    for name, overrides, rates in variants:
        tab = f.evidence_tab("invalid-" + name, rates=rates, policy_overrides=overrides)
        f.accept_evidence(tab, error="BillingPolicy", label="refuse unsupported policy before work: " + name)

    # The ordinary accepted supplier-report profile cannot squat on the new
    # namespace even with genuine supplier/issuer/agent signatures.
    tab = f.evidence_tab("reserved-namespace-squatting", cap=1)
    instruction = f.ix("claims_core", "accept_financed_tab", tab["accounts"],
        remaining=f.remaining(["company", "issuer", "supplier", tab["financier"]]), **tab["args"])
    f.require_refusal("ordinary acceptance cannot select reserved evidence namespace",
        instruction, "BillingProfile", tab["signers"])


def prepare_cases(f):
    definitions = [
        ("primary", 2_000, ((3, 1, 4_000),), (300,), 1_400, 900),
        ("smaller-seller-claim", 2_000, ((3, 1, 4_000),), (300,), 400, 400),
        ("cap-bounds-support", 2_000, ((3, 1, 4_000),), (3_000,), 6_000, 2_000),
        ("no-evidence", 2_000, ((3, 1, 4_000),), None, 1_400, 0),
        ("no-seller-claim", 2_000, ((3, 1, 4_000),), (300,), None, 0),
        ("no-records", 2_000, ((3, 1, 4_000),), None, None, 0),
        ("zero-seller-claim", 2_000, ((3, 1, 4_000),), (300,), 0, 0),
        ("zero-supported-use", 2_000, ((3, 1, 4_000),), (0,), 1_400, 0),
        ("component-rounding", 10, ((1, 2, 10), (1, 3, 10)), (1, 1), 10, 2),
        ("support-wider-than-u64", 2_000, ((MAX_U64, 1, 2),), (2,), MAX_U64, 2_000),
        ("eight-metrics", 50, tuple((i, 3, 10) for i in range(1, 9)), (1,)*8, 50, 15),
        ("evidence-after-work", 2_000, ((3, 1, 4_000),), (300,), 1_400, 900),
        ("deadline-boundaries", 2_000, ((3, 1, 4_000),), (300,), 1_400, 900),
        ("late-evidence", 2_000, ((3, 1, 4_000),), None, 1_400, 0),
        ("late-claim", 2_000, ((3, 1, 4_000),), (300,), None, 0),
    ]
    cases = {}
    for name, cap, rates, units, claimed, amount in definitions:
        # The decisive revoke-before-first-bill case also conserves its accepted
        # interest authority across the earning and release CPIs.
        tab = f.evidence_tab(name, cap=cap, rates=rates,
            maximum_interest=200 if name == "primary" else 0)
        f.accept_evidence(tab)
        report = f.report(tab, units=units) if units is not None else None
        seller_claim = f.monetary_claim(tab, claimed) if claimed is not None else None
        cases[name] = dict(tab=tab, report=report, claim=seller_claim, amount=amount)
        if report is not None and seller_claim is not None:
            calculated = min(cap, claimed, supported_amount(tab["billing_policy"], report["units"]))
            f.h.check(name + " independent expected monetary vector", calculated, amount)

    primary = cases["primary"]["tab"]
    collision = f.evidence_tab("same-work-different-order",
        policy_overrides=dict(work_id=primary["billing_policy"]["work_id"]))
    # Change 5 (spec section 10 item 7, section 3.9): a supplier's work id is no
    # longer unique across Tabs. The second order commits with its own bill and
    # run; the signed records of one order still verify against no other (the
    # cross-order signature refusals below). It gets no records and finalizes at
    # zero, releasing its whole cap, so every total below still balances.
    f.accept_evidence(collision, label="same supplier work cannot back a second accepted order")
    f.h.check("the same work on a second order has its own bill", collision["bill"] != primary["bill"], True)
    f.h.check("the same work on a second order has its own run address",
        collision["settlement"]["run"] != primary["settlement"]["run"], True)
    cases["same-work-different-order"] = dict(tab=collision, report=None, claim=None, amount=0)

    accepted = f.h.snapshot([primary["bill"], primary["claim"], primary["reservation"], primary["receipt"]])
    # Change 5 amendment: a landed commit's number is used; its retry is refused
    # and changes nothing (main returned the original outcome).
    f.accept_evidence(primary, error="NumberUsed", label="exact accepted evidence-policy retry retains the existing order")
    f.h.check("exact evidence acceptance does not reset records or funding",
        f.h.snapshot([primary["bill"], primary["claim"], primary["reservation"], primary["receipt"]]), accepted)
    return cases


def reject_bad_records(f, cases):
    case = cases["primary"]
    tab, report, monetary_claim = case["tab"], case["report"], case["claim"]

    # Valid source signatures over ineligible facts must still fail natively.
    mutations = [
        ("different-request", dict(request_hash=ident("wrong-request"))),
        ("empty-record", dict(record_id=ZERO)),
        ("empty-result", dict(result_hash=ZERO)),
        ("provisional-estimate", dict(finality=0)),
        ("unsupported-finality", dict(finality=2)),
        ("failed-work-outcome", dict(outcome=2)),
        ("work-before-admission", dict(started_at=NOW-1)),
        ("completion-before-start", dict(started_at=NOW+1)),
        ("future-completion", dict(completed_at=NOW+1)),
        ("exceeds-admitted-units", dict(units=[4_001]+[0]*7)),
        ("unpriced-metric", dict(units=[300, 1]+[0]*6)),
    ]
    for name, changed in mutations:
        rejected = {**copy.deepcopy(report), **changed}
        f.submit_report(tab, rejected, error="BillingEvidence",
            label="authenticated source cannot bill " + name)

    f.submit_report(tab, report, source=f.other_meter, error="BillingSignature",
        label="a genuine signature from another source cannot establish usage")
    f.submit_report(tab, report, digest_override=ident("unrelated-signed-message"), error="BillingSignature",
        label="a genuine source signature for another message is unusable")

    changed_policy = copy.deepcopy(tab["billing_policy"])
    changed_policy["price_numerators"][0] += 1
    changed_hash = phase_digest(POLICY_DOMAIN, f.domain, tab["bill"], tab["claim"], policy_bytes(changed_policy))
    repriced = phase_digest(REPORT_DOMAIN, f.domain, tab["bill"], tab["claim"], report_bytes(report), changed_hash)
    f.submit_report(tab, report, digest_override=repriced, error="BillingSignature",
        label="source-signed facts cannot reprice the frozen accepted tariff")

    other = cases["smaller-seller-claim"]
    wrong_context = phase_digest(REPORT_DOMAIN, f.domain, tab["bill"], tab["claim"],
        report_bytes(other["report"]), tab["policy_hash"])
    f.submit_report(other["tab"], other["report"], digest_override=wrong_context, error="BillingSignature",
        label="a source record from another accepted context cannot cross orders")

    valid_digest = phase_digest(REPORT_DOMAIN, f.domain, tab["bill"], tab["claim"],
        report_bytes(report), tab["policy_hash"])
    valid_proof = ed25519_ix(f.meter, valid_digest)
    forged = bytearray(valid_proof.data)
    forged[16] ^= 1  # Change one signature byte; preserve the accepted key/digest.
    f.h.check("forged proof retains the exact accepted source key", bytes(forged[80:112]), bytes(f.meter.pubkey()))
    f.h.check("forged proof retains the exact canonical source digest", bytes(forged[112:144]), valid_digest)
    with f.fee_payer(f.submitter):
        instruction = f.ix("claims_core", "submit_bill_evidence",
            dict(bill=tab["bill"], claim=tab["claim"], instructions=SYSVAR_INSTRUCTIONS),
            report=report, signature_ix_index=0)
        f.send("native Ed25519 rejects a corrupted signature for the correct key and digest",
            [Instruction(ED25519, bytes(forged), []), instruction], reject=True)
        row = f.h.cases[-1]
        row["passed"] = False
        # Pinned native Ed25519 InvalidSignature is custom error 2. This
        # precompile admission failure precedes every Core instruction handler.
        f.h.check("forged signature fails at the actual native precompile index",
            row["result"]["err"], {"InstructionError": [0, {"Custom": 2}]})
        f.h.check("forged signature never reaches Core dispatch", row["result"]["meta"]["logs"], [])
        f.h.check("forged signature leaves all protected accepted state unchanged",
            row["observed_after"], row["observed_before"])
        row["refusal"] = dict(instruction_index=0, error_code=2, native_error="InvalidSignature",
            error_program=str(ED25519), accepted_key=str(f.meter.pubkey()), digest=valid_digest.hex())
        row["passed"] = True
    f.submit_report(tab, report, signature_ix_index=1, error="BillingSignature",
        label="signature verification must be a preceding native instruction")
    proof = ed25519_ix(f.meter, valid_digest)
    data = bytearray(proof.data)
    struct.pack_into("<H", data, 4, 0)  # Valid native self-reference; not canonical inline framing.
    f.submit_report(tab, report, proof=Instruction(ED25519, bytes(data), []), error="BillingSignature",
        label="cross-instruction signature offsets cannot replace canonical inline proof")

    with f.fee_payer(f.submitter):
        instruction = f.ix("claims_core", "submit_bill_evidence",
            dict(bill=tab["bill"], claim=tab["claim"], instructions=SYSVAR_INSTRUCTIONS),
            remaining=[M(f.meter.pubkey(), True)], report=report, signature_ix_index=0)
        f.require_refusal("an active meter transaction signer is not a detached source proof",
            instruction, "BillingSignature", [f.meter])

    f.submit_claim(tab, {**monetary_claim, "claim_id": ZERO}, error="BillingClaim",
        label="seller monetary claim requires a canonical nonzero identity")
    f.submit_claim(tab, monetary_claim, source=f.other_meter, error="BillingSignature",
        label="meter authority cannot replace the accepted supplier's monetary claim")
    wrong_phase = phase_digest(REPORT_DOMAIN, f.domain, tab["bill"], tab["claim"],
        seller_claim_bytes(monetary_claim), tab["policy_hash"])
    f.submit_claim(tab, monetary_claim, digest_override=wrong_phase, error="BillingSignature",
        label="supplier signature for another phase cannot establish its final claim")


def revoke_before_earning(f, cases):
    company = f.parties["company"]
    f.send("owner removes initiating agent before any authenticated bill is established",
        f.ix("principal_registry", "revoke_actor",
            dict(owner=company["owner"].pubkey(), principal=f.company, actor=f.actors[0]),
            expected_generation=1), [company["owner"]])
    for case in cases.values():
        f.h.check("accepted order has no debt at agent removal",
            f.state("FundedClaim", case["tab"]["claim"])["debt"], 0)
    rejected = f.evidence_tab("revoked-agent-new-work", cap=1)
    instruction = f.ix("claims_core", "accept_evidence_financed_tab", rejected["evidence_accounts"],
        remaining=f.remaining(["company", "issuer", "supplier", rejected["financier"]]), **rejected["evidence_args"])
    f.require_refusal("removed initiating agent cannot accept another work lot",
        instruction, "CredentialInactive", rejected["signers"], program="principal_registry")

    # These are current explicit supplier-report claims, a distinct assurance,
    # not a compatibility fallback for the new evidence namespace.
    trusted = f.acceptance("explicit-supplier-report-control", cap=1_000, maximum_interest=0,
        fees=False, index=1)
    f.accept(trusted, label="another live actor still admits the explicit trusted-supplier profile")
    run = f.earn(trusted, "explicit-trusted-completed-work", 400,
        label="accepted supplier-report profile keeps its stated assurance")
    f.release(trusted, "trusted-profile-unused", 600)
    return trusted, run


def admit_records(f, cases):
    delayed_reports = {"evidence-after-work", "deadline-boundaries"}
    delayed_claims = {"deadline-boundaries"}
    for name, case in cases.items():
        if case["report"] is not None and name not in delayed_reports:
            case["source_bundle"] = f.submit_report(case["tab"], case["report"],
                label="replacement submitter admits supported prior work " + name)
        if case["claim"] is not None and name not in delayed_claims:
            case["claim_bundle"] = f.submit_claim(case["tab"], case["claim"],
                label="replacement submitter admits supplier's bounded claim " + name)

    primary = cases["primary"]
    tab = primary["tab"]
    changed = copy.deepcopy(primary["report"])
    changed["units"][0] += 1
    f.submit_report(tab, changed, error="BillingReplay",
        label="same final record cannot be replaced with higher supported usage")
    changed = {**primary["report"], "record_id": ident("second-final-record")}
    f.submit_report(tab, changed, error="BillingReplay",
        label="new record ID cannot multiply the one accepted final observation")
    f.submit_claim(tab, {**primary["claim"], "amount": 1_401}, error="BillingReplay",
        label="same immutable seller claim cannot be raised after admission")
    f.submit_claim(tab, {**primary["claim"], "claim_id": ident("second-final-claim")}, error="BillingReplay",
        label="new claim ID cannot multiply an immutable final monetary claim")

    # Change 5 amendment: once a record is admitted, any later record, the same
    # bytes included, is refused (main made an exact replay a no-op).
    retained = f.h.snapshot([tab["bill"]])
    f.submit_report(tab, primary["report"], payer=f.finalizer, proof=primary["source_bundle"][0], error="BillingReplay",
        label="another holder replays exact source bytes without a new source signature")
    f.submit_claim(tab, primary["claim"], payer=f.finalizer, proof=primary["claim_bundle"][0], error="BillingReplay",
        label="another holder replays exact claim bytes without a new supplier signature")
    f.h.check("record replay preserves original admitted facts and times", f.h.snapshot([tab["bill"]]), retained)

    f.earn(tab, "ordinary-earn-cannot-bypass-source", 1, reject=True, error="BillingProfile",
        label="ordinary supplier-only earning cannot bypass accepted evidence")
    f.finalize(cases["no-seller-claim"]["tab"], error="BillingFinality",
        label="finalizer cannot release capacity while the claim window is open and no seller claim is in")


def deadline_cases(f, cases):
    primary = cases["primary"]
    f.at(25)
    f.release(primary["tab"], "ordinary-expiry-cannot-drop-evidence",
        primary["tab"]["terms"]["cap"], supplier=False, reject=True)
    code = next(item["code"] for item in f.core.value["errors"] if item["name"] == "BillingProfile")
    assert_core_refusal(f.h.cases[-1], code, anchor_error="BillingProfile")

    after_work = cases["evidence-after-work"]
    after_work["report"].update(started_at=NOW+2, completed_at=NOW+19)
    after_work["source_bundle"] = f.submit_report(after_work["tab"], after_work["report"],
        label="prior eligible work may submit evidence after its work cutoff")

    late = cases["late-evidence"]
    ineligible = f.report(late["tab"], overrides=dict(completed_at=NOW+21))
    f.submit_report(late["tab"], ineligible, error="BillingEvidence",
        label="source signature cannot make post-window work eligible")

    f.manage_facility("stop-new-risk-before-supported-bill", limit=0, enabled=False)

    boundary = cases["deadline-boundaries"]
    f.at(40)
    boundary["report"]["completed_at"] = NOW+20
    boundary["source_bundle"] = f.submit_report(boundary["tab"], boundary["report"],
        label="evidence admitted exactly at its native cutoff is timely")
    f.at(41)
    f.submit_report(late["tab"], f.report(late["tab"]), error="BillingDeadline",
        label="backdated source time cannot make late native admission timely")
    f.submit_report(primary["tab"], primary["report"], payer=f.replacement_collector,
        proof=primary["source_bundle"][0], error="BillingReplay",
        label="timely source replay survives expired presentation time")
    f.at(45)
    boundary["claim_bundle"] = f.submit_claim(boundary["tab"], boundary["claim"],
        label="seller claim admitted exactly at its native cutoff is timely")
    f.finalize(cases["no-seller-claim"]["tab"], error="BillingFinality",
        label="without a seller claim, finalization is strictly after the last inclusive admission cutoff")
    f.at(46)
    late_claim = cases["late-claim"]
    f.submit_claim(late_claim["tab"], f.monetary_claim(late_claim["tab"]), error="BillingDeadline",
        label="a new monetary claim cannot appear after its accepted deadline")
    f.submit_claim(primary["tab"], primary["claim"], payer=f.replacement_collector,
        proof=primary["claim_bundle"][0], error="BillingReplay",
        label="timely monetary-claim replay preserves original admission after the deadline")


def finalize_cases(f, cases, trusted, trusted_run):
    primary = cases["primary"]["tab"]
    protected_prior = [trusted["claim"], trusted["reservation"], trusted["receipt"],
        trusted_run["run"], trusted_run["receipt"]]
    prior_right = f.h.snapshot(protected_prior)

    # No verifier acts during this interval. The finalized amount comes from
    # timely retained facts, even though both work and actor mandate have expired.
    f.at(86_400)
    for case in cases.values():
        f.h.check("verifier inactivity has not erased accepted backing",
            f.state("FundedClaim", case["tab"]["claim"])["remaining"], case["tab"]["terms"]["cap"])
    f.h.check("inactivity alone does not establish unsupported buyer debt",
        f.state("FundedClaim", primary["claim"])["debt"], 0)

    mismatch = f.finalization(primary)
    mismatch["accounts"]["claim"] = cases["smaller-seller-claim"]["tab"]["claim"]
    # Change 5: the run derives from the Tab, so a consistent forgery also names
    # the run under the other Tab; the bill's identity check then refuses it.
    mismatch["accounts"]["run"] = run_address(mismatch["accounts"]["claim"], primary["billing_policy"]["work_id"])
    f.finalize(primary, request=mismatch, error="BillingIdentity",
        label="a bill cannot finalize another accepted financial claim")
    full_cap = cases["cap-bounds-support"]["tab"]
    mismatch = f.finalization(full_cap)
    mismatch["accounts"]["facility"] = f.other_facility
    f.finalize(full_cap, request=mismatch, error="BillingIdentity",
        label="even a full-cap bill must bind its actual accepted facility")
    f.finalize(primary, missing_books=True, error="FundingBookAccounts",
        label="late journal refusal rolls back bill earning and Registry consumption")

    financier = f.parties["financier"]
    f.h.check("other accepted supplier right retains shared cash backing before finalization",
        f.state("FinancierCustody", financier["custody"])["payable"], 400)
    f.scenario_results = []
    for name, case in cases.items():
        tab, amount = case["tab"], case["amount"]
        cap, fee_cap = tab["terms"]["cap"], tab["evidence_args"]["maximum_interest"]
        allocated_fee = amount * fee_cap // cap
        unused, fee_release = cap-amount, fee_cap-allocated_fee
        before = dict(
            budget=f.registry.read(f.h.svm, f.budget, "Budget"),
            reservation=f.registry.read(f.h.svm, tab["reservation"], "Reservation"),
            custody=f.state("FinancierCustody", financier["custody"]),
            line=f.state("CustomerCreditLine", tab["line"]),
            facility=f.state("FundingFacility", tab["facility"]),
            cash=f.h.amount(financier["custody_token"]),
            books={role: f.state("FinanceBook", f.parties[role]["book"])["data"]["positions"]
                for role in ("company", "issuer", "supplier", "financier")})
        case["finalization"] = f.finalize(tab,
            label="independent caller establishes deterministic bill then releases residual " + name)
        f.assert_final_amount(tab, amount)
        claim = f.state("FundedClaim", tab["claim"])
        reservation = f.registry.read(f.h.svm, tab["reservation"], "Reservation")
        budget = f.registry.read(f.h.svm, f.budget, "Budget")
        custody = f.state("FinancierCustody", financier["custody"])
        line = f.state("CustomerCreditLine", tab["line"])
        facility = f.state("FundingFacility", tab["facility"])
        f.h.check(name + " Registry starts from exact admitted authority",
            before["reservation"]["remaining"], cap+fee_cap)
        for field, expected in (("remaining", allocated_fee), ("consumed", amount),
                ("released", unused+fee_release)):
            f.h.check(name + " combined Registry CPI " + field, reservation[field], expected)
        f.h.check(name + " Registry reservation exact conservation",
            reservation["remaining"]+reservation["consumed"]+reservation["released"], cap+fee_cap)
        f.h.check(name + " budget releases only unused principal and fees",
            budget["reserved"], before["budget"]["reserved"]-cap-fee_release)
        f.h.check(name + " budget records principal spent once",
            budget["consumed"], before["budget"]["consumed"]+amount)
        for field, expected in (("fee_cap", fee_cap), ("allocated_run_fee_caps", allocated_fee),
                ("fee_authority_remaining", allocated_fee), ("released_fee_caps", fee_release),
                ("released_unallocated_fee_caps", fee_release)):
            f.h.check(name + " conserved claim interest authority " + field, claim[field], expected)
        if amount:
            f.h.check(name + " earned run receives only its proportional interest cap",
                f.state("FundedRun", tab["settlement"]["run"])["interest_terms"]["maximum_interest"], allocated_fee)
        for field, change in (("unused", -cap), ("payable", amount), ("accounted_cash", 0)):
            f.h.check(name + " finalization custody " + field, custody[field], before["custody"][field]+change)
        for field, change in (("reserved", -cap), ("principal_outstanding", amount),
                ("fee_exposure", -fee_release)):
            f.h.check(name + " finalization line " + field, line[field], before["line"][field]+change)
        f.h.check(name + " facility retains exactly earned unpaid backing",
            facility["reserved"], before["facility"]["reserved"]-unused)
        f.h.check(name + " deterministic billing itself transfers no token",
            f.h.amount(financier["custody_token"]), before["cash"])

        changes = {
            "company": dict(customer_reserved=-cap, customer_principal=amount,
                credit_charge_exposure=-fee_release),
            "issuer": dict(unused_supplier=-cap, unpaid_supplier=amount, owned_principal=amount),
            "supplier": dict(supplier_committed=-cap, supplier_receivable=amount),
            "financier": dict(funding_reserved=-unused),
        }
        for role, deltas in changes.items():
            positions = f.state("FinanceBook", f.parties[role]["book"])["data"]["positions"]
            for field, delta in deltas.items():
                f.h.check(name + " exact journal " + role + "." + field,
                    positions[field], before["books"][role][field]+delta)
        bill = f.bill_state(tab)
        event = f.finalized_event(tab)
        f.scenario_results.append(dict(name=name, cap=cap, maximum_interest=fee_cap,
            supported_amount=bill["supported_amount"],
            seller_claim=None if bill["seller_claim"] is None else bill["seller_claim"]["amount"],
            established_amount=bill["established_amount"], released_amount=bill["released_amount"],
            fee_authority_remaining=claim["fee_authority_remaining"],
            reservation={field: reservation[field] for field in ("remaining", "consumed", "released")},
            bill=str(tab["bill"]), financial_claim=str(tab["claim"]),
            finalization_step=event["header"]["step_id"].hex(),
            earned_operation=event["earned"]["operation_id"].hex() if event["earned_books"] else None,
            released_operation=event["release"]["operation_id"].hex() if event["release_books"] else None))

    f.h.check("new evidence bills preserve unrelated accepted claim, run and receipts byte-for-byte",
        f.h.snapshot(protected_prior), prior_right)
    total = sum(case["amount"] for case in cases.values()) + 400
    f.h.check("all valid rights remain backed after unused releases",
        f.state("FinancierCustody", financier["custody"])["payable"], total)
    f.h.check("all unused work capacity has been released",
        f.state("FinancierCustody", financier["custody"])["unused"], 0)
    f.h.check("shared facility still backs the prior 400 and every new bill",
        f.state("FundingFacility", f.facility)["reserved"], total)

    zero = cases["no-evidence"]["tab"]
    # Change 5: a zero bill leaves no run account (finalization closes the one it
    # allocated), so a payout names a run that does not exist and is refused
    # before ClaimsCore's handler runs (Anchor AccountNotInitialized on `run`).
    # Main refused its version-0 placeholder run with FundingRun.
    f.collect_from(zero, 1, error="AccountNotInitialized",
        label="allocated zero-bill run placeholder cannot authorize a supplier payout")
    logs = f.h.cases[-1]["result"]["meta"]["logs"]
    f.h.check("zero-bill payout names a run account that does not exist",
        sum("AnchorError caused by account: run. Error Code: AccountNotInitialized." in line for line in logs), 1)

    replay_accounts = [primary["bill"], primary["claim"], primary["reservation"],
        primary["settlement"]["run"],
        f.budget, f.line, f.facility, financier["custody"], financier["custody_token"]]
    before_replay = f.h.snapshot(replay_accounts)
    # Change 5 amendment: finalizing a finalized bill is refused.
    f.finalize(primary, payer=f.replacement_collector, request=cases["primary"]["finalization"], error="BillingReplay",
        label="another caller recovers the exact final bill with its original stale revision")
    f.h.check("finalization recovery creates no new money, authority or receipt",
        f.h.snapshot(replay_accounts), before_replay)


def assert_collection_transfer_rollback(f, tab, amount):
    row = f.h.cases[-1]
    keys, transfers = row["account_keys"], []
    for group in row["result"]["meta"]["inner_instructions"]:
        for inner in group:
            instruction = inner["instruction"]
            if keys[instruction["programIdIndex"]] != str(TOKEN):
                continue
            data, accounts = instruction["data"], instruction["accounts"]
            assert data[0] == [len(data)-1] and accounts[0] == [len(accounts)-1]
            transfers.append((bytes(data[1:]), [keys[index] for index in accounts[1:]]))
    financier = f.parties[tab["financier"]]
    expected = [(bytes([12]) + u64(amount) + bytes([6]),
        [str(financier["custody_token"]), str(f.mint),
            str(f.h.ata(tab["terms"]["supplier"], f.mint)), str(financier["wallet"])])]
    f.h.check("late collection journal refusal follows the exact successful SPL token leg", transfers, expected)
    assert f"Program {TOKEN} success" in row["result"]["meta"]["logs"]
    f.h.check("token leg and all financial, wallet and Registry writes roll back together",
        row["observed_after"], row["observed_before"])
    row["refusal"]["successful_token_transfer_before_rollback"] = dict(
        source=str(financier["custody_token"]), destination=str(f.h.ata(tab["terms"]["supplier"], f.mint)), amount=amount)


def independent_collection(f, cases, trusted, trusted_run):
    case, financier, supplier = cases["primary"], f.parties["financier"], f.parties["supplier"]
    tab, amount = case["tab"], case["amount"]
    wrong_destination = f.collection(tab, tab["settlement"], amount)
    wrong_destination["accounts"]["destination"] = f.parties["assignee"]["owner_ata"]
    f.collect_from(tab, amount, request=wrong_destination, error="FundingTokenRouting",
        label="independent collection cannot redirect the accepted supplier destination")
    f.collect_from(tab, amount, missing_books=True, error="FundingBookAccounts",
        label="late accounting refusal rolls back completed SPL collection and wallet nonce")
    assert_collection_transfer_rollback(f, tab, amount)

    # Independently prepared economic requests compete for the same unpaid
    # range. These are ordered native submissions, not a public mempool race.
    first = f.collection(tab, tab["settlement"], amount)
    second = f.collection(tab, tab["settlement"], amount)
    f.h.check("independent collectors derive the same economic operation",
        first["args"]["operation_id"], second["args"]["operation_id"])
    balances = (f.h.amount(financier["custody_token"]), f.h.amount(supplier["owner_ata"]))
    custody_before = f.state("FinancierCustody", financier["custody"])
    facility_before = f.state("FundingFacility", f.facility)
    budget_before = f.registry.read(f.h.svm, f.budget, "Budget")
    line_before = f.state("CustomerCreditLine", f.line)
    bill_before = f.h.snapshot([tab["bill"]])
    f.collect_from(tab, amount, payer=f.collector, request=first,
        label="independent collector pays prior earned right after initiating agent removal")
    claim = f.state("FundedClaim", tab["claim"])
    run = f.state("FundedRun", tab["settlement"]["run"])
    for field, expected in (("remaining", 0), ("payable", 0), ("debt", amount),
            ("paid", amount), ("fee_authority_remaining", 90)):
        f.h.check("independent collection preserves buyer obligation " + field, claim[field], expected)
    f.h.check("accepted financial run pays its exact range once", run["gross_paid"], amount)
    f.h.check("collection preserves earned customer principal", run["principal"]["outstanding"], amount)
    f.h.check("collection retains the accepted proportional interest cap", run["interest_terms"]["maximum_interest"], 90)
    f.h.check("supplier receives the exact established bill",
        f.h.amount(supplier["owner_ata"])-balances[1], amount)
    f.h.check("cash leaves accepted custody exactly once",
        balances[0]-f.h.amount(financier["custody_token"]), amount)
    custody = f.state("FinancierCustody", financier["custody"])
    for field in ("accounted_cash", "payable"):
        f.h.check("collection reduces only established custody " + field,
            custody[field], custody_before[field]-amount)
    facility = f.state("FundingFacility", f.facility)
    f.h.check("collection consumes only this run's facility backing",
        facility["reserved"], facility_before["reserved"]-amount)
    f.h.check("actual payout creates exact external facility draw",
        facility["drawn"], facility_before["drawn"]+amount)
    f.h.check("collection never refills the company's spent allowance",
        f.registry.read(f.h.svm, f.budget, "Budget"), budget_before)
    f.h.check("collection preserves credit-line principal and fee exposure",
        f.state("CustomerCreditLine", f.line), line_before)
    f.h.check("collection does not rewrite authenticated billing history", f.h.snapshot([tab["bill"]]), bill_before)

    stable_accounts = [tab["bill"], tab["claim"], tab["reservation"],
        tab["settlement"]["run"], first["receipt"], f.budget, f.line, f.facility,
        financier["custody"], financier["custody_token"], supplier["owner_ata"]]
    stable = f.h.snapshot(stable_accounts)
    # Change 5 amendment: the second request names the money-step count the
    # first collection advanced, so it is refused as stale (main: a no-op).
    f.collect_from(tab, amount, payer=f.replacement_collector, request=second, error="TabStale",
        label="replacement collector recovers completed range without a duplicate transfer")
    f.h.check("second collector sees the original money and receipt without duplication",
        f.h.snapshot(stable_accounts), stable)
    f.finalize(tab, payer=f.submitter, request=case["finalization"], error="BillingReplay",
        label="finalizer recovery after collection does not rewind the paid bill")
    f.h.check("post-collection finalizer retry preserves paid state and original receipts",
        f.h.snapshot(stable_accounts), stable)
    f.collection_result = dict(amount=amount, collected_once=True,
        collectors=[str(f.collector.pubkey()), str(f.replacement_collector.pubkey())],
        operation_id=first["args"]["operation_id"].hex(), receipt=str(first["receipt"]),
        buyer_principal=claim["debt"], fee_authority_remaining=claim["fee_authority_remaining"],
        submission_scope="Two independently prepared requests, ordered native submissions; no public mempool race")

    total_new_unpaid = sum(item["amount"] for item in cases.values())-amount
    f.h.check("shared cash still backs the unrelated accepted 400 supplier right",
        f.state("FinancierCustody", financier["custody"])["payable"], total_new_unpaid+400)
    prior_cash = f.h.amount(supplier["owner_ata"])
    old_collection = f.collection(trusted, trusted_run, 400)
    f.collect_from(trusted, 400, payer=f.replacement_collector, request=old_collection,
        label="independent collector pays unchanged trusted-profile right after new unused releases")
    f.h.check("old accepted supplier-report right pays its exact preserved amount",
        f.h.amount(supplier["owner_ata"])-prior_cash, 400)
    f.h.check("old accepted principal survives its independent collection",
        f.state("FundedClaim", trusted["claim"])["debt"], 400)
    f.h.check("remaining shared custody protects every other valid new bill",
        f.state("FinancierCustody", financier["custody"])["payable"], total_new_unpaid)
    f.h.check("remaining shared facility backing agrees with all unpaid bills",
        f.state("FundingFacility", f.facility)["reserved"], total_new_unpaid)
    f.positions("company", customer_reserved=0, customer_principal=sum(item["amount"] for item in cases.values())+400,
        credit_charge_exposure=90)
    f.positions("supplier", supplier_committed=0, supplier_receivable=total_new_unpaid, cash_received=amount+400)


def close_settled_orders(f, cases):
    """Change 5 (spec section 3.5). A zero bill settles at finalization: nothing
    was earned and the whole cap was released. Anyone closes its Tab, hold and
    bill; each deposit returns to the payer recorded when the record was created,
    whoever sends the close, and the mandate's closed-Tab chain absorbs the Tab's
    step count and final fingerprint."""
    closer = f.replacement_collector
    # A close of an order that still owes something is a no-op. (A close naming a
    # record that is already gone fails its transaction instead; the client builds
    # closes from a finalized read for that reason.)
    primary = cases["primary"]["tab"]
    watched = [primary["claim"], primary["reservation"], primary["bill"], primary["settlement"]["run"], primary["mandate"]]
    before = f.h.snapshot(watched)
    with f.fee_payer(closer):
        f.send("Change 5: closing an order that still owes the buyer's debt changes nothing",
            close_tab_instruction(f, primary)[0])
    f.h.check("close of an unsettled order is a no-op", f.h.snapshot(watched), before)
    f.close_results = [close_settled_order(f, case["tab"], name, closer)
        for name, case in cases.items() if not case["amount"]]


def zero_bill_finalization_retry(f, cases):
    """A finalized zero bill is finalized again by another caller. Change 5
    amendment: the retry is refused, so the finalize instruction's run account
    (`init_if_needed`) is never created again and no deposit is stranded."""
    case = cases["no-records"]
    tab = case["tab"]
    run = tab["settlement"]["run"]
    payer = f.submitter
    before = lamports(f, payer.pubkey())
    f.finalize(tab, payer=payer, request=case["finalization"], error="BillingReplay",
        label="Change 5 probe: another caller retries a finalized zero bill")
    f.h.check("a refused zero-bill finalization retry leaves no run account", f.h.svm.get_account(run) is None, True)
    f.h.check("a refused zero-bill finalization retry costs its caller only the fee",
        before - lamports(f, payer.pubkey()), f.h.cases[-1]["result"]["meta"]["fee"])
    return True


def exercise(f):
    f.setup(financier_wallet=True)
    f.grant(f.facility, index=1)
    f.other_facility = f.open_facility(name="wrong-bill-facility-control")
    unsupported_policies(f)
    cases = prepare_cases(f)
    reject_bad_records(f, cases)
    trusted, trusted_run = revoke_before_earning(f, cases)
    admit_records(f, cases)
    deadline_cases(f, cases)
    finalize_cases(f, cases, trusted, trusted_run)
    independent_collection(f, cases, trusted, trusted_run)
    f.zero_bill_retry_clean = zero_bill_finalization_retry(f, cases)
    close_settled_orders(f, cases)
    f.catch_up()


def main():
    encoding_vectors()
    f = EvidenceBillingFixture()
    try:
        exercise(f)
    except Exception as error:
        f.finish("evidence-billing", error=error)
        raise
    receipt = f.finish("evidence-billing")
    result = dict(schema="dexter-evidence-billing-native-scenarios/v1", status="passed",
        transport="native-v1 LiteSVM", public_transactions_sent=0,
        source_assurance="Synthetic named meter signs facts; provider truth and live provider integration are not qualified",
        profile="One immutable final source report and one immutable final seller claim for a finite accepted work lot",
        admission_removed_before_first_bill=True, inactivity_after_last_cutoff_seconds=86_400-45,
        scenarios=f.scenario_results, collection=f.collection_result,
        closes=f.close_results, findings=getattr(f, "findings", []),
        native_suite=receipt,
        boundary="Compiled-program local execution; no production deployment, public RPC admission, validator finality or live provider qualification")
    path = OUT / "evidence-billing-scenarios.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(dict(scenarios=str(path), sha256=digest(path), scenario_count=len(f.scenario_results))))


if __name__ == "__main__":
    main()

