#!/usr/bin/env python3
"""Non-payment on one level of the recursive-enterprise cast.

The customer orders 1,000,000 from the prime contractor, backed by lender 1
behind credit issuer 1. The prime delivers and is paid from lender 1's wallet.
The customer then pays 100,000 and never pays again; credit issuer 1 pays its
lender 30,000 and never pays again. Each thing a creditor can try is sent as a
transaction and recorded as accepted or refused:

  the standing repayment permission, granted, used, exceeded, revoked, used again
  taking the money from the debtor's account
  blocking the debtor's new orders
  the lender taking back money still promised to the seller

and the seller collects the rest of its claim after all of it.

Rates, limits and dates are synthetic parameters (12% a year buyer rate, 8% a
year lender rate, 10% protocol share of interest collected, 60-day order).
Same harness, same compiled programs and same rules as recursive_enterprise.py:
no account bytes are written, the clock moves forward only, and every refusal
is checked for its error, raising program and byte-identical state.

Run:    <python> foundation/onchain/tests/recursive_enterprise_nonpayment.py
Record: <python> foundation/onchain/tests/recursive_enterprise_nonpayment.py --record <directory>
"""
from recursive_enterprise import *
from financing_governed_repayment import GovernedFixture

SUITE = "recursive-enterprise-nonpayment"
ORDER, SECOND = 1_000_000, 10_000
SLACK = SECOND + interest_room(SECOND)       # room for one more order of 10,000 on every limit
WALLET_CASH = {"customer": 300_000, "issuer_1": 50_000}


class NonPayment(Enterprise, GovernedFixture):
    def holdings(self):
        """Every token a principal holds: owner account, custody, and repayment wallet."""
        result = {}
        for name, _ in CAST:
            party = self.parties[name]
            total = self.h.amount(party["owner_ata"])
            if "custody_token" in party:
                total += self.h.amount(party["custody_token"])
            if name in self.repayment_wallets:
                total += self.h.amount(self.repayment_wallets[name]["custody_token"])
            result[name] = total
        return result

    @contextlib.contextmanager
    def as_wallet(self, name):
        """Point a principal's custody fields at its repayment wallet for one helper call."""
        party, wallet = self.parties[name], self.repayment_wallets[name]
        saved = dict(party)
        party.update({k: wallet[k] for k in ("custody", "custody_token", "wallet", "config", "binding", "profile")})
        try:
            yield
        finally:
            party.clear()
            party.update(saved)


