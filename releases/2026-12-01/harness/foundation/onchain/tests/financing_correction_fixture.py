"""Native correction helpers with explicit original-lineage and whole-book checks.

Instruction encoders come from the freshly generated program IDLs. Economic
expectations are supplied by the declared correction rules, not inferred from
the observed program result.
"""
from __future__ import annotations
import copy

from financing_commercial import CommercialFixture
from financing_support import *

sys.path.insert(0, str(ROOT / "foundation/money/model"))
from financed_corrections import apply as correction_oracle, preview as correction_preview, record_repayment_refund


class CorrectionFixture(CommercialFixture):
    CLAIM_ORIGIN_FIELDS = (
        "terms", "acceptance_hash", "supplier_principal", "usage_namespace",
        "service_unit", "unit_price", "external_contract_hash", "credit_line",
        "facility", "custody", "issuer", "issuer_custody", "assignment_policy_hash",
        "seller_fee_agreement", "seller_fee_allocation", "seller_fee_terms", "interest_terms",
    )
    # Change 5: a run keeps only its own facts; namespace, unit, price,
    # supplier, debtor and mint are its Tab's (CLAIM_ORIGIN_FIELDS), and its
    # earning (operation id, units, price) is the RunEarned event.
    RUN_ORIGIN_FIELDS = (
        "claim", "run_id", "gross_earned", "capture_digest", "interest_terms",
    )
    EARN_ORIGIN_FIELDS = ("principal", "operation_id", "request_digest", "kind", "mint", "claim", "run", "amount")

    def register_external_contributor(self, role, seed, amount):
        """Register a real unrelated Principal whose current owner volunteers cash."""
        owner = key(seed)
        self.h.svm.airdrop(owner.pubkey(), 100_000_000_000)
        principal_id = ident("independent-cash-contributor-" + role)
        principal = pda(REGISTRY, b"principal", owner.pubkey(), principal_id)
        domain = ident("unrelated-contributor-domain-" + role)
        book = pda(CORE, b"financial-book", principal, self.mint)
        projection = pda(POOL, b"financial-projection", book)
        owner_ata = self.h.ata(owner.pubkey(), self.mint)
        self.parties[role] = dict(name=role, owner=owner, principal_id=principal_id,
            principal=principal, generation=1, book=book, projection=projection, owner_ata=owner_ata)
        self.observe(principal, book, projection, owner_ata)
        self.send("independent owner registers a contributor in another domain",
            self.ix("principal_registry", "create_principal",
                dict(owner=owner.pubkey(), principal=principal),
                args=dict(principal_id=principal_id, domain=domain, kind=1,
                    governing_policy=ident("single-owner-ed25519-profile"))), [owner])
        self.send("initialize unrelated contributor's authenticated financial book",
            self.ix("claims_core", "initialize_finance_book", dict(book=book), principal=principal))
        self.send("initialize unrelated contributor's Pool projection",
            self.ix("pool_issuer", "initialize_financial_projection", dict(book=book, projection=projection)))
        self.send("create unrelated contributor's canonical owner token account", self.h.ata_ix(owner.pubkey(), self.mint))
        self.transfer_tokens("fund only the independent owner's volunteered synthetic cash", owner_ata, amount)
        actual = self.registry.read(self.h.svm, principal, "Principal")
        self.h.check("voluntary contributor is genuinely outside the bill's domain", actual["domain"] != self.domain, True)
        self.h.check("voluntary contribution retains authenticated current owner", actual["owner"], owner.pubkey())

    def remember_origin(self, tab, run):
        claim = self.state("FundedClaim", tab["claim"])
        billed = self.state("FundedRun", run["run"])
        earned = self.view(run["receipt"])
        return dict(
            claim={name: copy.deepcopy(claim[name]) for name in self.CLAIM_ORIGIN_FIELDS},
            run={name: copy.deepcopy(billed[name]) for name in self.RUN_ORIGIN_FIELDS},
            principal_originated=billed["principal"]["originated"],
            earned={name: copy.deepcopy(earned[name]) for name in self.EARN_ORIGIN_FIELDS},
        )

    def assert_origin(self, label, tab, run, original):
        claim = self.state("FundedClaim", tab["claim"])
        billed = self.state("FundedRun", run["run"])
        self.h.check(label + " frozen accepted claim",
            {name: claim[name] for name in self.CLAIM_ORIGIN_FIELDS}, original["claim"])
        self.h.check(label + " original delivered run",
            {name: billed[name] for name in self.RUN_ORIGIN_FIELDS}, original["run"])
        self.h.check(label + " original principal remains attributed",
            billed["principal"]["originated"], original["principal_originated"])
        # Change 5: the capture is the run's RunEarned event, history the Tab's
        # fingerprint replays (the ledger checks every replay), so it cannot change.
        earned = self.view(run["receipt"])
        self.h.check(label + " immutable capture/payment record " + str(run["receipt"]),
            {name: earned[name] for name in self.EARN_ORIGIN_FIELDS}, original["earned"])
        # Change 5 (spec section 10, item 6): a run lives under its Tab.
        expected_run = run_address(tab["claim"], billed["run_id"])
        self.h.check(label + " run address derives from its Tab and run id", run["run"], expected_run)
        self.h.check(label + " principal conservation",
            billed["principal"]["originated"],
            sum(billed["principal"][field] for field in ("outstanding", "repaid", "extinguished")))

    def book_snapshot(self):
        return {role: copy.deepcopy(self.state("FinanceBook", party["book"])["data"]["positions"])
            for role, party in self.parties.items()}

    def assert_book_deltas(self, label, before, changes):
        """Assert every field of every known book, including unchanged parties."""
        for role, original in before.items():
            expected = copy.deepcopy(original)
            for field, delta in changes.get(role, {}).items():
                assert field in expected, ("Unknown independent book expectation", field)
                expected[field] += delta
                assert expected[field] >= 0, ("Invalid economic expectation", role, field)
            actual = self.state("FinanceBook", self.parties[role]["book"])["data"]["positions"]
            self.h.check(label + " complete financial book " + role, actual, expected)

    def assert_protected(self, label, role="financier"):
        party = self.parties[role]
        custody = self.state("FinancierCustody", party["custody"])
        actual = self.h.amount(party["custody_token"])
        self.h.check(label + " actual cash covers allocated backing", actual >= custody["accounted_cash"], True)
        self.h.check(label + " allocated cash covers all accepted rights",
            custody["accounted_cash"] >= custody["unused"] + custody["payable"], True)

    def role_of(self, principal):
        return next(role for role, party in self.parties.items() if party["principal"] == principal)

    @staticmethod
    def interest_preview(run, now):
        """Independent integer simple-interest calculation for the fixture clock."""
        terms, old = run["interest_terms"], run["interest"]
        elapsed = max(0, min(now, terms["accrual_cutoff"]) - old["last_accrued_at"])
        denominator = 10_000 * terms["seconds_per_year"]
        numerator = (run["principal"]["outstanding"] * terms["annual_rate_bps"] * elapsed
            + old["fractional_numerator"])
        return min(terms["maximum_interest"] - old["accrued"], numerator // denominator)

    def correction(self, tab, run, name, unpaid=0, returned=0, *, compensation=0,
            waiver=0, maximum_interest=0, collection=None, repayment=None,
            funder="supplier", creditor=None, outage=False, reason=None,
            plan_override=None, account_overrides=None, arg_overrides=None,
            remaining_roles=None, omit_signers=(), number=None):
        claim = self.state("FundedClaim", tab["claim"])
        delivered = self.state("FundedRun", run["run"])
        plan = plan_override or correction_preview(delivered["principal"], delivered["gross_paid"],
            delivered["corrections"], unpaid, returned, compensation)
        company, supplier = [self.parties[role] for role in ("company", "supplier")]
        creditor = creditor or self.role_of(delivered["current_creditor"])
        current, backing = self.parties[creditor], self.parties[tab["financier"]]
        funding = self.parties[funder]
        consent = plan["creditor_shortfall"] > 0 or waiver > 0
        raw = ident(name)
        op = self.operation(b"correct-run", run["run"], raw)
        receipt = self.receipt(self.company, op)
        # Change 5 (spec section 10, items 10 and 11): collected-money returns
        # are bounded per run, so a correction names no collection; a refund of a
        # prior repayment draws on that payer route's repayment record.
        record = repayment["record"] if isinstance(repayment, dict) else repayment
        original = self.repayment_source(record) if record else None
        if record:
            self.observe(record)
        args = dict(request_id=raw, reason_hash=reason or ident("authorized-provider-adjustment-" + name),
            unpaid_reduction=unpaid, collected_return=returned, creditor_compensation=compensation,
            interest_waiver=waiver, maximum_new_interest=maximum_interest,
            expected_steps=claim["money_steps"],
            company_owner_generation=company["generation"],
            supplier_owner_generation=supplier["generation"] if plan["total"] else 0,
            creditor_owner_generation=current["generation"] if consent else 0,
            funding_owner_generation=funding["generation"] if plan["required_cash"] else 0,
            service_without_pool=outage,
            # Change 5: cash legs are numbered by their funder's book window; a
            # correction without cash legs by the company's book window.
            number=self.number((funding if plan["required_cash"] else company)["book"]) if number is None else number)
        accounts = dict(company_owner=company["owner"].pubkey(),
            supplier_owner=supplier["owner"].pubkey() if plan["total"] else None,
            principal=self.company, supplier_principal=supplier["principal"], creditor_principal=current["principal"],
            creditor_owner=current["owner"].pubkey() if consent else None,
            funding_principal=funding["principal"] if plan["required_cash"] else None,
            funding_authority=funding["owner"].pubkey() if plan["required_cash"] else None,
            funding_from=funding["owner_ata"] if plan["required_cash"] else None,
            budget=self.budget, reservation=tab["reservation"],
            line=tab["line"], claim=tab["claim"], run=run["run"], custody=backing["custody"],
            custody_token=backing["custody_token"], facility=tab["facility"],
            creditor_custody=current["custody"] if plan["creditor_cash"] else None,
            creditor_destination=current["custody_token"] if plan["creditor_cash"] else None,
            repayment_record=record if record and plan["prior_repayment_refund"] else None,
            refund_destination=original["debit_from"] if original and plan["prior_repayment_refund"] else None)
        roles = ["company", creditor]
        if plan["total"]:
            roles += ["supplier"]
        if unpaid:
            roles += ["issuer", tab["financier"]]
        if plan["required_cash"]:
            roles += [funder]
        if plan["prior_repayment_refund"] and original:
            roles += [self.role_of(original["debit_principal"])]
        signers = [company["owner"]]
        if plan["total"]:
            signers += [supplier["owner"]]
        if consent:
            signers += [current["owner"]]
        if plan["required_cash"]:
            signers += [funding["owner"]]
        accounts.update(account_overrides or {})
        args.update(arg_overrides or {})
        instruction = self.ix("claims_core", "correct_financed_run", accounts,
            remaining=self.remaining(roles if remaining_roles is None else remaining_roles, outage), args=args)
        return dict(instruction=instruction, receipt=receipt, operation_id=op,
            signers=[keypair for keypair in signers if keypair.pubkey() not in omit_signers],
            args=args, accounts=accounts, plan=plan, tab=tab, run=run,
            creditor=creditor, funder=funder, original_repayment=original)

    def repayment_source(self, record):
        """What a refund draws on: one payer route's repayment record."""
        state = self.state("RepaymentRecord", record)
        return dict(record=record, debit_principal=state["payer_principal"], debit_authority=state["payer_authority"],
            debit_from=state["payer_source"], current_creditor=state["creditor"],
            principal_paid=state["principal_paid"], interest_paid=state["interest_paid"],
            protocol_interest=state["protocol_interest_paid"], usage=state["usage"])

    def earn_request(self, tab, name, units, *, payment_name=None):
        """The earn instruction FinancingFixture.earn would send, without sending it."""
        supplier, financier = self.parties["supplier"], self.parties[tab["financier"]]
        run_id = ident("completed-run-" + name)
        args = dict(payment_id=ident("payment-attempt-" + (payment_name or name)), namespace=tab["namespace"],
            run_id=run_id, service_unit=tab["service_unit"], external_contract_hash=tab["external_contract_hash"],
            units=units, unit_price=tab["unit_price"], expected_steps=self.steps(tab["claim"]),
            service_without_pool=False)
        accounts = dict(supplier=supplier["owner"].pubkey(), supplier_principal=supplier["principal"],
            principal=self.company, budget=self.budget, reservation=tab["reservation"],
            line=tab["line"], claim=tab["claim"], custody=financier["custody"],
            custody_token=financier["custody_token"], run=run_address(tab["claim"], run_id))
        return dict(instruction=self.ix("claims_core", "earn_financed_run", accounts,
            remaining=self.remaining(["company", "issuer", "supplier", tab["financier"]]), **args), args=args)

    def simulate(self, instructions, signers=()):
        """What the programs would decide for a transaction, without committing
        it: used to state a Change 5 contract change without altering the
        scenario that follows."""
        instructions = list(instructions) if isinstance(instructions, (list, tuple)) else [instructions]
        supplied = {signer.pubkey() for signer in signers}
        instructions = [Instruction(item.program_id, bytes(item.data),
            [M(meta.pubkey, meta.is_signer or meta.pubkey in supplied, meta.is_writable) for meta in item.accounts])
            for item in instructions]
        result = self.h.svm.simulate_transaction(self.h.transaction(instructions, signers))
        return not isinstance(result, FailedTransactionMetadata), result

    def step_event(self, kind, request):
        """The Tab event a request produced, found by its operation and request digest."""
        view = self.view(request["receipt"])
        found = [value for _, event, value in self.h.ledger.events if event == kind
            and value["detail"]["operation_id"] == view["operation_id"]
            and value["detail"]["request_digest"] == view["request_digest"]]
        assert len(found) == 1, (kind, len(found))
        return found[0], view

    def assert_result(self, request):
        """Change 5: the correction's result is its RunCorrected event. Its step id
        binds the exact request digest, and the event body is folded into the
        Tab's fingerprint, which the ledger replays after every transaction."""
        event, view = self.step_event("RunCorrected", request)
        result = event["correction"]
        step = hashlib.sha256(b"DEXTER:TAB-STEP:1" + bytes(request["operation_id"]) + bytes(view["request_digest"])).digest()
        self.h.check("correction result hash covers exact immutable response", event["header"]["step_id"], step)
        self.h.check("financial journal names its precise correction result", view["operation_id"], request["operation_id"])
        self.h.check("correction result commits complete affected-book journal",
            [(x["principal"], x["sequence"]) for x in event["books"]],
            [(x["principal"], x["sequence"]) for x in view["effects"]])
        self.h.check("correction result retains exact accepted request", result["request"],
            {**request["args"], "expected_steps": 0})
        return result

    def reject_with_cause(self, label, request, error, token_outcomes):
        """The selected direct-Core negatives also prove error origin and stage."""
        token_error = error == "TokenInsufficientFunds"
        # The admitted standard SPL program uses TokenError::InsufficientFunds=1.
        code = 1 if token_error else next(e["code"] for e in self.core.value["errors"] if e["name"] == error)
        self.send(label, request["instruction"], request["signers"], reject=True,
            error=None if token_error else error, receipt=request["receipt"])
        accounts, args = request["accounts"], request["args"]
        transfers = []
        def transfer(source, destination, authority, amount):
            if amount:
                transfers.append(dict(source=source, mint=self.mint, destination=destination,
                    authority=authority, amount=amount))
        if "unpaid_reduction" in args:
            plan = request["plan"]
            transfer(accounts["funding_from"], accounts["creditor_destination"],
                accounts["funding_authority"], plan["creditor_cash"])
            transfer(accounts["funding_from"], accounts["refund_destination"],
                accounts["funding_authority"], plan["prior_repayment_refund"])
        else:
            transfer(accounts["lender_from"], accounts["refund_destination"],
                accounts["lender_authority"], args["lender_interest_refund"])
            transfer(accounts["protocol_from"], accounts["refund_destination"],
                accounts["protocol_authority"], args["protocol_interest_refund"])
        assert len(token_outcomes) <= len(transfers)
        expected_transfers = [dict(transfer, outcome=outcome)
            for transfer, outcome in zip(transfers, token_outcomes)]
        assert_core_refusal(self.h.cases[-1], code,
            anchor_error=None if token_error else error, token_transfers=expected_transfers)

    def correct(self, label, request, *, reject=False, replay=False, error=None, token_outcomes=()):
        assert error is None or reject or replay
        assert error is not None or not token_outcomes
        if reject or replay:
            before = self.h.snapshot(self.h.observe)
            if replay:
                # Change 5 amendment: a landed correction is never applied again;
                # its retry is refused (the Tab moved on) and changes nothing.
                self.execute(label, request, True, error or "TabStale")
            elif error is not None:
                self.reject_with_cause(label, request, error, token_outcomes)
            else:
                self.execute(label, request, reject)
            if replay:
                self.h.check(label + " no protected state changes", self.h.snapshot(self.h.observe), before)
                self.assert_result(request)
            return
        tab, run, args = request["tab"], request["run"], request["args"]
        old_run = self.state("FundedRun", run["run"])
        old_claim = self.state("FundedClaim", tab["claim"])
        old_custody = self.state("FinancierCustody", request["accounts"]["custody"])
        old_facility = self.state("FundingFacility", tab["facility"])
        old_budget = self.registry.read(self.h.svm, self.budget, "Budget")
        old_reservation = self.registry.read(self.h.svm, tab["reservation"], "Reservation")
        books = self.book_snapshot()
        before_tokens = {str(address): self.h.amount(address) for party in self.parties.values()
            for address in (party["owner_ata"], party.get("custody_token")) if address}
        for field in ("funding_from", "refund_destination", "creditor_destination"):
            address = request["accounts"].get(field)
            if address:
                before_tokens[str(address)] = self.h.amount(address)
        after_corrections, after_principal, plan = correction_oracle(old_run["principal"], old_run["gross_paid"],
            old_run["corrections"], args["unpaid_reduction"], args["collected_return"], args["creditor_compensation"])
        new_interest = self.interest_preview(old_run, self.now)
        outstanding_interest = old_run["interest"]["accrued"] + new_interest - old_run["interest"]["collected"] \
            - old_run["interest"]["waived"] - args["interest_waiver"]
        released = (old_run["interest_terms"]["maximum_interest"] - old_run["interest"]["accrued"]
            - new_interest - old_run["fee_authority_released"]) if after_principal["outstanding"] == 0 and outstanding_interest == 0 else 0
        self.execute(label, request)
        result = self.assert_result(request)
        self.h.check(label + " independent economic plan", result["plan"], plan)
        self.h.check(label + " independent principal evolution", result["principal_after"], after_principal)
        self.h.check(label + " independent monotonic bill adjustments", result["corrections_after"], after_corrections)
        self.h.check(label + " interest before changing principal", result["newly_accrued_interest"], new_interest)
        self.h.check(label + " only unused charge authority is released", result["unused_charge_authority_released"], released)
        current = self.state("FundedRun", run["run"])
        self.h.check(label + " durable run principal", current["principal"], after_principal)
        self.h.check(label + " durable run correction counters", current["corrections"], after_corrections)
        for field in ("gross_paid", "gross_earned", "ownership_revision", "current_creditor", "acquisition_basis", "capture_digest"):
            self.h.check(label + " historical " + field, current[field], old_run[field])
        for field in ("collected", "protocol_collected", "protocol_waived"):
            self.h.check(label + " no implicit collected-interest refund " + field,
                current["interest"][field], old_run["interest"][field])
        facility = self.state("FundingFacility", tab["facility"])
        expected_facility = {**old_facility}
        if args["unpaid_reduction"]:
            expected_facility["reserved"] -= args["unpaid_reduction"]
            expected_facility["revision"] += 1
        self.h.check(label + " separate financier facility debt and terms", facility, expected_facility)
        claim = self.state("FundedClaim", tab["claim"])
        for field in ("paid", "repaid", "released", "seller_fee_state", "seller_fee_allocation"):
            self.h.check(label + " no implicit reset of claim " + field, claim[field], old_claim[field])
        self.h.check(label + " unpaid supplier right reduced only by surrender", claim["payable"], old_claim["payable"]-args["unpaid_reduction"])
        custody = self.state("FinancierCustody", request["accounts"]["custody"])
        self.h.check(label + " aggregate custody payable reduced by the same surrender",
            custody["payable"], old_custody["payable"]-args["unpaid_reduction"])
        budget = self.registry.read(self.h.svm, self.budget, "Budget")
        reservation = self.registry.read(self.h.svm, tab["reservation"], "Reservation")
        self.h.check(label + " lifetime expenditure authority never replenished", budget["consumed"], old_budget["consumed"]+new_interest)
        self.h.check(label + " reservation keeps historical consumed authority", reservation["consumed"], old_reservation["consumed"]+new_interest)
        self.h.check(label + " correction is distinct from unused principal release", reservation["released"], old_reservation["released"]+released)
        changes = {}
        def change(role, field, amount):
            target = changes.setdefault(role, {})
            target[field] = target.get(field, 0) + amount
        change("company", "customer_principal", -plan["principal_credit"])
        change(request["creditor"], "owned_principal", -plan["principal_credit"])
        change("company", "interest_owed", new_interest-args["interest_waiver"])
        change(request["creditor"], "interest_owned", new_interest-args["interest_waiver"])
        change("company", "credit_charge_exposure", -args["interest_waiver"]-released)
        if args["unpaid_reduction"]:
            change("issuer", "unpaid_supplier", -args["unpaid_reduction"])
            change("supplier", "supplier_receivable", -args["unpaid_reduction"])
            change(tab["financier"], "funding_reserved", -args["unpaid_reduction"])
        if plan["required_cash"]:
            change(request["funder"], "cash_sent", plan["required_cash"])
        if plan["creditor_cash"]:
            change(request["creditor"], "cash_received", plan["creditor_cash"])
        if plan["prior_repayment_refund"]:
            change(self.role_of(request["original_repayment"]["debit_principal"]), "cash_received", plan["prior_repayment_refund"])
        self.assert_book_deltas(label, books, changes)
        expected_tokens = dict(before_tokens)
        if plan["required_cash"]:
            expected_tokens[str(request["accounts"]["funding_from"])] -= plan["required_cash"]
        if plan["creditor_cash"]:
            expected_tokens[str(request["accounts"]["creditor_destination"])] += plan["creditor_cash"]
        if plan["prior_repayment_refund"]:
            expected_tokens[str(request["accounts"]["refund_destination"])] += plan["prior_repayment_refund"]
        for address, expected in expected_tokens.items():
            self.h.check(label + " exact token balance " + address, self.h.amount(Pubkey.from_string(address)), expected)
        self.assert_protected(label, tab["financier"])
        return result

    def interest_refund(self, tab, run, original, name, lender_amount=0, protocol_amount=0,
            *, lender=None, protocol="protocol", outage=False, account_overrides=None, arg_overrides=None,
            number=None):
        # Change 5 (spec section 10, item 11): a refund draws on the repayment
        # record of the original payer route, which bounds all its refunds.
        record = original["record"] if isinstance(original, dict) else original
        source = self.repayment_source(record)
        lender = lender or self.role_of(source["current_creditor"])
        previous, take = self.parties[lender], self.parties[protocol]
        raw = ident(name)
        operation = self.operation(b"refund-run-interest", run["run"], raw)
        receipt = self.receipt(self.company, operation)
        usage = record
        accounts = dict(principal=self.company, claim=tab["claim"], run=run["run"],
            repayment_record=record,
            lender_principal=previous["principal"] if lender_amount else None,
            lender_authority=previous["owner"].pubkey() if lender_amount else None,
            lender_from=previous["owner_ata"] if lender_amount else None,
            protocol_principal=take["principal"] if protocol_amount else None,
            protocol_authority=take["owner"].pubkey() if protocol_amount else None,
            protocol_from=take["owner_ata"] if protocol_amount else None,
            refund_destination=source["debit_from"])
        args = dict(request_id=raw, reason_hash=ident("voluntary-collected-interest-return-"+name),
            lender_interest_refund=lender_amount, protocol_interest_refund=protocol_amount,
            lender_owner_generation=previous["generation"] if lender_amount else 0,
            protocol_owner_generation=take["generation"] if protocol_amount else 0,
            expected_steps=self.steps(tab["claim"]), service_without_pool=outage,
            # Change 5 amendment: the refund's payer numbers it (the lender when it
            # returns any interest, otherwise the protocol beneficiary).
            number=self.number((previous if lender_amount else take)["book"]) if number is None else number)
        roles = [self.role_of(source["debit_principal"])]
        signers = []
        if lender_amount:
            roles.append(lender); signers.append(previous["owner"])
        if protocol_amount:
            roles.append(protocol); signers.append(take["owner"])
        accounts.update(account_overrides or {}); args.update(arg_overrides or {})
        self.observe(usage)
        return dict(instruction=self.ix("claims_core", "refund_funded_interest", accounts,
            remaining=self.remaining(roles, outage), args=args), receipt=receipt, operation_id=operation,
            usage=usage, signers=signers, args=args, accounts=accounts,
            tab=tab, run=run, source=source, lender=lender, protocol=protocol)

    def refund_interest(self, label, request, *, reject=False, replay=False, error=None, token_outcomes=()):
        assert error is None or reject or replay
        assert error is not None or not token_outcomes
        if reject or replay:
            before = self.h.snapshot(self.h.observe)
            if replay:
                # Change 5 amendment: a landed refund is never applied again.
                self.execute(label, request, True, error or "TabStale")
            elif error is not None:
                self.reject_with_cause(label, request, error, token_outcomes)
            else:
                self.execute(label, request, reject)
            if replay:
                self.h.check(label + " replay has no protected effect", self.h.snapshot(self.h.observe), before)
            return
        tab, run, args = request["tab"], request["run"], request["args"]
        # Change 5: an interest refund is a Tab step (item 16), so the Tab's step
        # count and fingerprint advance; every other Tab fact, the run and all
        # backing must stay byte-for-byte intact. Its usage lives on the record.
        protected_rights = [run["run"], tab["facility"], self.budget, tab["reservation"]]
        protected_rights += [party["custody"] for party in self.parties.values() if "custody" in party]
        def rights():
            claim = dict(self.state("FundedClaim", tab["claim"]))
            for field in ("steps", "money_steps", "fingerprint"):
                claim.pop(field)
            record = dict(self.state("RepaymentRecord", request["usage"]))
            record.pop("usage")
            return dict(claim=claim, record=record, accounts=self.h.snapshot(protected_rights))
        before_rights = rights()
        books = self.book_snapshot()
        before_usage = self.state("RepaymentRecord", request["usage"])["usage"]
        expected_usage = record_repayment_refund(before_usage, request["source"],
            lender_interest=args["lender_interest_refund"], protocol_interest=args["protocol_interest_refund"])
        old_cash = {str(address): self.h.amount(address) for address in
            (request["accounts"]["lender_from"], request["accounts"]["protocol_from"], request["accounts"]["refund_destination"]) if address}
        self.execute(label, request)
        event, view = self.step_event("InterestRefunded", request)
        step = hashlib.sha256(b"DEXTER:TAB-STEP:1" + bytes(request["operation_id"]) + bytes(view["request_digest"])).digest()
        self.h.check(label + " immutable interest refund result hash", event["header"]["step_id"], step)
        result = dict(event["refund"], usage_after=self.state("RepaymentRecord", request["usage"])["usage"])
        self.h.check(label + " independent original receipt capacities", result["usage_after"], expected_usage)
        self.h.check(label + " principal refund capacity cannot refill", result["usage_after"]["principal_refunded"], before_usage["principal_refunded"])
        self.h.check(label + " durable shared original repayment usage", self.state("RepaymentRecord", request["usage"])["usage"], expected_usage)
        self.h.check(label + " original debts, backing, rights and interest history stay intact", rights(), before_rights)
        changes = {}
        def change(role, field, amount):
            current = changes.setdefault(role, {})
            current[field] = current.get(field, 0) + amount
        total = args["lender_interest_refund"] + args["protocol_interest_refund"]
        change(self.role_of(request["source"]["debit_principal"]), "cash_received", total)
        for role, field, source in ((request["lender"], "lender_interest_refund", "lender_from"),
                (request["protocol"], "protocol_interest_refund", "protocol_from")):
            if args[field]:
                change(role, "cash_sent", args[field])
                old_cash[str(request["accounts"][source])] -= args[field]
        old_cash[str(request["accounts"]["refund_destination"])] += total
        self.assert_book_deltas(label, books, changes)
        for address, amount in old_cash.items():
            self.h.check(label + " exact voluntary refund cash " + address, self.h.amount(Pubkey.from_string(address)), amount)
        return result

    def rotate(self, role, seed, name):
        party = self.parties[role]
        old_owner, generation = party["owner"], party["generation"]
        replacement = key(seed)
        self.h.svm.airdrop(replacement.pubkey(), 100_000_000_000)
        operation_id = ident("correction-owner-rotation-" + name)
        receipt = pda(REGISTRY, b"owner-rotation", party["principal"], operation_id)
        self.observe(receipt)
        instruction = self.ix("principal_registry", "rotate_principal_owner",
            dict(principal=party["principal"], current_owner=old_owner.pubkey(),
                new_owner=replacement.pubkey(), receipt=receipt,
                recovery_policy=pda(REGISTRY, b"recovery-policy", party["principal"])),
            args=dict(operation_id=operation_id, expected_authority_generation=generation,
                new_owner=replacement.pubkey()))
        self.send("both current and replacement owners approve " + role + " rotation",
            instruction, [old_owner, replacement])
        party.update(owner=replacement, generation=generation + 1,
            owner_ata=self.h.ata(replacement.pubkey(), self.mint))
        self.observe(party["owner_ata"])
        self.send("create replacement " + role + " owner cash account",
            self.h.ata_ix(replacement.pubkey(), self.mint))
        return old_owner
