"""Independent model of linked-order backing, written from the specification's words alone (Dec 3, 2026).

A second model, built without reading the first: the state and the transitions T0 to T13, the walk, the admission rule,
cost and floor, fees with a fixed part and a cap, interest with its cap, Dexter's share on each run's running total,
parking, detach and close, and the bound-earning addendum's form A (bound purchases pass their earning up in the earn
step). Where the words could be read more than one way, the reading is a switch in Params; every default is the final
wording:
  * deliveries (runs) on a loan: every earn on a linked purchase is a delivery with its own principal, its own share
    of the interest cap (section 5 item 1), its own interest and its own Dexter share rounded on its own running
    total; apply and repayments pay the run at the cursor (the first run still owing), interest first;
  * the interest cap exactly (section 5): given on earn pro rata to earnings so far, the delivery that earns the last
    of the ceiling takes the cap less what was given and less what lapses released; a lapse releases
    floor(lapsed so far * cap / ceiling), the last lapse brings the released total to the cap less what earnings were
    given; a delivery that owes nothing releases what it was given and did not use (T16), and an undone repayment
    does not give that back;
  * the share reserve: floor_div(share_bps * (interest_paid + interest_outstanding + fee_authority_remaining)) less
    interest_share_taken; an undo returns principal only, and is refused when link_seller_paid_at >= first_repaid_at;
  * one signed figure rep_net (floor less debt); a detached order's share and exposure read zero (T13);
  * T5 records when the seller was paid; T8's two undo routes; waived fees (section 5);
  * the addendum: the share term in both first lines is min(kids_share, link_withheld + net_ahead(payable + remaining))
    for an order with bound purchases; the walk keeps the bound sums and limits a bound floor report like any report;
    at a forced earning the floor report is min(fresh floor, old report + amount) and the net report
    min(fresh floor - debt, old net report); slack never below zero.
"""

BPS = 10_000

# run tuple layout
PR, BK, IP, IW, GV, RL, SK, PA, PO = range(9)


class Refused(Exception):
    pass


class ShortError(Exception):
    pass


class OptionalRefused(Exception):
    pass


class RoomError(Exception):
    """A bound purchase earned and the order above could not earn enough to match it."""


class Params:
    def __init__(self, fee_bps=0, fee_fixed=0, fee_max=None, int_cap_bps=0, share_bps=0, max_depth=6,
                 bound_form='words',        # 'upper': final words (floor report += earned, net report only falls)
                                            # 'delta': an earlier form (report the change in the fresh figure)
                 bound_walk_floor='clamp',  # how a walk reports a bound purchase's floor: 'clamp' (rises limited by
                                            # room, like every report) or 'fresh'
                 bound_share='ahead',        # share term inside the bound first line: 'spec' (the specification's
                                            # min(kids_share, W + net_ahead)) or 'reach' (net_ahead widened by what
                                            # bound purchases can still force the order to earn)
                 undo_restores_cap=False,   # does undoing a repayment give back cap that T16 released?
                 fee_per_collection=False,  # a fixed fee part charged on every collection (refused by the final words)
                 last_takes='after_releases',   # the delivery that earns the last of the ceiling takes what is left:
                                                # 'after_releases' (cap less given less lapse releases) or
                                                # 'cap_less_given' (cap less given only)
                 undo_rebook=False,         # after T16 released a delivery's unused cap and its repayment is undone,
                                            # may it book interest again up to the share it was given?
                 bound_walk_sums=True,      # does the walk keep bound_cost and bound_floor equal to the reports?
                 share_form='words',        # 'words': the specification, section 3 (paid + outstanding + still bookable);
                                            # 'cap': the old fee_cap - released_fee_caps
                 undo_at_or_after=True,                # T8: refuse when seller_paid_at >= first_repaid_at (False: '>')
                 slack_max0=True,           # addendum: slack never below zero
                 zero_report=True,          # addendum: an order above that need not earn reports with zero
                 last_release='total'):     # section 5 item 2, the release that takes the last of the ceiling:
                                            # 'total' (brings the released total to cap less given) or
                                            # 'cap_less_given' (releases cap less given on top of earlier releases)
        self.last_release = last_release
        self.share_form, self.undo_at_or_after, self.slack_max0, self.zero_report = share_form, undo_at_or_after, slack_max0, zero_report
        self.last_takes, self.undo_rebook, self.bound_walk_sums = last_takes, undo_rebook, bound_walk_sums
        self.fee_bps, self.fee_fixed, self.fee_max = fee_bps, fee_fixed, fee_max
        self.int_cap_bps, self.share_bps, self.max_depth = int_cap_bps, share_bps, max_depth
        self.bound_form, self.bound_walk_floor, self.bound_share = bound_form, bound_walk_floor, bound_share
        self.undo_restores_cap = undo_restores_cap
        self.fee_per_collection = fee_per_collection

    def __repr__(self):
        return 'Params(%s)' % ', '.join('%s=%r' % kv for kv in sorted(self.__dict__.items()))


SETTINGS = {
    'no fee': dict(),
    '1% fee': dict(fee_bps=100),
    'fee + interest': dict(fee_bps=100, int_cap_bps=200, share_bps=1000),
}

