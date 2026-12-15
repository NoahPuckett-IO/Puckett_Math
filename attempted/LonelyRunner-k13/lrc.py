"""Independent implementation of the prime-gate verification for the Lonely Runner Conjecture.

Framework (Rosenfeld; Trakulthongchai; Sungkawichai-Trakulthongchai; Allikvere), written from the papers only.
k speeds, prime p.  A vector w in Z_{Lp}^k with no coordinate divisible by p is (k,p,L)-proper if
  (a) gcd(L, w_j : j != i) > 1 for some i, or
  (b) some t in (Lp)^{-1} Z has ||t w_i|| >= 1/(k+1) for all i.
J(k,p) = level-1 vectors never shown proper at any level.  J(k,p) empty  =>  p | v_1...v_k for any primitive
counterexample (given LRC(k-1)).

Level one: speed classes and time classes folded to 1..n, n=(p-1)/2.  Class s covers time a iff (k+1) d(a s) < p.
A k-multiset is improper at level 1 iff its classes cover all n times.
"""
import numpy as np
import numba as nb
from numba import njit

# ----------------------------------------------------------------------------------------------
# level one: covers
# ----------------------------------------------------------------------------------------------

def fold(x, p):
    x %= p
    return min(x, p - x)


def cover_table(k, p):
    """cov[s] = bitset (W words) of times a in 1..n covered by class s; cand[a] = classes covering time a."""
    n = (p - 1) // 2
    W = (n + 63) // 64 + 1
    cov = np.zeros((n + 1, W), dtype=np.uint64)
    cand_lists = [[] for _ in range(n + 1)]
    for s in range(1, n + 1):
        for a in range(1, n + 1):
            if (k + 1) * fold(a * s, p) < p:
                cov[s, a >> 6] |= np.uint64(1) << np.uint64(a & 63)
                cand_lists[a].append(s)
    m = max(len(c) for c in cand_lists[1:])
    cand = np.zeros((n + 1, m), dtype=np.int64)
    ncand = np.zeros(n + 1, dtype=np.int64)
    for a in range(1, n + 1):
        ncand[a] = len(cand_lists[a])
        cand[a, :len(cand_lists[a])] = cand_lists[a]
    full = np.zeros(W, dtype=np.uint64)
    for a in range(1, n + 1):
        full[a >> 6] |= np.uint64(1) << np.uint64(a & 63)
    return cov, cand, ncand, full


@njit(cache=True)
def popc(x):
    x = x - ((x >> np.uint64(1)) & np.uint64(0x5555555555555555))
    x = (x & np.uint64(0x3333333333333333)) + ((x >> np.uint64(2)) & np.uint64(0x3333333333333333))
    x = (x + (x >> np.uint64(4))) & np.uint64(0x0F0F0F0F0F0F0F0F)
    return (x * np.uint64(0x0101010101010101)) >> np.uint64(56)


