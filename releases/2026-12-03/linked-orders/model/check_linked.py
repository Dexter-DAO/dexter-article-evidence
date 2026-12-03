#!/usr/bin/env python3
"""Checker for linked-order backing: explores the model in linked_model.py.

For every tree shape and every setting (no fee; Dexter's 1% seller fee; the
fee with interest on each loan and Dexter's share of it) it:

1. funds each wallet with exactly what the admission rule made it reserve,
   and has the lender take out every free dollar after every event;
2. runs every order of events over a grid of earn amounts, three ways:
     lazy   nobody ever sends an optional step (no apply, release or refresh);
     eager  every optional step is sent after every event;
     free   each optional step is itself an event that may or may not be sent;
3. runs random walks with partial earns, partial collections, repayments from
   other money and their undoing, corrections, write-offs, and applies made
   while Dexter's account cannot receive its share;
4. compares the reserve with the true worst case: the most that ever left a
   wallet on any explored path, a closed form written independently of the
   rule (without interest; after an earlier review's admission rule), and
   scripted corners.

A wallet that cannot make a payment (`Short`), a refused step nobody may
refuse, or a broken identity (`audit`) is a failure.

    nice -n 19 ionice -c3 python3 check_linked.py            # everything, on 4 workers
    nice -n 19 ionice -c3 python3 check_linked.py --quick    # coarse grids only
    python3 check_linked.py --report                         # print from results.jsonl
"""
from __future__ import annotations

import itertools
import json
import os
import random
import sys
import time
from multiprocessing import Pool

from linked_model import World, Rejected, Short, MAX_DEPTH, bookable

sys.setrecursionlimit(100_000)
WORKERS = 4            # never more: this machine also runs production
MAX_STATES = int(os.environ.get("LINK_MAX_STATES", 15_000))   # eager and free runs stop here and say so
RESULTS = "results.jsonl"   # one line per finished job, so a stopped run loses nothing
HERE = os.path.dirname(os.path.abspath(__file__))
BIG = 10 ** 13
K = 1_000

# ------------------------------------------------------------------ shapes
# (name, wallet, ceiling, the order it is bought under or None, linked under it?, bound to it?)
CHAIN = [("prime", "W", 1000 * K, None), ("A", "W", 200 * K, "prime"), ("B", "W", 150 * K, "prime"),
         ("integrator", "W", 400 * K, "prime"), ("C", "W", 180 * K, "integrator"), ("D", "W", 120 * K, "integrator")]
DEEP = [("O0", "W", 1000 * K, None), ("O1", "W", 700 * K, "O0"), ("O2", "W", 400 * K, "O1"),
        ("O3", "W", 300 * K, "O2"), ("O4", "W", 200 * K, "O3")]


def chain(bound=(), unlinked=(), other=None):
    return [(n, (other[1] if other and n in other[0] else w), c, p, p is not None and n not in unlinked
             and not (other and n in other[0]), n in bound) for n, w, c, p in CHAIN]