FIELDS = (
    'id', 'w', 'ceiling', 'parent', 'depth', 'name',
    'mark', 'mark_ever', 'in_set', 'detached', 'closed', 'kids', 'kids_ever', 'linked_purchase',
    'R', 'P', 'paid', 'debt', 'fee_col', 'fee_waived',
    'icap', 'given', 'earned_cum', 'lapsed', 'rel_lapse', 'rel_settle', 'runs',
    'W', 'applied', 'spaid', 'sent', 'released', 'share_owed', 'ishare_owed', 'pdown', 'pup',
    'seller_paid_at', 'first_repaid_at',
    'k_cost', 'k_net', 'k_exp', 'k_share', 'r_cost', 'r_net', 'r_exp', 'r_share',
    'passes', 'bound', 'b_earned', 'b_cost', 'b_floor', 'b_reach', 'r_bfloor', 'r_reach',
)
KEY_FIELDS = tuple(f for f in FIELDS[6:] if f not in ('seller_paid_at', 'first_repaid_at'))


def new_order(oid, w, ceiling, name):
    o = dict.fromkeys(FIELDS, 0)
    o.update(id=oid, w=w, ceiling=ceiling, parent=None, depth=0, name=name, mark=False, mark_ever=False,
             in_set=False, detached=False, closed=False, kids=(), kids_ever=(), linked_purchase=False,
             runs=(), R=ceiling, passes=False, bound=False)
    return o


