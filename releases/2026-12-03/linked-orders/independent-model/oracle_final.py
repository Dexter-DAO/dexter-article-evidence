"""Brute-force worst case for the final wording, including the addendum's form A.

Same principle as oracle.py: no cost, floor, walk, parking, relief, share reserve or bound reports. It plays only
the steps that move money, as the final words state them:
  earn (a delivery with its share of the interest cap; a bound purchase's earning passes up: the order above earns
  the least amount whose net covers what its bound purchases have earned, and so on up every bound level),
  collect (T5 withholding), lapse (cap released per section 5; an order with bound purchases may not lapse below
  what they can still pass up), interest booking on a delivery with principal and within its share, apply (the run
  at the cursor, interest first, Dexter's share on that run's running total, T16 at settlement), release, the
  refresh of reported exposures along a path, detach (a detached purchase's exposure reads zero), and in exact mode
  repayment from other money (cash in).
Exact simplifications as before: an order that is not a link's income order is collected the moment it earns; a
share owed to Dexter is counted as leaving.
"""

import sys
from model_final import BPS

sys.setrecursionlimit(100000)


class TooBig(Exception):
    pass


# order state layout
(R_, P_, PAID, W_, REXP, KEXP, DET, ATT, GIVEN, ECUM, LAPSED, RLAPSE, RSETTLE, BEARN, DEBT, RUNS) = range(16)
# run layout
PR, BK, IP, IW, GV, RL = range(6)


