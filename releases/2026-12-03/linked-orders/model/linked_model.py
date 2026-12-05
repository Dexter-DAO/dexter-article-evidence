"""Executable model of linked-order backing (the linked-orders specification and its bound-earning addendum, Dec 3, 2026).

An integer state machine, in the manner of foundation/money/model/pool_model.py:
every transition is a method of `World`, a refused transition raises `Rejected`
and changes nothing, and only a real payment changes a wallet's cash. It is not
a Solana program. The names follow the specification's section 2 ("What is recorded").

Words:
  order      an accepted purchase with a ceiling (`cap`); its buyer owes what
             its seller earns (`debt`), and a wallet pays the seller.
  wallet     the custody record that pays orders and must hold everything it
             protects.
  link       an income order whose seller marked its payouts "held in the
             paying wallet" (`has_mark`), with the purchases that seller buys
             from the same wallet attached under it (`parent`).
  walk       the one computation: from an order up through the orders above it
             to the top, recomputing each order's figures and settling the
             wallet's saving (`link_relief`).
  bound      (the addendum) a purchase whose earning is, by the terms of the
             order above it, also earned on that order in the same step.

`Short` is the failure this design exists to prevent: the wallet could not
make a payment it owes. The checker treats it as fatal.
"""
from __future__ import annotations

BPS = 10_000
MAX_DEPTH = 6          # purchases under a top order: the specification, section 3


class Rejected(Exception):
    """A transition the rules refuse. Nothing changed."""


class Short(Exception):
    """The wallet could not pay what it owes. Must be unreachable."""


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise Rejected(reason)


# ---------------------------------------------------------------- records

ORDER_FIXED = ("name", "wallet", "cap", "fee_bps", "int_cap", "share_bps", "parent", "binds", "bound")
ORDER_STATE = (
    # the order's own money, as today (FundedClaim)
    "remaining", "payable", "paid", "debt", "repaid", "extinguished", "released", "unpaid_reduced",
    "fee_taken",
    # the loan's interest (what the order's buyer owes on top of `debt`)
    "int_authority", "int_outstanding", "int_collected", "int_booked", "int_allocated", "int_rel_lapsed", "int_rel_settled",
    # link amounts the order's own steps keep current (the tail of the specification, section 2)
    "has_mark", "in_set", "detached", "had_kids", "depth", "link_kids",
    "link_withheld", "link_applied", "link_share_paid", "link_share_owed",
    "link_parked_down", "link_parked_up",
    "share_taken", "share_owed", "first_repaid", "released_since",
    # what the purchases under it last reported
    "kids_cost", "kids_net", "kids_exposure", "kids_share",
    # what it last reported to the order above it
    "rep_cost", "rep_net", "rep_exposure", "rep_share",
    # bound earning (the addendum): sums over bound purchases, and a bound purchase's two more reports
    "bound_earned", "bound_cost", "bound_floor", "bound_reach", "rep_floor", "rep_reach",
    # the checker's own bookkeeping (not part of the design)
    "earns", "repaid_outside",
)
WALLET_STATE = ("cash", "unused", "payable", "link_withheld", "link_share", "link_parked", "link_relief",
                "paid_out", "received", "withdrawn")


class Order:
    __slots__ = ORDER_FIXED + ORDER_STATE

    def __init__(self, name, wallet, cap, fee_bps, int_cap, share_bps, parent, binds, bound):
        self.name, self.wallet, self.cap = name, wallet, cap
        self.fee_bps, self.int_cap, self.share_bps, self.parent = fee_bps, int_cap, share_bps, parent
        self.binds, self.bound = binds, bound
        for f in ORDER_STATE:
            setattr(self, f, 0)
        self.remaining = cap
        self.int_authority = int_cap


class Wallet:
    __slots__ = ("name",) + WALLET_STATE

    def __init__(self, name):
        self.name = name
        for f in WALLET_STATE:
            setattr(self, f, 0)

    def protected(self) -> int:
        """What no withdrawal or new order may touch. Today's two amounts,
        plus money withheld for businesses, the reserve for Dexter's share of
        interest, and amounts parked until the next walk, less the saving."""
        value = (self.unused + self.payable + self.link_withheld + self.link_share
                 + self.link_parked - self.link_relief)
        assert value >= 0, "protected below zero"
        return value


# ---------------------------------------------------------------- the rule

def cumulative_fee(o: Order, gross: int) -> int:
    """Dexter's seller fee on the first `gross` dollars the order pays:
    rounded down on the running total, as the program does."""
    return gross * o.fee_bps // BPS


