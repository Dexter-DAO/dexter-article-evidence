#!/usr/bin/env python3
"""Recursive enterprise among independent principals, on the existing programs.

A customer buys an outcome from a prime contractor. The prime buys from two
suppliers and from an integrator. The integrator is itself a coordinator: it
buys from two more suppliers. Three separate lenders back the three levels,
each behind its own credit issuer. Every principal has its own owner key, its
own books and its own token account; the two coordinators and the three
issuers start with no tokens.

  level 1  customer   -> prime                      lender 1 / issuer 1
  level 2  prime      -> supplier A, supplier B,
                         integrator                 lender 2 / issuer 2
  level 3  integrator -> supplier C, supplier D     lender 3 / issuer 3

Two runs, each on a fresh chain:

  recursive-enterprise-base     every order is delivered in full
  recursive-enterprise-stress   one supplier fails, deliveries are partial, two
                                agents are revoked or replaced, and every
                                misuse this file can state is sent and refused

Nothing here adds a mechanism. Every transaction is an instruction of the
compiled PrincipalRegistry, ClaimsCore, PoolIssuer programs and the retained
Swig wallet, built by the helpers the existing suites use (commit_legs.py,
financing_commercial.py, evidence_billing.py). This file adds only: a larger
cast, parameters the shared helpers hard-code (limits, rates, dates), an
independent Python model of what every balance should be, and a check after
every accepted transaction that each lender's tokens cover what it has
promised. No account bytes are written from the harness. The clock moves
forward only.

Refusals are checked as in commit_legs.py: transaction error, first failing
program frame, Anchor error name and number from that frame's log, and
byte-identical state for every writable account except the fee payer.

Run in a prepared checkout:
  <python> foundation/onchain/tests/recursive_enterprise.py
Record:
  <python> foundation/onchain/tests/recursive_enterprise.py --record <directory>
"""
from commit_legs import *
from financing_commercial import CommercialFixture
from evidence_billing import EvidenceBillingFixture
from tab_closes import close_tab_instruction, close_run_instruction, close_record_instruction

DAY = 86_400
TERM = 60 * DAY                      # every order, permission and enrollment ends on day 60
BUYER_RATE_BPS = 1_200               # a buyer pays its credit issuer 12% a year
LENDER_RATE_BPS = 800                # an issuer pays its lender 8% a year
PROTOCOL_SHARE_BPS = 1_000           # the protocol takes 10% of interest actually collected
INTEREST_ROOM_BPS = 200              # each order reserves room for interest up to 2% of its maximum

CAST = (
    ("customer", "the customer"),
    ("prime", "the prime contractor"),
    ("integrator", "the integrator"),
    ("supplier_a", "supplier A"),
    ("supplier_b", "supplier B"),
    ("supplier_c", "supplier C"),
    ("supplier_d", "supplier D"),
    ("lender_1", "lender 1"),
    ("lender_2", "lender 2"),
    ("lender_3", "lender 3"),
    ("issuer_1", "credit issuer 1"),
    ("issuer_2", "credit issuer 2"),
    ("issuer_3", "credit issuer 3"),
    ("protocol", "the protocol"),
)
LABEL = dict(CAST)
LEVELS = {
    1: dict(buyer="customer", lender="lender_1", issuer="issuer_1"),
    2: dict(buyer="prime", lender="lender_2", issuer="issuer_2"),
    3: dict(buyer="integrator", lender="lender_3", issuer="issuer_3"),
}
# name -> (level, seller, maximum)
ORDERS = {
    "outcome": (1, "prime", 1_000_000),
    "part-a": (2, "supplier_a", 200_000),
    "part-b": (2, "supplier_b", 150_000),
    "subsystem": (2, "integrator", 400_000),
    "part-c": (3, "supplier_c", 180_000),
    "part-d": (3, "supplier_d", 120_000),
}
CUSTOMER_CASH = 1_030_000            # the customer's own money, held outside until it repays


def interest_room(cap):
    return cap * INTEREST_ROOM_BPS // 10_000


def level_total(level, orders=ORDERS):
    return sum(cap for _, (n, _, cap) in orders.items() if n == level)


def level_room(level, orders=ORDERS):
    return sum(cap + interest_room(cap) for _, (n, _, cap) in orders.items() if n == level)


def simple_interest(principal, rate_bps, seconds):
    """Independent of the programs: simple interest, rounded down to a whole unit."""
    return principal * rate_bps * seconds // (10_000 * YEAR)


def protocol_cut(interest):
    return interest * PROTOCOL_SHARE_BPS // 10_000


