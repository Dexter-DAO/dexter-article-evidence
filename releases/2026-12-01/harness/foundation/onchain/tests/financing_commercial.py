#!/usr/bin/env python3
"""New native-v1 financing title, cash, interest, fee and sponsorship checks."""
from financing_fixture import *


class CommercialFixture(FinancingFixture):
    def capital_request(self, name, amount, *, adoption=False, generation=None, number=None):
        party = self.parties["financier"]
        raw = ident(name)
        tag = b"capital-adopt" if adoption else b"capital-contribute"
        receipt = self.receipt(party["principal"], self.operation(tag, party["owner"].pubkey(), raw))
        accounts = dict(owner=party["owner"].pubkey(), principal=party["principal"], custody=party["custody"],
            custody_token=party["custody_token"])
        args = dict(request_id=raw, amount=amount,
            number=self.number(party["custody"]) if number is None else number,
            authority_generation=party["generation"] if generation is None else generation)
        if adoption:
            args["provenance_hash"] = ident("explicit-owner-attestation-for-surplus")
        else:
            accounts["from"] = party["owner_ata"]
        instruction = self.ix("claims_core", "adopt_financier_surplus" if adoption else "contribute_financier_capital",
            accounts, remaining=self.remaining(["financier"]), args=args)
        return dict(instruction=instruction, receipt=receipt, signers=[party["owner"]])

    def execute(self, name, request, reject=False, error=None):
        self.send(name, request["instruction"], request["signers"], reject=reject, error=error, receipt=request["receipt"])

    def refused_with(self, error, program="claims_core"):
        """The last case was refused by exactly `error` and changed nothing the
        harness observes (the harness compares every observed account)."""
        row = self.h.cases[-1]
        code = next(e["code"] for e in self.idls[program].value["errors"] if e["name"] == error)
        logs = (row["result"].get("meta") or {}).get("logs") or []
        self.h.check(row["name"] + ": refused by " + error,
            any(f"Error Code: {error}. Error Number: {code}." in line for line in logs), True)
        self.h.check(row["name"] + ": changes nothing", row["observed_after"], row["observed_before"])

    def assignment(self, tab, run, name, *, consideration=57_000, costs=123, seller="issuer", buyer="assignee"):
        selling, buying, fee = [self.parties[x] for x in (seller, buyer, "fee")]
        raw = ident(name)
        operation = self.operation(b"assign-run", selling["owner"].pubkey(), raw)
        receipt = self.receipt(self.company, operation)
        accounts = dict(seller_owner=selling["owner"].pubkey(), buyer_owner=buying["owner"].pubkey(),
            principal=self.company, seller=selling["principal"], buyer=buying["principal"],
            budget=self.budget, reservation=tab["reservation"],
            claim=tab["claim"], run=run["run"], seller_custody=selling["custody"], buyer_custody=buying["custody"],
            purchase_from=buying["owner_ata"], seller_destination=selling["custody_token"],
            buyer_destination=buying["custody_token"], cost_principal=fee["principal"] if costs else None,
            cost_custody=fee["custody"] if costs else None, cost_destination=fee["custody_token"] if costs else None)
        # Change 5: an assignment is a Tab money step; the Tab's money-step
        # count replaces both the claim revision and the run's ownership revision.
        args = dict(request_id=raw, consideration=consideration, acquisition_costs=costs,
            acquisition_cost_evidence_hash=ident("documented-real-acquisition-cost") if costs else bytes(32),
            expected_steps=self.steps(tab["claim"]),
            seller_owner_generation=selling["generation"], buyer_owner_generation=buying["generation"])
        roles = ["company", seller, buyer] + (["fee"] if costs else [])
        instruction = self.ix("claims_core", "assign_funded_run", accounts, remaining=self.remaining(roles), args=args)
        return dict(instruction=instruction, receipt=receipt, signers=[selling["owner"], buying["owner"]], args=args, accounts=accounts)

    def repayment(self, tab, run, name, amount, *, payer="company", creditor="assignee", maximum_interest=6_000,
            outage=False, expected_steps=None, generation=None, protocol=True, number=None):
        paying, current, take = [self.parties[x] for x in (payer, creditor, "protocol")]
        raw = ident(name)
        operation = self.operation(b"repay-run", paying["owner"].pubkey(), raw)
        receipt = self.receipt(self.company, operation)
        # Change 5: what this payer route has paid the creditor the request
        # names lives in its repayment record, created on the route's first
        # payment; its window numbers the route's payments.
        record = repayment_record_address(run["run"], paying["owner_ata"], current["principal"])
        self.observe(record)
        accounts = dict(repayment_authority=paying["owner"].pubkey(), repayment_principal=paying["principal"],
            principal=self.company, budget=self.budget, reservation=tab["reservation"],
            line=tab["line"], claim=tab["claim"], run=run["run"], creditor_custody=current["custody"],
            destination=current["custody_token"], protocol_custody=take["custody"],
            protocol_destination=take["custody_token"], repayment_record=record)
        accounts["from"] = paying["owner_ata"]
        args = dict(request_id=raw, amount=amount, maximum_interest=maximum_interest,
            expected_steps=self.steps(tab["claim"]) if expected_steps is None else expected_steps,
            repayment_owner_generation=paying["generation"] if generation is None else generation,
            number=self.number(record) if number is None else number, service_without_pool=outage)
        # The protocol flag is retained for historical fixture call sites;
        # accepted sharing terms now fix book membership even when the actual
        # allocation is zero or its destination becomes unavailable.
        terms = self.state("FundedRun", run["run"])["interest_terms"]
        accounts["protocol_custody"] = next((party["custody"] for party in self.parties.values()
            if party.get("custody_token") == terms["protocol_destination"]), None) if terms["protocol_share_bps"] else None
        accounts["protocol_destination"] = terms["protocol_destination"] if terms["protocol_share_bps"] else None
        roles = ["company", payer, creditor]
        if terms["protocol_share_bps"] > 0:
            roles.append(terms["protocol_beneficiary"])
        instruction = self.ix("claims_core", "repay_funded_run", accounts, remaining=self.remaining(roles, outage), args=args)
        return dict(instruction=instruction, receipt=receipt, record=record, signers=[paying["owner"]],
            args=args, accounts=accounts)

    def facility_repayment(self, name, amount, *, maximum_interest=1_800, outage=False, protocol=True, number=None):
        paying, financier, take = [self.parties[x] for x in ("issuer", "financier", "protocol")]
        raw = ident(name)
        operation = self.operation(b"repay-facility", paying["owner"].pubkey(), raw)
        receipt = self.receipt(paying["principal"], operation)
        accounts = dict(repayment_authority=paying["owner"].pubkey(), repayment_principal=paying["principal"],
            issuer=paying["principal"], facility=self.facility, financier_custody=financier["custody"],
            destination=financier["custody_token"], protocol_custody=take["custody"],
            protocol_destination=take["custody_token"])
        accounts["from"] = paying["owner_ata"]
        args = dict(request_id=raw, amount=amount, maximum_interest=maximum_interest,
            expected_facility_revision=self.state("FundingFacility", self.facility)["revision"],
            repayment_owner_generation=paying["generation"],
            # Numbered by the paying principal's own book window.
            number=self.number(paying["book"]) if number is None else number,
            service_without_pool=outage)
        terms = self.state("FundingFacility", self.facility)["interest_terms"]
        accounts["protocol_custody"] = next((party["custody"] for party in self.parties.values()
            if party.get("custody_token") == terms["protocol_destination"]), None) if terms["protocol_share_bps"] else None
        accounts["protocol_destination"] = terms["protocol_destination"] if terms["protocol_share_bps"] else None
        roles = ["issuer", "financier"]
        if terms["protocol_share_bps"] > 0:
            roles.append(terms["protocol_beneficiary"])
        instruction = self.ix("claims_core", "repay_funding_facility", accounts,
            remaining=self.remaining(roles, outage), args=args)
        return dict(instruction=instruction, receipt=receipt, signers=[paying["owner"]],
            args=args, accounts=accounts)

    def fee_credit(self, tab, run, name, amount, *, generation=None, destination=None, outage=False, number=None,
            expected_steps=None):
        """Change 5: a seller-fee credit returns fees collected on one run and is
        bounded by that run's collected fees (spec section 10, item 10)."""
        beneficiary, supplier = self.parties["fee"], self.parties["supplier"]
        raw = ident(name)
        operation = self.operation(b"fee-credit", beneficiary["owner"].pubkey(), raw)
        receipt = self.receipt(beneficiary["principal"], operation)
        accounts = dict(beneficiary_owner=beneficiary["owner"].pubkey(), beneficiary=beneficiary["principal"],
            claim=tab["claim"], run=run["run"], destination=destination or supplier["owner_ata"])
        accounts["from"] = beneficiary["owner_ata"]
        # Change 5 amendment: the fee beneficiary numbers its credits; its book's
        # window admits each number once.
        args = dict(request_id=raw, amount=amount,
            owner_generation=beneficiary["generation"] if generation is None else generation,
            expected_steps=self.steps(tab["claim"]) if expected_steps is None else expected_steps,
            service_without_pool=outage,
            number=self.number(beneficiary["book"]) if number is None else number)
        instruction = self.ix("claims_core", "credit_seller_fee", accounts,
            remaining=self.remaining(["fee", "supplier"], outage), args=args)
        return dict(instruction=instruction, receipt=receipt, signers=[beneficiary["owner"]], args=args,
            run=run, tab=tab, name=name, amount=amount, destination=destination)

    # Change 5, spec section 3.5: close at settlement. Closes are permissionless
    # Tab steps; each returns a deposit to the rent payer recorded at creation.
    def keeper(self):
        """An unrelated closer: closes need no signer but the fee payer."""
        if not hasattr(self, "_keeper"):
            self._keeper = key(141)
            self.h.svm.airdrop(self._keeper.pubkey(), 10_000_000_000)
        return self._keeper

    def lamports(self, address):
        account = self.h.svm.get_account(address)
        return 0 if account is None else account.lamports

    def closes(self, tab, runs, records=()):
        """The settled Tab's closes in order: each run, then each repayment
        record (run, record), whose close waits for its run, then the Tab with
        its Registry hold, which waits for every run and record. A record not
        yet on chain is created by the settling step in the same transaction, so
        its rent payer is that transaction's payer."""
        def payer_of(address, kind, default=None):
            account = self.h.svm.get_account(address)
            if account is None:
                assert default is not None, (kind, str(address), "not on chain")
                return default
            reader = self.registry if kind == "Reservation" else self.core
            return reader.read(self.h.svm, address, kind)["deposit_payer"]
        claim = self.state("FundedClaim", tab["claim"])
        instructions = []
        for run in runs:
            instructions.append(self.ix("claims_core", "close_run",
                dict(claim=tab["claim"], run=run, run_payer=payer_of(run, "FundedRun"))))
        for run, record in records:
            instructions.append(self.ix("claims_core", "close_repayment_record", dict(claim=tab["claim"], run=run,
                record=record, record_payer=payer_of(record, "RepaymentRecord", self.h.payer.pubkey()))))
        instructions.append(self.ix("claims_core", "close_tab", dict(claim=tab["claim"],
            tab_payer=claim["deposit_payer"], hold=tab["reservation"], mandate=claim["terms"]["mandate"],
            hold_payer=payer_of(tab["reservation"], "Reservation"),
            bill=None, bill_payer=None, binding=None, binding_payer=None)))
        return instructions

    def settle_and_close(self, label, tab, runs, records=(), *, settling=None, signers=(), closer=None):
        """Send the Tab's closes appended to its settling instruction (ordinary
        settlement) or alone (a separate permissionless close, paid by
        `closer`), then prove every record is gone, each deposit reached its
        recorded payer, the Tab's history ended at TabClosed and the mandate's
        closed-Tab chain folded it in."""
        claim = self.state("FundedClaim", tab["claim"])
        mandate_before = self.registry.read(self.h.svm, claim["terms"]["mandate"], "Mandate")
        closing = [record for _, record in records] + list(runs) + [tab["claim"], tab["reservation"]]
        deposits = {}
        for address in closing:
            account = self.h.svm.get_account(address)
            if account is None:
                continue  # created and closed within this transaction: net zero
            kind = {str(tab["reservation"]): "Reservation"}.get(str(address))
            if kind is None:
                kind = ("FundedClaim" if address == tab["claim"] else "FundedRun" if address in runs
                    else "RepaymentRecord")
            payer = (self.registry if kind == "Reservation" else self.core).read(self.h.svm, address, kind)["deposit_payer"]
            deposits[str(payer)] = deposits.get(str(payer), 0) + account.lamports
        instructions = ([settling["instruction"]] if settling else []) + self.closes(tab, runs, records)
        original = self.h.payer
        if closer is not None:
            self.h.payer = closer
        try:
            fee_payer = self.h.payer.pubkey()
            before = {payer: self.lamports(Pubkey.from_string(payer)) for payer in {*deposits, str(fee_payer)}}
            self.send(label, instructions, list((settling or {}).get("signers", ())) + list(signers),
                receipt=(settling or {}).get("receipt"))
        finally:
            self.h.payer = original
        if self.h.svm.get_account(tab["claim"]) is not None:
            left = self.state("FundedClaim", tab["claim"])
            facts = {field: left[field] for field in ("remaining", "payable", "debt", "interest_outstanding",
                "fee_authority_remaining", "open_runs", "open_records")}
            facts["hold_remaining"] = self.registry.read(self.h.svm, tab["reservation"], "Reservation")["remaining"]
            for address in runs:
                if self.h.svm.get_account(address) is not None:
                    state = self.state("FundedRun", address)
                    facts[str(address)] = dict(principal=state["principal"], interest=state["interest"],
                        gross_earned=state["gross_earned"], gross_paid=state["gross_paid"],
                        corrections=state["corrections"])
            raise AssertionError((label, "the Tab did not close; closes were no-ops", facts))
        fee = self.h.cases[-1]["result"]["fee"]
        self.h.cases[-1]["change5_close"] = dict(tab=str(tab["claim"]), appended_to_settlement=settling is not None,
            fee_payer=str(fee_payer), fee=fee, deposits_by_payer=deposits,
            closed=[str(address) for address in closing])
        for payer, amount in sorted(deposits.items()):
            expected = before[payer] + amount - (fee if payer == str(fee_payer) else 0)
            self.h.check(label + ": deposits return to recorded payer " + payer, self.lamports(Pubkey.from_string(payer)), expected)
        if str(fee_payer) not in deposits:
            self.h.check(label + ": the closer pays only the transaction fee",
                self.lamports(fee_payer), before[str(fee_payer)] - fee)
        for address in closing:
            self.h.check(label + ": closed record is gone " + str(address), self.h.svm.get_account(address) is None
                or self.h.svm.get_account(address).lamports == 0, True)
        closed = [value for case, event, value in self.h.ledger.events if case == label and event == "TabClosed"]
        self.h.check(label + ": one TabClosed ends the Tab's history", len(closed), 1)
        self.h.check(label + ": TabClosed names the Tab", closed[0]["header"]["tab"], tab["claim"])
        self.h.check(label + ": TabClosed returns the Tab deposit to its payer", closed[0]["tab_payer"], claim["deposit_payer"])
        mandate = self.registry.read(self.h.svm, claim["terms"]["mandate"], "Mandate")
        self.h.check(label + ": mandate counts the closed Tab", mandate["closed_tabs"], mandate_before["closed_tabs"] + 1)
        link = hashlib.sha256(b"DEXTER:CLOSED-TAB:1" + bytes(mandate_before["closed_tabs_head"]) + bytes(tab["claim"])
            + u32(closed[0]["steps"]) + bytes(closed[0]["prior_fingerprint"])).digest()
        self.h.check(label + ": mandate's closed-Tab chain folds in the Tab's final fingerprint",
            mandate["closed_tabs_head"], link)
        self.closed = getattr(self, "closed", []) + [dict(label=label, tab=str(tab["claim"]), fee_payer=str(fee_payer),
            fee=fee, deposits=deposits, appended=settling is not None, steps=closed[0]["steps"])]
        return closed[0]