def fee_ahead(o: Order, more: int) -> int:
    """The fee still to leave if the order pays `more` further dollars."""
    return cumulative_fee(o, o.paid + more) - o.fee_taken


def net_ahead(o: Order, more: int) -> int:
    return more - fee_ahead(o, more)


def left_wallet(o: Order) -> int:
    """Dollars that have left the wallet through this order's own payouts."""
    return o.paid - o.link_withheld - o.link_applied + o.link_share_paid


def kept(o: Order) -> int:
    """Withheld dollars the wallet kept for good: applied to the seller's
    debts, less Dexter's share of the interest in them."""
    return o.link_applied - o.link_share_paid


def net_earned(o: Order, more: int = 0) -> int:
    """What the order has paid and will pay its seller, after the fee, for
    everything earned so far and `more` dollars of further earning."""
    return (o.paid - o.fee_taken) + net_ahead(o, o.payable + more)


def _first(o: Order, ahead: int, more_earning: int) -> int:
    """The line where the purchases under the order take everything it can
    still pay. Bound purchases can only take what the order above has earned
    beyond what they have already drawn on (`slack`), plus their own floors."""
    plain = o.kids_cost - o.bound_cost
    bound = 0
    if o.bound_cost:
        slack = net_earned(o, more_earning) - o.bound_earned
        bound = min(o.bound_cost, max(0, slack) + o.bound_floor)
    reach = o.payable + o.remaining if o.bound_cost else ahead
    return (fee_ahead(o, ahead) + left_wallet(o) + plain + bound
            + min(o.kids_share, o.link_withheld + net_ahead(o, reach)))


def cost(o: Order) -> int:
    """The most the wallet can ever pay out, over the order's whole life, for
    this order and every purchase under it."""
    ahead = o.payable + o.remaining
    return max(_first(o, ahead, o.remaining),
               o.remaining + o.payable + o.paid - kept(o) + o.kids_net)


def floor(o: Order) -> int:
    """The same, if the order's seller earns nothing more of its own accord."""
    return max(_first(o, o.payable, 0), o.payable + o.paid - kept(o) + o.kids_net)


def exposure(o: Order) -> int:
    """What the order can still come to cost its buyer (`tab_cost` in the
    program). A detached purchase reports none."""
    if o.detached:
        return 0
    return o.remaining + o.debt + o.int_outstanding + o.int_authority


def bookable(o: Order) -> int:
    """Interest that may be booked now: only on a debt, and only within the
    part of the cap that what was earned has been given and not used up."""
    return o.int_allocated - o.int_booked - o.int_rel_settled if o.debt else 0


def share_ahead(o: Order) -> int:
    """The most of Dexter's share of interest that can still be taken on this
    order's loan: the share of the loan's whole interest ceiling rounded down
    once, less what has been paid. A share owed and not yet paid stays in it."""
    if o.parent is None or not o.in_set or o.detached:
        return 0
    lifetime = o.int_collected + o.int_outstanding + o.int_authority
    return lifetime * o.share_bps // BPS - o.share_taken


def gross_for(o: Order, net_needed: int) -> int:
    """The least further earning whose net, after the order's fee, is `net_needed`."""
    base = net_ahead(o, o.payable)
    gross = net_needed
    while net_ahead(o, o.payable + gross) - base < net_needed:
        gross += net_needed - (net_ahead(o, o.payable + gross) - base)
    return gross


# ---------------------------------------------------------------- the world

