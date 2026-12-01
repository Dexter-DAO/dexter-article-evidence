"""Change 5 closes (spec section 3.5) for the suites built on financing_fixture.

A settled Tab closes permissionlessly with its Registry hold and, for an
evidence order, its bill and (recoverable orders) its BillAuthorityBinding.
Each deposit returns to the payer recorded when the record was created,
whoever sends the close, and the mandate's closed-Tab chain absorbs the Tab's
step count and final fingerprint. These helpers build the close, record what
each payer should get back, and check it afterwards; they patch nothing.
"""
import hashlib
import struct

from financing_support import CORE, Pubkey, pda


def lamports(f, address):
    account = f.h.svm.get_account(address)
    return 0 if account is None else account.lamports


def close_tab_instruction(f, tab):
    """close_tab for one Tab. Evidence orders name their bill and the canonical
    binding address (with its payer when a recoverable order created it)."""
    claim = f.state("FundedClaim", tab["claim"])
    hold = f.registry.read(f.h.svm, tab["reservation"], "Reservation")
    accounts = dict(claim=tab["claim"], tab_payer=claim["deposit_payer"], hold=tab["reservation"],
        mandate=tab["mandate"], hold_payer=hold["deposit_payer"], bill=None, bill_payer=None,
        binding=None, binding_payer=None)
    if "bill" in tab:
        bill = f.bill_state(tab)
        binding = pda(CORE, b"bill-authority", tab["bill"])
        account = f.h.svm.get_account(binding)
        binding_payer = f.state("BillAuthorityBinding", binding)["deposit_payer"] \
            if account is not None and account.owner == CORE else None
        accounts.update(bill=tab["bill"], bill_payer=bill["deposit_payer"], binding=binding, binding_payer=binding_payer)
    return f.ix("claims_core", "close_tab", accounts), accounts, claim


def close_run_instruction(f, tab, run):
    """close_run for one of the Tab's runs, naming the run's recorded rent payer."""
    payer = f.state("FundedRun", run)["deposit_payer"]
    return f.ix("claims_core", "close_run", dict(claim=tab["claim"], run=run, run_payer=payer)), payer


def close_record_instruction(f, tab, run, record):
    """close_repayment_record for one repayment route of a run."""
    payer = f.state("RepaymentRecord", record)["deposit_payer"]
    return f.ix("claims_core", "close_repayment_record",
        dict(claim=tab["claim"], run=run, record=record, record_payer=payer)), payer


def settlement_closes(f, tab, *, runs=(), records=()):
    """Every close a settled Tab needs, in the order the programs require
    (runs, then the repayment records of closed runs, then the Tab with its
    hold and bill, which waits for no open run or record), and the extra
    records those closes return deposits for."""
    instructions, extra = [], {}
    for index, run in enumerate(runs, 1):
        instruction, payer = close_run_instruction(f, tab, run)
        instructions.append(instruction)
        extra[f"run {index}"] = (run, payer)
    for index, (run, record) in enumerate(records, 1):
        instruction, payer = close_record_instruction(f, tab, run, record)
        instructions.append(instruction)
        extra[f"repayment record {index}"] = (record, payer)
    instruction, accounts, claim = close_tab_instruction(f, tab)
    instructions.append(instruction)
    return instructions, accounts, extra, claim


def before_close(f, tab, accounts, extra=None):
    """What the close should move: each record's deposit and its payer's balance."""
    records = dict(tab=(tab["claim"], accounts["tab_payer"]), hold=(tab["reservation"], accounts["hold_payer"]))
    records.update(extra or {})
    if accounts["bill"] is not None:
        records["bill"] = (accounts["bill"], accounts["bill_payer"])
    if accounts["binding_payer"] is not None:
        records["binding"] = (accounts["binding"], accounts["binding_payer"])
    deposits = {kind: lamports(f, address) for kind, (address, _) in records.items()}
    payers = {str(payer) for _, payer in records.values()}
    return dict(records=records, deposits=deposits,
        payer_before={payer: lamports(f, Pubkey.from_string(payer)) for payer in payers},
        mandate=f.registry.read(f.h.svm, tab["mandate"], "Mandate"), binding=accounts["binding"])