SHAPES = {
    "test chain": {
        "what": "customer 1,000,000; prime buys 200,000 + 150,000 + 400,000; integrator buys 180,000 + 120,000",
        "orders": chain()},
    "deep chain": {
        "what": "five levels, one purchase per level: 1,000,000; 700,000; 400,000; 300,000; 200,000",
        "orders": [(n, w, c, p, p is not None, False) for n, w, c, p in DEEP]},
    "wide tree": {
        "what": "sale 1,000,000; purchases 600,000 + 600,000 + a 500,000 middle business buying 300,000 + 400,000",
        "orders": [("sale", "W", 1000 * K, None, False, False), ("s1", "W", 600 * K, "sale", True, False),
                   ("s2", "W", 600 * K, "sale", True, False), ("mid", "W", 500 * K, "sale", True, False),
                   ("m1", "W", 300 * K, "mid", True, False), ("m2", "W", 400 * K, "mid", True, False)]},
    "mixed tree": {
        "what": "seven orders, four levels",
        "orders": [("root", "W", 1000 * K, None, False, False), ("k1", "W", 800 * K, "root", True, False),
                   ("j1", "W", 500 * K, "k1", True, False), ("h1", "W", 300 * K, "j1", True, False),
                   ("h2", "W", 250 * K, "j1", True, False), ("j2", "W", 200 * K, "k1", True, False),
                   ("k2", "W", 150 * K, "root", True, False)]},
    "small tree": {
        "what": "four orders, three levels: 1,000,000; purchases 300,000 + 600,000; the 600,000 one buys 500,000",
        "orders": [("top", "W", 1000 * K, None, False, False), ("a", "W", 300 * K, "top", True, False),
                   ("mid", "W", 600 * K, "top", True, False), ("m", "W", 500 * K, "mid", True, False)]},
    "late link": {
        "what": "a 1,000,000 order has already paid its seller 400,000 when 500,000 + 400,000 of purchases "
                "are linked under it; the 400,000 one buys 250,000",
        "prepaid": {"big": 400 * K},
        "orders": [("big", "W", 1000 * K, None, False, False), ("p1", "W", 500 * K, "big", True, False),
                   ("p2", "W", 400 * K, "big", True, False), ("q1", "W", 250 * K, "p2", True, False)]},
    "two lenders": {
        "what": "the test chain with the integrator's two purchases backed by another wallet: "
                "that link saves nothing, the prime's link saves everything",
        "orders": chain(other=(("C", "D"), "W3"))},
    "one supplier out": {
        "what": "the test chain where supplier A has not opted in: its 200,000 is set aside for it alone",
        "orders": chain(unlinked=("A",))},
    # ---- the addendum: bound earning (the bound-earning addendum)
    "bound chain": {
        "what": "the test chain with every link bound: a purchase's earning is earned on the order above",
        "orders": chain(bound=("A", "B", "integrator", "C", "D"))},
    "bound lower link": {
        "what": "the test chain with only the integrator's link bound (C and D)",
        "orders": chain(bound=("C", "D"))},
    "bound upper link": {
        "what": "the test chain with only the prime's link bound (A, B and the integrator): the 300,000 stays",
        "orders": chain(bound=("A", "B", "integrator"))},
    "bound late": {
        "what": "the integrator had already earned and been paid 100,000 before C and D were bound under its order",
        "prepaid": {"integrator": 100 * K},
        "orders": chain(bound=("C", "D"))},
    "bound deep": {
        "what": "the five-level chain with every link bound",
        "orders": [(n, w, c, p, p is not None, p is not None) for n, w, c, p in DEEP]},
    "underwriter": {
        "what": "the test chain with an underwriter's wallet U standing behind the integrator's two purchases",
        "orders": chain(other=(("C", "D"), "U"))},
}
SETTINGS = {
    "no fee": dict(fee_bps=0, int_bps=0, share_bps=0),
    "1% fee": dict(fee_bps=100, int_bps=0, share_bps=0),
    "fee + interest": dict(fee_bps=100, int_bps=200, share_bps=1000),   # interest capped at 2% of each loan; Dexter takes 10% of it
}