@njit(cache=True)
def enum_covers(cov, cand, ncand, full, kmax, chosen0, nch0, excl0, out, maxout, stats, forb):
    """Enumerate every minimal (irredundant) cover containing the classes chosen0[:nch0] (which must already be
    pairwise irredundant), avoiding excluded classes, of size <= kmax.  Each set found exactly once.
    out rows: [size, c_1..c_size] (sorted not guaranteed).  Returns number written.
    stats[0] += nodes.
    """
    n = cov.shape[0] - 1
    W = cov.shape[1]
    # explicit stack of states
    D = kmax + 1
    chosen = np.zeros(D, dtype=np.int64)
    c1 = np.zeros((D, W), dtype=np.uint64)      # covered >= 1
    c2 = np.zeros((D, W), dtype=np.uint64)      # covered >= 2
    excl = np.zeros((D, n + 1), dtype=np.uint8)
    # branching info per depth
    btime = np.zeros(D, dtype=np.int64)
    bidx = np.zeros(D, dtype=np.int64)
    topg = np.zeros(D + 1, dtype=np.int64)
    tmpU = np.zeros(W, dtype=np.uint64)
    c1s = np.zeros(W, dtype=np.uint64)
    c2s = np.zeros(W, dtype=np.uint64)
    fl = np.zeros(n + 1, dtype=np.uint8)
    nout = 0
    # init depth = nch0
    for w in range(W):
        c1[nch0, w] = 0
        c2[nch0, w] = 0
    for i in range(nch0):
        s = chosen0[i]
        chosen[i] = s
        for w in range(W):
            c2[nch0, w] |= c1[nch0, w] & cov[s, w]
            c1[nch0, w] |= cov[s, w]
    for s in range(n + 1):
        excl[nch0, s] = excl0[s]
    for i in range(nch0):
        excl[nch0, chosen0[i]] = 1
    d = nch0
    # at entering depth d: choose branching time, set bidx=0
    entering = True
    while True:
        if entering:
            stats[0] += 1
            # check done
            unc = 0
            for w in range(W):
                unc += popc(full[w] & ~c1[d, w])
            if unc == 0:
                if nout < maxout:
                    out[nout, 0] = d
                    for i in range(d):
                        out[nout, 1 + i] = chosen[i]
                nout += 1
                d -= 1
                entering = False
                if d < nch0:
                    break
                continue
            r = kmax - d
            ok = r > 0
            if r == 1:
                # last slot: the added class must cover every uncovered time, in particular the first one
                a0 = -1
                for w in range(W):
                    x = full[w] & ~c1[d, w]
                    if x != 0:
                        b = 0
                        while not ((x >> np.uint64(b)) & np.uint64(1)):
                            b += 1
                        a0 = w * 64 + b
                        break
                for j in range(ncand[a0]):
                    s = cand[a0, j]
                    if excl[d, s] != 0:
                        continue
                    cov_all = True
                    for w in range(W):
                        if (full[w] & ~c1[d, w]) & ~cov[s, w]:
                            cov_all = False
                            break
                    if not cov_all:
                        continue
                    # irredundancy of the earlier classes after adding s
                    red = False
                    for i in range(d):
                        t = chosen[i]
                        pv = np.uint64(0)
                        for w in range(W):
                            c2w = c2[d, w] | (c1[d, w] & cov[s, w])
                            pv |= cov[t, w] & ~c2w
                        if pv == 0:
                            red = True
                            break
                    if red:
                        continue
                    stats[0] += 1
                    if nout < maxout:
                        out[nout, 0] = d + 1
                        for i in range(d):
                            out[nout, 1 + i] = chosen[i]
                        out[nout, 1 + d] = s
                    nout += 1
                d -= 1
                entering = False
                if d < nch0:
                    break
                continue
            if ok:
                # choose uncovered time with fewest available candidates; also gain bound
                best = -1
                bestc = 1 << 30
                for w in range(W):
                    x = full[w] & ~c1[d, w]
                    while x != 0:
                        lowbit = x & (~x + np.uint64(1))
                        b = 0
                        y = lowbit
                        while y > np.uint64(1):
                            y >>= np.uint64(1)
                            b += 1
                        a = w * 64 + b
                        x ^= lowbit
                        cnt = 0
                        for j in range(ncand[a]):
                            if excl[d, cand[a, j]] == 0:
                                cnt += 1
                        if cnt < bestc:
                            bestc = cnt
                            best = a
                if bestc == 0:
                    ok = False
                elif r == 2:
                    # two slots left: branch on candidates s_i of the rarest time (siblings excluded as in the
                    # general branching), then finish with one class t covering the rest.
                    for w in range(W):
                        tmpU[w] = full[w] & ~c1[d, w]
                    for j in range(ncand[best]):
                        s = cand[best, j]
                        if excl[d, s] != 0:
                            continue
                        # state after adding s
                        for w in range(W):
                            c2s[w] = c2[d, w] | (c1[d, w] & cov[s, w])
                            c1s[w] = c1[d, w] | cov[s, w]
                        red = False
                        for i in range(d):
                            t = chosen[i]
                            pv = np.uint64(0)
                            for w in range(W):
                                pv |= cov[t, w] & ~c2s[w]
                            if pv == 0:
                                red = True
                                break
                        if red:
                            excl[d, s] = 1
                            continue
                        # first uncovered time after s
                        a0 = -1
                        for w in range(W):
                            x = full[w] & ~c1s[w]
                            if x != 0:
                                b = 0
                                while not ((x >> np.uint64(b)) & np.uint64(1)):
                                    b += 1
                                a0 = w * 64 + b
                                break
                        stats[0] += 1
                        if a0 < 0:
                            # s alone finishes the cover (size d+1)
                            if nout < maxout:
                                out[nout, 0] = d + 1
                                for i in range(d):
                                    out[nout, 1 + i] = chosen[i]
                                out[nout, 1 + d] = s
                            nout += 1
                            excl[d, s] = 1
                            continue
                        # mark forbidden partners of s temporarily via a scratch flag array
                        for q in range(forb.shape[1]):
                            fl[forb[s, q]] = 1
                        for jj in range(ncand[a0]):
                            t = cand[a0, jj]
                            if t == s or excl[d, t] != 0 or fl[t] != 0:
                                continue
                            cov_all = True
                            for w in range(W):
                                if (full[w] & ~c1s[w]) & ~cov[t, w]:
                                    cov_all = False
                                    break
                            if not cov_all:
                                continue
                            red2 = False
                            for i in range(d + 1):
                                u = chosen[i] if i < d else s
                                pv = np.uint64(0)
                                for w in range(W):
                                    c2w = c2s[w] | (c1s[w] & cov[t, w])
                                    pv |= cov[u, w] & ~c2w
                                if pv == 0:
                                    red2 = True
                                    break
                            if red2:
                                continue
                            if nout < maxout:
                                out[nout, 0] = d + 2
                                for i in range(d):
                                    out[nout, 1 + i] = chosen[i]
                                out[nout, 1 + d] = s
                                out[nout, 2 + d] = t
                            nout += 1
                        for q in range(forb.shape[1]):
                            fl[forb[s, q]] = 0
                        excl[d, s] = 1
                    ok = False   # handled completely; backtrack
                else:
                    # gain bound: the r largest gains of available classes must reach |U|
                    for t in range(r):
                        topg[t] = 0
                    for s in range(1, n + 1):
                        if excl[d, s] == 0:
                            g = 0
                            for w in range(W):
                                g += popc(cov[s, w] & ~c1[d, w])
                            if g > topg[r - 1]:
                                # insert into descending list of length r
                                t = r - 1
                                while t > 0 and topg[t - 1] < g:
                                    topg[t] = topg[t - 1]
                                    t -= 1
                                topg[t] = g
                    tot = 0
                    for t in range(r):
                        tot += topg[t]
                    if tot < unc:
                        ok = False
            if not ok:
                d -= 1
                entering = False
                if d < nch0:
                    break
                continue
            btime[d] = best
            bidx[d] = 0
        # try next candidate at depth d
        a = btime[d]
        found = False
        while bidx[d] < ncand[a]:
            s = cand[a, bidx[d]]
            bidx[d] += 1
            if excl[d, s] != 0:
                continue
            # add s: new state at d+1
            for w in range(W):
                c2[d + 1, w] = c2[d, w] | (c1[d, w] & cov[s, w])
                c1[d + 1, w] = c1[d, w] | cov[s, w]
            # irredundancy: every chosen class keeps a private time
            red = False
            for i in range(d):
                t = chosen[i]
                pv = np.uint64(0)
                for w in range(W):
                    pv |= cov[t, w] & ~c2[d + 1, w]
                if pv == 0:
                    red = True
                    break
            # exclusions for children: everything excluded at d, plus s itself and earlier candidates of a
            if red:
                excl[d, s] = 1   # later siblings must not use s either
                continue
            for q in range(n + 1):
                excl[d + 1, q] = excl[d, q]
            excl[d + 1, s] = 1
            for q in range(forb.shape[1]):
                excl[d + 1, forb[s, q]] = 1
            excl[d, s] = 1      # subsequent siblings exclude s
            chosen[d] = s
            found = True
            break
        if found:
            d += 1
            entering = True
        else:
            d -= 1
            entering = False
            if d < nch0:
                break
    return nout