def exercise(f):
    core = lambda name, code, index=0: dict(program=CORE, name=name, code=code, index=index)
    registry = lambda name, code, index=0: dict(program=REGISTRY, name=name, code=code, index=index)
    P = f.parties
    customer, prime, issuer, lender = P["customer"], P["prime"], P["issuer_1"], P["lender_1"]

    # ---- setup: level 1 only -------------------------------------------------
    f.register()
    f.send("setup: an unrelated account opens a token account", f.h.ata_ix(f.outsider.pubkey(), f.mint))
    f.create_custody("protocol", 0)
    f.transfer_tokens(f"setup: the customer's own {CUSTOMER_CASH:,} arrives in its owner token account",
        customer["owner_ata"], CUSTOMER_CASH)
    room = ORDER + interest_room(ORDER)
    f.enroll(1, room + SLACK)
    f.finance(1, cash=ORDER + SECOND, facility_limit=ORDER + SECOND, line_limit=room + SLACK, per_order=room,
        sellers=["prime"])
    f.repayment_wallet("customer", WALLET_CASH["customer"])
    f.repayment_wallet("issuer_1", WALLET_CASH["issuer_1"])
    for program in ("principal_registry", "claims_core"):
        named = [(t["name"], x["name"]) for t in f.idls[program].value["types"] if t["type"]["kind"] == "struct"
            for x in t["type"]["fields"] if any(w in x["name"] for w in ("due", "past", "default", "delinq", "matur"))]
        f.h.check(f"{program}: no record has a field named for a due date, past-due, default, delinquency or maturity", named, [])
    f.mark("opening: after setup, before any order")
    opening, f.opening_case = f.holdings(), len(f.h.cases)

    # ---- day 0 and day 10: order, delivery, first collection -----------------
    order = f.prepare("outcome", 1, "prime", ORDER)
    f.place(order, "day 0 ACCEPTED: the customer's agent orders 'outcome' from the prime contractor, maximum 1,000,000, "
        "backed by lender 1")
    f.to_day(10, "the prime delivers in full")
    run = f.deliver("outcome", "outcome-delivery", ORDER, "day 10: the prime reports 'outcome' delivered in full, 1,000,000; "
        "the customer now owes credit issuer 1 1,000,000")
    f.collect_for("outcome", run, 400_000, "day 10 ACCEPTED: an outside key collects 400,000 of the prime's 1,000,000 "
        "from lender 1's wallet; credit issuer 1 now owes lender 1 400,000", section="seller")

    # ---- day 10: standing repayment permissions ------------------------------
    with f.on("outcome"):
        first = f.governed_run(order, run, "customer-pull-1", 100_000, "customer-standing", role="customer",
            maximum_interest=interest_room(ORDER))
        customer_grant = f.grant_permission(first, overrides=dict(executor=issuer["owner"].pubkey(),
            expires_at=NOW + TERM, per_payment_amount=100_000, per_payment_principal=100_000,
            per_payment_interest=interest_room(ORDER), total_amount=300_000, total_principal=300_000,
            total_interest=interest_room(ORDER)))
        f.h.cases[-1]["name"] = ("day 10: the customer's owner gives credit issuer 1 a standing permission to take "
            "repayments from the customer's repayment wallet: up to 100,000 a payment, 300,000 in all, until day 60")
        facility_first = f.governed_facility("issuer-pull-1", 30_000, "issuer-standing", role="issuer_1",
            maximum_interest=interest_room(ORDER))
        issuer_grant = f.grant_permission(facility_first, overrides=dict(executor=lender["owner"].pubkey(),
            expires_at=NOW + TERM, per_payment_amount=30_000, per_payment_principal=30_000,
            per_payment_interest=interest_room(ORDER), total_amount=50_000, total_principal=50_000,
            total_interest=interest_room(ORDER)))
        f.h.cases[-1]["name"] = ("day 10: credit issuer 1's owner gives lender 1 a standing permission to take "
            "repayments from the issuer's repayment wallet: up to 30,000 a payment, 50,000 in all, until day 60")

    # ---- day 20: the permissions work while they stand -----------------------
    f.to_day(20, "each creditor takes one repayment under its standing permission")
    buyer_interest = simple_interest(ORDER, BUYER_RATE_BPS, 10 * DAY)
    lender_interest = simple_interest(400_000, LENDER_RATE_BPS, 10 * DAY)
    with f.on("outcome"):
        with f.paid_by(issuer["owner"]):
            pull = f.governed_run(order, run, "customer-pull-1", 100_000, "customer-standing", role="customer",
                maximum_interest=buyer_interest)
            f.pay("day 20 ACCEPTED: credit issuer 1 takes 100,000 from the customer's repayment wallet under the "
                "standing permission; the customer signs nothing", pull)
        f.note(section="standing permission", leg="buyer to issuer", changed="nothing")
        with f.paid_by(issuer["owner"]):
            over = f.governed_run(order, run, "customer-pull-over", 100_001, "customer-standing", role="customer",
                maximum_interest=0)
            f.pay("standing permission refused: credit issuer 1 takes 100,001 when the permission allows 100,000 a "
                "payment", over, reject=True)
        f.note(section="standing permission", leg="buyer to issuer", changed="amount, one unit above the per-payment limit",
            refuse=registry("RepaymentPermission", 6032))
        with f.paid_by(f.outsider):
            outsider_pull = f.governed_run(order, run, "customer-pull-outsider", 50_000, "customer-standing",
                role="customer", maximum_interest=0)
            f.pay("standing permission refused: an outside key, not the named creditor, takes 50,000 under the "
                "customer's standing permission", outsider_pull, reject=True)
        f.note(section="standing permission", leg="buyer to issuer", changed="caller is not the permission's named executor",
            refuse=registry("RepaymentPermission", 6032))
        with f.paid_by(lender["owner"]):
            facility_pull = f.governed_facility("issuer-pull-1", 30_000, "issuer-standing", role="issuer_1",
                maximum_interest=lender_interest)
            f.pay("day 20 ACCEPTED: lender 1 takes 30,000 from credit issuer 1's repayment wallet under the standing "
                "permission; the issuer signs nothing", facility_pull)
        f.note(section="standing permission", leg="issuer to lender", changed="nothing")
    owed = ORDER - (100_000 - buyer_interest)
    lent = 400_000 - (30_000 - lender_interest)
    f.h.check("after one payment the customer owes credit issuer 1 903,287 of principal",
        f.state("CustomerCreditLine", f.levels[1]["line"])["principal_outstanding"], owed)
    f.h.check("after one payment credit issuer 1 owes lender 1 370,876 of principal",
        f.state("FundingFacility", f.levels[1]["facility"])["drawn"], lent)

    # ---- day 25: both debtors revoke and stop paying -------------------------
    f.to_day(25, "both debtors revoke their standing permissions")
    f.revoke_permission(customer_grant)
    f.h.cases[-1]["name"] = "day 25: the customer's owner revokes the standing repayment permission; no one else signs"
    f.note(section="standing permission", leg="buyer to issuer", changed="nothing")
    f.revoke_permission(issuer_grant)
    f.h.cases[-1]["name"] = "day 25: credit issuer 1's owner revokes its standing repayment permission; no one else signs"
    f.note(section="standing permission", leg="issuer to lender", changed="nothing")

    # ---- day 30: what each creditor then tries --------------------------------
    f.to_day(30, "neither debtor pays; each creditor tries what it can")
    with f.on("outcome"):
        with f.paid_by(issuer["owner"]):
            again = f.governed_run(order, run, "customer-pull-2", 100_000, "customer-standing", role="customer",
                maximum_interest=interest_room(ORDER))
            f.pay("standing permission refused: credit issuer 1 takes 100,000 under the permission the customer "
                "revoked", again, reject=True)
        f.note(section="standing permission", leg="buyer to issuer", changed="permission revoked by the debtor", refuse=registry("RepaymentPermission", 6032))
        with f.paid_by(lender["owner"]):
            facility_again = f.governed_facility("issuer-pull-2", 20_000, "issuer-standing", role="issuer_1",
                maximum_interest=interest_room(ORDER))
            f.pay("standing permission refused: lender 1 takes 20,000 under the permission credit issuer 1 revoked",
                facility_again, reject=True)
        f.note(section="standing permission", leg="issuer to lender", changed="permission revoked by the debtor", refuse=registry("RepaymentPermission", 6032))
    with f.as_wallet("customer"):
        f.withdraw(f.withdrawal("customer-empties-repayment-wallet", 200_000, role="customer"),
            label="limit shown, ACCEPTED: the customer's owner withdraws the 200,000 left in its repayment wallet while "
            "it owes credit issuer 1 903,287; nothing holds it")
    f.note(section="taking the money", leg="buyer to issuer", changed="nothing")

    # Taking the money from the debtor's account.
    with f.paid_by(issuer["owner"]):
        take = Instruction(TOKEN, bytes([12]) + u64(903_287) + bytes([6]),
            [M(customer["owner_ata"], w=True), M(f.mint), M(issuer["custody_token"], w=True), M(issuer["owner"].pubkey(), True)])
        f.send("taking the money refused: credit issuer 1's owner signs a token transfer of 903,287 out of the "
            "customer's own token account, which holds 1,230,000", take, [], reject=True)
        f.note(section="taking the money", leg="buyer to issuer", changed="transfer signed by the creditor, not the account's owner",
            refuse=dict(program=TOKEN, name=None, code=4, index=0, decoded="OwnerMismatch"))
    with f.on("outcome"):
        request = f.repayment(order, run, "issuer-repays-itself-from-customer", 100_000, payer="issuer", creditor="issuer",
            maximum_interest=interest_room(ORDER))
        record = repayment_record_address(run["run"], customer["owner_ata"], issuer["principal"])
        f.observe(record)
        accounts = dict(request["accounts"], repayment_record=record)
        accounts["from"] = customer["owner_ata"]
        f.send("taking the money refused: credit issuer 1's owner sends the repayment instruction itself, naming the "
            "customer's token account as the source", f.ix("claims_core", "repay_funded_run", accounts,
                remaining=f.remaining(["company", "issuer", P["protocol"]["principal"]]), args=request["args"]),
            [issuer["owner"]], reject=True)
        f.note(section="taking the money", leg="buyer to issuer", changed="repayment sent by the creditor from the debtor's account",
            refuse=core("ConstraintTokenOwner", 2015))
    f.h.check("credit issuer 1's custody holds the 99,672 it received from the customer",
        f.h.amount(issuer["custody_token"]), 100_000 - protocol_cut(buyer_interest))
    f.withdraw(f.withdrawal("lender-takes-issuer-custody", 99_672, role="issuer_1", owner=lender["owner"]), reject=True,
        label="taking the money refused: lender 1's owner withdraws the 99,672 in credit issuer 1's custody to itself")
    f.note(section="taking the money", leg="issuer to lender", changed="withdrawal signed by the creditor, not the custody's owner",
        refuse=core("FundingOwner", 6023))
    with f.deal(1):
        request = f.facility_repayment("lender-repays-itself-from-issuer", 20_000, maximum_interest=interest_room(ORDER))
        accounts = dict(request["accounts"], repayment_authority=lender["owner"].pubkey())
        accounts["from"] = issuer["owner_ata"]
        f.send("taking the money refused: lender 1's owner sends the facility repayment instruction itself, naming "
            "credit issuer 1 as the payer", f.ix("claims_core", "repay_funding_facility", accounts,
                remaining=f.remaining(["issuer", "financier", P["protocol"]["principal"]]), args=request["args"]),
            [lender["owner"]], reject=True)
        f.note(section="taking the money", leg="issuer to lender", changed="repayment sent by the creditor in the debtor's name",
            refuse=core("ConstraintTokenOwner", 2015))
    free = SECOND + 30_000 - protocol_cut(lender_interest)
    f.h.check("lender 1's wallet holds 600,000 for the prime and 39,913 free (10,000 never promised plus the 29,913 "
        "it received from credit issuer 1)", [f.custody_facts("lender_1")[k] for k in ("promised", "free")], [600_000, free])
    f.withdraw(f.withdrawal("lender-takes-back-promised", free + 1, role="lender_1"), reject=True,
        label="taking the money refused: lender 1's owner withdraws 39,914 when 39,913 is free; the extra unit is part "
        "of the 600,000 its wallet still holds for the prime, though its own debtor has stopped paying")
    f.note(section="taking the money", leg="lender wallet", changed="amount, above free cash",
        refuse=core("FundingCashShortfall", 6033, 1))

    # Blocking the debtor's new orders.
    second = f.prepare("second-order", 1, "prime", SECOND)
    f.place(second, "limit shown, ACCEPTED: the customer's agent orders 10,000 more from the prime while the customer "
        "owes 903,287 and has revoked its permission; credit issuer 1 signs and the line has room, and no program "
        "marks the customer past due", section="blocking new orders", leg="past due")
    f.give_back("second-order", "prime-gives-up-second", SECOND, "the prime gives up the 10,000 order", section="blocking new orders")
    third = f.prepare("third-order", 1, "prime", SECOND)
    with f.on("third-order"):
        f.send("blocking new orders, refused: the customer's agent orders 10,000 more and credit issuer 1 does not sign",
            f.commit_instruction(third), [third["signers"][0], third["signers"][2]], reject=True)
        f.note(section="blocking new orders", leg="issuer's signature", changed="credit issuer's signature absent",
            refuse=core("OwnerAuthority", 6001))
        f.set_facility("day 30: lender 1's owner switches its facility off for new orders", limit=ORDER + SECOND, enabled=False)
        f.note(section="blocking new orders", leg="lender's facility", changed="nothing")
        f.send("blocking new orders, refused: the customer's agent orders 10,000 more with credit issuer 1's signature "
            "after lender 1 switched its facility off", f.commit_instruction(third), third["signers"], reject=True)
        f.note(section="blocking new orders", leg="lender's facility", changed="lender's facility switched off",
            refuse=core("FundingAdmission", 6040))
    f.tabs.pop("third-order")
    f.all_tabs.pop("third-order")

    # ---- day 40: the seller is still paid in full ----------------------------
    f.to_day(40, "the prime collects the rest")
    f.collect_for("outcome", run, 600_000, "day 40 ACCEPTED: an outside key collects the prime's remaining 600,000 from "
        "lender 1's wallet; the customer has stopped paying, credit issuer 1 has stopped paying and the facility is "
        "switched off", section="seller")
    f.h.check("the prime holds the full 1,000,000 it earned", f.h.amount(prime["owner_ata"]), ORDER)
    f.h.check("lender 1's wallet holds nothing more for this order",
        [f.custody_facts("lender_1")[k] for k in ("promised", "tokens")], [0, free])
    f.h.check("credit issuer 1 now owes lender 1 970,876 of principal",
        f.state("FundingFacility", f.levels[1]["facility"])["drawn"], lent + 600_000)
    f.h.check("the customer still owes credit issuer 1 903,287 of principal",
        f.state("CustomerCreditLine", f.levels[1]["line"])["principal_outstanding"], owed)
    f.mark("closing: the seller paid in full; both debts unpaid")

    # ---- who holds what, against the script's own model ----------------------
    closing = f.holdings()
    expected = {name: 0 for name, _ in CAST}
    expected["prime"] = ORDER
    expected["customer"] = -100_000
    expected["issuer_1"] = 100_000 - protocol_cut(buyer_interest) - 30_000
    expected["lender_1"] = -ORDER + 30_000 - protocol_cut(lender_interest)
    expected["protocol"] = protocol_cut(buyer_interest) + protocol_cut(lender_interest)
    actual = {name: closing[name] - opening[name] for name, _ in CAST}
    for name, label in CAST:
        f.h.check(f"closing: {label}'s tokens changed by exactly what the model expects", actual[name], expected[name])
    f.h.check("closing: the changes sum to zero", sum(actual.values()), 0)
    return dict(opening=opening, closing=closing, change=actual, expected=expected,
        unpaid=dict(customer_owes_issuer_principal=owed, issuer_owes_lender_principal=lent + 600_000,
            buyer_interest_paid=buyer_interest, lender_interest_paid=lender_interest))