def build(shape: str, setting: str) -> tuple[World, dict]:
    spec, cfg = SHAPES[shape], SETTINGS[setting]
    w = World()
    for name in sorted({o[1] for o in spec["orders"]}):
        w.add_wallet(name, BIG)
    binding = {o[3] for o in spec["orders"] if o[5]}
    for name, wallet, cap, parent, linked, bound in spec["orders"]:
        terms = dict(fee_bps=cfg["fee_bps"], share_bps=cfg["share_bps"], binds=int(name in binding),
                     int_cap=0 if parent is None else cap * cfg["int_bps"] // 10_000)
        if parent is None or not linked:
            w.accept(name, wallet, cap, **terms)
        else:
            if not w.orders[parent].has_mark:
                w.open_link(parent)
            w.accept(name, wallet, cap, parent=parent, bound=int(bound), **terms)
        paid = spec.get("prepaid", {}).get(name)
        if paid:
            w.earn(name, paid)
            w.collect(name)
            w.orders[name].earns = 0
    info = {"today": {}, "reserve": {}, "start_paid": {}}
    for name, wal in w.wallets.items():
        info["today"][name] = sum(o.remaining + o.payable for o in w.orders.values() if o.wallet == name)
        w.withdraw_free(name)
        info["reserve"][name] = wal.cash
        info["start_paid"][name] = wal.paid_out
    info["unit"] = {o.name: o.remaining for o in w.orders.values()}
    w.audit()
    return w, info


# ------------------------------------------------------ independent closed form
def reference_worst(shape: str, setting: str, steps: int = 4) -> int:
    """The most the wallets can still pay out, from first principles: every
    order earns any amount on a grid; a bound purchase's earning is earned on
    the order above (grossed up for that order's fee); a business in the
    middle is paid what its order earned, less the fee, less what its
    purchases from the same wallet earned (never below zero). No reference to
    `cost` or `floor`. Each wallet's own worst outcome, summed."""
    spec, cfg = SHAPES[shape], SETTINGS[setting]
    orders = spec["orders"]
    prepaid = spec.get("prepaid", {})
    bps = cfg["fee_bps"]
    kids = {o[0]: [k for k in orders if k[3] == o[0] and k[4]] for o in orders}
    fee_of = lambda total: total * bps // 10_000
    worst: dict[str, int] = {}
    choices = [[(o[2] - prepaid.get(o[0], 0)) * s // steps for s in range(steps + 1)] for o in orders]
    for combo in itertools.product(*choices):
        total = {o[0]: prepaid.get(o[0], 0) + v for o, v in zip(orders, combo)}
        for name, wallet, cap, parent, linked, bound in reversed(orders):      # purchases before the order above
            forced = sum(total[k[0]] for k in kids[name] if k[5])
            while total[name] - fee_of(total[name]) < forced:
                total[name] += forced - (total[name] - fee_of(total[name]))
            assert total[name] <= cap
        out: dict[str, int] = {}
        for name, wallet, cap, parent, linked, bound in orders:
            g = total[name] - prepaid.get(name, 0)
            fee = fee_of(total[name]) - fee_of(prepaid.get(name, 0))
            owed_under = sum(total[k[0]] for k in kids[name])       # what was earned before is still owed above
            out[wallet] = out.get(wallet, 0) + (g if not kids[name] else fee + max(0, g - fee - owed_under))
        for wallet, v in out.items():
            worst[wallet] = max(worst.get(wallet, 0), v)
    return sum(worst.values())


# ------------------------------------------------------------ exploration
def refresh_all(w: World) -> None:
    for o in sorted(w.orders.values(), key=lambda x: -x.depth):
        if not o.in_set or o.detached:
            continue
        if w.can_detach(o):
            w.detach(o.name)
        else:
            w.refresh(o.name)


def send_everything(w: World) -> None:
    """Every optional step, until nothing changes."""
    while True:
        before = w.snapshot()
        for o in w.orders.values():
            if not o.has_mark:
                continue
            for k in w.kids(o):
                if k.share_owed:
                    w.pay_owed_share(o.name, k.name)
                if k.in_set and not k.detached and o.link_withheld > o.link_share_owed and k.debt + k.int_outstanding:
                    w.apply(o.name, k.name)
        refresh_all(w)
        for o in w.orders.values():
            if o.has_mark and o.link_withheld - o.link_share_owed > o.kids_exposure:
                w.release_withheld(o.name)
        refresh_all(w)
        if w.snapshot() == before:
            return


def nature(w: World, unit: dict, steps: int, interest: bool) -> list[tuple]:
    """Events nobody can stop: a seller earns, a ceiling lapses, anyone
    collects, interest accrues."""
    evs = []
    for o in w.orders.values():
        if o.remaining and not o.earns:
            amounts = {unit[o.name] * j // steps for j in range(1, steps + 1)} | {o.remaining}
            evs += [("earn", o.name, a) for a in sorted(amounts) if 0 < a <= o.remaining]
        if w.lapsable(o):
            evs.append(("lapse", o.name))
        if o.payable:
            evs.append(("collect", o.name))
        if interest and bookable(o):
            evs.append(("accrue", o.name))
    return evs


def chosen(w: World) -> list[tuple]:
    """Steps someone may or may not send."""
    evs = [("refresh_all",)]
    for o in w.orders.values():
        if not o.has_mark:
            continue
        if o.link_withheld - o.link_share_owed > o.kids_exposure:
            evs.append(("release_withheld", o.name))
        for k in w.kids(o):
            if k.in_set and not k.detached and o.link_withheld > o.link_share_owed and k.debt + k.int_outstanding:
                evs.append(("apply", o.name, k.name))
    return evs


def do(w: World, ev: tuple):
    if ev[0] == "refresh_all":
        return refresh_all(w)
    if ev[0] == "earn_rest":
        return w.earn(ev[1], w.orders[ev[1]].remaining)
    return getattr(w, ev[0])(*ev[1:])


def paid_total(w: World) -> int:
    return sum(x.paid_out for x in w.wallets.values())


def finish(w: World) -> None:
    """At the end of a path: send every optional step, let what can lapse
    lapse, and require that the wallet protects nothing and every linked
    order can close."""
    while True:
        before = w.snapshot()
        send_everything(w)
        for o in w.orders.values():
            if w.lapsable(o):
                w.lapse(o.name)
        if w.snapshot() == before:
            break
    w.audit()
    for wal in w.wallets.values():
        assert (wal.unused, wal.payable, wal.link_withheld, wal.link_share, wal.link_parked, wal.link_relief) \
            == (0, 0, 0, 0, 0, 0), f"left over in {wal.name}: {wal.protected()}"
    for o in w.orders.values():
        assert w.closable(o), f"{o.name} cannot close"


def explore(job: tuple) -> dict:
    shape, setting, mode, steps = job
    started = time.time()
    w, info = build(shape, setting)
    interest = SETTINGS[setting]["int_bps"] > 0
    unit = info["unit"]
    limit = 300_000 if mode == "lazy" else MAX_STATES
    best: dict[int, int] = {}
    nxt: dict[int, tuple] = {}
    stats = {"states": 0, "transitions": 0, "ends": 0, "idle_held": 0, "truncated": 0}

    def visit(state: tuple) -> int:
        key = hash(state)
        if key in best:
            return best[key]
        if stats["states"] >= limit:
            stats["truncated"] = 1
            return 0
        stats["states"] += 1
        w.restore(state)
        nat = nature(w, unit, steps, interest)
        evs = nat + (chosen(w) if mode == "free" else [])
        top, top_ev = 0, None
        if not [e for e in nat if e[0] != "lapse"]:
            stats["ends"] += 1
            stats["idle_held"] = max(stats["idle_held"], sum(x.protected() for x in w.wallets.values()))
            finish(w)
            w.restore(state)
        for ev in evs:
            w.restore(state)
            before = paid_total(w)
            try:
                do(w, ev)
                if mode == "eager":
                    send_everything(w)
            except Rejected as r:
                raise AssertionError(f"{shape}/{setting}/{mode}: {ev} refused: {r}")
            except Short as s:
                raise AssertionError(f"{shape}/{setting}/{mode}: WALLET SHORT at {ev}: {s}")
            for name in w.wallets:
                w.withdraw_free(name)
            w.audit()
            child = w.snapshot()
            if child == state:
                continue
            stats["transitions"] += 1
            value = paid_total(w) - before + visit(child)
            if value > top:
                top, top_ev = value, ev
        best[key] = top
        nxt[key] = top_ev
        return top

    start = w.snapshot()
    worst = visit(start)
    path, state = [], start                           # replay the worst path
    while nxt.get(hash(state)) is not None:
        ev = nxt[hash(state)]
        w.restore(state)
        do(w, ev)
        if mode == "eager":
            send_everything(w)
        for name in w.wallets:
            w.withdraw_free(name)
        path.append(list(ev))
        state = w.snapshot()
    w.restore(state)
    pre = SHAPES[shape].get("prepaid", {})
    top_name = SHAPES[shape]["orders"][0][0]
    return {"shape": shape, "setting": setting, "mode": mode, "steps": steps, "worst": worst,
            "reserve": sum(info["reserve"].values()), "reserve_by_wallet": info["reserve"],
            "today": sum(info["today"].values()), "stats": stats, "path": path,
            "earned": {o.name: o.paid + o.payable - pre.get(o.name, 0) for o in w.orders.values()},
            "collected": {o.name: o.paid for o in w.orders.values()}, "seconds": round(time.time() - started, 1),
            "debt_left": {o.name: o.debt for o in w.orders.values() if o.debt and o.name != top_name}}


CONSENTED = ("correct_unpaid", "write_off", "undo_repayment", "undo_apply")   # steps that may be refused for lack of free cash


def fuzz(job: tuple) -> dict:
    shape, setting, walks, seed = job
    rng = random.Random(seed)
    interest = SETTINGS[setting]["int_bps"] > 0
    w, info = build(shape, setting)
    start = w.snapshot()
    worst = events = refused = 0
    used: dict[str, int] = {}
    for _ in range(walks):
        w.restore(start)
        inflow = False
        trail = []
        while True:
            options = []
            for o in w.orders.values():
                q = max(1, info["unit"][o.name] // 4)
                if o.remaining:
                    options.append(("earn", o.name, min(o.remaining, q * rng.randint(1, 4))))
                if w.lapsable(o):
                    options.append(("lapse", o.name, rng.choice([None, min(w.lapsable(o), q)])))
                if o.payable:
                    options.append(("collect", o.name, rng.choice([None, None, max(1, o.payable * rng.randint(1, 99) // 100)]),
                                    rng.random() < 0.85))
                    options.append(("correct_unpaid", o.name, max(1, min(o.debt, o.payable) * rng.randint(1, 100) // 100)))
                if interest and bookable(o):
                    options.append(("accrue", o.name, rng.choice([None, max(1, bookable(o) // 3)])))
                if o.debt + o.int_outstanding and o.parent is not None:
                    options.append(("repay_outside", o.name, rng.choice([None, max(1, (o.debt + o.int_outstanding) // 3)])))
                    if rng.random() < 0.2:
                        options.append(("write_off", o.name, rng.choice([None, max(1, o.debt // 2)])))
                if o.parent is not None and o.in_set and not o.detached and o.repaid > o.repaid_outside and rng.random() < 0.3:
                    options.append(("undo_apply", o.parent, o.name, max(1, (o.repaid - o.repaid_outside) // rng.randint(1, 3))))
                if o.repaid_outside and rng.random() < 0.3:
                    options.append(("undo_repayment", o.name, max(1, o.repaid_outside // rng.randint(1, 3))))
                if o.in_set and not o.detached:
                    options.append(("refresh", o.name))
                    if w.can_detach(o):
                        options.append(("detach", o.name))
                if o.share_owed:
                    options.append(("pay_owed_share", o.parent, o.name))
            for ev in chosen(w):
                options.append(ev + (rng.random() < 0.8,) if ev[0] == "apply" else ev)
            if not [x for x in options if x[0] in ("earn", "collect")]:
                break
            ev = rng.choice(options)
            try:
                do(w, ev)
                events += 1
                trail.append(ev)
                inflow = inflow or ev[0] == "repay_outside"
                used[ev[0]] = used.get(ev[0], 0) + 1
            except Rejected as r:
                if ev[0] not in CONSENTED:
                    raise AssertionError(f"{shape}/{setting}/fuzz: {ev} refused: {r} after {trail}")
                refused += 1
            except Short as s:
                raise AssertionError(f"{shape}/{setting}/fuzz: WALLET SHORT at {ev}: {s} after {trail}")
            if rng.random() < 0.7:
                for name in w.wallets:
                    w.withdraw_free(name)
            try:
                w.audit()
            except AssertionError as e:
                raise AssertionError(f"{shape}/{setting}/fuzz: {e} after {trail[-14:]}")
        try:
            finish(w)
        except Rejected as r:
            raise AssertionError(f"{shape}/{setting}/fuzz: a closing step was refused ({r}) after {trail}")
        if not inflow:
            worst = max(worst, paid_total(w) - sum(info["start_paid"].values()))
    return {"shape": shape, "setting": setting, "walks": walks, "events": events, "refused": refused,
            "worst_without_inflow": worst, "reserve": sum(info["reserve"].values()), "used": used}


# ------------------------------------------------------- scripted corners
# Settings where the worst case needs a step the coarse grids do not take (a
# collection sent in parts, so withheld money reaches the interest of every
# loan) or lies past the state limit. Each script is a path anyone could send.
CORNERS = {
    ("wide tree", "fee + interest"): [
        ("earn", "sale", 1000 * K), ("earn", "s1", 600 * K), ("earn", "s2", 600 * K), ("earn", "mid", 500 * K),
        ("earn", "m1", 300 * K), ("earn", "m2", 400 * K),
        ("collect", "m1"), ("collect", "m2"), ("collect", "s1"), ("collect", "s2"),
        ("accrue", "m1"), ("accrue", "m2"), ("accrue", "s1"), ("accrue", "s2"), ("accrue", "mid"),
        ("collect", "mid"), ("apply", "mid", "m1"), ("apply", "mid", "m2"),
        ("collect", "sale", 15 * K), ("apply", "sale", "s1"), ("collect", "sale", 15 * K), ("apply", "sale", "s2"),
        ("collect", "sale", 15 * K), ("apply", "sale", "mid"), ("collect", "sale")],
    ("mixed tree", "fee + interest"): [
        ("lapse", "k1"), ("lapse", "k2"), ("refresh", "k1"), ("refresh", "k2"),
        ("earn", "root", 1000 * K), ("collect", "root"),
        ("earn", "h1", 300 * K), ("earn", "h2", 250 * K), ("collect", "h1"), ("collect", "h2"),
        ("accrue", "h1"), ("accrue", "h2"), ("earn", "j2", 200 * K), ("collect", "j2"),
        ("earn", "j1", 500 * K), ("collect", "j1"), ("apply", "j1", "h1"), ("apply", "j1", "h2")],
    ("bound deep", "fee + interest"): [
        ("earn", "O4", 200 * K), ("collect", "O4"), ("accrue", "O4"), ("collect", "O3"), ("apply", "O3", "O4"),
        ("accrue", "O3"), ("collect", "O2"), ("apply", "O2", "O3"), ("accrue", "O2"), ("collect", "O1"),
        ("apply", "O1", "O2"), ("earn_rest", "O0"), ("collect", "O0"), ("apply", "O0", "O1")],
}


def corner(shape: str, setting: str) -> int:
    w, info = build(shape, setting)
    for ev in CORNERS[(shape, setting)]:
        do(w, ev)
        for name in w.wallets:
            w.withdraw_free(name)
        w.audit()
    finish(w)
    return paid_total(w) - sum(info["start_paid"].values())


def undo_after_release() -> str:
    """A case from the independent check: a loan is repaid, its unused interest cap is
    released (T16), and the repayment is undone. The cap does not come back:
    no interest can be booked on it again, and the path ends with every
    supplier paid and the wallet protecting nothing."""
    w, info = build("wide tree", "fee + interest")
    for ev in [("earn", "s1", 600 * K), ("collect", "s1"), ("repay_outside", "s1")]:
        do(w, ev)
    assert w.orders["s1"].int_authority == 0 and bookable(w.orders["s1"]) == 0
    w.undo_repayment("s1", 600 * K)                       # the lender still holds the cash it was repaid
    assert w.orders["s1"].debt == 600 * K and bookable(w.orders["s1"]) == 0
    try:
        w.accrue("s1")
        raise AssertionError("interest booked on cap that was released")
    except Rejected:
        pass
    for name in w.wallets:
        w.withdraw_free(name)
    w.audit()
    for ev in [("earn", "sale", 1000 * K), ("earn", "s2", 600 * K), ("earn", "mid", 500 * K), ("earn", "m1", 300 * K),
               ("earn", "m2", 400 * K), ("accrue", "s2"), ("accrue", "mid"), ("accrue", "m1"), ("accrue", "m2"),
               ("collect", "sale"), ("apply", "sale", "s1"), ("collect", "mid"), ("apply", "mid", "m1"),
               ("collect", "s2"), ("collect", "m1"), ("collect", "m2")]:
        do(w, ev)
        for name in w.wallets:
            w.withdraw_free(name)
        w.audit()
    finish(w)
    return (f"repaid, cap released, repayment undone on the wide tree: no interest bookable again, "
            f"every supplier paid, paid out {paid_total(w) - sum(info['start_paid'].values()):,} "
            f"of {sum(info['reserve'].values()):,} reserved, wallet short 0")


# ----------------------------------------------------------- recorded runs
ROW_FIELDS = ("remaining", "payable", "paid", "debt", "int_outstanding", "link_withheld", "link_applied",
              "link_share_paid", "link_share_owed", "link_parked_down", "link_parked_up", "share_taken",
              "kids_cost", "kids_net", "kids_exposure", "kids_share", "rep_cost", "rep_net", "rep_exposure",
              "rep_share", "bound_earned", "bound_cost", "bound_floor", "bound_reach", "rep_floor", "rep_reach",
              "detached")


def table_row(w: World, what: str, result=None) -> dict:
    wal = w.wallets["W"]
    return {"step": what, "result": result, "wallet": {
        "cash": wal.cash, "unused": wal.unused, "payable": wal.payable, "link_withheld": wal.link_withheld,
        "link_share": wal.link_share, "link_parked": wal.link_parked, "link_relief": wal.link_relief,
        "protected": wal.protected(), "paid_out": wal.paid_out, "received": wal.received, "withdrawn": wal.withdrawn},
        "orders": {o.name: {f: getattr(o, f) for f in ROW_FIELDS} for o in w.orders.values()}}


def recorded(setting: str, script: str, bound: bool = False) -> dict:
    """The runs the program must reproduce, amount for amount (the build plan).
    `bound`: every link bound (the addendum)."""
    cfg = SETTINGS[setting]
    w = World()
    w.add_wallet("W", 0)
    rows = []
    b = int(bound)
    terms = lambda cap: dict(fee_bps=cfg["fee_bps"], int_cap=cap * cfg["int_bps"] // 10_000, share_bps=cfg["share_bps"])

    def step(what, fn, *args, **kwargs):
        result = fn(*args, **kwargs)
        w.audit()
        rows.append(table_row(w, what, result))

    def admit(name, cap, parent, binds=0):
        try:
            step(f"purchase {name} admitted under {parent}'s order, {cap:,}", w.accept, name, "W", cap,
                 parent=parent, bound=b, binds=binds, **terms(cap))
        except Rejected as r:
            rows.append(table_row(w, f"purchase {name} refused without more cash: {r}"))
            w.deposit("W", cap)
            step(f"lender adds {cap:,}; purchase {name} admitted under {parent}'s order", w.accept, name, "W", cap,
                 parent=parent, bound=b, binds=binds, **terms(cap))
            step("lender withdraws what is free", w.withdraw_free, "W")

    w.deposit("W", 1000 * K)
    step("customer's order to the prime accepted, 1,000,000", w.accept, "prime", "W", 1000 * K,
         fee_bps=cfg["fee_bps"], binds=b)
    step("the prime's owner marks the order: held in the paying wallet", w.open_link, "prime")
    admit("A", 200 * K, "prime")
    admit("B", 150 * K, "prime")
    admit("integrator", 400 * K, "prime", binds=b)
    step("the integrator's owner marks its order", w.open_link, "integrator")
    admit("C", 180 * K, "integrator")
    admit("D", 120 * K, "integrator")
    rest = lambda name: w.orders[name].remaining
    interest = bool(cfg["int_bps"])
    if script == "worst corner":
        for name in ("C", "D"):
            step(f"{name} earns all of its ceiling", w.earn, name, rest(name))
        for name in ("C", "D"):
            step(f"{name} collects", w.collect, name)
        if interest:
            step("interest on C's loan reaches its cap", w.accrue, "C")
            step("interest on D's loan reaches its cap", w.accrue, "D")
        for name in ("A", "B"):
            step(f"{name} earns all of its ceiling", w.earn, name, rest(name))
        for name in ("A", "B"):
            step(f"{name} collects", w.collect, name)
        if w.lapsable(w.orders["integrator"]):
            step("the integrator earns nothing more of its own; the rest of its ceiling lapses", w.lapse, "integrator")
        if w.orders["integrator"].payable:
            step("the integrator collects what passed up to its order", w.collect, "integrator")
            step("apply: withheld money pays C's loan", w.apply, "integrator", "C")
            step("apply: withheld money pays D's loan", w.apply, "integrator", "D")
        if interest:
            step("interest on A's loan reaches its cap", w.accrue, "A")
            step("interest on B's loan reaches its cap", w.accrue, "B")
        step("the prime earns the rest of its ceiling", w.earn, "prime", rest("prime"))
        step("the prime collects: the part its purchases can still owe stays", w.collect, "prime")
        for name in ("A", "B", "integrator"):
            if w.orders[name].debt + w.orders[name].int_outstanding:
                step(f"apply: withheld money pays {name}'s loan", w.apply, "prime", name)
        step("refresh from the integrator's order", w.refresh, "integrator")
        if w.orders["prime"].link_withheld > w.orders["prime"].kids_exposure:
            step("the rest of the withheld money is released to the prime", w.release_withheld, "prime")
    else:
        for name in ("C", "D"):
            step(f"{name} earns all of its ceiling", w.earn, name, rest(name))
        for name in ("C", "D"):
            step(f"{name} collects", w.collect, name)
        if interest:
            step("interest on C's loan reaches its cap", w.accrue, "C")
            step("interest on D's loan reaches its cap", w.accrue, "D")
        step("the integrator earns the rest of its ceiling", w.earn, "integrator", rest("integrator"))
        step("the integrator collects: what its purchases can owe stays", w.collect, "integrator")
        step("apply: withheld money pays C's loan", w.apply, "integrator", "C")
        step("apply: withheld money pays D's loan", w.apply, "integrator", "D")
        for name in ("A", "B"):
            step(f"{name} earns all of its ceiling", w.earn, name, rest(name))
        for name in ("A", "B"):
            step(f"{name} collects", w.collect, name)
        if interest:
            for name in ("A", "B", "integrator"):
                step(f"interest on {name}'s loan reaches its cap", w.accrue, name)
        step("the prime earns the rest of its ceiling", w.earn, "prime", rest("prime"))
        step("the prime collects", w.collect, "prime")
        for name in ("A", "B", "integrator"):
            step(f"apply: withheld money pays {name}'s loan", w.apply, "prime", name)
    before = w.snapshot()
    finish(w)
    if w.snapshot() != before:
        rows.append(table_row(w, "every remaining optional step sent (release, detach, refresh)"))
    return {"setting": setting, "script": script, "bound": bound, "rows": rows,
            "paid_out": w.wallets["W"].paid_out, "debt_left": {o.name: o.debt for o in w.orders.values() if o.debt},
            "collected": {o.name: o.paid for o in w.orders.values()},
            "withdrawn": w.wallets["W"].withdrawn, "received": w.wallets["W"].received}


def print_recorded(run: dict) -> None:
    print(f"\n--- recorded run: test chain{', every link bound' if run['bound'] else ''}, {run['setting']}, {run['script']} ---")
    print(f"{'step':<74}{'cash':>11}{'unused':>11}{'payable':>10}{'withheld':>10}{'share':>7}{'parked':>10}{'relief':>10}{'protected':>11}{'paid out':>11}")
    for row in run["rows"]:
        v = row["wallet"]
        print(f"{row['step'][:73]:<74}{v['cash']:>11,}{v['unused']:>11,}{v['payable']:>10,}{v['link_withheld']:>10,}"
              f"{v['link_share']:>7,}{v['link_parked']:>10,}{v['link_relief']:>10,}{v['protected']:>11,}{v['paid_out']:>11,}")
    print(f"paid out in all {run['paid_out']:,}; collected {run['collected']}; debt left unpaid {run['debt_left']}")


# ------------------------------------------------------------------ main
def run_job(job):
    kind, args = job
    result = (kind, explore(args) if kind == "explore" else fuzz(args))
    with open(os.path.join(HERE, RESULTS), "a") as f:
        f.write(json.dumps({"job": [kind, list(args)], "result": result[1]}) + "\n")
    return result


def saved_results() -> dict:
    found = {}
    path = os.path.join(HERE, RESULTS)
    if os.path.exists(path):
        for line in open(path):
            row = json.loads(line)
            found[json.dumps(row["job"])] = (row["job"][0], row["result"])
    return found


def main() -> None:
    quick = "--quick" in sys.argv
    jobs = []
    for shape, spec in SHAPES.items():
        n = len(spec["orders"])
        for setting in SETTINGS:
            interest = SETTINGS[setting]["int_bps"] > 0
            fine = 2 if (not quick and not interest and shape in ("test chain", "small tree", "late link")) else 1
            jobs.append(("explore", (shape, setting, "lazy", fine)))
            if setting != "1% fee":                          # the closed form covers the fee alone exactly
                jobs.append(("explore", (shape, setting, "eager", 1)))
                if n <= 4:                                   # every optional step as its own event: small shapes only
                    jobs.append(("explore", (shape, setting, "free", 1)))
            jobs.append(("fuzz", (shape, setting, 100 if quick else 600, 20261203)))
    jobs.sort(key=lambda j: (j[0] != "fuzz", -len(SHAPES[j[1][0]]["orders"])))
    key = lambda j: json.dumps([j[0], list(j[1])])
    have = {} if "--fresh" in sys.argv else saved_results()
    results = [have[key(j)] for j in jobs if key(j) in have]
    missing = [j for j in jobs if key(j) not in have]
    os.nice(19)
    if missing and "--report" not in sys.argv:
        with Pool(WORKERS) as pool:
            for done in pool.imap_unordered(run_job, missing, chunksize=1):
                results.append(done)
                print(f"  done {len(results)}/{len(jobs)}: {done[0]} {done[1]['shape']} / {done[1]['setting']}"
                      f"{' / ' + done[1]['mode'] if done[0] == 'explore' else ''}", file=sys.stderr, flush=True)
        missing = []

    print("LINKED-ORDER BACKING: CHECKER OUTPUT")
    for kind, args in missing:
        print(f"NOT RUN: {kind} {args}")
    print(f"depth limit in the model: {MAX_DEPTH} purchases under a top order; state limit for eager and free runs: {MAX_STATES:,}")
    print("\n== 1. The reserve the rule holds against the true worst case ==")
    explored = [r for kind, r in results if kind == "explore"]
    fuzzed = [r for kind, r in results if kind == "fuzz"]
    summary = []
    for shape, spec in SHAPES.items():
        print(f"\n{shape}: {spec['what']}")
        for setting in SETTINGS:
            rows = [r for r in explored if r["shape"] == shape and r["setting"] == setting]
            fz = next((r for r in fuzzed if r["shape"] == shape and r["setting"] == setting), None)
            if not rows or fz is None:
                print(f"  {setting:<15} not run")
                continue
            reserve, today = rows[0]["reserve"], rows[0]["today"]
            scripted = corner(shape, setting) if (shape, setting) in CORNERS else None
            worst_seen = max([r["worst"] for r in rows] + [fz["worst_without_inflow"]] + ([scripted] if scripted else []))
            line = f"  {setting:<15} sum of ceilings today {today:>10,}   rule reserves {reserve:>10,}   saving {today - reserve:>9,}"
            ref = None
            if SETTINGS[setting]["int_bps"] == 0:
                ref = reference_worst(shape, setting)
                assert ref <= reserve, f"closed form {ref} above the reserve {reserve}"
                line += f"   closed form worst {ref:>10,}"
            true_worst = max(worst_seen, ref or 0)
            verdict = "TIGHT" if true_worst == reserve else f"over-reserves by {reserve - true_worst:,}"
            print(line + f"   most ever paid out on any path {worst_seen:>10,}   {verdict}")
            if scripted is not None:
                print(f"      scripted corner: pays out {scripted:,}")
            if len(rows[0]["reserve_by_wallet"]) > 1:
                print(f"      by wallet: {rows[0]['reserve_by_wallet']}")
            summary.append({"shape": shape, "setting": setting, "today": today, "reserve": reserve,
                            "reserve_by_wallet": rows[0]["reserve_by_wallet"], "worst_seen": worst_seen, "closed_form": ref})
            for r in rows:
                s = r["stats"]
                print(f"      {r['mode']:<5} grid 1/{r['steps']}: {s['states']:>9,} states, {s['transitions']:>10,} transitions, "
                      f"{s['ends']:>8,} end states, worst paid out {r['worst']:>10,}, wallet short 0, "
                      f"held idle at an end before any refresh at most {s['idle_held']:>9,}  ({r['seconds']}s)"
                      + ("  STOPPED AT THE STATE LIMIT: not exhaustive" if s.get("truncated") else ""))
            print(f"      random walks: {fz['walks']:,} walks, {fz['events']:,} events, {fz['refused']:,} consented steps refused "
                  f"for lack of free cash, wallet short 0, optional steps refused 0; steps taken {fz['used']}")

    print("\n== 2. The worst corner (from the eager runs: every optional step sent after every event) ==")
    for shape in ("test chain", "bound chain", "bound lower link"):
        for setting in SETTINGS:
            r = next((x for x in explored if x["shape"] == shape and x["setting"] == setting and x["mode"] == "eager"), None)
            if r:
                print(f"  {shape}, {setting}: paid out {r['worst']:,} of {r['reserve']:,} reserved; earned {r['earned']}; "
                      f"collected {r['collected']}; debt left with the lender {r['debt_left']}")
                print(f"     events: {r['path']}")

    print("\n== 2b. A repayment undone after its interest cap was released ==")
    print("  " + undo_after_release())

    print("\n== 3. Recorded runs on the test chain (the program must reproduce these amounts) ==")
    runs = []
    for bound in (False, True):
        for setting in ("no fee", "fee + interest"):
            for script in ("worst corner", "every level earns"):
                run = recorded(setting, script, bound)
                runs.append(run)
                print_recorded(run)
    with open(os.path.join(HERE, "cases.json"), "w") as f:
        json.dump({"summary": summary, "recorded_runs": runs}, f, indent=1)
    print("\nwrote cases.json")
    total = [sum(r["stats"][k] for r in explored) for k in ("states", "transitions")]
    print(f"\ntotals: {total[0]:,} states, {total[1]:,} transitions, {sum(r['walks'] for r in fuzzed):,} random walks")
    print("RESULT: no state found where a wallet was short; every identity held on every explored state.")


if __name__ == "__main__":
    main()