def exercise(f):
    f.setup()
    financier = f.parties["financier"]
    f.transfer_tokens("fund disposable current financier owner contribution", financier["owner_ata"], 5_000)
    f.execute("capital contribution refuses stale owner generation", f.capital_request("capital-stale-owner", 5_000, generation=2), True)
    contributed = f.capital_request("new-authenticated-owner-capital", 5_000)
    f.execute("owner contribution records actual token inflow and allocated own capital", contributed)
    # Change 5 amendment: a landed number is never applied again (NumberUsed).
    f.execute("contribution retry works even after source cash is exhausted", contributed, True, "NumberUsed")
    data = check_receipt(f.core, f.h.svm, contributed["receipt"], f.h.ledger)
    f.h.check("capital receipt preserves true transfer amount", data["capital_token_inflow"], 5_000)
    f.h.check("capital receipt names actual owner debit", data["capital_from"], financier["owner_ata"])
    f.transfer_tokens("unsolicited surplus is only a token balance change", financier["custody_token"], 77)
    f.h.check("unsolicited cash is not allocated by mere arrival", f.state("FinancierCustody", financier["custody"])["accounted_cash"], 1_005_000)
    f.execute("owner cannot allocate more than actual surplus", f.capital_request("too-much-surplus", 78, adoption=True), True)
    adopted = f.capital_request("owner-adopts-provenance-bound-surplus", 77, adoption=True)
    f.execute("owner explicitly allocates surplus with provenance without inventing an inflow", adopted)
    f.execute("surplus allocation receipt retry does not allocate twice", adopted, True, "NumberUsed")
    f.positions("financier", capital_allocated=1_005_077, cash_received=5_000)

    tab = f.acceptance("commercial-delivery-title")
    f.accept(tab)
    f.exercise_fee_parent(tab)
    # Change 5: the second child Tab settled by its full release; anyone may
    # close it (no run, no repayment) and its deposits return to its payers.
    f.settle_and_close("anyone closes the second fee child Tab after its full unused release",
        f.tabs["second-fee-child"], [], closer=f.keeper())
    run = f.earn(tab, "commercial-completed-run", 60_000)
    # Change 5: a run reads its supplier payment wallet from its Tab's terms.
    original_supplier = f.state("FundedClaim", tab["claim"])["terms"]["supplier"]
    assigned = f.assignment(tab, run, "whole-residual-assignment")
    f.execute("current creditor assigns delivered whole residual for actual consideration and costs", assigned)
    # Change 5 amendment: a landed Tab step is refused on retry (TabStale).
    f.execute("assignment historical retry preserves title and cash", assigned, True, "TabStale")
    title = f.state("FundedRun", run["run"])
    f.h.check("receivable belongs to current financier after assignment", title["current_creditor"], f.parties["assignee"]["principal"])
    f.h.check("assignment keeps supplier entitled to the same unpaid gross", title["gross_earned"] - title["gross_paid"], 60_000)
    f.h.check("assignment never changes original supplier payment destination",
        f.state("FundedClaim", tab["claim"])["terms"]["supplier"], original_supplier)
    f.h.check("acquisition basis includes only actual paid consideration and evidenced costs", title["acquisition_basis"], 57_123)
    f.execute("former creditor cannot reassign someone else's residual", f.assignment(tab, run, "stale-creditor-assignment"), True)
    f.positions("issuer", owned_principal=0, unpaid_supplier=60_000, cash_received=57_000)
    f.positions("assignee", owned_principal=60_000, cash_sent=57_123)

    bad_sponsor = dict(payer="supplier", funding_source="EarnedSupplierProceeds",
        overrides=dict(native_cost_lamports=600_001, reimbursement=60_001, maximum_total_charge=60_051))
    f.collect(f.collection(tab, run, 60_000, sponsor=bad_sponsor), reject=True,
        label="sponsorship greater than newly earned proceeds rolls back every payment leg")
    bad_sponsor = dict(payer="supplier", funding_source="EarnedSupplierProceeds", overrides=dict(authority_generation=2))
    f.collect(f.collection(tab, run, 60_000, sponsor=bad_sponsor), reject=True,
        label="unapproved current-owner sponsorship refuses and rolls back earned transfer")
    f.collect(f.collection(tab, run, 60_000, sponsor=dict(payer="company", funding_source="OwnerCash")), reject=True,
        label="governed wallet bundle refuses an unqualified owner-cash reimbursement source")
    sponsored = f.collection(tab, run, 60_000, sponsor=dict(payer="supplier", funding_source="EarnedSupplierProceeds"))
    f.collect(sponsored, label="successful wallet supplier collection reimburses approved token cost and margin")
    receipt = check_receipt(f.core, f.h.svm, sponsored["receipt"], f.h.ledger)
    f.h.check("gross-to-net supplier credit is separate from sponsorship debit", receipt["supplier_net"], 59_171)
    f.h.check("approved sponsor reimbursement is exact", receipt["sponsor_reimbursement"], 500)
    f.h.check("approved sponsor margin is exact", receipt["sponsor_margin"], 50)
    f.h.check("supplier receives actual final tokens after both agreed charges", f.h.amount(f.parties["supplier"]["owner_ata"]), 58_621)
    f.h.check("sponsor custody receives exact approved charge", f.h.amount(f.parties["sponsor"]["custody_token"]), 550)
    f.h.check("supplier entitlement fulfilled while company debt survives", f.state("FundedClaim", tab["claim"])["debt"], 60_000)
    # Change 5 amendment: rebuilt against fresh state, the landed collection is
    # refused because its paid_before range is already paid.
    replay = f.collection(tab, run, 60_000, paid_before=0)
    f.collect(replay, reject=True, label="same collection can recover without reapproving or recharging sponsorship")
    f.refused_with("FundingTerms")
    f.h.check("sponsorship can only be charged once", f.h.amount(f.parties["sponsor"]["custody_token"]), 550)
    f.positions("sponsor", cash_received=550, sponsor_reimbursement=500, sponsor_margin=50)
    f.positions("supplier", supplier_receivable=0, cash_received=59_171, cash_sent=550, seller_fees_paid=829)
    f.release(tab, "commercial-unused-work", 40_000)

    escrow_facility = f.open_facility("issuer", "sponsor-owner-cash", external=False)
    escrow_line, escrow_policy = f.open_line(escrow_facility, "sponsor-owner-cash")
    f.grant(escrow_facility, 1)
    escrow_tab = f.acceptance("sponsored-escrow", cap=1_000, maximum_interest=0, index=1,
        financier="issuer", facility=escrow_facility, line=escrow_line, policy=escrow_policy, fees=False)
    f.accept(escrow_tab)
    escrow_run = f.earn(escrow_tab, "sponsored-escrow-run", 1_000)
    escrow_collection = f.collection(escrow_tab, escrow_run, 1_000,
        sponsor=dict(payer="company", funding_source="OwnerCash"))
    f.collect(escrow_collection, label="escrow alternative sponsors collection from separately approved owner cash")
    escrow_data = check_receipt(f.core, f.h.svm, escrow_collection["receipt"], f.h.ledger)
    f.h.check("owner-cash sponsorship leaves supplier credit intact", escrow_data["supplier_net"], 1_000)
    f.h.check("owner-cash sponsorship is not a supplier-proceeds deduction", escrow_data["supplier_proceeds_reimbursement"], 0)
    escrow_repayment = f.repayment(escrow_tab, escrow_run, "repay-sponsored-escrow", 1_000, creditor="issuer", maximum_interest=0)
    # Change 5: the settling repayment carries the Tab's closes (spec 3.5);
    # the repayment record it creates closes in the same transaction.
    f.settle_and_close("company repays distinct issuer-owned capital without external self-debt", escrow_tab,
        [escrow_run["run"]], [(escrow_run["run"], escrow_repayment["record"])], settling=escrow_repayment)

    f.advance(YEAR)
    f.execute("repayment cannot select former creditor after title assignment",
        f.repayment(tab, run, "wrong-creditor-repayment", 1_000, creditor="issuer"), True)
    f.execute("payer accepted interest ceiling remains enforceable",
        f.repayment(tab, run, "too-low-interest-authorization", 1_000, maximum_interest=999), True)
    partial = f.repayment(tab, run, "third-party-interest-service", 1_000, payer="issuer")
    f.execute("ordinary authorized third-party cash services buyer interest without company approval", partial)
    data = check_receipt(f.core, f.h.svm, partial["receipt"], f.h.ledger)
    f.h.check("repayment receipt distinguishes actual payer from company debtor", data["debit_principal"], f.parties["issuer"]["principal"])
    f.h.check("partial interest is allocated only from cash collected", data["protocol_interest"], 370)
    f.h.check("interest-only payment preserves customer principal", data["principal_paid"], 0)
    f.h.check("one year of accepted synthetic borrower interest", f.state("FundedRun", run["run"])["interest"]["accrued"], 6_000)
    f.h.check("buyer repayment leaves issuer-financier draw untouched", f.state("FundingFacility", f.facility)["drawn"], 60_000)
    final = f.repayment(tab, run, "customer-clears-title-current-owner", 65_000, maximum_interest=5_000)
    f.execute("company repays remaining principal and interest to current creditor", final)
    f.execute("repayment historical receipt is recovered without repeat debit", final, True, "NumberUsed")
    f.h.check("current creditor receives principal plus retained collected interest", f.h.amount(f.parties["assignee"]["custody_token"]), 63_780)
    f.h.check("protocol take is allocated from actual borrower interest", f.h.amount(f.parties["protocol"]["custody_token"]), 2_220)
    f.h.check("original supplier remains fully paid after all financing changes", f.state("FundedRun", run["run"])["gross_paid"], 60_000)
    f.positions("company", customer_principal=0, interest_owed=0, credit_charge_exposure=0, customer_reserved=0, cash_sent=66_550)
    f.positions("assignee", owned_principal=0, interest_owned=0, cash_received=63_780, lender_interest=3_780)

    f.freeze(f.parties["protocol"]["custody_token"])
    waived_take = f.facility_repayment("facility-service-with-protocol-unavailable", 100, maximum_interest=100, protocol=False)
    f.execute("frozen protocol take cannot block accepted financing repayment", waived_take)
    waived_receipt = check_receipt(f.core, f.h.svm, waived_take["receipt"], f.h.ledger)
    f.h.check("unavailable protocol take is permanently waived for that collection", waived_receipt["protocol_waived"], 37)
    f.h.check("unavailable protocol receives no tokens", waived_receipt["protocol_interest"], 0)
    f.freeze(f.parties["protocol"]["custody_token"], False)
    facility = f.facility_repayment("issuer-clears-distinct-facility-debt", 61_700, maximum_interest=1_700)
    f.execute("issuer separately repays external financier principal and accrued funding interest", facility)
    # Change 5: the exact retry names the facility's stale revision; a rebuild
    # would meet the payer's book window (NumberUsed, double_charge.py).
    f.execute("facility repayment receipt retry cannot debit twice", facility, True, "FundingRevision")
    f.h.check("issuer facility principal is independently extinguished", f.state("FundingFacility", f.facility)["drawn"], 0)
    f.h.check("restoring protocol availability does not revive waived take", f.h.amount(f.parties["protocol"]["custody_token"]), 2_849)
    f.positions("financier", facility_assets=0, interest_owned=0, lender_interest=1_171, cash_received=66_171)
    f.positions("issuer", facility_debt=0, interest_owed=0, cash_sent=63_800)
    f.positions("protocol", cash_received=2_849, protocol_interest=2_849)

    # Change 5: the run itself counts the fees credited on it (seller_fee_credited);
    # every other run fact (debt, title, interest) and the hold, budget and
    # facility must be byte-for-byte unchanged by credits.
    def debt_facts():
        title = dict(f.state("FundedRun", run["run"]))
        title.pop("seller_fee_credited")
        return dict(run=title, accounts=f.h.snapshot([tab["reservation"], f.budget, f.facility]))
    before_debt = debt_facts()
    f.execute("fee credit cannot exceed the original actual collection",
        f.fee_credit(tab, run, "oversized-fee-credit", 830), True)
    f.execute("fee credit cannot redirect supplier funds to another owner",
        f.fee_credit(tab, run, "wrong-fee-credit-route", 829,
            destination=f.parties["issuer"]["owner_ata"]), True)
    first_credit = f.fee_credit(tab, run, "seller-fee-credit-first", 400)
    f.execute("fee beneficiary returns a first actual portion to original supplier", first_credit)
    f.execute("fee-credit receipt recovers without a duplicate return", first_credit, True, "TabStale")
    # Change 5 amendment evidence: the same credit rebuilt against fresh state
    # keeps its number, which the beneficiary's book already admitted.
    rebuilt = f.fee_credit(tab, run, "seller-fee-credit-first", 400, number=first_credit["args"]["number"])
    f.h.check("rebuilt seller-fee credit names a fresh step count", rebuilt["args"]["expected_steps"],
        f.state("FundedClaim", tab["claim"])["money_steps"])
    f.execute("a rebuilt seller-fee credit with its landed number is refused", rebuilt, True, "NumberUsed")
    rest_credit = f.fee_credit(tab, run, "seller-fee-credit-remainder", 429)
    f.h.check("the next seller-fee credit takes a fresh number", rest_credit["args"]["number"], first_credit["args"]["number"] + 1)
    f.execute("fee beneficiary returns the remaining actual collected fee", rest_credit)
    f.h.check("fee credits preserve debt, title, budget and facility facts", debt_facts(), before_debt)
    f.h.check("fee credits are counted on the run that collected them",
        f.state("FundedRun", run["run"])["seller_fee_credited"], 829)
    f.h.check("fee state distinguishes returned fees from new credit capacity", f.state("FundedClaim", tab["claim"])["seller_fee_state"]["credited"], 829)
    f.h.check("original supplier receives exact cumulative fee credit", f.h.amount(f.parties["supplier"]["owner_ata"]), 60_450)
    f.positions("supplier", seller_fees_paid=829, seller_fee_credits_received=829, cash_received=61_000, cash_sent=550)
    f.positions("fee", seller_fees=829, seller_fee_refunds=829, cash_received=952, cash_sent=829)
    f.execute("returned seller fees cannot be returned a second time under a different ID",
        f.fee_credit(tab, run, "seller-fee-credit-overrun", 1), True)
    f.h.check("full fee credit never refills the standing seller authorization", f.fee_allocated(), 2_069)
    f.fee_parent_owner_change()
    f.h.check("financing fee lifetime allocation is not refilled by repayment or refunds",
        f.state("CustomerCreditLine", f.line)["allocated_fee_caps"], 10_000)
    f.h.check("Registry retains consumed principal plus earned interest",
        f.registry.read(f.h.svm, f.budget, "Budget")["consumed"], 67_000)
    f.h.check("Registry frees only never-earned authority",
        f.registry.read(f.h.svm, f.budget, "Budget")["reserved"], 0)
    # Change 5: fee credits landed after full repayment, so the Tab stayed open
    # for them (spec 3.5, item 9); now a third party closes it in one transaction.
    f.settle_and_close("keeper closes the fully repaid and fee-credited commercial Tab", tab, [run["run"]],
        [(run["run"], partial["record"]), (run["run"], final["record"])], closer=f.keeper())
    f.catch_up()


def main():
    f = CommercialFixture()
    try:
        exercise(f)
    except Exception as error:
        f.finish("financing-commercial", error=error)
        raise
    f.finish("financing-commercial")


if __name__ == "__main__":
    main()