class World:
    def __init__(self):
        self.wallets: dict[str, Wallet] = {}
        self.orders: dict[str, Order] = {}
        self.order_names: list[str] = []
        self.clock = 0

    # --- plumbing -------------------------------------------------------
    def snapshot(self) -> tuple:
        return (tuple(tuple(getattr(w, f) for f in WALLET_STATE) for w in self.wallets.values()),
                tuple(tuple(getattr(self.orders[n], f) for f in ORDER_STATE) for n in self.order_names))

    def restore(self, snap: tuple) -> None:
        for w, values in zip(self.wallets.values(), snap[0]):
            for f, v in zip(WALLET_STATE, values):
                setattr(w, f, v)
        for n, values in zip(self.order_names, snap[1]):
            o = self.orders[n]
            for f, v in zip(ORDER_STATE, values):
                setattr(o, f, v)

    def _atomic(self, body):
        """Run a transition; a refusal leaves nothing changed."""
        before = self.snapshot()
        self.clock += 1
        try:
            return body()
        except (Rejected, Short):
            self.restore(before)
            raise

    def wallet_of(self, o: Order) -> Wallet:
        return self.wallets[o.wallet]

    def kids(self, o: Order) -> list[Order]:
        return [k for k in self.orders.values() if k.parent == o.name]

    def _check(self, w: Wallet) -> None:
        """The one rule: the wallet holds at least everything it protects."""
        require(w.cash >= w.protected(), "FundingCashShortfall")

    def _pay_out(self, w: Wallet, amount: int) -> None:
        """A payment the wallet owes (a seller, Dexter). It must always work."""
        if amount > w.cash:
            raise Short(f"{w.name} owes {amount} and holds {w.cash}")
        w.cash -= amount
        w.paid_out += amount

    def _still_covered(self, w: Wallet, what: str) -> None:
        if w.cash < w.protected():
            raise Short(f"{w.name} holds {w.cash} and protects {w.protected()} after {what}")

    def _settle_authority(self, o: Order, step: str | None = None) -> None:
        """T16. The interest cap follows the ceiling. What is earned is given
        its share of the cap (rounded down on the running total; the last
        earning takes what is left). A lapse releases the share of the ceiling
        that lapsed, never any part already given to earnings. A loan that
        owes nothing releases what its earnings were given and did not use.

        `step` says which kind of step just moved the ceiling: "earn", "lapse",
        or None for a step that moved none (its remainder was settled by the
        step that took the last of the ceiling). Changed from the first
        version (Dec 3, 2026): the kind was inferred from the totals, and a last
        lapse whose own share of the cap rounds to nothing was taken for an
        earning, so the leftover unit went to earnings. The specification (section 5 item 2)
        and today's `release_unused` release it: the last lapse brings the
        released total to the cap less what earnings were given."""
        earned = o.cap - o.remaining - o.released
        lapsed = o.released * o.int_cap // o.cap
        given = earned * o.int_cap // o.cap
        if o.remaining == 0:                          # the last step takes the remainder, whichever it was
            if step == "earn" or (step is None and (o.int_allocated < given or o.int_rel_lapsed >= lapsed)):
                given = o.int_cap - o.int_rel_lapsed
            else:
                lapsed = o.int_cap - o.int_allocated
        o.int_allocated = max(o.int_allocated, given)
        o.int_rel_lapsed = max(o.int_rel_lapsed, min(lapsed, o.int_cap - o.int_allocated))
        if o.debt == 0 and o.int_outstanding == 0:
            o.int_rel_settled = o.int_allocated - o.int_booked
        o.int_authority = o.int_cap - o.int_booked - o.int_rel_lapsed - o.int_rel_settled
        assert o.int_authority >= 0 and o.int_allocated + o.int_rel_lapsed <= o.int_cap

    def _linked(self, o: Order) -> bool:
        return bool(o.in_set) and not o.detached

    def _park_down(self, o: Order, amount: int) -> None:
        """The order's own amounts fell without money leaving. The wallet keeps
        protecting those dollars until a walk shows how much the set freed."""
        if self._linked(o) and amount:
            o.link_parked_down += amount
            self.wallet_of(o).link_parked += amount

    def _park_up(self, o: Order, amount: int) -> None:
        """Something happened that can raise what the set needs by at most
        `amount`. The wallet protects that much more until a walk settles it."""
        if self._linked(o) and amount:
            o.link_parked_up += amount
            self.wallet_of(o).link_parked += amount

    # --- setup ------------------------------------------------------------
    def add_wallet(self, name: str, cash: int = 0) -> Wallet:
        w = Wallet(name)
        w.cash = cash
        self.wallets[name] = w
        return w

    def deposit(self, wallet: str, amount: int) -> None:
        self.wallets[wallet].cash += amount

    def withdraw_free(self, wallet: str) -> int:
        """The lender takes out everything that is free."""
        w = self.wallets[wallet]
        free = w.cash - w.protected()
        assert free >= 0
        w.cash -= free
        w.withdrawn += free
        return free

    # --- accepting --------------------------------------------------------
    def accept(self, name, wallet, cap, fee_bps=0, int_cap=0, share_bps=0, parent=None,
               binds=0, bound=0) -> dict:
        """Accept an order. With `parent`, it is a purchase admitted under a
        link (T2); without, an ordinary order (T1), which reserves its whole
        ceiling as today. `binds`: the order's own terms say it earns whatever
        the purchases bound under it earn. `bound`: this purchase is one of those."""
        def body():
            require(name not in self.orders and cap > 0, "NumberUsed")
            w = self.wallets[wallet]
            before = w.protected()
            o = Order(name, wallet, cap, fee_bps, int_cap, share_bps, parent, binds, bound)
            w.unused += cap
            if parent is not None:
                n = self.orders[parent]
                require(bool(n.has_mark), "LinkNoMark")
                require(n.wallet == wallet, "LinkOtherWallet")
                require(not n.detached, "LinkEnded")
                require(n.depth + 1 <= MAX_DEPTH, "LinkTooDeep")
                if bound:
                    require(bool(n.binds), "BoundNotInTerms")
                    require(net_earned(n, n.remaining) >= n.bound_reach + cap, "BoundBeyondOrder")
                if not n.in_set:                      # the top order joins a set with its first purchase
                    n.in_set = 1
                    n.rep_cost, n.rep_net = cost(n), floor(n) - n.debt
                    n.rep_exposure, n.rep_share = exposure(n), 0
                o.in_set, o.depth = 1, n.depth + 1
                self.orders[name] = o
                o.rep_cost, o.rep_net = cap, 0
                o.rep_exposure, o.rep_share = exposure(o), share_ahead(o)
                n.kids_cost += o.rep_cost
                n.kids_exposure += o.rep_exposure
                n.kids_share += o.rep_share
                n.link_kids += 1
                n.had_kids = 1
                if bound:
                    o.rep_reach = cap
                    n.bound_cost += cap
                    n.bound_reach += cap
                w.link_share += o.rep_share
                w.link_relief += cap + o.rep_share    # counted as fully riding, then the walk takes back what it adds
                self._walk(n, allow=cap + o.rep_share)
            else:
                require(not bound, "BoundNeedsLink")
                self.orders[name] = o
            self.order_names = list(self.orders)
            self._check(w)
            return {"added_to_reserve": w.protected() - before}
        try:
            return self._atomic(body)
        except (Rejected, Short):
            self.orders.pop(name, None)
            self.order_names = list(self.orders)
            raise

    def open_link(self, name: str) -> None:
        """The seller's owner marks every later dollar the order pays as held
        in the paying wallet for the purchases it will attach (T0)."""
        o = self.orders[name]
        require(not o.has_mark, "EarmarkOverlap")
        require(o.remaining + o.payable > 0, "EarmarkBeyondOrder")
        o.has_mark = 1

    # --- the walk -----------------------------------------------------------
    def _walk(self, start: Order, allow: int = 0) -> int:
        """Recompute `start` and every order above it, and settle the wallet's
        saving. Returns the change in what the wallet protects.

        A report never rises by more than the amounts parked up on the path so
        far (plus `allow`, which only an admission or the undoing of a
        repayment passes)."""
        w = self.wallet_of(start)
        before = w.protected()
        parked_down = parked_up = share_change = 0
        m = start
        while True:
            parked_down += m.link_parked_down
            parked_up += m.link_parked_up
            m.link_parked_down = m.link_parked_up = 0
            room = allow + parked_up
            new_floor = floor(m)
            new = (min(cost(m), m.rep_cost + room), min(new_floor - m.debt, m.rep_net + room),
                   exposure(m), share_ahead(m))
            old = (m.rep_cost, m.rep_net, m.rep_exposure, m.rep_share)
            assert new[2] <= old[2] or (m is start and allow), "exposure rose"
            m.rep_cost, m.rep_net, m.rep_exposure, m.rep_share = new
            share_change += new[3] - old[3]
            top_change = new[0] - old[0]
            d_floor = d_reach = 0
            if m.bound:
                d_floor = min(new_floor, m.rep_floor + room) - m.rep_floor
                d_reach = (m.remaining + m.payable + m.paid + m.unpaid_reduced) - m.rep_reach   # its ceiling not yet lapsed
                m.rep_floor += d_floor
                m.rep_reach += d_reach
            if m.parent is None:
                break
            p = self.orders[m.parent]
            p.kids_cost += new[0] - old[0]
            p.kids_net += new[1] - old[1]
            p.kids_exposure += new[2] - old[2]
            p.kids_share += new[3] - old[3]
            if m.bound:
                p.bound_cost += new[0] - old[0]
                p.bound_floor += d_floor
                p.bound_reach += d_reach
            assert min(p.kids_cost, p.kids_exposure, p.kids_share, p.bound_cost, p.bound_floor, p.bound_reach) >= 0
            m = p
        w.link_share += share_change
        w.link_parked -= parked_down + parked_up
        w.link_relief += share_change - parked_down - top_change
        assert w.link_relief >= 0 and w.link_share >= 0 and w.link_parked >= 0, "walk identity"
        change = w.protected() - before
        assert change <= allow, "a walk raised what the wallet protects"
        return change

    def refresh(self, name: str) -> int:
        """Anyone: walk from this order to the top (T12). It moves no money."""
        def body():
            o = self.orders[name]
            require(self._linked(o), "LinkNotLinked")
            change = self._walk(o)
            self._check(self.wallet_of(o))
            return change
        return self._atomic(body)

    # --- earning, lapsing, corrections ---------------------------------------
    def earn(self, name: str, amount: int) -> None:
        """The seller earns (T3). For a purchase that is not bound this is
        today's step. A bound purchase's earning is also earned on the order
        above, in the same step, up through every bound level."""
        def body():
            self._earn(self.orders[name], amount)
            self.orders[name].earns += 1
        self._atomic(body)

    def _earn(self, o: Order, amount: int) -> None:
        require(0 < amount <= o.remaining, "FundingAmount")
        w = self.wallet_of(o)
        o.remaining -= amount
        o.payable += amount
        o.debt += amount
        w.unused -= amount
        w.payable += amount
        self._settle_authority(o, "earn")
        self._pass_up(o, amount)

    def _pass_up(self, o: Order, earned: int) -> None:
        """A bound purchase earned (or the purchases bound under it did): the
        order above is told now, not at the next walk. Its floor report may
        rise by at most what was earned; its floor-less-debt report may only
        fall. The order above counts the earning against its own and earns
        whatever its net is then short of."""
        if not (o.bound and self._linked(o)):
            return
        n = self.orders[o.parent]
        now = floor(o)
        d_floor = min(now, o.rep_floor + earned) - o.rep_floor
        d_net = min(now - o.debt, o.rep_net) - o.rep_net
        o.rep_floor += d_floor
        n.bound_floor += d_floor
        o.rep_net += d_net
        n.kids_net += d_net
        n.bound_earned += earned
        short = n.bound_earned - net_earned(n)
        if short > 0:
            gross = gross_for(n, short)
            if gross > n.remaining:
                raise Short(f"{n.name} cannot earn the {gross} that {o.name}'s earning passes up")
            self._earn(n, gross)
        else:
            self._pass_up(n, 0)

    def lapsable(self, o: Order) -> int:
        """How much of the unearned ceiling may be released: all of it, unless
        bound purchases under the order can still pass earning up to it."""
        if not o.bound_reach:
            return o.remaining
        need = o.bound_reach - net_earned(o)
        if need <= 0:
            return o.remaining
        return max(0, o.remaining - gross_for(o, need))

    def lapse(self, name: str, amount: int | None = None) -> None:
        """Unearned ceiling is released or lapses (T7)."""
        def body():
            o = self.orders[name]
            amount_ = self.lapsable(o) if amount is None else amount
            require(0 < amount_ <= self.lapsable(o), "FundingRevision")
            w = self.wallet_of(o)
            o.remaining -= amount_
            o.released += amount_
            w.unused -= amount_
            self._park_down(o, amount_)
            self._settle_authority(o, "lapse")
        self._atomic(body)

    def correct_unpaid(self, name: str, amount: int) -> None:
        """A correction cuts an earned, unpaid bill (T8). The buyer's debt
        falls with it. On an order in the middle of a chain the cut can raise
        what the set needs, so the wallet must have that much free."""
        def body():
            o = self.orders[name]
            require(0 < amount <= o.payable and amount <= o.debt, "FundingAmount")
            w = self.wallet_of(o)
            o.payable -= amount
            o.debt -= amount
            o.unpaid_reduced += amount
            w.payable -= amount
            require(net_earned(o) >= o.bound_earned, "BoundEarned")
            require(net_earned(o, o.remaining) >= o.bound_reach, "BoundBeyondOrder")
            self._park_down(o, amount)
            if o.parent is not None and o.had_kids:
                self._park_up(o, amount)
            self._settle_authority(o)
            self._check(w)
        self._atomic(body)

    # --- collecting -------------------------------------------------------------
    def collect(self, name: str, amount: int | None = None, fee_ok: bool = True) -> dict:
        """Anyone: pay an earned amount (T4, T5). On a linked income order the
        part its purchases can still come to owe stays in the wallet."""
        def body():
            o = self.orders[name]
            gross = o.payable if amount is None else amount
            require(0 < gross <= o.payable, "FundingAmount")
            w = self.wallet_of(o)
            fee = cumulative_fee(o, o.paid + gross) - o.fee_taken
            net = gross - fee if fee_ok else gross    # a fee Dexter's account cannot receive is waived to the seller
            held = 0
            if o.has_mark:
                held = min(net, max(0, o.kids_exposure - (o.link_withheld - o.link_share_owed)))
            self._pay_out(w, gross - net)
            self._pay_out(w, net - held)
            if o.has_mark and net > held:             # the seller was paid: see `undo_repayment`
                for k in self.kids(o):
                    if k.first_repaid:
                        k.released_since = 1
            o.payable -= gross
            o.paid += gross
            o.fee_taken += fee
            o.link_withheld += held
            w.payable -= gross
            w.link_withheld += held
            self._still_covered(w, "a collection")
            return {"gross": gross, "fee": fee, "withheld": held, "to_seller": net - held}
        return self._atomic(body)

    def release_withheld(self, name: str) -> int:
        """Anyone: withheld money above what the purchases can still come to
        owe, and above any share owed to Dexter, goes to the business (T11)."""
        def body():
            o = self.orders[name]
            extra = o.link_withheld - o.link_share_owed - o.kids_exposure
            require(extra > 0, "LinkNothingToRelease")
            w = self.wallet_of(o)
            self._pay_out(w, extra)
            o.link_withheld -= extra
            for k in self.kids(o):                    # the program compares two times; the model keeps the answer
                if k.first_repaid:
                    k.released_since = 1
            w.link_withheld -= extra
            self._still_covered(w, "a release")
            return extra
        return self._atomic(body)

    # --- the loan ----------------------------------------------------------------
    def accrue(self, name: str, amount: int | None = None) -> int:
        """Time passes: interest is booked on a loan with debt, within its cap."""
        o = self.orders[name]
        room = bookable(o)
        amount = room if amount is None else min(amount, room)
        require(o.debt > 0 and amount > 0, "NothingToAccrue")
        o.int_booked += amount
        o.int_outstanding += amount
        self._settle_authority(o)
        return amount

    def _split(self, o: Order, pay: int) -> tuple[int, int, int]:
        """Interest first, then principal; Dexter's share of the interest,
        rounded down on the loan's running total. A share owed from an earlier
        apply is not charged twice."""
        interest = min(pay, o.int_outstanding)
        principal = pay - interest
        share = (o.int_collected + interest) * o.share_bps // BPS - o.share_taken - o.share_owed
        return principal, interest, share

    def apply(self, parent: str, kid: str, dexter_ok: bool = True) -> dict:
        """Anyone: withheld money pays down a purchase's debt in place (T6).
        No dollar moves except Dexter's share of the interest. If Dexter's
        account cannot receive it, the share stays withheld and owed."""
        def body():
            n, k = self.orders[parent], self.orders[kid]
            require(k.parent == n.name and self._linked(k) and k.wallet == n.wallet, "LinkNotLinked")
            owed = k.debt + k.int_outstanding
            pay = min(owed, n.link_withheld - n.link_share_owed)
            require(pay > 0, "EarmarkNothingOwed" if owed == 0 else "EarmarkNothingHeld")
            w = self.wallet_of(n)
            principal, interest, share = self._split(k, pay)
            k.debt -= principal
            k.repaid += principal
            k.int_outstanding -= interest
            k.int_collected += interest
            k.first_repaid = 1
            self._settle_authority(k)
            k.rep_net += principal                    # the debt fell by exactly this
            n.kids_net += principal
            n.kids_exposure -= k.rep_exposure - exposure(k)   # the sum falls by this purchase's fall
            k.rep_exposure = exposure(k)
            if dexter_ok:
                assert share <= k.rep_share, "share reserve"
                self._pay_out(w, share)
                k.share_taken += share
                n.link_share_paid += share
                w.link_share -= share
                k.rep_share -= share
                n.kids_share -= share
                moved = pay
            else:                                     # the share's dollars stay withheld, owed to Dexter
                k.share_owed += share
                n.link_share_owed += share
                moved = pay - share
            n.link_withheld -= moved
            n.link_applied += moved
            w.link_withheld -= moved
            self._park_down(n, moved)
            self._still_covered(w, "an apply")
            return {"paid": pay, "principal": principal, "interest": interest,
                    "dexter_share": share if dexter_ok else 0, "share_owed": 0 if dexter_ok else share}
        return self._atomic(body)

    def pay_owed_share(self, parent: str, kid: str) -> int:
        """Anyone: a share Dexter's account could not receive is paid to it
        from the dollars kept for it."""
        def body():
            n, k = self.orders[parent], self.orders[kid]
            share = k.share_owed
            require(k.parent == n.name and share > 0, "LinkNothingOwed")
            w = self.wallet_of(n)
            self._pay_out(w, share)
            k.share_owed -= share
            k.share_taken += share
            k.rep_share -= share
            n.kids_share -= share
            n.link_share_owed -= share
            n.link_share_paid += share
            n.link_applied += share
            n.link_withheld -= share
            w.link_withheld -= share
            w.link_share -= share
            self._park_down(n, share)
            self._still_covered(w, "a share payment")
            return share
        return self._atomic(body)

    def repay_outside(self, name: str, amount: int | None = None) -> dict:
        """The buyer repays from other money (T10), by any payer and any
        means, collection after default included. Dexter's share comes out of
        the payer's money, so the wallet receives the rest."""
        def body():
            o = self.orders[name]
            owed = o.debt + o.int_outstanding
            pay = owed if amount is None else min(amount, owed)
            require(pay > 0, "EarmarkNothingOwed")
            w = self.wallet_of(o)
            principal, interest, share = self._split(o, pay)
            o.debt -= principal
            o.repaid += principal
            o.repaid_outside += principal
            o.int_outstanding -= interest
            o.int_collected += interest
            o.share_taken += share
            o.first_repaid = 1
            self._settle_authority(o)
            w.cash += pay - share
            w.received += pay - share
            if o.parent is not None:
                self._park_up(o, principal)
            self._check(w)
            return {"paid": pay, "principal": principal, "interest": interest, "dexter_share": share}
        return self._atomic(body)

    def undo_repayment(self, name: str, amount: int) -> int:
        """A repayment from other money is undone (T8): the wallet returns it
        and the debt is back. On a linked purchase it walks like an admission,
        and is refused if the income order above has released withheld money
        since the purchase was first repaid."""
        def body():
            o = self.orders[name]
            require(0 < amount <= o.repaid_outside, "FundingAmount")
            w = self.wallet_of(o)
            linked = o.parent is not None and self._linked(o)
            if linked:
                require(not o.released_since, "LinkReleasedSince")
            require(w.cash >= amount, "FundingCashShortfall")
            self._pay_out(w, amount)
            w.received -= amount
            w.paid_out -= amount                      # a return of money received, not a payout of the set
            o.debt += amount
            o.repaid -= amount
            o.repaid_outside -= amount
            self._settle_authority(o)                 # interest authority already released is not restored
            if linked:
                self._walk(o, allow=amount)
            self._check(w)
            return amount
        return self._atomic(body)

    def undo_apply(self, parent: str, kid: str, amount: int) -> int:
        """A repayment that withheld dollars made is undone (T8): the dollars
        go back to being withheld on the income order, and the debt is back.
        No dollar leaves the wallet."""
        def body():
            n, k = self.orders[parent], self.orders[kid]
            require(k.parent == n.name and self._linked(k), "LinkNotLinked")
            require(0 < amount <= k.repaid - k.repaid_outside, "FundingAmount")
            # once the income order can pay no more and holds nothing, purchases may have left
            # the set on that footing; withheld dollars cannot come back to it
            require(n.remaining + n.payable + n.link_withheld > 0, "LinkSpent")
            w = self.wallet_of(n)
            k.debt += amount
            k.repaid -= amount
            n.link_withheld += amount
            n.link_applied -= amount
            w.link_withheld += amount
            w.link_relief += amount               # the wallet kept these dollars; now it holds them for the business again
            self._settle_authority(k)
            self._walk(k, allow=amount)
            self._check(w)
            return amount
        return self._atomic(body)

    def write_off(self, name: str, amount: int | None = None) -> int:
        """The lender gives up debt on a linked purchase (T9). Withheld money
        that could pay it is applied first; the wallet needs free cash for it."""
        def body():
            o = self.orders[name]
            amount_ = o.debt if amount is None else amount
            require(0 < amount_ <= o.debt, "FundingAmount")
            if o.parent is not None and self._linked(o):
                n = self.orders[o.parent]
                require(n.link_withheld - n.link_share_owed == 0, "LinkApplyFirst")
            o.debt -= amount_
            o.extinguished += amount_
            if o.debt == 0:
                o.int_outstanding = 0
            self._settle_authority(o)
            if o.parent is not None:
                self._park_up(o, amount_)
            self._check(self.wallet_of(o))
            return amount_
        return self._atomic(body)

    # --- ending -------------------------------------------------------------------
    def can_detach(self, k: Order) -> bool:
        if k.parent is None or not self._linked(k):
            return False
        if k.remaining or k.payable or k.link_kids or k.link_withheld or k.share_owed:
            return False
        n = self.orders[k.parent]
        loan_done = k.debt == 0 and k.int_outstanding == 0
        link_spent = n.remaining == 0 and n.payable == 0 and n.link_withheld == 0
        return loan_done or link_spent

    def detach(self, name: str) -> None:
        """Anyone: a purchase that can pay no more, and whose debt is settled
        or can no longer be reached by withheld money, leaves its set (T13)."""
        def body():
            k = self.orders[name]
            require(self.can_detach(k), "LinkStillOpen")
            n = self.orders[k.parent]
            k.detached = 1                            # its share reserve reads zero from here
            self._walk(k)
            n.link_kids -= 1
            self._check(self.wallet_of(k))
        self._atomic(body)

    def closable(self, o: Order) -> bool:
        """What `close_tab` adds for a linked order."""
        if not o.in_set:
            return True
        parked = o.link_parked_down or o.link_parked_up
        return (not parked and o.link_kids == 0 and o.link_withheld == 0
                and (o.parent is None or bool(o.detached)))

    # --- reading -------------------------------------------------------------------
    def true_cost(self, o: Order) -> tuple[int, int, int]:
        """`cost`, `floor` and share with every figure below it fresh (for the
        checker: what a walk from every order would give)."""
        saved = (o.kids_cost, o.kids_net, o.kids_share, o.bound_cost, o.bound_floor)
        o.kids_cost = o.kids_net = o.kids_share = o.bound_cost = o.bound_floor = 0
        for k in self.kids(o):
            if not k.in_set:
                continue
            c, f, s = self.true_cost(k)
            o.kids_cost += c
            o.kids_net += f - k.debt
            o.kids_share += s
            if k.bound:
                o.bound_cost += c
                o.bound_floor += f
        result = (cost(o), floor(o), share_ahead(o))
        o.kids_cost, o.kids_net, o.kids_share, o.bound_cost, o.bound_floor = saved
        return result

    def parked_up_under(self, o: Order) -> int:
        return o.link_parked_up + sum(self.parked_up_under(k) for k in self.kids(o) if k.in_set)

    def left_set(self, o: Order) -> int:
        return left_wallet(o) + sum(self.left_set(k) for k in self.kids(o) if k.in_set)

    def true_need(self, wallet: str) -> int:
        """What the wallet's linked sets and plain orders can still take out
        of it, with nothing stale."""
        total = 0
        for o in self.orders.values():
            if o.wallet != wallet:
                continue
            if not o.in_set:
                total += o.remaining + o.payable
            elif o.parent is None:
                total += self.true_cost(o)[0] - self.left_set(o)
        return total

    def audit(self) -> None:
        """Identities that hold after every transition (the specification, section 3)."""
        for w in self.wallets.values():
            mine = [o for o in self.orders.values() if o.wallet == w.name]
            assert w.cash >= w.protected(), f"{w.name}: cash {w.cash} below protected {w.protected()}"
            assert w.unused == sum(o.remaining for o in mine)
            assert w.payable == sum(o.payable for o in mine)
            assert w.link_withheld == sum(o.link_withheld for o in mine)
            assert w.link_parked == sum(o.link_parked_down + o.link_parked_up for o in mine)
            assert w.link_share == sum(o.rep_share for o in mine if o.in_set)
            ident = 0
            for o in mine:
                if not o.in_set:
                    continue
                ident += o.remaining + o.payable + o.paid - kept(o) + o.rep_share + o.link_parked_down
                if o.parent is None:
                    ident -= o.rep_cost
            assert w.link_relief == ident, f"{w.name}: saving {w.link_relief} against identity {ident}"
            need = self.true_need(w.name)
            assert w.protected() >= need, f"{w.name}: protects {w.protected()}, true need {need}"
        for o in self.orders.values():
            ks = [k for k in self.kids(o) if k.in_set]
            if not o.in_set:
                continue
            if not o.detached:
                ups = self.parked_up_under(o)
                true_c, true_f, _ = self.true_cost(o)
                assert true_c <= o.rep_cost + ups, f"{o.name}: true cost {true_c} above report {o.rep_cost} + {ups}"
                if o.parent is not None:              # nothing reads a top order's floor
                    assert true_f - o.debt <= o.rep_net + ups, f"{o.name}: floor report too low"
                    if o.bound:
                        assert true_f <= o.rep_floor + ups, f"{o.name}: bound floor report too low"
            assert o.kids_cost == sum(k.rep_cost for k in ks)
            assert o.kids_net == sum(k.rep_net for k in ks)
            assert o.kids_exposure == sum(k.rep_exposure for k in ks)
            assert o.kids_share == sum(k.rep_share for k in ks)
            assert o.bound_cost == sum(k.rep_cost for k in ks if k.bound)
            assert o.bound_floor == sum(k.rep_floor for k in ks if k.bound)
            assert o.bound_reach == sum(k.rep_reach for k in ks if k.bound)
            assert net_earned(o) >= sum(k.payable + k.paid for k in ks if k.bound and not k.detached) or not o.binds
            assert o.link_kids == sum(1 for k in ks if not k.detached)
            assert o.link_share_owed == sum(k.share_owed for k in ks)
            assert left_wallet(o) >= 0 and o.link_withheld >= o.link_share_owed
            assert o.cap == o.remaining + o.released + o.payable + o.paid + o.unpaid_reduced