class Oracle:
    def __init__(self, model, wid, mode='grid', fracs=(1,), repay=False, max_states=1_500_000, tiny_earn=False,
                 collect_parts=False, interest_fracs=None, eager_refresh=False, detach=False):
        self.eager_refresh = eager_refresh
        self.detach_moves = detach
        self.p = model.p
        self.mode, self.fracs, self.repay, self.max_states = mode, fracs, repay, max_states
        self.tiny_earn, self.collect_parts = tiny_earn, collect_parts
        self.interest_fracs = interest_fracs or fracs
        ords = [o for o in model.orders if o['w'] == wid]
        self.ids = [o['id'] for o in ords]
        self.pos = {oid: i for i, oid in enumerate(self.ids)}
        self.n = len(ords)
        self.name = [o['name'] for o in ords]
        self.ceiling = [o['ceiling'] for o in ords]
        self.icap = [o['icap'] for o in ords]
        self.parent = [self.pos.get(o['parent']) if o['parent'] is not None else None for o in ords]
        self.kids_ever = [tuple(self.pos[k] for k in o['kids_ever']) for o in ords]
        self.income = [bool(o['mark']) and bool(o['kids_ever']) for o in ords]
        self.in_set = [bool(o['in_set']) for o in ords]
        self.lp = [bool(o['linked_purchase']) for o in ords]
        self.bound = [bool(o['bound']) for o in ords]
        self.passes = [bool(o['passes']) for o in ords]
        self.waived = [o['fee_waived'] for o in ords]
        self.room_failures = 0
        self.memo = {}
        self.choice = {}

    # ------------------------------------------------------------------ helpers
    def amounts(self, x, fracs=None):
        if x <= 0:
            return []
        if self.mode == 'exact':
            return list(range(1, x + 1))
        s = set()
        for d in (fracs or self.fracs):
            for k in range(1, d + 1):
                a = x * k // d
                if a > 0:
                    s.add(a)
        return sorted(s)

    def cumfee(self, total):
        p = self.p
        if total <= 0:
            return 0
        f = p.fee_fixed + (p.fee_bps * total) // BPS
        if p.fee_max is not None:
            f = min(f, p.fee_max)
        return min(f, total)

    def earned_net(self, i, s, e):
        tot = s[PAID] + s[P_] + e
        return tot - self.cumfee(tot) + self.waived[i]

    def io(self, s):
        return sum(r[BK] - r[IP] - r[IW] for r in s[RUNS])

    def ar(self, i, s):
        return self.icap[i] - sum(r[BK] for r in s[RUNS]) - s[RLAPSE] - s[RSETTLE]

    def exposure(self, i, s):
        if s[DET]:
            return 0
        return s[R_] + s[DEBT] + self.io(s) + self.ar(i, s)

    def reach(self, i, st):
        return sum(self.ceiling[k] - st[k][LAPSED] for k in self.kids_ever[i] if self.bound[k] and st[k] is not None)

    def linked(self, i, s):
        return self.in_set[i] and not s[DET]

    # ------------------------------------------------------------------ projection
    def project(self, m):
        st = []
        out0 = 0
        for oid in self.ids:
            o = m.orders[oid]
            i = self.pos[oid]
            if o['closed']:
                st.append(None)
                continue
            out0 += o['share_owed']
            if self.income[i]:
                P, paid = o['P'], o['paid']
            else:
                out0 += o['P']
                P, paid = 0, 0
            att = True
            if o['parent'] is not None:
                att = oid in m.orders[o['parent']]['kids']
            runs = tuple((r[0], r[1], r[2], r[3], r[4], r[5]) for r in o['runs'])
            st.append((o['R'], P, paid, o['W'] - o['share_owed'], o['r_exp'], o['k_exp'], bool(o['detached']), att,
                       o['given'], o['earned_cum'], o['lapsed'], o['rel_lapse'], o['rel_settle'], o['b_earned'],
                       o['debt'] if self.lp[i] else 0, runs))
        return tuple(st), out0

    # ------------------------------------------------------------------ the earn step with pass-up
    def do_earn(self, st, i, a):
        """Return (new state, outflow) or None if the pass-up finds no room."""
        st = list(st)
        s = list(st[i])
        s[R_] -= a
        s[ECUM] += a
        out = 0
        if self.income[i]:
            s[P_] += a
        else:
            out += a
        if self.lp[i]:
            s[DEBT] += a
            if s[R_] == 0:
                g = self.icap[i] - s[GIVEN] - (s[RLAPSE] if self.p.last_takes == 'after_releases' else 0)
            else:
                g = (s[ECUM] * self.icap[i]) // self.ceiling[i] - s[GIVEN]
            g = max(0, g)
            s[GIVEN] += g
            s[RUNS] = s[RUNS] + ((a, 0, 0, 0, g, 0),)
        st[i] = tuple(s)
        if self.bound[i] and self.parent[i] is not None:
            n = self.parent[i]
            sn = list(st[n])
            sn[BEARN] += a
            st[n] = tuple(sn)
            target = sn[BEARN]
            e = 0
            if self.earned_net(n, st[n], 0) < target:
                hi = st[n][R_]
                if hi <= 0 or self.earned_net(n, st[n], hi) < target:
                    self.room_failures += 1
                    return None
                lo = 1
                while lo < hi:
                    mid = (lo + hi) // 2
                    if self.earned_net(n, st[n], mid) >= target:
                        hi = mid
                    else:
                        lo = mid + 1
                e = lo
            if e > 0:
                r = self.do_earn(tuple(st), n, e)
                if r is None:
                    return None
                st2, o2 = r
                return st2, out + o2
        return tuple(st), out

    # ------------------------------------------------------------------ moves
    def moves(self, st):
        for i in range(self.n):
            s = st[i]
            if s is None:
                continue
            ams = list(self.amounts(s[R_]))
            if self.tiny_earn and s[R_] > 1 and 1 not in ams and s[ECUM] == 0 and self.mode != 'exact':
                ams = [1] + ams
            for a in ams:
                r = self.do_earn(st, i, a)
                if r is not None:
                    yield ('earn %s %d' % (self.name[i], a), r[1], r[0])
            for u in self.amounts(s[R_]):
                if self.passes[i] and self.earned_net(i, s, s[R_] - u) < self.reach(i, st):
                    continue
                t = list(s)
                t[R_] -= u
                t[LAPSED] += u
                if self.icap[i] and self.lp[i]:
                    if t[R_] == 0:
                        rel = self.icap[i] - t[GIVEN] - (t[RLAPSE] if getattr(self.p, 'last_release', 'total') == 'total' else 0)
                    else:
                        rel = (t[LAPSED] * self.icap[i]) // self.ceiling[i] - t[RLAPSE]
                    t[RLAPSE] += max(0, rel)
                yield ('lapse %s %d' % (self.name[i], u), 0, self._set(st, i, tuple(t)))
            if self.income[i] and s[P_] > 0:
                gs = range(1, s[P_] + 1) if (self.mode == 'exact' and self.collect_parts) else (s[P_],)
                for g in gs:
                    fee = self.cumfee(s[PAID] + g) - self.cumfee(s[PAID])
                    net = g - fee
                    held = min(net, max(0, s[KEXP] - s[W_]))
                    t = list(s)
                    t[P_] -= g
                    t[PAID] += g
                    t[W_] += held
                    yield ('collect %s %d (held %d)' % (self.name[i], g, held), g - held, self._set(st, i, tuple(t)))
            if self.lp[i]:
                for k, r in enumerate(s[RUNS]):
                    room = r[GV] - r[BK]
                    if r[PR] > 0 and (not r[RL] or self.p.undo_rebook) and room > 0:
                        for x in self.amounts(room, self.interest_fracs):
                            t = list(s)
                            rr = list(r)
                            rr[BK] += x
                            runs = list(t[RUNS])
                            runs[k] = tuple(rr)
                            t[RUNS] = tuple(runs)
                            yield ('accrue %s run %d %d' % (self.name[i], k, x), 0, self._set(st, i, tuple(t)))
            if self.income[i] and s[W_] > 0:
                for kid in self.kids_ever[i]:
                    sk = st[kid]
                    if sk is None or not sk[ATT]:
                        continue
                    res = self._apply(st, i, kid)
                    if res is not None:
                        yield res
            if self.income[i] and s[W_] > s[KEXP]:
                e = s[W_] - s[KEXP]
                t = list(s)
                t[W_] -= e
                yield ('release %s %d' % (self.name[i], e), e, self._set(st, i, tuple(t)))
            if self.linked(i, s) and self.parent[i] is not None:
                nxt = self._refresh_path(st, i)
                if nxt != st:
                    yield ('refresh from %s' % self.name[i], 0, nxt)
            # detach (moves no money under the final words: a settled loan's exposure is already zero after T16,
            # and the other condition leaves the order above nothing to withhold or release)
            if self.detach_moves and self.linked(i, s) and self.parent[i] is not None and s[ATT] and s[R_] == 0 and s[P_] == 0 \
                    and s[W_] == 0 and not any(st[k] is not None and st[k][ATT] for k in self.kids_ever[i]):
                par = self.parent[i]
                sp = st[par]
                settled = s[DEBT] == 0 and self.io(s) == 0
                pdone = sp[R_] == 0 and sp[P_] == 0 and sp[W_] == 0
                if settled or pdone:
                    t = list(s)
                    t[DET] = True
                    t[ATT] = False
                    nxt = self._refresh_path(self._set(st, i, tuple(t)), i, force=True)
                    yield ('detach %s' % self.name[i], 0, nxt)
            if self.repay and self.lp[i]:
                k = self._cursor(s)
                if k is not None:
                    r = s[RUNS][k]
                    owes = r[PR] + r[BK] - r[IP] - r[IW]
                    for amt in self.amounts(owes):
                        i_ = min(amt, r[BK] - r[IP] - r[IW])
                        pr = amt - i_
                        sh = self._share(r, i_)
                        t = list(s)
                        rr = list(r)
                        rr[IP] += i_
                        rr[PR] -= pr
                        t[DEBT] -= pr
                        runs = list(t[RUNS])
                        runs[k] = tuple(rr)
                        t[RUNS] = tuple(runs)
                        t = self._settle(t, k)
                        yield ('repay %s %d' % (self.name[i], amt), -(amt - sh), self._set(st, i, tuple(t)))

    def _cursor(self, s):
        for k, r in enumerate(s[RUNS]):
            if r[PR] + r[BK] - r[IP] - r[IW] > 0:
                return k
        return None

    def _share(self, r, i):
        sb = self.p.share_bps
        return (sb * (r[IP] + i)) // BPS - (sb * r[IP]) // BPS

    def _settle(self, t, k):
        r = list(t[RUNS][k])
        if r[PR] + r[BK] - r[IP] - r[IW] == 0 and not r[RL]:
            unused = r[GV] - r[BK]
            if unused > 0:
                r[RL] = unused
                t[RSETTLE] += unused
                runs = list(t[RUNS])
                runs[k] = tuple(r)
                t[RUNS] = tuple(runs)
        return t

    def _apply(self, st, i, kid):
        s, sk = st[i], st[kid]
        k = self._cursor(sk)
        if k is None:
            return None
        r = sk[RUNS][k]
        owes = r[PR] + r[BK] - r[IP] - r[IW]
        amt = min(owes, s[W_])
        if amt <= 0:
            return None
        i_ = min(amt, r[BK] - r[IP] - r[IW])
        pr = amt - i_
        sh = self._share(r, i_)
        tk = list(sk)
        rr = list(r)
        rr[IP] += i_
        rr[PR] -= pr
        tk[DEBT] -= pr
        runs = list(tk[RUNS])
        runs[k] = tuple(rr)
        tk[RUNS] = tuple(runs)
        tk = self._settle(tk, k)
        now = self.exposure(kid, tk)
        tn = list(s)
        tn[W_] -= amt
        tn[KEXP] += now - tk[REXP]
        tk[REXP] = now
        nxt = list(st)
        nxt[i] = tuple(tn)
        nxt[kid] = tuple(tk)
        return ('apply %s<-%s %d (interest %d, share %d)' % (self.name[i], self.name[kid], amt, i_, sh), sh, tuple(nxt))

    def _refresh_path(self, st, i, force=False):
        nxt = list(st)
        j = i
        while self.parent[j] is not None:
            sj = nxt[j]
            if not force and not self.linked(j, sj):
                break
            now = self.exposure(j, sj)
            if now != sj[REXP]:
                par = self.parent[j]
                sp = list(nxt[par])
                sp[KEXP] += now - sj[REXP]
                nxt[par] = tuple(sp)
                tj = list(sj)
                tj[REXP] = now
                nxt[j] = tuple(tj)
            j = self.parent[j]
            force = False
        return tuple(nxt)

    @staticmethod
    def _set(st, i, t):
        nxt = list(st)
        nxt[i] = t
        return tuple(nxt)

    # ------------------------------------------------------------------ search
    def refresh_all(self, st):
        for i in range(self.n):
            s = st[i]
            if s is not None and self.linked(i, s) and self.parent[i] is not None:
                st = self._refresh_path(st, i)
        return st

    def best(self, st):
        m = self.memo
        if self.eager_refresh:
            st = self.refresh_all(st)
        if st in m:
            return m[st]
        if len(m) > self.max_states:
            raise TooBig(len(m))
        b = 0
        ch = None
        for label, out, nxt in self.moves(st):
            if self.eager_refresh and label.startswith('refresh'):
                continue
            v = out + self.best(nxt)
            if v > b:
                b = v
                ch = (label, out, nxt)
        m[st] = b
        if ch is not None:
            self.choice[st] = ch
        return b

    def worst(self, model):
        st, out0 = self.project(model)
        return out0 + self.best(st)

    def witness(self, model):
        st, out0 = self.project(model)
        self.best(st)
        path = [('already earned, collected at once', out0)] if out0 else []
        if self.eager_refresh:
            st = self.refresh_all(st)
        while st in self.choice:
            label, out, nxt = self.choice[st]
            path.append((label, out))
            st = self.refresh_all(nxt) if self.eager_refresh else nxt
        return path