def verify_close(f, tab, name, before, *, payer=None, payers=None):
    """Every record is gone, each deposit reached its recorded payer, and the
    mandate's chain absorbed the Tab's final fingerprint from TabClosed.
    `payers` names the expected rent payer of each record; by default every
    record was funded by the commit's fee payer."""
    payer = payer or f.h.payer.pubkey()
    records, deposits = before["records"], before["deposits"]
    expected = {kind: payer for kind in records}
    expected.update(payers or {})
    f.h.check(name + " deposits were funded by the commit's fee payer" if payers is None
        else name + " each record names the payer that funded it",
        {kind: owner for kind, (_, owner) in records.items()}, expected)
    for kind, (address, _) in records.items():
        f.h.check(name + " closed " + kind + " account is gone", f.h.svm.get_account(address) is None, True)
    if before["binding"] is not None and "binding" not in records:
        f.h.check(name + " recoverable-binding address stays empty",
            f.h.svm.get_account(before["binding"]) is None, True)
    for owner, balance in before["payer_before"].items():
        refund = sum(deposits[kind] for kind, (_, p) in records.items() if str(p) == owner)
        f.h.check(name + " each deposit returns to its recorded payer",
            lamports(f, Pubkey.from_string(owner)) - balance, refund)
    closed = [value for _, event, value in f.h.ledger.events if event == "TabClosed"
        and value["header"]["tab"] == tab["claim"]]
    f.h.check(name + " closes once", len(closed), 1)
    event = closed[0]
    f.h.check(name + " TabClosed returns the Tab's deposit to its payer",
        (event["tab_payer"], event["tab_lamports"]), (records["tab"][1], deposits["tab"]))
    # TabClosed names every record the close removed with its payer and
    # deposit; a record the order did not have is reported as all zero.
    none = (Pubkey.default(), Pubkey.default(), 0)
    for kind in ("hold", "bill", "binding"):
        expected = (records[kind][0], records[kind][1], deposits[kind]) if kind in records else none
        f.h.check(f"{name} TabClosed reports its {kind}, the {kind}'s payer and its deposit",
            (event[kind], event[kind + "_payer"], event[kind + "_lamports"]), expected)
    mandate, after = before["mandate"], f.registry.read(f.h.svm, tab["mandate"], "Mandate")
    link = hashlib.sha256(b"DEXTER:CLOSED-TAB:1" + bytes(mandate["closed_tabs_head"]) + bytes(tab["claim"])
        + struct.pack("<I", event["steps"]) + bytes(event["prior_fingerprint"])).digest()
    f.h.check(name + " mandate counts the closed Tab", after["closed_tabs"], mandate["closed_tabs"] + 1)
    f.h.check(name + " mandate chain absorbs the Tab's final fingerprint", after["closed_tabs_head"], link)
    return dict(name=name, tab=str(tab["claim"]), order=tab["order"], steps=event["steps"],
        fingerprint=event["prior_fingerprint"].hex(), deposits=deposits, payer=str(payer))


def unobserve_payers(f, before, observed):
    """A deposit payer is a wallet that later pays fees, not protected state:
    a suite that observes every writable account it sends must not keep it."""
    for _, payer in before["records"].values():
        if payer not in observed:
            f.protected.discard(payer)
    f.h.observe = sorted(f.protected, key=bytes)


def close_settled_order(f, tab, name, closer):
    """Send close_tab for a settled Tab from an outside fee payer and check it."""
    instruction, accounts, claim = close_tab_instruction(f, tab)
    before = before_close(f, tab, accounts)
    payer = f.h.payer.pubkey()
    observed = set(f.protected)
    with f.fee_payer(closer):
        f.send("Change 5: an outside key closes settled order " + name, instruction)
    unobserve_payers(f, before, observed)
    result = verify_close(f, tab, name, before, payer=payer)
    f.h.check(name + " TabClosed carries the Tab's final fingerprint",
        (bytes.fromhex(result["fingerprint"]), result["steps"]), (claim["fingerprint"], claim["steps"]))
    result["closer"] = str(closer.pubkey())
    return result


def tab_from_events(f, tab):
    """A closed Tab's final amounts, replayed from its events alone. Models the
    steps a Tab with no runs can take (commit, release, closes) and refuses any
    other money step rather than guess its effect."""
    state = None
    for _, event, value in f.h.ledger.events:
        header = value.get("header") if isinstance(value, dict) else None
        if header is None or header.get("tab") != tab["claim"]:
            continue
        if event == "TabCommitted":
            state = dict(terms=value["tab_state"]["terms"], remaining=value["tab_state"]["remaining"],
                payable=0, debt=0, paid=0, released=0)
        elif event == "UnusedReleased":
            state["remaining"] -= value["detail"]["amount"]
            state["released"] += value["detail"]["amount"]
        elif event in ("TabClosed", "ReportAdmitted", "ClaimAdmitted"):
            continue
        else:
            raise AssertionError(("tab_from_events does not model", event))
    return state