class Enterprise(CommitLegs, CommercialFixture, EvidenceBillingFixture):
    def __init__(self):
        super().__init__()
        # Replace the shared fixture's eight fixed parties with this cast.
        self.parties, self.protected = {}, set()
        for seed, (name, _) in enumerate(CAST, start=150):
            owner = key(seed)
            self.h.svm.airdrop(owner.pubkey(), 100_000_000_000)
            principal_id = ident("principal-" + name)
            principal = pda(REGISTRY, b"principal", owner.pubkey(), principal_id)
            party = dict(name=name, owner=owner, principal_id=principal_id, principal=principal, generation=1)
            party["book"] = pda(CORE, b"financial-book", principal, self.mint)
            party["projection"] = pda(POOL, b"financial-projection", party["book"])
            party["owner_ata"] = self.h.ata(owner.pubkey(), self.mint)
            self.parties[name] = party
            self.observe(principal, party["book"], party["projection"], party["owner_ata"])
        for seed, level in zip((180, 182, 184), LEVELS.values()):
            buyer = self.parties[level["buyer"]]
            buyer["agents"] = [key(seed), key(seed + 1)]
            buyer["budget"] = pda(REGISTRY, b"budget", buyer["principal"], self.mint)
            buyer["actors"] = [pda(REGISTRY, b"actor", buyer["principal"], ident("actor-" + str(i))) for i in (1, 2)]
            self.observe(buyer["budget"], *buyer["actors"])
        self.observe(self.funder)
        self.levels = {n: dict(level) for n, level in LEVELS.items()}
        self.fee_agreements = {"main": dict(agreement_hash=ident("no-seller-fee-agreed"))}
        self.company = self.budget = self.facility = self.line = self.assignment_policy = None
        self.actors, self.mandates, self.agent, self.agent2 = [], [], None, None
        self.outsider = key(200)
        self.h.svm.airdrop(self.outsider.pubkey(), 100_000_000_000)
        self.audits = 0
        self.charges = {}
        self.all_tabs = {}
        self.timeline = []
        self.model = {}
        self.day = 0

    # -- who is dealing ------------------------------------------------------
    @contextlib.contextmanager
    def deal(self, level, seller=None):
        """Point the shared helpers' fixed role names at one level's parties.
        The helpers read parties["company"/"issuer"/"financier"/"supplier"/"fee"]
        and self.company/budget/actors/agent/facility/line; nothing else changes."""
        data = self.levels[level]
        buyer = self.parties[data["buyer"]]
        aliases = dict(company=buyer, issuer=self.parties[data["issuer"]], financier=self.parties[data["lender"]],
            fee=self.parties["protocol"])
        if seller is not None:
            aliases["supplier"] = self.parties[seller]
        saved = (dict(self.parties), self.company, self.budget, self.actors, self.agent, self.agent2,
            self.mandates, self.facility, self.line, self.assignment_policy)
        self.parties.update(aliases)
        self.company, self.budget, self.actors = buyer["principal"], buyer["budget"], buyer["actors"]
        self.agent, self.agent2 = buyer["agents"]
        self.mandates = [data.get("permission")] * 2
        self.facility, self.line, self.assignment_policy = data.get("facility"), data.get("line"), data.get("policy")
        try:
            yield data
        finally:
            (parties, self.company, self.budget, self.actors, self.agent, self.agent2,
                self.mandates, self.facility, self.line, self.assignment_policy) = saved
            for name in aliases:
                if name in parties: self.parties[name] = parties[name]
                else: self.parties.pop(name, None)

    def on(self, order):
        tab = self.tabs[order]
        return self.deal(tab["level"], tab["seller"])

    # -- every accepted transaction is followed by the backing audit -----------
    def send(self, label, instruction, signers=(), **options):
        result = super().send(label, instruction, signers, **options)
        if not (options.get("reject") or options.get("error")):
            self.audit(label)
        return result

    def custody_facts(self, name):
        party = self.parties[name]
        state = self.state("FinancierCustody", party["custody"])
        return dict(tokens=self.h.amount(party["custody_token"]), accounted=state["accounted_cash"],
            unused=state["unused"], payable=state["payable"],
            promised=state["unused"] + state["payable"], free=state["accounted_cash"] - state["unused"] - state["payable"])

    def audit(self, label):
        """After each accepted transaction: every lender's tokens cover its
        accounted cash, its accounted cash covers what it has promised, and what
        it has promised equals the open orders it backs, counted one by one."""
        for level in self.levels.values():
            party = self.parties[level["lender"]]
            if "custody" not in party or self.h.svm.get_account(party["custody"]) is None:
                continue
            facts = self.custody_facts(level["lender"])
            backed = unused = payable = 0
            for tab in self.tabs.values():
                if tab.get("lender") != level["lender"] or self.h.svm.get_account(tab["claim"]) is None:
                    continue
                claim = self.state("FundedClaim", tab["claim"])
                unused += claim["remaining"]; payable += claim["payable"]; backed += 1
            assert facts["tokens"] >= facts["accounted"] >= facts["promised"], (label, level["lender"], facts)
            assert (facts["unused"], facts["payable"]) == (unused, payable), (label, level["lender"], facts, unused, payable)
            self.audits += 1

    # -- clock ---------------------------------------------------------------
    def to_day(self, day, what):
        assert day >= self.day
        self.day, self.now = day, NOW + day * DAY
        self.h.svm.set_clock(Clock(100 + day * DAY, NOW, 0, 0, self.now))
        self.h.check(f"clock is day {day}: {what}", self.h.svm.get_clock().unix_timestamp, NOW + day * DAY)
        self.mark(f"day {day}: {what}")

    def balances(self):
        """Every token account in the scenario, by holder."""
        result = {}
        for name, _ in CAST:
            party = self.parties[name]
            result[name] = dict(owner=self.h.amount(party["owner_ata"]),
                custody=self.h.amount(party["custody_token"]) if "custody_token" in party else 0)
        result["mint_reserve"] = dict(owner=self.h.amount(self.funder), custody=0)
        return result

    def mark(self, moment):
        """One row of the capital timeline: where every unit sits at this moment."""
        row = dict(moment=moment, day=self.day, balances=self.balances(), lenders={}, debts={})
        for n, level in self.levels.items():
            if "facility" not in level:
                continue
            facts = self.custody_facts(level["lender"])
            facility = self.state("FundingFacility", level["facility"])
            line = self.state("CustomerCreditLine", level["line"])
            row["lenders"][level["lender"]] = dict(facts, lent_to_issuer=facility["drawn"])
            row["debts"][level["buyer"]] = dict(owed_to=level["issuer"], principal=line["principal_outstanding"],
                held_for_orders=line["reserved"])
        self.timeline.append(row)


    def structure(self):
        """Who stands where, read back from the records the programs wrote."""
        registry_read = lambda address, kind: self.registry.read(self.h.svm, address, kind)
        owners = {str(party["owner"].pubkey()): name for name, party in self.parties.items() if name in LABEL}
        principals = {str(party["principal"]): name for name, party in self.parties.items() if name in LABEL}
        custodies = {str(party["custody"]): name for name, party in self.parties.items() if name in LABEL and "custody" in party}
        result = dict(principals=[], permissions=[], facilities=[], credit_lines=[], orders=[])
        for name, label in CAST:
            party = self.parties[name]
            state = registry_read(party["principal"], "Principal")
            result["principals"].append(dict(name=name, label=label, principal=str(party["principal"]),
                owner=str(state["owner"]), owner_generation=state["authority_generation"]))
        for n, level in self.levels.items():
            buyer = self.parties[level["buyer"]]
            budget = registry_read(buyer["budget"], "Budget")
            facility = self.state("FundingFacility", level["facility"])
            line = self.state("CustomerCreditLine", level["line"])
            result["facilities"].append(dict(level=n, lender=principals[str(facility["financier"])],
                issuer=principals[str(facility["issuer"])], limit=facility["commitment_limit"],
                reserved=facility["reserved"], lent=facility["drawn"],
                annual_rate_bps=facility["interest_terms"]["annual_rate_bps"]))
            result["credit_lines"].append(dict(level=n, buyer=principals[str(line["company"])],
                issuer=principals[str(line["issuer"])], limit=line["limit"], reserved=line["reserved"],
                annual_rate_bps=line["interest_terms"]["annual_rate_bps"],
                budget=dict(ceiling=budget["ceiling"], held=budget["reserved"], consumed=budget["consumed"])))
        for name, tab in self.all_tabs.items():
            if self.h.svm.get_account(tab["claim"]) is None:
                continue
            claim = self.state("FundedClaim", tab["claim"])
            mandate = registry_read(claim["terms"]["mandate"], "Mandate")
            actor = registry_read(mandate["actor"], "Actor")
            result["orders"].append(dict(order=name, buyer=principals[str(claim["terms"]["principal"])],
                seller=principals[str(claim["supplier_principal"])], seller_payout_key_owner=owners[str(claim["terms"]["supplier"])],
                lender=custodies[str(claim["custody"])], issuer=principals[str(claim["issuer"])],
                maximum=claim["terms"]["cap"], held=claim["remaining"], expires_day=(claim["terms"]["expires_at"] - NOW) // DAY,
                evidence_order="bill" in tab, agent_key=str(actor["current_key"]), agent_active=actor["active"],
                permission=dict(per_order_limit=mandate["per_operation_limit"],
                    sellers=sorted(owners[str(k)] for k in mandate["sellers"][:mandate["seller_count"]]),
                    facility_lender=principals[str(self.state("FundingFacility", mandate["source"])["financier"])],
                    expires_day=(mandate["expires_at"] - NOW) // DAY)))
        return result

    def holders(self):
        """Token account -> (holder, kind) for every account in the scenario."""
        result = {str(self.funder): ("mint_reserve", "reserve"),
            str(self.h.ata(self.outsider.pubkey(), self.mint)): ("unrelated_account", "owner")}
        for name, _ in CAST:
            party = self.parties[name]
            result[str(party["owner_ata"])] = (name, "owner")
            if "custody_token" in party:
                result[str(party["custody_token"])] = (name, "wallet" if party.get("profile") == 1 else "custody")
        return result

    def flows(self, start):
        """Every token transfer in accepted transactions from case `start` on,
        read from the recorded transactions and their inner instructions."""
        holders, moves = self.holders(), []
        for index, row in enumerate(self.h.cases[start:], start):
            if row["expected"] == "reject":
                continue
            keys, raw = row["account_keys"], row["result"]
            found = [(item["program_id"], bytes.fromhex(item["data_hex"]), [m["pubkey"] for m in item["ordered_metas"]])
                for item in row["instructions"]]
            for group in (raw.get("meta") or raw).get("inner_instructions") or []:
                for inner in group:
                    instruction = inner["instruction"]
                    data, accounts = instruction["data"], instruction["accounts"]
                    found.append((keys[instruction["programIdIndex"]], bytes(data[1:]), [keys[i] for i in accounts[1:]]))
            for program, data, accounts in found:
                if program != str(TOKEN) or not data or data[0] != 12:
                    continue
                source, destination = accounts[0], accounts[2]
                assert source in holders and destination in holders, (row["name"], source, destination)
                moves.append(dict(case=index, name=row["name"], amount=struct.unpack_from("<Q", data, 1)[0],
                    source=holders[source][0], source_kind=holders[source][1],
                    destination=holders[destination][0], destination_kind=holders[destination][1]))
        return moves

    # -- setup ---------------------------------------------------------------
    def register(self):
        for name, label in CAST:
            party = self.parties[name]
            self.send(f"setup: {label} registers as a principal with its own owner key",
                self.ix("principal_registry", "create_principal",
                    dict(owner=party["owner"].pubkey(), principal=party["principal"]),
                    args=dict(principal_id=party["principal_id"], domain=self.domain, kind=1,
                        governing_policy=ident("single-owner-ed25519-profile"))), [party["owner"]])
            self.send(f"setup: {label}'s financial book is opened",
                self.ix("claims_core", "initialize_finance_book", dict(book=party["book"]), principal=party["principal"]))
            self.send(f"setup: {label}'s public projection is opened",
                self.ix("pool_issuer", "initialize_financial_projection",
                    dict(book=party["book"], projection=party["projection"])))
            self.send(f"setup: {label}'s owner token account is created",
                self.h.ata_ix(party["owner"].pubkey(), self.mint))

    def enroll(self, level, budget):
        data = self.levels[level]
        buyer = self.parties[data["buyer"]]
        label = LABEL[data["buyer"]]
        self.send(f"setup: {label}'s owner sets its budget to {budget:,}", self.ix("principal_registry", "create_budget",
            dict(owner=buyer["owner"].pubkey(), principal=buyer["principal"], budget=buyer["budget"]),
            args=dict(asset=self.mint, ceiling=budget)), [buyer["owner"]])
        self.send(f"setup: {label}'s owner enrolls its agent until day 60", self.ix("principal_registry", "create_actor",
            dict(owner=buyer["owner"].pubkey(), principal=buyer["principal"], actor=buyer["actors"][0]),
            args=dict(actor_id=ident("actor-1"), current_key=buyer["agents"][0].pubkey(),
                valid_from=NOW - 100, valid_until=NOW + TERM)), [buyer["owner"]])

    def terms(self, rate, cap):
        protocol = self.parties["protocol"]
        return dict(version=1, annual_rate_bps=rate, seconds_per_year=YEAR, maximum_interest=cap,
            accrual_cutoff=NOW + 2 * YEAR, protocol_share_bps=PROTOCOL_SHARE_BPS,
            protocol_beneficiary=protocol["principal"], protocol_destination=protocol["custody_token"],
            repayment_priority="InterestFirst", stop_on_shortfall=False)

    def finance(self, level, *, cash, facility_limit, line_limit, per_order, sellers):
        """One level's financing: the lender's wallet, its facility to the issuer,
        the issuer's credit line to the buyer, and the buyer's permission to its agent."""
        data = self.levels[level]
        lender, issuer, buyer = [self.parties[data[x]] for x in ("lender", "issuer", "buyer")]
        names = [LABEL[data[x]] for x in ("lender", "issuer", "buyer")]
        self.create_custody(data["issuer"], 0)
        self.create_custody(data["lender"], cash, wallet=True)
        facility_id = ident("facility-level-" + str(level))
        facility = pda(CORE, b"funding-facility", lender["principal"], facility_id)
        authority = pda(CORE, b"facility-authority", facility)
        self.observe(facility, authority)
        self.send(f"setup: {names[0]} and {names[1]} open a facility: {names[0]} will back up to {facility_limit:,} "
            f"of {names[1]}'s credit at {LENDER_RATE_BPS / 100:g}% a year",
            self.ix("claims_core", "open_funding_facility",
                dict(owner=lender["owner"].pubkey(), financier=lender["principal"], issuer_owner=issuer["owner"].pubkey(),
                    issuer=issuer["principal"], custody=lender["custody"], facility=facility, facility_authority=authority,
                    protocol_custody=self.parties["protocol"]["custody"]),
                facility_id=facility_id, commitment_limit=facility_limit, accept_until=NOW + TERM, external=True,
                terms_hash=ident("facility-contract-level-" + str(level)),
                interest_terms=self.terms(LENDER_RATE_BPS, interest_room(facility_limit)),
                financier_generation=lender["generation"], issuer_generation=issuer["generation"]),
            [lender["owner"], issuer["owner"]])
        line_id = ident("credit-line-level-" + str(level))
        line = pda(CORE, b"credit-line", buyer["principal"], line_id)
        policy = hashlib.sha256(b"DEXTER:WITHIN-DOMAIN-WHOLE-RESIDUAL:1" + bytes(CORE) + self.domain).digest()
        self.observe(line)
        self.send(f"setup: {names[2]}'s owner and {names[1]} open a credit line of {line_limit:,} "
            f"at {BUYER_RATE_BPS / 100:g}% a year",
            self.ix("claims_core", "open_customer_credit_line",
                dict(owner=buyer["owner"].pubkey(), company=buyer["principal"], issuer_owner=issuer["owner"].pubkey(),
                    issuer=issuer["principal"], issuer_custody=issuer["custody"], facility=facility, credit_line=line,
                    protocol_custody=self.parties["protocol"]["custody"]),
                line_id=line_id, limit=line_limit, interest_terms=self.terms(BUYER_RATE_BPS, interest_room(line_limit)),
                assignment_policy_hash=policy, owner_generation=buyer["generation"],
                issuer_generation=issuer["generation"]), [buyer["owner"], issuer["owner"]])
        data.update(facility=facility, line=line, policy=policy)
        data["permission"] = self.permit_agent(level, "agent-1", 0, per_order=per_order, sellers=sellers)

    def permit_agent(self, level, name, index, *, per_order, sellers, expires=TERM, source=None, lender=None):
        data = self.levels[level]
        buyer = self.parties[data["buyer"]]
        mandate_id = ident("mandate-" + name)
        mandate = pda(REGISTRY, b"mandate", buyer["principal"], mandate_id)
        self.observe(mandate)
        self.send(f"setup: {LABEL[data['buyer']]}'s owner permits its agent to order from "
            f"{', '.join(LABEL[s] for s in sellers)} only, on {lender or LABEL[data['lender']] + chr(39) + 's facility'} only, "
            f"up to {per_order:,} an order, until day {expires // DAY}",
            self.ix("principal_registry", "create_mandate",
                dict(owner=buyer["owner"].pubkey(), principal=buyer["principal"], actor=buyer["actors"][index],
                    budget=buyer["budget"], mandate=mandate),
                args=dict(mandate_id=mandate_id, source=source or data["facility"], per_operation_limit=per_order,
                    expires_at=NOW + expires),
                # The Registry stores a permission's sellers in ascending key order.
                rules=dict(sellers=sorted((self.parties[s]["owner"].pubkey() for s in sellers), key=bytes), terms=[])),
            [buyer["owner"]])
        return mandate

    def cast(self, *, orders=ORDERS, slack=None):
        """`slack` per level: extra lender cash, facility limit, credit line and
        budget above the exact fit, so a refusal in the stress run has one cause."""
        keys = [str(self.parties[name]["owner"].pubkey()) for name, _ in CAST]
        keys += [str(agent.pubkey()) for level in LEVELS.values() for agent in self.parties[level["buyer"]]["agents"]]
        self.h.check("every principal's owner key and every agent key is a different key", len(set(keys)), len(keys))
        self.h.check("every principal is a different account",
            len({str(self.parties[name]["principal"]) for name, _ in CAST}), len(CAST))
        self.register()
        self.send("setup: an unrelated account opens a token account", self.h.ata_ix(self.outsider.pubkey(), self.mint))
        self.create_custody("protocol", 0)
        self.transfer_tokens(f"setup: the customer's own {CUSTOMER_CASH:,} arrives in its owner token account",
            self.parties["customer"]["owner_ata"], CUSTOMER_CASH)
        for level in self.levels:
            extra = dict(dict(cash=0, facility=0, line=0, budget=0), **(slack or {}).get(level, {}))
            sellers = sorted({seller for _, (n, seller, _) in orders.items() if n == level})
            total = level_total(level, orders)
            self.enroll(level, level_room(level, orders) + extra["budget"])
            self.finance(level, cash=total + extra["cash"], facility_limit=total + extra["facility"],
                line_limit=level_room(level, orders) + extra["line"],
                per_order=max(cap + interest_room(cap) for _, (n, _, cap) in orders.items() if n == level),
                sellers=sellers)

    # -- orders --------------------------------------------------------------
    def prepare(self, name, level, seller, cap, *, agent_index=0, mandate=None):
        with self.deal(level, seller) as data:
            tab = self.acceptance(name, cap=cap, maximum_interest=interest_room(cap), index=agent_index,
                financier=data["lender"], fees=False, mandate=mandate or data["permission"])
        tab["terms"]["expires_at"] = NOW + TERM
        tab.update(level=level, seller=seller, lender=data["lender"], buyer=data["buyer"], cap=cap, runs=[], records=[])
        self.all_tabs[name] = tab
        return tab

    def place(self, tab, label, *, refuse=None, signers=None, section="orders", leg="commit", changed="nothing"):
        with self.on(tab["name"]):
            self.send(label, self.commit_instruction(tab), tab["signers"] if signers is None else signers,
                reject=refuse is not None, receipt=tab["receipt"])
        return self.note(section=section, leg=leg, changed=changed, refuse=refuse)

    def deliver(self, order, run_name, amount, label, **options):
        tab = self.tabs[order]
        with self.on(order):
            run = self.earn(tab, run_name, amount, label=label, **options)
        if not options.get("reject"):
            run.update(amount=amount, day=self.day, name=run_name)
            tab["runs"].append(run)
        return run

    def collect_for(self, order, run, amount, label, *, refuse=None, section="settlement", changed="nothing", **accounts):
        tab = self.tabs[order]
        with self.on(order), self.paid_by(self.collector):
            request = self.collection(tab, run, amount)
            if accounts:
                request = self.with_accounts(request, **accounts)
            self.send(label, self.wallet_bundle(request["instruction"], action=1, caller=self.h.payer, generation=0,
                role=tab["lender"]), request["signers"], reject=refuse is not None, receipt=request["receipt"])
        return self.note(section=section, leg="collection", changed=changed, refuse=refuse)

    def give_back(self, order, name, amount, label, *, by_seller=True, refuse=None, section="settlement", then=()):
        tab = self.tabs[order]
        with self.on(order):
            with self.paid_by(self.h.payer if by_seller else self.outsider):
                request = self.build_release(tab, name, amount, supplier=by_seller)
                self.send(label, [request["instruction"], *then], request["signers"], reject=refuse is not None,
                    receipt=request["receipt"])
        return self.note(section=section, leg="release", changed="nothing", refuse=refuse)

    def repay(self, order, label, *, close=True):
        """The buyer's owner repays every run of one order to its credit issuer:
        principal plus the interest this file's own model expects, to the unit."""
        tab = self.tabs[order]
        data = self.levels[tab["level"]]
        paid = []
        with self.on(order):
            for index, run in enumerate(tab["runs"]):
                interest = simple_interest(run["amount"], BUYER_RATE_BPS, (self.day - run["day"]) * DAY)
                request = self.repayment(tab, run, f"repay-{order}-{run['name']}", run["amount"] + interest,
                    payer="company", creditor="issuer", maximum_interest=interest)
                tab["records"].append((run["run"], request["record"]))
                last = index == len(tab["runs"]) - 1
                text = label if len(tab["runs"]) == 1 else f"{label} (delivery {index + 1} of {len(tab['runs'])})"
                if last and close:
                    self.settle_and_close(text, tab, [r["run"] for r in tab["runs"]], tab["records"], settling=request)
                else:
                    self.execute(text, request)
                paid.append(dict(principal=run["amount"], interest=interest, protocol=protocol_cut(interest)))
                self.charges.setdefault(order, []).append((run["amount"], self.day - run["day"]))
        return paid

    def issuer_settles(self, level, label_prefix, *, received, lent, days, still_promised=0):
        """The issuer moves what its buyer repaid out of its custody, repays its
        lender principal plus the facility interest the model expects, and the
        lender withdraws everything that is now free."""
        data = self.levels[level]
        issuer_name, lender_name = data["issuer"], data["lender"]
        issuer, lender = self.parties[issuer_name], self.parties[lender_name]
        funding_interest = simple_interest(lent, LENDER_RATE_BPS, days * DAY)
        self.h.check(f"{LABEL[issuer_name]}'s custody holds exactly what its buyer repaid, net of the protocol's share",
            self.h.amount(issuer["custody_token"]), received)
        self.withdraw(self.withdrawal(f"issuer-{level}-takes-repayment", received, role=issuer_name),
            label=f"{label_prefix}: {LABEL[issuer_name]}'s owner moves the {received:,} its buyer repaid out of its custody")
        with self.deal(level):
            request = self.facility_repayment(f"issuer-{level}-repays-lender", lent + funding_interest,
                maximum_interest=funding_interest)
            self.execute(f"{label_prefix}: {LABEL[issuer_name]} repays {LABEL[lender_name]} {lent:,} plus "
                f"{funding_interest:,} interest for {days} days", request)
        free = self.custody_facts(lender_name)["free"]
        self.withdraw(self.withdrawal(f"lender-{level}-withdraws-all", free, role=lender_name),
            label=f"{label_prefix}: {LABEL[lender_name]}'s owner withdraws everything that is free, {free:,}")
        self.h.check(f"{LABEL[lender_name]}'s wallet holds exactly what is still promised from it, {still_promised:,}",
            [self.custody_facts(lender_name)[k] for k in ("tokens", "accounted", "promised", "free")],
            [still_promised, still_promised, still_promised, 0])
        return funding_interest


def base_case(f):
    """Every order is delivered in full. Days: 0 orders; 10 suppliers C and D
    deliver; 20 integrator and suppliers A and B deliver; 30 the prime delivers;
    45 the customer pays."""
    f.cast()
    f.mark("opening: after setup, before any order")
    opening, f.opening_case = f.balances(), len(f.h.cases)
    for name, (level, seller, cap) in ORDERS.items():
        buyer = LEVELS[level]["buyer"]
        f.place(f.prepare(name, level, seller, cap),
            f"day 0 ACCEPTED: {LABEL[buyer]}'s agent orders '{name}' from {LABEL[seller]}, maximum {cap:,}, "
            f"backed by {LABEL[LEVELS[level]['lender']]}")
    f.mark("day 0: all six orders accepted")
    f.structure_day0 = f.structure()
    for level, data in f.levels.items():
        facts = f.custody_facts(data["lender"])
        f.h.check(f"{LABEL[data['lender']]}: every unit in the wallet is promised, none has moved",
            (facts["tokens"], facts["promised"], facts["free"]), (level_total(level), level_total(level), 0))

    def delivered_and_paid(order, day):
        level, seller, cap = ORDERS[order]
        lender = LEVELS[level]["lender"]
        run = f.deliver(order, order + "-delivery", cap,
            f"day {day}: {LABEL[seller]} reports '{order}' delivered in full, {cap:,}")
        before = f.h.amount(f.parties[seller]["owner_ata"])
        f.collect_for(order, run, cap, f"day {day} ACCEPTED: an outside key collects {LABEL[seller]}'s {cap:,} "
            f"straight from {LABEL[lender]}'s wallet")
        f.h.check(f"{LABEL[seller]} holds {cap:,} more than before", f.h.amount(f.parties[seller]["owner_ata"]) - before, cap)

    def settle_level(level, day, days):
        """The level's buyer repays each of its orders; its issuer repays its lender; the lender withdraws."""
        data = LEVELS[level]
        received = interest_total = 0
        for order, (n, seller, cap) in ORDERS.items():
            if n != level:
                continue
            for part in f.repay(order, f"day {day}: {LABEL[data['buyer']]}'s owner repays {LABEL[data['issuer']]} for "
                    f"'{order}' with {days} days of interest; the order's records close"):
                received += part["principal"] + part["interest"] - part["protocol"]
                interest_total += part["interest"]
        funding = f.issuer_settles(level, f"day {day}", received=received, lent=level_total(level), days=days)
        f.model[level] = dict(buyer_interest=interest_total, funding_interest=funding)

    f.to_day(10, "suppliers C and D deliver")
    delivered_and_paid("part-c", 10)
    delivered_and_paid("part-d", 10)
    f.to_day(20, "the integrator and suppliers A and B deliver; the integrator settles level 3")
    delivered_and_paid("subsystem", 20)
    delivered_and_paid("part-a", 20)
    delivered_and_paid("part-b", 20)
    settle_level(3, 20, 10)
    f.to_day(30, "the prime delivers; the prime settles level 2")
    delivered_and_paid("outcome", 30)
    settle_level(2, 30, 10)
    f.to_day(45, "the customer pays; level 1 settles")
    settle_level(1, 45, 15)
    f.mark("closing: every order closed, every wallet withdrawn")
    f.catch_up()
    return reconcile(f, opening, delivered={name: cap for name, (_, _, cap) in ORDERS.items()})


def reconcile(f, opening, *, delivered, orders=ORDERS):
    """Closing balances against an expectation built only from the scenario's
    stated prices, rates and days. Nothing in `expected` is read from the chain."""
    closing = f.balances()
    expected = {name: 0 for name, _ in CAST}
    interest = {order: 0 for order in orders}
    for order, (level, seller, _) in orders.items():
        amount = delivered[order]
        buyer, issuer = LEVELS[level]["buyer"], LEVELS[level]["issuer"]
        charge = sum(simple_interest(part, BUYER_RATE_BPS, d * DAY) for part, d in f.charges.get(order, ()))
        cut = sum(protocol_cut(simple_interest(part, BUYER_RATE_BPS, d * DAY)) for part, d in f.charges.get(order, ()))
        f.h.check(f"reconciliation: what was repaid on '{order}' is what was delivered",
            sum(part for part, _ in f.charges.get(order, ())), amount)
        interest[order] = charge
        expected[seller] += amount
        expected[buyer] -= amount + charge
        expected[issuer] += charge - cut
        expected["protocol"] += cut
    for level, data in LEVELS.items():
        funding = f.model[level]["funding_interest"]
        expected[data["issuer"]] -= funding
        expected[data["lender"]] += funding - protocol_cut(funding)
        expected["protocol"] += protocol_cut(funding)
    actual = {name: sum(closing[name].values()) - sum(opening[name].values()) for name, _ in CAST}
    for name, label in CAST:
        f.h.check(f"reconciliation: {label}'s tokens changed by exactly what the model expects", actual[name], expected[name])
    f.h.check("reconciliation: the changes sum to zero; no unit was created or lost", sum(actual.values()), 0)
    f.h.check("reconciliation: the mint reserve did not move after setup", closing["mint_reserve"], opening["mint_reserve"])
    for name, label in CAST:
        positions = f.state("FinanceBook", f.parties[name]["book"])["data"]["positions"]
        for field in ("unused_supplier", "unpaid_supplier", "customer_principal", "owned_principal", "funding_reserved",
                "facility_assets", "facility_debt", "interest_owed", "interest_owned", "customer_reserved",
                "credit_charge_exposure", "supplier_committed", "supplier_receivable"):
            f.h.check(f"closing book: {label} has no open {field}", positions[field], 0)
    for order, tab in f.all_tabs.items():
        f.h.check(f"closing: order '{order}' and its budget hold are closed and gone",
            (f.h.svm.get_account(tab["claim"]), f.h.svm.get_account(tab["reservation"])), (None, None))
    for level, data in f.levels.items():
        facility = f.state("FundingFacility", data["facility"])
        line = f.state("CustomerCreditLine", data["line"])
        f.h.check(f"closing: {LABEL[data['lender']]}'s facility has nothing reserved and nothing lent",
            (facility["reserved"], facility["drawn"]), (0, 0))
        f.h.check(f"closing: {LABEL[data['buyer']]}'s credit line has nothing reserved and nothing owed",
            (line["reserved"], line["principal_outstanding"], line["fee_exposure"]), (0, 0, 0))
    moves = f.flows(f.opening_case)
    net = {name: 0 for name, _ in CAST}
    for move in moves:
        for side, sign in (("source", -1), ("destination", 1)):
            if move[side] in net:
                net[move[side]] += sign * move["amount"]
    f.h.check("flows: the transfers read from the recorded transactions explain every holder's change", net, actual)
    for level, data in LEVELS.items():
        paid_out = {}
        for move in moves:
            if move["source"] == data["lender"] and move["source_kind"] == "wallet":
                paid_out[move["destination"]] = paid_out.get(move["destination"], 0) + move["amount"]
        sellers = {seller for _, (n, seller, _) in orders.items() if n == level}
        f.h.check(f"flows: {LABEL[data['lender']]}'s wallet paid only that level's sellers and {LABEL[data['lender']]} "
            f"itself; never {LABEL[data['buyer']]}, which placed the orders", set(paid_out) <= sellers | {data["lender"]}, True)
        f.h.check(f"flows: {LABEL[data['lender']]}'s wallet paid each seller exactly what that seller delivered",
            {seller: amount for seller, amount in sorted(paid_out.items()) if seller != data["lender"]},
            {seller: total for seller, total in ((seller, sum(delivered[o] for o, (n, x, _) in orders.items()
                if n == level and x == seller)) for seller in sorted(sellers)) if total})
    return dict(opening=opening, closing=closing, change=actual, expected=expected, buyer_interest=interest, moves=moves,
        funding_interest={LEVELS[n]["lender"]: f.model[n]["funding_interest"] for n in LEVELS}, delivered=delivered)



STRESS_ORDERS = dict(ORDERS, **{"spare-part": (2, "supplier_b", 1_000)})
STRESS_SLACK = {
    # Level 2: lender 2 holds 50,000 it has promised to nobody; the budget is exact.
    2: dict(cash=50_000, facility=50_000, line=51_000, budget=0),
    # Level 3: lender 3's cash is exact; everything else has room for 5,000 more.
    3: dict(cash=0, facility=5_000, line=5_100, budget=5_100),
}
DELIVERED = {"outcome": 850_000, "part-a": 200_000, "part-b": 150_000, "spare-part": 1_000,
    "subsystem": 270_000, "part-c": 180_000, "part-d": 0}


def stress_case(f):
    """One supplier fails, deliveries are partial, agents are replaced and
    revoked, and each misuse is sent and refused. Days: 0 orders; 5 the
    integrator replaces its agent's key; 10 supplier C delivers, supplier D never
    does; 15 the prime revokes its agent and enrolls another; 20 the integrator
    delivers 270,000 of 400,000; 30 an inspector's report sets the customer's
    bill at 850,000 of 1,000,000; 45 the customer pays; 61 supplier D's expired
    order is released by an outside key."""
    orders = {name: value for name, value in STRESS_ORDERS.items() if name != "spare-part"}
    f.cast(orders=orders, slack=STRESS_SLACK)
    f.mark("opening: after setup, before any order")
    opening, f.opening_case = f.balances(), len(f.h.cases)
    core = lambda name, code, index=0: dict(program=CORE, name=name, code=code, index=index)
    registry = lambda name, code, index=0: dict(program=REGISTRY, name=name, code=code, index=index)
    P = f.parties
    customer, prime, integrator = P["customer"], P["prime"], P["integrator"]
    L1, L2, L3 = P["lender_1"], P["lender_2"], P["lender_3"]

    # ---- day 0: the customer's order is an evidence order ------------------
    # An inspector (the meter key) reports how much was delivered; the bill is
    # the smallest of the order maximum, the prime's claim and the report.
    with f.deal(1, "prime") as data:
        outcome = f.evidence_tab("outcome", cap=1_000_000, maximum_interest=interest_room(1_000_000),
            rates=((1, 1, 1_000_000),), mandate=data["permission"],
            policy_overrides=dict(work_until=NOW + 35 * DAY, evidence_deadline=NOW + 40 * DAY,
                claim_deadline=NOW + 40 * DAY))
        outcome.update(financier="lender_1", level=1, seller="prime", lender="lender_1", buyer="customer",
            cap=1_000_000, runs=[], records=[])
        f.all_tabs["outcome"] = outcome
        f.accept_evidence(outcome, label="day 0 ACCEPTED: the customer's agent orders 'outcome' from the prime "
            "contractor, maximum 1,000,000, backed by lender 1; an inspector's report will set the bill")
    f.note(section="orders", leg="commit", changed="nothing")

    # ---- day 0: what the prime's agent may not do ---------------------------
    a = f.prepare("part-a", 2, "supplier_a", 200_000)
    f.place(a, "day 0 ACCEPTED: the prime's agent orders 'part-a' from supplier A, maximum 200,000, backed by lender 2")
    f.place(f.prepare("part-b", 2, "supplier_b", 150_000),
        "day 0 ACCEPTED: the prime's agent orders 'part-b' from supplier B, maximum 150,000, backed by lender 2")
    sub = f.prepare("subsystem", 2, "integrator", 400_000)
    with f.on("subsystem"):
        f.set_budget("the prime's owner raises its budget by one unit to 765,001, so the next refusal has one cause",
            level_room(2, orders) + 1)
        v = variant(sub)
        v["terms"]["cap"] = 400_001
        v["args"]["seller_fee_terms"]["gross_cap"] = 400_001
        f.send("authority refused: the prime's agent orders 'subsystem' at 400,001; with its interest room that is "
            "one unit above the agent's per-order limit of 408,000", f.commit_instruction(v), v["signers"], reject=True)
        f.note(section="authority", leg="per-order limit", changed="amount, one unit above the per-order limit",
            refuse=registry("PerOperationLimit", 6011))
        f.send("authority refused: the integrator's agent signs the prime's 'subsystem' order in the prime agent's place",
            f.commit_instruction(f.signed_by(variant(sub), integrator["agents"][0])),
            [integrator["agents"][0], *sub["signers"][1:]], reject=True)
        f.note(section="authority", leg="agent key", changed="agent key, another principal's agent",
            refuse=registry("CredentialKey", 6005))
    with f.deal(2, "supplier_c"):
        stranger = f.acceptance("prime-orders-from-supplier-c", cap=10_000, maximum_interest=interest_room(10_000),
            financier="lender_2", fees=False, mandate=f.levels[2]["permission"])
        stranger["terms"]["expires_at"] = NOW + TERM
        f.send("authority refused: the prime's agent orders 10,000 from supplier C, a registered seller its "
            "permission does not name; supplier C signs", f.commit_instruction(stranger), stranger["signers"], reject=True)
        f.note(section="authority", leg="permitted sellers", changed="seller, not in the owner's permission",
            refuse=registry("IntentMismatch", 6010))
        f.tabs.pop("prime-orders-from-supplier-c")
    with f.on("subsystem"):
        f.set_budget("the prime's owner lowers its budget by one unit to 764,999", level_room(2, orders) - 1)
        f.send("authority refused: the prime's agent orders 'subsystem' (400,000 plus 8,000 interest room) when the "
            "owner's budget has 407,999 left", f.commit_instruction(sub), sub["signers"], reject=True)
        f.note(section="authority", leg="budget", changed="budget, one unit below what the order needs",
            refuse=registry("BudgetExhausted", 6012))
        f.set_budget("the prime's owner restores its budget to 765,000", level_room(2, orders))
        # The capital that backs the customer's order cannot be named for the prime's purchases.
        v = variant(sub)
        v["terms"]["source"] = f.levels[1]["facility"]
        v["accounts"].update(facility=f.levels[1]["facility"], financier=L1["principal"],
            facility_authority=pda(CORE, b"facility-authority", f.levels[1]["facility"]),
            custody=L1["custody"], custody_token=L1["custody_token"], wallet_binding=L1["binding"],
            wallet_config=L1["config"], wallet_authority=L1["wallet"])
        f.send("redirect refused: the prime's agent names lender 1's facility and wallet, which back the customer's "
            "order, as the backing for its own 'subsystem' purchase; the prime has no credit line on that facility",
            f.ix("claims_core", "accept_financed_tab", v["accounts"],
                remaining=f.remaining(["company", "issuer", "supplier", "lender_1"]), **v["args"]), v["signers"], reject=True)
        f.note(section="redirect", leg="lender facility", changed="lender facility, wallet and cash record of another level",
            refuse=core("FundingFacility", 6025))
    f.place(sub, "day 0 ACCEPTED: the prime's agent orders 'subsystem' from the integrator, maximum 400,000, backed by lender 2")
    f.h.check("lender 2 holds 800,000: 750,000 promised to three sellers and 50,000 free",
        [f.custody_facts("lender_2")[k] for k in ("tokens", "promised", "free")], [800_000, 750_000, 50_000])

    # ---- day 0: one wallet cannot be promised twice ------------------------
    c = f.prepare("part-c", 3, "supplier_c", 180_000)
    f.place(c, "day 0 ACCEPTED: the integrator's agent orders 'part-c' from supplier C, maximum 180,000, backed by lender 3")
    d = f.prepare("part-d", 3, "supplier_d", 120_000)
    with f.on("part-d"):
        v = variant(d)
        v["terms"]["cap"] = 120_001
        v["args"]["seller_fee_terms"]["gross_cap"] = 120_001
        budget = f.registry.read(f.h.svm, f.budget, "Budget")
        f.h.check("before the 120,001 order: the integrator's budget, credit line and lender 3's facility limit all "
            "cover it; only lender 3's free cash (120,000) does not",
            [budget["ceiling"] - budget["reserved"] - budget["consumed"] >= 120_001 + interest_room(120_000),
             f.state("FundingFacility", f.facility)["commitment_limit"] - 180_000 >= 120_001,
             f.custody_facts("lender_3")["free"]], [True, True, 120_000])
        f.send("double pledge refused: the integrator's agent orders 'part-d' at 120,001 when lender 3's wallet has "
            "120,000 not already promised", f.commit_instruction(v), v["signers"], reject=True)
        f.note(section="double pledge", leg="lender cash", changed="amount, one unit above the lender's free cash",
            refuse=core("FundingCashShortfall", 6033))
        # The integrator is owed up to 400,000 from lender 2's wallet. It names that wallet as backing for its own purchase.
        v = variant(d)
        v["accounts"].update(custody=L2["custody"], custody_token=L2["custody_token"], wallet_binding=L2["binding"],
            wallet_config=L2["config"], wallet_authority=L2["wallet"])
        f.send("rehypothecation refused: the integrator's agent names lender 2's wallet, where 400,000 is promised to "
            "the integrator, as the cash behind its own 'part-d' order on lender 3's facility; an order can name only the "
            "wallet its facility is bound to",
            f.ix("claims_core", "accept_financed_tab", v["accounts"],
                remaining=f.remaining(["company", "issuer", "supplier", "lender_3", "lender_2"]), **v["args"]),
            v["signers"], reject=True)
        f.note(section="rehypothecation", leg="lender cash", changed="cash record and wallet of another level",
            refuse=core("FundingFacility", 6025))
    f.place(d, "day 0 ACCEPTED: the integrator's agent orders 'part-d' from supplier D, maximum 120,000; exactly "
        "lender 3's remaining free cash")
    f.h.check("lender 3 holds 300,000 and all of it is promised",
        [f.custody_facts("lender_3")[k] for k in ("tokens", "promised", "free")], [300_000, 300_000, 0])

    # A second facility on the same wallet does not make the same cash available twice.
    issuer3 = P["issuer_3"]
    second_id = ident("facility-level-3-second")
    second = pda(CORE, b"funding-facility", L3["principal"], second_id)
    second_authority = pda(CORE, b"facility-authority", second)
    f.observe(second, second_authority)
    f.send("lender 3 and credit issuer 3 open a second facility of 50,000 on the same lender 3 wallet",
        f.ix("claims_core", "open_funding_facility",
            dict(owner=L3["owner"].pubkey(), financier=L3["principal"], issuer_owner=issuer3["owner"].pubkey(),
                issuer=issuer3["principal"], custody=L3["custody"], facility=second, facility_authority=second_authority,
                protocol_custody=P["protocol"]["custody"]),
            facility_id=second_id, commitment_limit=50_000, accept_until=NOW + TERM, external=True,
            terms_hash=ident("facility-contract-level-3-second"), interest_terms=f.terms(LENDER_RATE_BPS, 1_000),
            financier_generation=1, issuer_generation=1), [L3["owner"], issuer3["owner"]])
    second_line_id = ident("credit-line-level-3-second")
    second_line = pda(CORE, b"credit-line", integrator["principal"], second_line_id)
    f.observe(second_line)
    f.send("the integrator's owner and credit issuer 3 open a second credit line of 51,000 on that facility",
        f.ix("claims_core", "open_customer_credit_line",
            dict(owner=integrator["owner"].pubkey(), company=integrator["principal"], issuer_owner=issuer3["owner"].pubkey(),
                issuer=issuer3["principal"], issuer_custody=issuer3["custody"], facility=second, credit_line=second_line,
                protocol_custody=P["protocol"]["custody"]),
            line_id=second_line_id, limit=51_000, interest_terms=f.terms(BUYER_RATE_BPS, 1_020),
            assignment_policy_hash=f.levels[3]["policy"], owner_generation=1, issuer_generation=1),
        [integrator["owner"], issuer3["owner"]])
    second_permission = f.permit_agent(3, "agent-1-second-facility", 0, per_order=51_000, sellers=["supplier_c"],
        source=second, lender="lender 3's second facility")
    with f.deal(3, "supplier_c"):
        again = f.acceptance("second-facility-order", cap=5_000, maximum_interest=interest_room(5_000),
            financier="lender_3", facility=second, line=second_line, fees=False, mandate=second_permission)
        again["terms"]["expires_at"] = NOW + TERM
        budget = f.registry.read(f.h.svm, f.budget, "Budget")
        f.h.check("before the second-facility order of 5,000: the budget (5,100 left), the second credit line and the "
            "second facility's limit all cover it; lender 3's wallet has nothing free",
            [budget["ceiling"] - budget["reserved"] - budget["consumed"], f.state("CustomerCreditLine", second_line)["limit"],
             f.state("FundingFacility", second)["commitment_limit"], f.custody_facts("lender_3")["free"]],
            [5_100, 51_000, 50_000, 0])
        f.send("double pledge refused: the integrator's agent orders 5,000 from supplier C on lender 3's second "
            "facility; the facility has room, the wallet behind it is already fully promised",
            f.commit_instruction(again), again["signers"], reject=True)
        f.note(section="double pledge", leg="second facility on one wallet", changed="facility, same wallet",
            refuse=core("FundingCashShortfall", 6033))
        f.tabs.pop("second-facility-order")

    # A claim on someone else's wallet is not cash the integrator can lend.
    escrow = pda(CORE, b"escrow-authority", integrator["principal"], f.mint)
    escrow_token = f.h.ata(escrow, f.mint)
    escrow_custody = pda(CORE, b"custody-reserve", escrow_token)
    f.observe(escrow_custody, escrow_token)
    f.send("the integrator opens an empty token account for a lending custody of its own", f.h.ata_ix(escrow, f.mint))

    def allocation(amount, name):
        request_id = ident("integrator-lending-custody-" + name)
        receipt = f.receipt(integrator["principal"], f.operation(b"custody", integrator["principal"], request_id))
        return f.ix("claims_core", "create_financier_custody",
            dict(owner=integrator["owner"].pubkey(), financier=integrator["principal"], wallet_binding=CORE,
                wallet_config=CORE, wallet_authority=escrow, custody_token=escrow_token, custody=escrow_custody,
                receipt=receipt), remaining=f.remaining(["integrator"]), request_id=request_id, profile=2,
            allocated_cash=amount, authority_generation=1,
            provenance_hash=ident("the-prime-owes-me-up-to-400000")), receipt
    instruction, receipt = allocation(400_000, "claims-its-receivable")
    f.send("rehypothecation refused: the integrator's owner opens a lending custody and counts the 400,000 the prime's "
        "order may pay it as cash; the custody's token account is empty", instruction, [integrator["owner"]], reject=True)
    f.note(section="rehypothecation", leg="lending capital", changed="allocated cash, 400,000 above the tokens held",
        refuse=core("FundingCashShortfall", 6033))
    instruction, receipt = allocation(0, "empty")
    f.send("ACCEPTED: the same custody opened with the cash it actually holds, 0", instruction, [integrator["owner"]],
        receipt=receipt)
    f.note(section="rehypothecation", leg="lending capital", changed="nothing")
    f.mark("day 0: all six orders accepted")
    f.structure_day0 = f.structure()

    # ---- day 5: the integrator replaces its agent's key ----------------------
    f.to_day(5, "the integrator replaces its agent's key")
    kept = [c["claim"], c["reservation"], d["claim"], d["reservation"], f.levels[3]["line"], integrator["budget"]]
    before = f.h.snapshot(kept)
    f.send("day 5: the integrator's owner replaces its agent's key", f.ix("principal_registry", "rotate_actor",
        dict(owner=integrator["owner"].pubkey(), principal=integrator["principal"], actor=integrator["actors"][0]),
        args=dict(expected_generation=1, new_key=integrator["agents"][1].pubkey(), valid_from=NOW - 100,
            valid_until=NOW + TERM)), [integrator["owner"]])
    f.h.check("replacing the agent's key left both of the integrator's orders, their budget holds, its credit line "
        "and its budget byte-identical", f.h.snapshot(kept), before)

    # ---- day 10: supplier C delivers; supplier D does not ---------------------
    f.to_day(10, "supplier C delivers; supplier D delivers nothing")
    run_c = f.deliver("part-c", "part-c-delivery", 180_000, "day 10: supplier C reports 'part-c' delivered in full, "
        "180,000; the agent key that placed the order no longer exists")
    f.collect_for("part-c", run_c, 180_000, "redirect refused: collection of supplier C's 180,000 with the payee "
        "swapped to the integrator's own token account", destination=integrator["owner_ata"], section="redirect",
        changed="payee token account", refuse=core("FundingTokenRouting", 6035, 1))
    f.collect_for("part-c", run_c, 180_001, "redirect refused: collection of 180,001 when supplier C earned 180,000",
        section="redirect", changed="amount, one unit above what was earned", refuse=core("FundingTerms", 6031, 1))
    f.collect_for("part-d", run_c, 1, "redirect refused: collection of 1 unit against supplier D's order using "
        "supplier C's delivery record; supplier D has delivered nothing", section="redirect",
        changed="delivery record belongs to another seller's order", refuse=core("FundingRun", 6028, 1))
    f.collect_for("part-c", run_c, 180_000, "day 10 ACCEPTED: an outside key collects supplier C's 180,000 straight "
        "from lender 3's wallet", section="settlement")
    f.h.check("supplier C holds its 180,000", f.h.amount(P["supplier_c"]["owner_ata"]), 180_000)
    f.give_back("part-d", "outsider-before-expiry", 120_000, "failed delivery, before expiry refused: an outside key "
        "releases the 120,000 held for supplier D's order, which supplier D has not delivered and has not given up",
        by_seller=False, section="failed delivery", refuse=core("FundingReleaseAuthority", 6043))
    with f.on("part-d"):
        raw = ident("release-buyer-before-expiry")
        instruction = f.ix("claims_core", "release_financier_unused",
            dict(principal=f.company, supplier_principal=P["supplier_d"]["principal"], supplier=integrator["owner"].pubkey(),
                budget=f.budget, reservation=d["reservation"], line=d["line"], claim=d["claim"], facility=d["facility"],
                custody=L3["custody"], custody_token=L3["custody_token"]),
            remaining=f.remaining(["company", "issuer", "supplier", "lender_3"]), request_id=raw, amount=120_000,
            expected_steps=f.steps(d["claim"]), service_without_pool=False, number=f.number(P["supplier_d"]["book"]))
        f.send("failed delivery, before expiry refused: the integrator's owner, the buyer, signs the release of supplier "
            "D's 120,000 in the seller's place", instruction, [integrator["owner"]], reject=True)
        f.note(section="failed delivery", leg="release", changed="release signed by the buyer, not the seller",
            refuse=core("FundingReleaseAuthority", 6043))
    f.mark("day 10: supplier C paid; supplier D's 120,000 still held")

    # ---- day 15: the prime revokes its agent and enrolls another -------------
    f.to_day(15, "the prime revokes its agent and enrolls a second one")
    prime_orders = [f.tabs[name] for name in ("part-a", "part-b", "subsystem")]
    kept = [x for tab in prime_orders for x in (tab["claim"], tab["reservation"])] + [f.levels[2]["line"], prime["budget"]]
    before = f.h.snapshot(kept)
    f.send("day 15: the prime's owner revokes the agent that placed its three orders", f.ix("principal_registry",
        "revoke_actor", dict(owner=prime["owner"].pubkey(), principal=prime["principal"], actor=prime["actors"][0]),
        expected_generation=1), [prime["owner"]])
    f.h.check("the prime's first agent is revoked", f.registry.read(f.h.svm, prime["actors"][0], "Actor")["active"], False)
    f.h.check("revoking the agent left the prime's three orders, their budget holds, its credit line and its budget "
        "byte-identical", f.h.snapshot(kept), before)
    with f.deal(2):
        f.set_budget("day 15: the prime's owner raises its budget by 1,020 for one spare part", level_room(2, orders) + 1_020)
    f.send("day 15: the prime's owner enrolls a second agent until day 60", f.ix("principal_registry", "create_actor",
        dict(owner=prime["owner"].pubkey(), principal=prime["principal"], actor=prime["actors"][1]),
        args=dict(actor_id=ident("actor-2"), current_key=prime["agents"][1].pubkey(), valid_from=NOW - 100,
            valid_until=NOW + TERM)), [prime["owner"]])
    second_agent = f.permit_agent(2, "agent-2", 1, per_order=1_020, sellers=["supplier_b"])
    with f.deal(2, "supplier_b"):
        dead = f.acceptance("spare-part-by-revoked-agent", cap=1_000, maximum_interest=interest_room(1_000),
            financier="lender_2", fees=False, mandate=f.levels[2]["permission"])
        dead["terms"]["expires_at"] = NOW + TERM
        budget = f.registry.read(f.h.svm, f.budget, "Budget")
        f.h.check("before the revoked agent's order of 1,000: the budget has exactly 1,020 left and lender 2 has "
            "50,000 free", [budget["ceiling"] - budget["reserved"] - budget["consumed"], f.custody_facts("lender_2")["free"]],
            [1_020, 50_000])
        f.send("authority refused: the prime's revoked agent orders a 1,000 spare part from supplier B under its old "
            "permission", f.commit_instruction(dead), dead["signers"], reject=True)
        f.note(section="authority", leg="revoked agent", changed="agent revoked by the owner",
            refuse=registry("CredentialInactive", 6004))
        f.tabs.pop("spare-part-by-revoked-agent")
    f.place(f.prepare("spare-part", 2, "supplier_b", 1_000, agent_index=1, mandate=second_agent),
        "day 15 ACCEPTED: the prime's second agent orders 'spare-part' from supplier B, maximum 1,000, backed by lender 2",
        section="authority", leg="replacement agent")

    # ---- day 20: partial delivery to the prime; level 3 settles what it can --
    f.to_day(20, "the integrator delivers 270,000 of 400,000; suppliers A and B deliver")
    run_sub = f.deliver("subsystem", "subsystem-partial", 270_000, "day 20: the integrator reports 270,000 of "
        "'subsystem' delivered; supplier D's piece is missing; the agent that placed this order is revoked")
    run_a = f.deliver("part-a", "part-a-delivery", 200_000, "day 20: supplier A reports 'part-a' delivered in full, 200,000")
    a = f.tabs["part-a"]
    f.collect_for("part-a", run_a, 200_000, "redirect refused: collection of supplier A's 200,000 with the payee "
        "swapped to the prime's own token account", destination=prime["owner_ata"], section="redirect",
        changed="payee token account", refuse=core("FundingTokenRouting", 6035, 1))
    with f.on("part-a"), f.paid_by(f.collector):
        request = f.collection(a, run_a, 200_000)
        extra = Instruction(TOKEN, bytes([12]) + u64(1) + bytes([6]),
            [M(L2["custody_token"], w=True), M(f.mint), M(prime["owner_ata"], w=True), M(L2["wallet"], True)])
        f.send("redirect refused: lender 2's wallet is asked to sign supplier A's collection plus a second transfer "
            "of 1 unit to the prime", f.envelope(compact_sign_many(L2["config"], L2["wallet"], [request["instruction"], extra])),
            request["signers"], reject=True, receipt=request["receipt"])
        f.note(section="redirect", leg="lender wallet", changed="second inner instruction in the wallet envelope",
            refuse=registry("FundingAction", 6030))
    with f.paid_by(L2["owner"]):
        pull = Instruction(TOKEN, bytes([12]) + u64(270_000) + bytes([6]),
            [M(L2["custody_token"], w=True), M(f.mint), M(L2["owner_ata"], w=True), M(L2["wallet"], True)])
        f.send("redirect refused: lender 2's owner asks its wallet directly to send it the 270,000 the integrator has "
            "earned, without the Registry's authorization", [compact_sign(L2["config"], L2["wallet"], pull)], [], reject=True)
        f.note(section="redirect", leg="lender wallet", changed="Registry authorization absent",
            refuse=dict(program=SWIG, name=None, code=3033, index=0, decoded=SWIG_3033))
    f.collect_for("part-a", run_a, 200_000, "redirect refused: collection of supplier A's 200,000 naming lender 1's "
        "cash record and token account, which back the customer's order, as the source", custody=L1["custody"],
        custody_token=L1["custody_token"], section="redirect",
        changed="source cash record and token account of another level", refuse=core("FundingTerms", 6031, 1))
    free = f.custody_facts("lender_2")["free"]
    f.h.check("lender 2 has 49,000 free and 751,000 promised", [free, f.custody_facts("lender_2")["promised"]], [49_000, 751_000])
    f.withdraw(f.withdrawal("lender-2-free-plus-one", free + 1, role="lender_2"), reject=True,
        label="residual refused: lender 2's owner withdraws 49,001 when 49,000 is free and 751,000 is promised")
    f.note(section="residual", leg="lender wallet", changed="amount, one unit above free cash",
        refuse=core("FundingCashShortfall", 6033, 1))
    f.withdraw(f.withdrawal("lender-2-free", free, role="lender_2"),
        label="day 20 ACCEPTED: lender 2's owner withdraws exactly its free 49,000")
    f.note(section="residual", leg="lender wallet", changed="nothing")
    row = f.collect_for("part-a", run_a, 200_000, "day 20 ACCEPTED: an outside key collects supplier A's 200,000 "
        "straight from lender 2's wallet; the agent that placed the order is revoked")
    f.h.check("the revoked agent's key is not among the collection's account keys",
        str(prime["agents"][0].pubkey()) in row["account_keys"], False)
    f.h.check("the collection carries one signature, the outside key's", row["account_keys"][0], str(f.collector.pubkey()))
    run_b = f.deliver("part-b", "part-b-delivery", 150_000, "day 20: supplier B reports 'part-b' delivered in full, 150,000")
    f.collect_for("part-b", run_b, 150_000, "day 20 ACCEPTED: an outside key collects supplier B's 150,000 from lender 2's wallet")
    run_spare = f.deliver("spare-part", "spare-part-delivery", 1_000, "day 20: supplier B reports 'spare-part' delivered, 1,000")
    f.collect_for("spare-part", run_spare, 1_000, "day 20 ACCEPTED: an outside key collects supplier B's 1,000 from lender 2's wallet")
    f.collect_for("subsystem", run_sub, 270_000, "day 20 ACCEPTED: an outside key collects the integrator's 270,000 "
        "from lender 2's wallet")
    f.withdraw(f.withdrawal("lender-2-before-release", 1, role="lender_2"), reject=True,
        label="partial delivery refused: lender 2's owner withdraws 1 unit of the 130,000 still held for the "
        "undelivered part of 'subsystem'")
    f.note(section="partial delivery", leg="lender wallet", changed="amount, one unit above free cash of 0",
        refuse=core("FundingCashShortfall", 6033, 1))
    f.give_back("subsystem", "integrator-gives-up-undelivered", 130_000, "day 20 ACCEPTED: the integrator gives up "
        "the 130,000 of 'subsystem' it will not deliver", section="partial delivery")
    f.withdraw(f.withdrawal("lender-2-released-plus-one", 130_001, role="lender_2"), reject=True,
        label="residual refused: lender 2's owner withdraws 130,001 when the released 130,000 is free")
    f.note(section="residual", leg="lender wallet", changed="amount, one unit above free cash",
        refuse=core("FundingCashShortfall", 6033, 1))
    f.withdraw(f.withdrawal("lender-2-released", 130_000, role="lender_2"),
        label="day 20 ACCEPTED: lender 2's owner withdraws the released 130,000 the same day")
    f.note(section="residual", leg="lender wallet", changed="nothing")
    paid = f.repay("part-c", "day 20: the integrator's owner repays credit issuer 3 for 'part-c' with 10 days of "
        "interest; the order's records close")
    received = sum(x["principal"] + x["interest"] - x["protocol"] for x in paid)
    f.model[3] = dict(funding_interest=f.issuer_settles(3, "day 20", received=received, lent=180_000, days=10,
        still_promised=120_000))
    f.withdraw(f.withdrawal("lender-3-held-for-d", 1, role="lender_3"), reject=True,
        label="failed delivery refused: lender 3's owner withdraws 1 unit of the 120,000 still held for supplier D's order")
    f.note(section="failed delivery", leg="lender wallet", changed="amount, one unit above free cash of 0",
        refuse=core("FundingCashShortfall", 6033, 1))
    f.mark("day 20: level 3 settled except supplier D's order; level 2 delivered")

    # ---- day 30: the inspector's report sets the customer's bill -------------
    f.to_day(30, "the inspector reports 850,000 of 1,000,000 delivered to the customer; level 2 settles")
    times = dict(started_at=NOW + DAY, completed_at=NOW + 30 * DAY)
    with f.deal(1, "prime"):
        f.submit_report(outcome, f.report(outcome, units=(1_000_000,), overrides=times), source=prime["owner"],
            error="BillingSignature", label="partial delivery refused: the prime signs its own report of 1,000,000 "
            "delivered in the inspector's place")
        f.note(section="partial delivery", leg="inspector's report", changed="report signer",
            refuse=core("BillingSignature", f.error_code("BillingSignature"), 1))
        f.submit_report(outcome, f.report(outcome, units=(850_000,), overrides=times),
            label="day 30: an outside key submits the inspector's signed report: 850,000 delivered")
        f.submit_claim(outcome, f.monetary_claim(outcome, 1_000_000),
            label="day 30: an outside key submits the prime's signed claim for the full 1,000,000")
        f.finalize(outcome, label="day 30: an outside key finalizes the bill at the smallest of maximum, claim and "
            "report, 850,000; the other 150,000 is released in the same step")
        f.assert_final_amount(outcome, 850_000, early=True)
    inspected = dict(run=outcome["settlement"]["run"], amount=850_000, day=30, name="inspected")
    outcome["runs"].append(inspected)
    f.collect_for("outcome", inspected, 850_001, "partial delivery refused: collection of 850,001 for the prime when "
        "the bill is 850,000", section="partial delivery", changed="amount, one unit above the bill",
        refuse=core("FundingTerms", 6031, 1))
    f.collect_for("outcome", inspected, 850_000, "day 30 ACCEPTED: an outside key collects the prime's 850,000 "
        "straight from lender 1's wallet")
    elsewhere = f.h.ata(f.outsider.pubkey(), f.mint)
    f.h.check("when the prime collects, it owes credit issuer 2 621,000 of principal",
        f.state("CustomerCreditLine", f.levels[2]["line"])["principal_outstanding"], 621_000)
    f.transfer_tokens("limit shown, ACCEPTED: the prime's owner sends 100,000 of the 850,000 it just collected to an "
        "unrelated account while it owes credit issuer 2 621,000 plus interest; no program holds a coordinator's "
        "receipts for its creditors", elsewhere, 100_000, source=prime["owner_ata"], authority=prime["owner"])
    f.note(section="limit shown", leg="unsecured credit", changed="nothing")
    f.transfer_tokens("the unrelated account sends the 100,000 back to the prime", prime["owner_ata"], 100_000,
        source=elsewhere, authority=f.outsider)
    f.withdraw(f.withdrawal("lender-1-released", 150_000, role="lender_1"),
        label="day 30 ACCEPTED: lender 1's owner withdraws the released 150,000 the same day")
    f.note(section="residual", leg="lender wallet", changed="nothing")
    received = 0
    for order in ("part-a", "part-b", "spare-part", "subsystem"):
        for part in f.repay(order, f"day 30: the prime's owner repays credit issuer 2 for '{order}' with 10 days of "
                "interest; the order's records close"):
            received += part["principal"] + part["interest"] - part["protocol"]
    f.model[2] = dict(funding_interest=f.issuer_settles(2, "day 30", received=received, lent=621_000, days=10))
    f.mark("day 30: level 2 settled; the customer owes 850,000")

    # ---- day 45: the customer pays ------------------------------------------
    f.to_day(45, "the customer pays; level 1 settles")
    paid = f.repay("outcome", "day 45: the customer's owner repays credit issuer 1 850,000 with 15 days of interest",
        close=False)
    with f.deal(1, "prime"):
        run, record = outcome["records"][0]
        f.send("day 45: the settled customer order, its bill, its delivery record and its repayment record close",
            [close_run_instruction(f, outcome, run)[0], close_record_instruction(f, outcome, run, record)[0],
             close_tab_instruction(f, outcome)[0]])
    received = sum(x["principal"] + x["interest"] - x["protocol"] for x in paid)
    f.model[1] = dict(funding_interest=f.issuer_settles(1, "day 45", received=received, lent=850_000, days=15))

    # ---- day 61: the failed order expires ------------------------------------
    f.to_day(61, "supplier D's order expired on day 60")
    with f.on("part-d"):
        close = close_tab_instruction(f, d)[0]
    f.give_back("part-d", "expired-unused", 120_000, "day 61 ACCEPTED: an outside key releases the 120,000 held for "
        "supplier D's expired order and closes it; supplier D signs nothing and is paid nothing", by_seller=False,
        section="failed delivery", then=[close])
    f.protected.discard(f.h.payer.pubkey())
    f.h.observe = sorted(f.protected, key=bytes)
    f.withdraw(f.withdrawal("lender-3-after-expiry", 120_000, role="lender_3"),
        label="day 61 ACCEPTED: lender 3's owner withdraws the 120,000 that was held for supplier D")
    f.note(section="residual", leg="lender wallet", changed="nothing")
    f.h.check("lender 3's wallet is empty and nothing is promised from it",
        [f.custody_facts("lender_3")[k] for k in ("tokens", "promised", "free")], [0, 0, 0])
    f.h.check("supplier D was paid nothing", f.h.amount(P["supplier_d"]["owner_ata"]), 0)
    f.mark("closing: every order closed, every wallet withdrawn")
    f.catch_up()
    return reconcile(f, opening, delivered=DELIVERED, orders=STRESS_ORDERS)



def run(suite, exercise):
    f = Enterprise()
    try:
        result = exercise(f)
    except Exception as error:
        f.finish(suite, error=error)
        raise
    index = case_index(f, suite)
    for row in f.h.cases:
        if "commit_legs" in row:
            row["recursive_enterprise"] = row.pop("commit_legs")
    return f, f.finish(suite), index, result


def interface_facts(f):
    """Facts about the pinned programs read from their generated interfaces."""
    names = {program: sorted(f.idls[program].instructions) for program in PROGRAMS}
    release = f.core.instructions["release_financier_unused"]
    signers = []
    def walk(fields):
        for account in fields:
            if "accounts" in account: walk(account["accounts"])
            elif account.get("signer"): signers.append(account["name"])
    walk(release["accounts"])
    words = ("default", "seiz", "liquidat", "lien", "pledge", "collateral", "guarant", "cancel")
    return dict(instruction_names=names, instruction_counts={k: len(v) for k, v in names.items()},
        release_financier_unused_signers=signers,
        instructions_named_for_default_or_security={word: [n for v in names.values() for n in v if word in n] for word in words})


def record(results, directory, seconds):
    """Copy the finished runs into a record directory; no second execution."""
    directory = Path(directory).resolve()
    directory.mkdir(parents=True, exist_ok=True)
    rows, receipts, data = [], {}, {}
    for f, summary, index, result in results:
        suite = index[0]["suite"]
        raw = Path(summary["trace"]).read_bytes()
        packed = directory / (suite + "-trace.json.xz")
        packed.write_bytes(lzma.compress(raw))
        assert lzma.decompress(packed.read_bytes()) == raw
        annotated = [row for row in index if row["section"] != "setup"]
        receipts[suite] = dict(summary, trace=packed.name, trace_xz_sha256=digest(packed), backing_audits=f.audits,
            annotated_cases=len(annotated),
            annotated_refusals=sum(row["outcome"] == "refused" for row in annotated),
            annotated_acceptances=sum(row["outcome"] == "accepted" for row in annotated))
        rows.extend(index)
        data[suite] = dict(reconciliation={k: v for k, v in result.items() if k != "moves"}, moves=result["moves"],
            timeline=f.timeline, structure_day0=f.structure_day0, structure_closing=f.structure(),
            closed_orders=getattr(f, "closed", []))
    (directory / "case-index.json").write_text(json.dumps(rows, indent=1, default=json_value) + "\n")
    f = results[0][0]
    for name in ("build-receipt.json", "idl-receipt.json"):
        (directory / name).write_bytes((OUT / name).read_bytes())
    scenario = dict(cast=[dict(name=name, label=label) for name, label in CAST], levels=LEVELS,
        orders={"recursive-enterprise-base": ORDERS, "recursive-enterprise-stress": STRESS_ORDERS},
        delivered={"recursive-enterprise-base": {name: cap for name, (_, _, cap) in ORDERS.items()},
            "recursive-enterprise-stress": DELIVERED},
        terms=dict(buyer_rate_bps=BUYER_RATE_BPS, lender_rate_bps=LENDER_RATE_BPS, protocol_share_bps=PROTOCOL_SHARE_BPS,
            interest_room_bps=INTEREST_ROOM_BPS, order_term_days=TERM // DAY, customer_cash=CUSTOMER_CASH,
            stress_slack=STRESS_SLACK))
    manifest = dict(runs=receipts, run_seconds=round(seconds, 2), engine="solders 0.29.0 LiteSVM",
        program_sha256={name: value["sha256"] for name, value in f.build["artifacts"].items()},
        swig_sha256=SWIG_SHA256, build_receipt_sha256=digest(OUT / "build-receipt.json"),
        idl_receipt_sha256=digest(OUT / "idl-receipt.json"), fixture_inputs=f.fixture_inputs,
        interface_facts=interface_facts(f), scenario=scenario)
    (directory / "record.json").write_text(json.dumps(dict(manifest=manifest, runs=data), indent=1, default=json_value) + "\n")
    return manifest


def main():
    started = time.monotonic()
    results = [run(suite, exercise) for suite, exercise in (("recursive-enterprise-base", base_case),
        ("recursive-enterprise-stress", stress_case))]
    if "--record" in sys.argv:
        manifest = record(results, sys.argv[sys.argv.index("--record") + 1], time.monotonic() - started)
        print(json.dumps({suite: {k: v for k, v in receipt.items() if k in ("status", "transaction_count", "refused",
            "assertions", "backing_audits", "annotated_refusals", "annotated_acceptances")}
            for suite, receipt in manifest["runs"].items()}))


if __name__ == "__main__":
    main()