def canon_set(S, p):
    """canonical representative of the unit orbit of a set/multiset S of folded classes: min over s in S of
    sorted(fold(s^-1 x))."""
    best = None
    for s in set(S):
        inv = pow(s, -1, p)
        t = tuple(sorted(fold(inv * x, p) for x in S))
        if best is None or t < best:
            best = t
    return best


def all_minimal_covers(k, p, kmax=None, split_depth=1, maxout=50_000_000):
    """All minimal covers of size <= kmax containing class 1 (each set once).  Returns list of tuples, nodes."""
    if kmax is None:
        kmax = k
    cov, cand, ncand, full = cover_table(k, p)
    n = (p - 1) // 2
    chosen0 = np.zeros(kmax + 1, dtype=np.int64)
    chosen0[0] = 1
    excl0 = np.zeros(n + 1, dtype=np.uint8)
    out = np.zeros((min(maxout, 5_000_000), kmax + 1), dtype=np.int64)
    stats = np.zeros(2, dtype=np.int64)
    forb = np.zeros((n + 1, 0), dtype=np.int64)
    cnt = enum_covers(cov, cand, ncand, full, kmax, chosen0, 1, excl0, out, out.shape[0], stats, forb)
    if cnt > out.shape[0]:
        raise RuntimeError("output overflow %d" % cnt)
    res = [tuple(sorted(int(x) for x in out[i, 1:1 + out[i, 0]])) for i in range(cnt)]
    return res, int(stats[0])