class Model:
    def __init__(self, params):
        self.p = params
        self.orders = []
        self.wallets = []
        self.dexter_frozen = False
        self.clock = 0
        self.room_failures = 0

    def clone(self):
        m = Model.__new__(Model)
        m.p = self.p
        m.orders = [dict(o) for o in self.orders]
        m.wallets = [dict(w) for w in self.wallets]
        m.dexter_frozen = self.dexter_frozen
        m.clock = self.clock
        m.room_failures = self.room_failures
        return m

    def state_key(self):
        def rel_after(o):
            if o['parent'] is None or not o['first_repaid_at']:
                return False
            return self._seller_paid_since(self.orders[o['parent']], o)
        return (tuple(tuple(o[f] for f in KEY_FIELDS) + (rel_after(o),) for o in self.orders),
                self.dexter_frozen,
                tuple((w['cash'], w['unused'], w['payable'], w['W'], w['share'], w['parked'], w['relief'])
                      for w in self.wallets))

    def _seller_paid_since(self, n, x):
        a, b = n['seller_paid_at'], x['first_repaid_at']
        if not a or not b:
            return False
        return a >= b if self.p.undo_at_or_after else a > b

    def add_wallet(self):
        self.wallets.append(dict(id=len(self.wallets), cash=0, unused=0, payable=0, W=0, share=0, parked=0,
                                 relief=0, deposited=0, withdrawn=0, out=0))
        return len(self.wallets) - 1

    def wal(self, o):
        return self.wallets[o['w']]

    # ------------------------------------------------------------------ fees
    def cumfee(self, total):
        p = self.p
        if total <= 0:
            return 0
        f = p.fee_fixed + (p.fee_bps * total) // BPS
        if p.fee_max is not None:
            f = min(f, p.fee_max)
        return min(f, total)

    def fee_ahead(self, o, x):
        return self.cumfee(o['paid'] + x) - (o['fee_col'] + o['fee_waived'])

    def net_ahead(self, o, x):
        return x - self.fee_ahead(o, x)

    def earned_net(self, o, x):
        """Addendum section 4: what the order pays its seller for all it has earned and x more."""
        return (o['paid'] - o['fee_col']) + self.net_ahead(o, o['P'] + x)

    def least_earn_for(self, o, target):
        """Least e >= 0 with earned_net(o, e) >= target (None if more than remaining)."""
        if self.earned_net(o, 0) >= target:
            return 0
        lo, hi = 1, o['R']
        if hi <= 0 or self.earned_net(o, hi) < target:
            return None
        while lo < hi:
            mid = (lo + hi) // 2
            if self.earned_net(o, mid) >= target:
                hi = mid
            else:
                lo = mid + 1
        return lo

    # ------------------------------------------------------------------ interest
    def io(self, o):
        return sum(r[BK] - r[IP] - r[IW] for r in o['runs'])

    def ich(self, o):
        return sum(r[BK] for r in o['runs'])

    def irel(self, o):
        return o['rel_lapse'] + o['rel_settle']

    def ar(self, o):
        return o['icap'] - self.ich(o) - self.irel(o)

    def stake(self, o):
        return sum(r[SK] for r in o['runs'])

    def run_owes(self, r):
        return r[PR] + r[BK] - r[IP] - r[IW]

    def cursor(self, o):
        for k, r in enumerate(o['runs']):
            if self.run_owes(r) > 0:
                return k
        return None

    def _set_run(self, o, k, r):
        runs = list(o['runs'])
        runs[k] = tuple(r)
        o['runs'] = tuple(runs)

    def _settle(self, o, k):
        """T16: a delivery that owes nothing releases what it was given and did not use."""
        r = list(o['runs'][k])
        if self.run_owes(r) == 0 and r[RL] == 0:
            unused = r[GV] - r[BK]
            if unused > 0:
                r[RL] = unused
                o['rel_settle'] += unused
                self._set_run(o, k, r)

    def share_on_run(self, r, i):
        sb = self.p.share_bps
        return (sb * (r[IP] + i)) // BPS - (sb * r[IP]) // BPS

    # ------------------------------------------------------------------ predicates and figures
    def linked(self, o):
        return o['in_set'] and not o['detached']

    def left(self, o):
        return o['paid'] - o['W'] - o['applied'] + o['spaid']

    def kept(self, o):
        return o['applied'] - o['spaid']

    def _first_lines(self, o, for_cost):
        """First line of cost (for_cost) or floor, with the addendum's bound terms."""
        x_ahead = o['R'] if for_cost else 0
        base_fee = self.fee_ahead(o, o['P'] + o['R']) if for_cost else self.fee_ahead(o, o['P'])
        unbound = o['k_cost'] - o['b_cost']
        if o['b_cost'] or o['passes']:
            slack = self.earned_net(o, x_ahead) - o['b_earned']
            if self.p.slack_max0:
                slack = max(0, slack)
            bound_part = min(o['b_cost'], slack + o['b_floor'])
        else:
            bound_part = 0
        na = self.net_ahead(o, o['P'] + o['R']) if for_cost else self.net_ahead(o, o['P'])
        if self.p.bound_share == 'ahead' and o['b_cost']:
            # the reading the first model uses: for an order with bound purchases, the share term is capped
            # by everything the order can still pay, in floor as in cost
            na = self.net_ahead(o, o['P'] + o['R'])
        if self.p.bound_share == 'reach' and o['b_cost']:
            # the order can be made to earn up to what its bound purchases can still pass up
            na += max(0, o['b_reach'] - o['b_earned'])
        share_term = min(o['k_share'], o['W'] + na)      # the specification, section 3: link_withheld, owed shares included
        return base_fee + self.left(o) + unbound + bound_part + share_term

    def cost(self, o):
        l1 = self._first_lines(o, True)
        l2 = o['R'] + o['P'] + o['paid'] - self.kept(o) + o['k_net']
        return max(l1, l2)

    def floor(self, o):
        l1 = self._first_lines(o, False)
        l2 = o['P'] + o['paid'] - self.kept(o) + o['k_net']
        return max(l1, l2)

    def exposure(self, o):
        if o['detached']:
            return 0
        return o['R'] + o['debt'] + self.io(o) + self.ar(o)

    def share(self, o):
        if o['linked_purchase'] and o['in_set'] and not o['detached']:
            if self.p.share_form == 'cap':
                return (self.p.share_bps * (o['icap'] - self.irel(o))) // BPS - self.stake(o)
            interest_paid = sum(r[IP] for r in o['runs'])
            return (self.p.share_bps * (interest_paid + self.io(o) + self.ar(o))) // BPS - self.stake(o)
        return 0

    def protected(self, wid):
        w = self.wallets[wid]
        return w['unused'] + w['payable'] + w['W'] + w['share'] + w['parked'] - w['relief']

    def free(self, wid):
        return self.wallets[wid]['cash'] - self.protected(wid)

    def require(self, wid, what):
        if self.wallets[wid]['cash'] < self.protected(wid):
            raise Refused('%s: cash %d < protected %d' % (what, self.wallets[wid]['cash'], self.protected(wid)))

    def park_down(self, o, x):
        if self.linked(o) and x:
            o['pdown'] += x
            self.wal(o)['parked'] += x

    def park_up(self, o, x):
        if self.linked(o) and x:
            o['pup'] += x
            self.wal(o)['parked'] += x

    # ------------------------------------------------------------------ the walk
    def walk(self, start, allow=0, check=True):
        m = start
        down = up = share_change = top_change = 0
        while True:
            down += m['pdown']
            up += m['pup']
            m['pdown'] = m['pup'] = 0
            room = allow + up
            new_cost = min(self.cost(m), m['r_cost'] + room)
            new_net = min(self.floor(m) - m['debt'], m['r_net'] + room)
            new_exp = self.exposure(m)
            new_share = self.share(m)
            ch_cost, ch_net = new_cost - m['r_cost'], new_net - m['r_net']
            ch_exp, ch_share = new_exp - m['r_exp'], new_share - m['r_share']
            m['r_cost'], m['r_net'], m['r_exp'], m['r_share'] = new_cost, new_net, new_exp, new_share
            ch_bfloor = 0
            if m['bound']:
                f = self.floor(m)
                nb = f if self.p.bound_walk_floor == 'fresh' else min(f, m['r_bfloor'] + room)
                ch_bfloor = nb - m['r_bfloor']
                m['r_bfloor'] = nb
            share_change += ch_share
            if m['parent'] is None:
                top_change = ch_cost
                break
            par = self.orders[m['parent']]
            par['k_cost'] += ch_cost
            par['k_net'] += ch_net
            par['k_exp'] += ch_exp
            par['k_share'] += ch_share
            if m['bound'] and self.p.bound_walk_sums:
                par['b_cost'] += ch_cost
                par['b_floor'] += ch_bfloor
            elif m['bound']:
                m['r_bfloor'] -= ch_bfloor     # the sums above do not move, so the report does not either
            m = par
        w = self.wal(start)
        w['share'] += share_change
        w['parked'] -= down + up
        w['relief'] += share_change - down - top_change
        if check:
            self.require(start['w'], 'walk')
        return top_change - up

    # ------------------------------------------------------------------ cash
    def _out(self, o, amount, what):
        w = self.wal(o)
        w['cash'] -= amount
        w['out'] += amount
        if w['cash'] < 0:
            raise ShortError('%s: wallet %d cash %d after paying %d' % (what, w['id'], w['cash'], amount))

    def deposit(self, wid, amount):
        self.wallets[wid]['cash'] += amount
        self.wallets[wid]['deposited'] += amount

    def withdraw_free(self, wid):
        f = self.free(wid)
        if f > 0:
            self.wallets[wid]['cash'] -= f
            self.wallets[wid]['withdrawn'] += f
        return max(f, 0)

    def _consented(self, snap, wid, deposit_needed, what):
        need = self.protected(wid) - self.wallets[wid]['cash']
        if need > 0:
            if deposit_needed:
                self.deposit(wid, need)
                return need
            self.orders, self.wallets = snap.orders, snap.wallets
            raise Refused('%s: wallet needs %d free' % (what, need))
        return 0

    # ------------------------------------------------------------------ T1 / T0
    def accept_plain(self, wid, ceiling, name='', passes=False):
        o = new_order(len(self.orders), wid, ceiling, name or str(len(self.orders)))
        o['icap'] = (self.p.int_cap_bps * ceiling) // BPS
        o['passes'] = passes
        self.orders.append(o)
        self.wallets[wid]['unused'] += ceiling
        if self.free(wid) < 0:
            self.deposit(wid, -self.free(wid))
        return o['id']

    def open_mark(self, oid):
        o = self.orders[oid]
        if o['mark'] or o['closed']:
            raise Refused('mark')
        if o['R'] + o['P'] <= 0:
            raise Refused('T0: nothing left to pay')
        if self.p.fee_per_collection:
            raise Refused('T0: fee with a per-collection part')
        o['mark'] = o['mark_ever'] = True

    # ------------------------------------------------------------------ T2 admission (with the addendum's bound form)
    def admit(self, nid, ceiling, name='', deposit_needed=True, bound=False, passes=False):
        n = self.orders[nid]
        w = self.wal(n)
        if not n['mark'] or n['detached'] or n['closed']:
            raise Refused('admission: no open mark or detached')
        if n['depth'] + 1 > self.p.max_depth:
            raise Refused('admission: depth')
        if self.p.fee_per_collection:
            raise Refused('T2: fee with a per-collection part')
        icap = (self.p.int_cap_bps * ceiling) // BPS
        if bound:
            if not n['passes']:
                raise Refused('bound admission: order above has no bound term')
            if self.earned_net(n, n['R']) < n['b_reach'] + ceiling:
                raise Refused('bound admission: order above lacks capacity')
        before = self.protected(n['w'])
        snap = self.clone()
        try:
            if not n['in_set']:
                n['in_set'] = True
                n['r_cost'] = self.cost(n)
                n['r_net'] = self.floor(n) - n['debt']
                n['r_exp'] = self.exposure(n)
                n['r_share'] = self.share(n)
            x = new_order(len(self.orders), n['w'], ceiling, name or str(len(self.orders)))
            x['icap'] = icap
            x['parent'] = nid
            x['depth'] = n['depth'] + 1
            x['in_set'] = True
            x['linked_purchase'] = True
            x['bound'] = bound
            x['passes'] = passes
            self.orders.append(x)
            w['unused'] += ceiling
            sx = self.share(x)
            x['r_cost'], x['r_net'], x['r_exp'], x['r_share'] = ceiling, 0, ceiling + icap, sx
            n['k_cost'] += ceiling
            n['k_exp'] += ceiling + icap
            n['k_share'] += sx
            if bound:
                x['r_bfloor'], x['r_reach'] = 0, ceiling
                n['b_cost'] += ceiling
                n['b_reach'] += ceiling
            n['kids'] = n['kids'] + (x['id'],)
            n['kids_ever'] = n['kids_ever'] + (x['id'],)
            w['share'] += sx
            w['relief'] += ceiling + sx
            self.walk(n, allow=ceiling + sx, check=False)
            need = self.protected(n['w']) - w['cash']
            if need > 0:
                if deposit_needed:
                    self.deposit(n['w'], need)
                else:
                    raise Refused('admission: wallet short by %d' % need)
            x['added'] = self.protected(n['w']) - before
            return x['id']
        except Refused:
            self.orders, self.wallets = snap.orders, snap.wallets
            raise

    # ------------------------------------------------------------------ T3 earn, with the addendum's pass-up
    def earn(self, oid, a, _depth=0):
        o = self.orders[oid]
        if a <= 0 or a > o['R'] or o['closed']:
            raise Refused('earn')
        o['R'] -= a
        o['P'] += a
        o['debt'] += a
        o['earned_cum'] += a
        w = self.wal(o)
        w['unused'] -= a
        w['payable'] += a
        if o['linked_purchase']:
            # section 5 item 1: the delivery's share of the cap
            if o['R'] == 0:
                g = o['icap'] - o['given'] - (o['rel_lapse'] if self.p.last_takes == 'after_releases' else 0)
            else:
                g = (o['earned_cum'] * o['icap']) // o['ceiling'] - o['given']
            g = max(0, g)
            o['given'] += g
            o['runs'] = o['runs'] + ((a, 0, 0, 0, g, 0, 0, 0, 0),)
        if o['bound'] and o['parent'] is not None:
            self._pass_up(o, a, _depth)

    def _pass_up(self, x, a, depth):
        n = self.orders[x['parent']]
        if self.p.bound_form == 'delta':
            f = self.floor(x)
            n['b_floor'] += f - x['r_bfloor']
            x['r_bfloor'] = f
            nn = f - x['debt']
            n['k_net'] += nn - x['r_net']
            x['r_net'] = nn
        elif self.p.bound_form == 'words':
            # addendum section 4: floor report = min(floor now, old floor report + amount); floor-less-debt report =
            # min(that floor - debt now, old report)
            nb = min(self.floor(x), x['r_bfloor'] + a)
            n['b_floor'] += nb - x['r_bfloor']
            x['r_bfloor'] = nb
            nn = min(nb - x['debt'], x['r_net'])
            n['k_net'] += nn - x['r_net']
            x['r_net'] = nn
        elif self.p.bound_form == 'capped':
            nb = min(self.floor(x), x['r_bfloor'] + a)
            n['b_floor'] += nb - x['r_bfloor']
            x['r_bfloor'] = nb
            nn = self.floor(x) - x['debt']
            if nn < x['r_net']:
                n['k_net'] += nn - x['r_net']
                x['r_net'] = nn
        else:
            x['r_bfloor'] += a
            n['b_floor'] += a
            nn = self.floor(x) - x['debt']
            if nn < x['r_net']:
                n['k_net'] += nn - x['r_net']
                x['r_net'] = nn
        n['b_earned'] += a
        e = self.least_earn_for(n, n['b_earned'])
        if e is None:
            self.room_failures += 1
            raise RoomError('order %s cannot earn enough to match its bound purchases' % n['name'])
        if e > 0:
            self.earn(n['id'], e, depth + 1)
        elif self.p.zero_report and n['bound'] and n['parent'] is not None:
            self._pass_up(n, 0, depth + 1)

    # ------------------------------------------------------------------ T4 / T5
    def collect(self, oid, g, waive=False):
        o = self.orders[oid]
        if g <= 0 or g > o['P']:
            raise Refused('collect')
        fee = self.cumfee(o['paid'] + g) - self.cumfee(o['paid'])
        if self.p.fee_per_collection and o['paid'] > 0:
            fee = min(g, fee + self.p.fee_fixed)
        if waive:
            o['fee_waived'] += fee
            net = g
        else:
            o['fee_col'] += fee
            net = g - fee
        held = 0
        if o['mark']:
            held = min(net, max(0, o['k_exp'] - (o['W'] - o['share_owed'])))
        w = self.wal(o)
        o['P'] -= g
        w['payable'] -= g
        o['paid'] += g
        o['W'] += held
        w['W'] += held
        o['sent'] += net - held
        if o['mark'] and net - held > 0:
            o['seller_paid_at'] = self.clock
        self._out(o, g - held, 'collect %s' % o['name'])
        return held

    # ------------------------------------------------------------------ T6 apply (run at the cursor)
    def apply(self, nid, xid):
        n, x = self.orders[nid], self.orders[xid]
        if xid not in n['kids'] or x['parent'] != nid:
            raise Refused('apply: not attached')
        k = self.cursor(x)
        if k is None:
            raise Refused('apply: nothing owed')
        r = list(x['runs'][k])
        amt = min(self.run_owes(r), n['W'] - n['share_owed'])
        if amt <= 0:
            raise Refused('apply: nothing withheld')
        i = min(amt, r[BK] - r[IP] - r[IW])
        pr = amt - i
        s = self.share_on_run(r, i)
        frozen = self.dexter_frozen and s > 0
        r[IP] += i
        r[PR] -= pr
        r[PA] += pr
        if not frozen:
            r[SK] += s
        self._set_run(x, k, r)
        x['debt'] -= pr
        if not x['first_repaid_at']:
            x['first_repaid_at'] = self.clock
        self._settle(x, k)
        w = self.wal(n)
        if frozen:
            x['ishare_owed'] += s
            n['share_owed'] += s
            n['W'] -= amt - s
            n['applied'] += amt - s
            self.park_down(n, amt - s)
            w['W'] -= amt - s
        else:
            n['W'] -= amt
            n['applied'] += amt
            n['spaid'] += s
            self.park_down(n, amt)
            n['k_share'] -= s
            x['r_share'] -= s
            w['W'] -= amt
            w['share'] -= s
        n['k_net'] += pr
        x['r_net'] += pr
        now = self.exposure(x)
        n['k_exp'] += now - x['r_exp']
        x['r_exp'] = now
        if not frozen:
            self._out(n, s, 'share on apply')
        return amt

    def pay_link_share(self, nid):
        """Revised T6: pay Dexter's owed share out of the withheld dollars, then do what a paid share does."""
        n = self.orders[nid]
        if self.dexter_frozen or n['share_owed'] <= 0:
            raise Refused('pay_link_share')
        total = 0
        for k in n['kids_ever']:
            x = self.orders[k]
            s = x['ishare_owed']
            if s <= 0:
                continue
            runs = list(x['runs'])
            left = s
            for j, r in enumerate(runs):
                due = (self.p.share_bps * r[IP]) // BPS - r[SK]
                take = min(due, left)
                if take > 0:
                    r = list(r)
                    r[SK] += take
                    runs[j] = tuple(r)
                    left -= take
            x['runs'] = tuple(runs)
            x['ishare_owed'] = 0
            x['r_share'] -= s
            n['k_share'] -= s
            total += s
        n['share_owed'] -= total
        n['W'] -= total
        n['applied'] += total
        n['spaid'] += total
        self.park_down(n, total)
        w = self.wal(n)
        w['W'] -= total
        w['share'] -= total
        self._out(n, total, 'owed share paid')
        return total

    # ------------------------------------------------------------------ T7 lapse
    def lapse(self, oid, u):
        o = self.orders[oid]
        if u <= 0 or u > o['R']:
            raise Refused('lapse')
        if o['passes'] and self.earned_net(o, o['R'] - u) < o['b_reach']:
            raise Refused('lapse: would leave bound purchases without room')
        o['R'] -= u
        o['lapsed'] += u
        if o['icap'] and o['linked_purchase']:
            if o['R'] == 0:
                rel = o['icap'] - o['given'] - (o['rel_lapse'] if self.p.last_release == 'total' else 0)
            else:
                rel = (o['lapsed'] * o['icap']) // o['ceiling'] - o['rel_lapse']
            o['rel_lapse'] += max(0, rel)
        self.wal(o)['unused'] -= u
        self.park_down(o, u)
        if o['bound'] and o['parent'] is not None:
            o['r_reach'] -= u
            self.orders[o['parent']]['b_reach'] -= u

    # ------------------------------------------------------------------ interest booking
    def accrue(self, oid, k, i):
        o = self.orders[oid]
        if not o['linked_purchase'] or k >= len(o['runs']):
            raise Refused('accrue')
        r = list(o['runs'][k])
        if r[PR] <= 0 or (r[RL] and not self.p.undo_rebook) or i <= 0 or i > r[GV] - r[BK]:
            raise Refused('accrue: only on a delivery with principal, within its share')
        r[BK] += i
        self._set_run(o, k, r)

    # ------------------------------------------------------------------ T8 cut, credit; T9 write-off
    def _lower_principal(self, o, amount, latest_first=True):
        order = range(len(o['runs']) - 1, -1, -1) if latest_first else range(len(o['runs']))
        left = amount
        for k in order:
            if left <= 0:
                break
            r = list(o['runs'][k])
            take = min(left, r[PR])
            if take:
                r[PR] -= take
                self._set_run(o, k, r)
                left -= take
                self._settle(o, k)
        return amount - left

    def cut(self, oid, u, deposit_needed=False):
        o = self.orders[oid]
        if u <= 0 or u > o['P'] or u > o['debt']:
            raise Refused('cut')
        if o['passes'] and (self.earned_net(o, 0) - u < o['b_earned'] or
                            self.earned_net(o, o['R']) - u < o['b_reach']):
            raise Refused('cut: below what bound purchases earned or can reach')
        snap = self.clone()
        o['P'] -= u
        self.wal(o)['payable'] -= u
        o['debt'] -= u
        if o['linked_purchase']:
            self._lower_principal(o, u)
        self.park_down(o, u)
        if o['parent'] is not None and o['kids_ever']:
            self.park_up(o, u)
        return self._consented(snap, o['w'], deposit_needed, 'cut')

    def credit(self, oid, d, deposit_needed=False):
        o = self.orders[oid]
        if d <= 0 or d > o['debt'] or not o['linked_purchase']:
            raise Refused('credit')
        snap = self.clone()
        o['debt'] -= d
        self._lower_principal(o, d)
        self.park_up(o, d)
        return self._consented(snap, o['w'], deposit_needed, 'credit')

    def writeoff(self, oid, a, deposit_needed=False):
        o = self.orders[oid]
        if a <= 0 or a > o['debt'] or not o['linked_purchase']:
            raise Refused('writeoff')
        if self.linked(o) and (self.orders[o['parent']]['W'] - self.orders[o['parent']]['share_owed']) > 0:
            raise Refused('writeoff: withheld dollars above')
        snap = self.clone()
        o['debt'] -= a
        self._lower_principal(o, a, latest_first=False)
        if o['debt'] == 0:          # a write-off that takes the last of a debt clears booked interest
            runs = list(o['runs'])
            for k, r in enumerate(runs):
                r = list(r)
                r[IW] += r[BK] - r[IP] - r[IW]
                runs[k] = tuple(r)
            o['runs'] = tuple(runs)
            for k in range(len(o['runs'])):
                self._settle(o, k)
        self.park_up(o, a)
        return self._consented(snap, o['w'], deposit_needed, 'writeoff')

    # ------------------------------------------------------------------ T10 repayment from other money (and a return of collected money)
    def repay_other(self, oid, amount):
        o = self.orders[oid]
        if not o['linked_purchase']:
            raise Refused('repay')
        k = self.cursor(o)
        if k is None or amount <= 0:
            raise Refused('repay: nothing owed')
        r = list(o['runs'][k])
        amount = min(amount, self.run_owes(r))
        i = min(amount, r[BK] - r[IP] - r[IW])
        pr = amount - i
        s = self.share_on_run(r, i)
        r[IP] += i
        r[SK] += s
        r[PR] -= pr
        r[PO] += pr
        self._set_run(o, k, r)
        o['debt'] -= pr
        if not o['first_repaid_at']:
            o['first_repaid_at'] = self.clock
        self._settle(o, k)
        self.wal(o)['cash'] += amount - s
        self.park_up(o, pr)
        return amount

    # ------------------------------------------------------------------ T8 a repayment undone (both routes)
    def undo_apply(self, xid, a, deposit_needed=False):
        x = self.orders[xid]
        if not self.linked(x) or x['parent'] is None or a <= 0:
            raise Refused('undo')
        n = self.orders[x['parent']]
        if n['R'] == 0 and n['P'] == 0 and n['W'] == 0:
            raise Refused('undo: income order spent')
        ks = [k for k, r in enumerate(x['runs']) if r[PA] >= a]
        if not ks:
            raise Refused('undo: no such apply')
        k = ks[-1]
        snap = self.clone()
        r = list(x['runs'][k])
        r[PR] += a
        r[PA] -= a
        if self.p.undo_restores_cap and r[RL]:
            x['rel_settle'] -= r[RL]
            r[RL] = 0
        self._set_run(x, k, r)
        x['debt'] += a
        n['W'] += a
        n['applied'] -= a
        w = self.wal(n)
        w['W'] += a
        w['relief'] += a
        self.walk(x, allow=a, check=False)
        return self._consented(snap, x['w'], deposit_needed, 'undo apply')

    def undo_other(self, xid, a, deposit_needed=False):
        x = self.orders[xid]
        if not self.linked(x) or x['parent'] is None or a <= 0:
            raise Refused('undo')
        n = self.orders[x['parent']]
        if self._seller_paid_since(n, x):
            raise Refused('undo: seller paid since first repaid')
        ks = [k for k, r in enumerate(x['runs']) if r[PO] >= a]
        if not ks:
            raise Refused('undo: no such repayment')
        k = ks[-1]
        snap = self.clone()
        r = list(x['runs'][k])
        r[PR] += a
        r[PO] -= a
        if self.p.undo_restores_cap and r[RL]:
            x['rel_settle'] -= r[RL]
            r[RL] = 0
        self._set_run(x, k, r)
        x['debt'] += a
        self.wal(x)['cash'] -= a
        self.wal(x)['out'] += a
        self.walk(x, allow=a, check=False)
        return self._consented(snap, x['w'], deposit_needed, 'undo other')

    # ------------------------------------------------------------------ T11, T12, T13
    def release(self, nid):
        n = self.orders[nid]
        e = n['W'] - n['share_owed'] - n['k_exp']
        if e <= 0:
            raise Refused('release')
        n['W'] -= e
        n['released'] += e
        n['seller_paid_at'] = self.clock
        self.wal(n)['W'] -= e
        self._out(n, e, 'release')
        return e

    def refresh(self, oid):
        o = self.orders[oid]
        if not self.linked(o):
            raise Refused('refresh')
        snap = self.clone()
        try:
            return self.walk(o)
        except Refused:
            self.orders, self.wallets = snap.orders, snap.wallets
            raise OptionalRefused('refresh from %s refused' % o['name'])

    def can_detach(self, x):
        if not self.linked(x) or x['parent'] is None:
            return False
        if x['R'] or x['P'] or x['kids'] or x['W'] or x['ishare_owed']:
            return False
        par = self.orders[x['parent']]
        settled = x['debt'] == 0 and self.io(x) == 0
        par_done = par['R'] == 0 and par['P'] == 0 and par['W'] == 0
        return settled or par_done

    def detach(self, xid):
        x = self.orders[xid]
        if not self.can_detach(x):
            raise Refused('detach')
        snap = self.clone()
        x['detached'] = True
        try:
            self.walk(x)
        except Refused:
            self.orders, self.wallets = snap.orders, snap.wallets
            raise OptionalRefused('detach of %s refused' % x['name'])
        par = self.orders[x['parent']]
        par['kids'] = tuple(k for k in par['kids'] if k != xid)

    def closable(self, o):
        if o['R'] or o['P'] or o['W'] or o['pdown'] or o['pup'] or o['kids']:
            return False
        if o['in_set'] and o['parent'] is not None and not o['detached']:
            return False
        return True

    # ------------------------------------------------------------------ checks
    def relief_identity(self, wid):
        tot = 0
        for o in self.orders:
            if o['w'] != wid or not o['in_set']:
                continue
            tot += o['R'] + o['P'] + o['paid'] - self.kept(o) + o['r_share'] + o['pdown']
            if o['parent'] is None:
                tot -= o['r_cost']
        return tot, self.wallets[wid]['relief']

    def conservation(self, o):
        # paid = dollars that left through it + W + applied - share paid; dollars that left = fee + sent incl.
        # released + share paid (section 2)
        left_dollars = o['fee_col'] + o['sent'] + o['released'] + o['spaid']
        return o['paid'] == left_dollars + o['W'] + o['applied'] - o['spaid']

    def sums_consistent(self, o):
        ks = [self.orders[k] for k in o['kids_ever']]
        exp = (sum(k['r_cost'] for k in ks), sum(k['r_net'] for k in ks), sum(k['r_exp'] for k in ks),
               sum(k['r_share'] for k in ks))
        got = (o['k_cost'], o['k_net'], o['k_exp'], o['k_share'])
        bexp = (sum(k['r_cost'] for k in ks if k['bound']), sum(k['r_bfloor'] for k in ks if k['bound']),
                sum(k['r_reach'] for k in ks if k['bound']))
        bgot = (o['b_cost'], o['b_floor'], o['b_reach'])
        return exp == got and bexp == bgot, (exp, bexp), (got, bgot)

    def wallet_consistent(self, wid):
        os_ = [o for o in self.orders if o['w'] == wid]
        w = self.wallets[wid]
        return (w['unused'] == sum(o['R'] for o in os_) and w['payable'] == sum(o['P'] for o in os_)
                and w['W'] == sum(o['W'] for o in os_) and w['parked'] == sum(o['pdown'] + o['pup'] for o in os_)
                and w['share'] == sum(o['r_share'] for o in os_ if o['in_set'] and o['parent'] is not None))

    def fresh_figures(self, oid):
        out = {}

        def rec(i):
            o = self.orders[i]
            if o['detached']:
                f = (o['r_cost'], o['r_net'], o['r_exp'], o['r_share'], o['r_bfloor'])
                out[i] = f
                return f
            sums = [0, 0, 0, 0]
            bs = [0, 0]
            for k in o['kids_ever']:
                f = rec(k)
                for j in range(4):
                    sums[j] += f[j]
                if self.orders[k]['bound']:
                    bs[0] += f[0]
                    bs[1] += f[4]
            tmp = dict(o)
            tmp['k_cost'], tmp['k_net'], tmp['k_exp'], tmp['k_share'] = sums
            tmp['b_cost'], tmp['b_floor'] = bs
            fl = self.floor(tmp)
            f = (self.cost(tmp), fl - o['debt'], self.exposure(tmp), self.share(tmp), fl)
            out[i] = f
            return f
        rec(oid)
        return out

    def subtree(self, oid):
        res = [oid]
        for k in self.orders[oid]['kids_ever']:
            res += self.subtree(k)
        return res