def main():
    started = time.monotonic()
    f = NonPayment()
    try:
        result = exercise(f)
    except Exception as error:
        f.finish(SUITE, error=error)
        raise
    index = case_index(f, SUITE)
    for row in f.h.cases:
        if "commit_legs" in row:
            row["recursive_enterprise"] = row.pop("commit_legs")
    summary = f.finish(SUITE)
    if "--record" in sys.argv:
        directory = Path(sys.argv[sys.argv.index("--record") + 1]).resolve()
        directory.mkdir(parents=True, exist_ok=True)
        raw = Path(summary["trace"]).read_bytes()
        packed = directory / (SUITE + "-trace.json.xz")
        packed.write_bytes(lzma.compress(raw))
        assert lzma.decompress(packed.read_bytes()) == raw
        (directory / "case-index.json").write_text(json.dumps(index, indent=1, default=json_value) + "\n")
        annotated = [row for row in index if row["section"] != "setup"]
        record = dict(run=dict(summary, trace=packed.name, trace_xz_sha256=digest(packed), backing_audits=f.audits,
                annotated_refusals=sum(row["outcome"] == "refused" for row in annotated),
                annotated_acceptances=sum(row["outcome"] == "accepted" for row in annotated)),
            engine="solders 0.29.0 LiteSVM", synthetic_parameters=dict(buyer_rate_bps=BUYER_RATE_BPS,
                lender_rate_bps=LENDER_RATE_BPS, protocol_share_bps=PROTOCOL_SHARE_BPS, interest_room_bps=INTEREST_ROOM_BPS,
                order_term_days=TERM // DAY, order=ORDER, repayment_wallet_cash=WALLET_CASH),
            program_sha256={name: value["sha256"] for name, value in f.build["artifacts"].items()},
            swig_sha256=SWIG_SHA256, fixture_inputs=f.fixture_inputs, reconciliation=result, timeline=f.timeline)
        (directory / "record.json").write_text(json.dumps(record, indent=1, default=json_value) + "\n")
        print(json.dumps({k: record["run"][k] for k in ("status", "transaction_count", "refused", "assertions",
            "annotated_refusals", "annotated_acceptances")}))


if __name__ == "__main__":
    main()