# ----------------------------------------------------------------------------------------------
# lifting:  level L -> level cL
# ----------------------------------------------------------------------------------------------

@njit(cache=True)
def dist(x, N):
    x %= N
    if x < 0:
        x += N
    return x if 2 * x <= N else N - x


@njit(cache=True)
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


@njit(cache=True)
def is_gcd_proper(w, L):
    k = w.shape[0]
    if L == 1:
        return False
    for i in range(k):
        g = L
        for j in range(k):
            if j != i:
                g = gcd(g, w[j] % L)
                if g == 1:
                    break
        if g > 1:
            return True
    return False


@njit(cache=True)
def lift_one(w, L, c, p, k1, out, nout0, maxout):
    """All (k,p,cL)-improper lifts w' = w + a*(L p), a in [0,c)^k, of the level-L vector w (assumed improper at L).
    k1 = k+1.  Writes rows into out starting at nout0; returns new count (may exceed maxout -> overflow).
    Times: b in [1, cLp), folded b <= cLp/2.  Times with c | b are times of level L (all covered already, since w is
    witness-free at level L).  For other b, coordinate i with digit a sits at w_i b + a b L p  (mod cLp).
    """
    k = w.shape[0]
    N = c * L * p
    # clause masks: for each relevant time, for each coordinate, bitmask over digits that cover
    # first collect clauses; abort early if an empty clause exists (time witnesses every lift)
    maxcl = N // 2 + 1
    cl = np.zeros((maxcl, k), dtype=np.int64)
    ncl = 0
    LP = L * p
    for b in range(1, N // 2 + 1):
        if b % c == 0:
            continue
        anyc = False
        for i in range(k):
            m = 0
            base = (w[i] * b) % N
            step = (b * LP) % N
            pos = base
            for a in range(c):
                if k1 * dist(pos, N) < N:
                    m |= (1 << a)
                pos = (pos + step) % N
            cl[ncl, i] = m
            if m != 0:
                anyc = True
        if not anyc:
            return nout0          # time b is a witness for every lift
        ncl += 1
    # DFS over coordinates 0..k-1.  clause j is decided once all coordinates with nonzero mask are assigned;
    # lastvar[j] = max i with mask != 0.
    lastvar = np.zeros(ncl, dtype=np.int64)
    for j in range(ncl):
        lv = -1
        for i in range(k):
            if cl[j, i] != 0:
                lv = i
        lastvar[j] = lv
    # bucket clauses by lastvar
    order = np.argsort(lastvar)
    starts = np.zeros(k + 1, dtype=np.int64)
    for j in range(ncl):
        starts[lastvar[j] + 1] += 1
    for i in range(k):
        starts[i + 1] += starts[i]
    # (starts[i], starts[i+1]) = clauses with lastvar == i, in sorted order
    digit = np.zeros(k, dtype=np.int64)
    # satisfied flags tracked via recomputation at check time
    nout = nout0
    i = 0
    digit[0] = -1
    while i >= 0:
        digit[i] += 1
        if digit[i] >= c:
            i -= 1
            continue
        # check clauses whose last var is i
        good = True
        for t in range(starts[i], starts[i + 1]):
            j = order[t]
            sat = False
            for q in range(i + 1):
                if (cl[j, q] >> digit[q]) & 1:
                    sat = True
                    break
            if not sat:
                good = False
                break
        if not good:
            continue
        if i == k - 1:
            # complete witness-free lift; gcd test at level cL
            wl = np.empty(k, dtype=np.int64)
            for q in range(k):
                wl[q] = w[q] + digit[q] * LP
            if not is_gcd_proper(wl, c * L):
                if nout < maxout:
                    for q in range(k):
                        out[nout, q] = wl[q]
                nout += 1
        else:
            i += 1
            digit[i] = -1
    return nout


@njit(cache=True)
def lift_one_dpll(w, L, c, p, k1, out, nout0, maxout):
    """Same output as lift_one, by clause branching.  Clause j (a time b with c not dividing b) is satisfied by
    the literals (i, a) with bit a of cl[j, i] set.  At a node: pick an unsatisfied clause with fewest available
    literals; branch t asserts literal t and (in later siblings) literal t is removed from the domain.
    When every clause is satisfied, every completion of the unassigned coordinates (within their domains) is a
    witness-free lift."""
    k = w.shape[0]
    N = c * L * p
    LP = L * p
    maxcl = N // 2 + 1
    cl = np.zeros((maxcl, k), dtype=np.int64)
    ncl = 0
    for b in range(1, N // 2 + 1):
        if b % c == 0:
            continue
        anyc = False
        step = (b * LP) % N
        for i in range(k):
            m = 0
            pos = (w[i] * b) % N
            for a in range(c):
                if k1 * dist(pos, N) < N:
                    m |= (1 << a)
                pos = (pos + step) % N
            cl[ncl, i] = m
            if m != 0:
                anyc = True
        if not anyc:
            return nout0
        ncl += 1
    full = (1 << c) - 1
    D = k + 2
    dom = np.zeros((D, k), dtype=np.int64)
    asg = np.full((D, k), -1, dtype=np.int64)
    litv = np.zeros((D, k * c), dtype=np.int64)
    litd = np.zeros((D, k * c), dtype=np.int64)
    nlit = np.zeros(D, dtype=np.int64)
    idx = np.zeros(D, dtype=np.int64)
    for i in range(k):
        dom[0, i] = full
    nout = nout0
    d = 0
    entering = True
    wl = np.empty(k, dtype=np.int64)
    free = np.empty(k, dtype=np.int64)
    cur = np.empty(k, dtype=np.int64)
    while d >= 0:
        if entering:
            emptydom = False
            for i in range(k):
                if asg[d, i] < 0 and dom[d, i] == 0:
                    emptydom = True
                    break
            if emptydom:
                d -= 1
                entering = False
                continue
            # find unsatisfied clause with fewest available literals
            bestj = -1
            bestn = 1 << 30
            for j in range(ncl):
                sat = False
                navail = 0
                for i in range(k):
                    m = cl[j, i]
                    if m == 0:
                        continue
                    if asg[d, i] >= 0:
                        if (m >> asg[d, i]) & 1:
                            sat = True
                            break
                    else:
                        x = m & dom[d, i]
                        while x:
                            navail += 1
                            x &= x - 1
                if sat:
                    continue
                if navail < bestn:
                    bestn = navail
                    bestj = j
                    if navail == 0:
                        break
            if bestj < 0:
                # all satisfied: enumerate completions
                nf = 0
                for i in range(k):
                    if asg[d, i] < 0:
                        free[nf] = i
                        nf += 1
                for i in range(k):
                    cur[i] = asg[d, i]
                # odometer over free coordinates' domains
                for t in range(nf):
                    i = free[t]
                    x = dom[d, i]
                    a = 0
                    while not ((x >> a) & 1):
                        a += 1
                    cur[i] = a
                while True:
                    for q in range(k):
                        wl[q] = w[q] + cur[q] * LP
                    if not is_gcd_proper(wl, c * L):
                        if nout < maxout:
                            for q in range(k):
                                out[nout, q] = wl[q]
                        nout += 1
                    # advance
                    t = 0
                    while t < nf:
                        i = free[t]
                        x = dom[d, i]
                        a = cur[i] + 1
                        while a < c and not ((x >> a) & 1):
                            a += 1
                        if a < c:
                            cur[i] = a
                            break
                        a = 0
                        while not ((x >> a) & 1):
                            a += 1
                        cur[i] = a
                        t += 1
                    if t == nf:
                        break
                d -= 1
                entering = False
                continue
            if bestn == 0:
                d -= 1
                entering = False
                continue
            n_ = 0
            for i in range(k):
                m = cl[bestj, i]
                if m != 0 and asg[d, i] < 0:
                    x = m & dom[d, i]
                    for a in range(c):
                        if (x >> a) & 1:
                            litv[d, n_] = i
                            litd[d, n_] = a
                            n_ += 1
            nlit[d] = n_
            idx[d] = 0
        # next branch at depth d
        found = False
        while idx[d] < nlit[d]:
            t = idx[d]
            idx[d] += 1
            i = litv[d, t]
            a = litd[d, t]
            if not ((dom[d, i] >> a) & 1):
                continue
            for q in range(k):
                dom[d + 1, q] = dom[d, q]
                asg[d + 1, q] = asg[d, q]
            asg[d + 1, i] = a
            dom[d + 1, i] = 1 << a
            dom[d, i] &= ~(1 << a)
            found = True
            break
        if found:
            d += 1
            entering = True
        else:
            d -= 1
            entering = False
    return nout


@njit(cache=True)
def lift_set(S, L, c, p, k1, maxout):
    out = np.zeros((maxout, S.shape[1]), dtype=np.int64)
    nout = 0
    for r in range(S.shape[0]):
        nout = lift_one_dpll(S[r], L, c, p, k1, out, nout, maxout)
        if nout > maxout:
            return out, nout
    return out[:nout], nout


@njit(cache=True)
def lift_set_simple(S, L, c, p, k1, maxout):
    out = np.zeros((maxout, S.shape[1]), dtype=np.int64)
    nout = 0
    for r in range(S.shape[0]):
        nout = lift_one(S[r], L, c, p, k1, out, nout, maxout)
        if nout > maxout:
            return out, nout
    return out[:nout], nout


@njit(cache=True)
def cascade_rows(rows, p, k1, levels_c, maxkeep):
    """For each level-1 row (improper multiset, classes 1..n), lift successively by the multipliers levels_c.
    Returns survive[r] = number of improper vectors at the final level (0 = eventually proper at some level),
    and died_at[r] = index of the lift at which the set became empty (-1 if never)."""
    R = rows.shape[0]
    survive = np.zeros(R, dtype=np.int64)
    died = np.full(R, -1, dtype=np.int64)
    for r in range(R):
        S = rows[r:r + 1].copy()
        L = 1
        for li in range(levels_c.shape[0]):
            c = levels_c[li]
            cap = 256
            while True:
                S2, cnt = lift_set(S, L, c, p, k1, cap)
                if cnt <= cap or cap >= maxkeep:
                    break
                cap = min(maxkeep, 4 * cnt)
            if cnt > maxkeep:
                survive[r] = -cnt
                break
            L *= c
            S = S2
            if cnt == 0:
                died[r] = li
                break
        if died[r] < 0 and survive[r] == 0:
            survive[r] = S.shape[0]
    return survive, died


# ----------------------------------------------------------------------------------------------
# brute-force checks (tests only)
# ----------------------------------------------------------------------------------------------

def brute_improper(w, L, p, k):
    N = L * p
    for b in range(N):
        if all((k + 1) * min((b * x) % N, N - (b * x) % N) >= N for x in w):
            return False
    if L > 1:
        for i in range(len(w)):
            g = L
            for j, x in enumerate(w):
                if j != i:
                    g = np.gcd(g, x)
            if g > 1:
                return False
    return True