# ---------------------------------------------------------------------- shapes

def by_name(m, nm):
    for o in m.orders:
        if o['name'] == nm:
            return o['id']
    raise KeyError(nm)


def build(params, shape):
    m = Model(params)
    w0 = m.add_wallet()

    def top(name, c, wid=w0, passes=False):
        return m.accept_plain(wid, c, name, passes=passes)

    def link(parent, name, c, bound=False, passes=False):
        p = by_name(m, parent)
        if not m.orders[p]['mark']:
            m.open_mark(p)
        return m.admit(p, c, name, bound=bound, passes=passes)

    def test_chain(bind_prime=False, bind_int=False):
        top('P', 1_000_000, passes=bind_prime)
        link('P', 'A', 200_000, bound=bind_prime)
        link('P', 'B', 150_000, bound=bind_prime)
        link('P', 'I', 400_000, bound=bind_prime, passes=bind_int)
        link('I', 'C', 180_000, bound=bind_int)
        link('I', 'D', 120_000, bound=bind_int)

    if shape == 'test chain':
        test_chain()
    elif shape == 'bound: every link':
        test_chain(True, True)
    elif shape == 'bound: integrator only':
        test_chain(False, True)
    elif shape == 'bound: prime only':
        test_chain(True, False)
    elif shape == 'bound: integrator late':
        top('P', 1_000_000)
        link('P', 'A', 200_000); link('P', 'B', 150_000); link('P', 'I', 400_000, passes=True)
        I = by_name(m, 'I')
        m.earn(I, 100_000)
        m.collect(I, 100_000)
        m.withdraw_free(w0)
        link('I', 'C', 180_000, bound=True); link('I', 'D', 120_000, bound=True)
    elif shape == 'bound: five-level chain':
        top('O0', 1_000_000, passes=True)
        link('O0', 'O1', 700_000, bound=True, passes=True)
        link('O1', 'O2', 400_000, bound=True, passes=True)
        link('O2', 'O3', 300_000, bound=True, passes=True)
        link('O3', 'O4', 200_000, bound=True)
    elif shape == 'bound: underwriter (form C)':
        w1 = m.add_wallet()
        top('P', 1_000_000)
        link('P', 'A', 200_000); link('P', 'B', 150_000); link('P', 'I', 400_000)
        top('C', 180_000, wid=w1); top('D', 120_000, wid=w1)
    elif shape == 'deep chain':
        top('O0', 1_000_000)
        link('O0', 'O1', 700_000); link('O1', 'O2', 400_000); link('O2', 'O3', 300_000); link('O3', 'O4', 200_000)
    elif shape == 'wide tree':
        top('P', 1_000_000)
        link('P', 'A', 600_000); link('P', 'B', 600_000); link('P', 'M', 500_000)
        link('M', 'C', 300_000); link('M', 'D', 400_000)
    elif shape == 'mixed tree':
        top('root', 1_000_000)
        link('root', 'k1', 800_000); link('k1', 'j1', 500_000)
        link('j1', 'h1', 300_000); link('j1', 'h2', 250_000)
        link('k1', 'j2', 200_000); link('root', 'k2', 150_000)
    elif shape == 'small tree':
        top('P', 1_000_000)
        link('P', 'A', 300_000); link('P', 'M', 600_000); link('M', 'C', 500_000)
    elif shape == 'late link':
        top('P', 1_000_000)
        P = by_name(m, 'P')
        m.earn(P, 400_000); m.collect(P, 400_000); m.withdraw_free(w0)
        link('P', 'A', 500_000); link('P', 'I', 400_000); link('I', 'C', 250_000)
    elif shape == 'two lenders':
        w1 = m.add_wallet()
        top('P', 1_000_000)
        link('P', 'A', 200_000); link('P', 'B', 150_000); link('P', 'I', 400_000)
        top('C', 180_000, wid=w1); top('D', 120_000, wid=w1)
    elif shape == 'one supplier out':
        top('P', 1_000_000)
        top('A', 200_000)
        link('P', 'B', 150_000); link('P', 'I', 400_000)
        link('I', 'C', 180_000); link('I', 'D', 120_000)
    elif shape == 'chain depth 6':
        top('O0', 1_000_000)
        prev = 'O0'
        for j, c in enumerate([900_000, 700_000, 600_000, 400_000, 300_000, 200_000], start=1):
            link(prev, 'O%d' % j, c)
            prev = 'O%d' % j
    else:
        raise ValueError(shape)
    for w in m.wallets:
        m.withdraw_free(w['id'])
    return m


SHAPES = ['test chain', 'deep chain', 'wide tree', 'mixed tree', 'small tree', 'late link', 'two lenders',
          'one supplier out', 'chain depth 6']
BOUND_SHAPES = ['bound: every link', 'bound: integrator only', 'bound: prime only', 'bound: integrator late',
                'bound: five-level chain', 'bound: underwriter (form C)']


def today(m, wid):
    return sum(o['R'] + o['P'] for o in m.orders if o['w'] == wid)
