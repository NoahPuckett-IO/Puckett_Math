"""Bitset version of the minimal-cover enumeration (same search tree as lrc.enum_covers, faster per node).

Classes and times are bitsets.  av[d] = classes still available at depth d (not chosen, not excluded by sibling
order, not a forbidden partner of a chosen class).  candb[a] = classes covering time a.  forbb[s] = forbidden
partners of s (canonical second-element rule).
"""
import numpy as np
from numba import njit
from numba.extending import intrinsic
from numba.core import types, cgutils
from llvmlite import ir


@intrinsic
def hwpopc(typingctx, x):
    sig = types.int64(types.uint64)

    def codegen(context, builder, signature, args):
        fnty = ir.FunctionType(ir.IntType(64), [ir.IntType(64)])
        fn = cgutils.get_or_insert_function(builder.module, fnty, 'llvm.ctpop.i64')
        return builder.call(fn, args)
    return sig, codegen


@intrinsic
def hwctz(typingctx, x):
    sig = types.int64(types.uint64)

    def codegen(context, builder, signature, args):
        fnty = ir.FunctionType(ir.IntType(64), [ir.IntType(64), ir.IntType(1)])
        fn = cgutils.get_or_insert_function(builder.module, fnty, 'llvm.cttz.i64')
        return builder.call(fn, [args[0], ir.Constant(ir.IntType(1), 1)])
    return sig, codegen


def class_bitsets(cov, cand, ncand, n):
    Wc = (n + 1 + 63) // 64
    candb = np.zeros((n + 1, Wc), dtype=np.uint64)
    for a in range(1, n + 1):
        for j in range(ncand[a]):
            s = int(cand[a, j])
            candb[a, s >> 6] |= np.uint64(1) << np.uint64(s & 63)
    return candb


def forb_bitsets(forb, n):
    Wc = (n + 1 + 63) // 64
    fb = np.zeros((n + 1, Wc), dtype=np.uint64)
    for s in range(1, n + 1):
        for x in forb[s]:
            x = int(x)
            fb[s, x >> 6] |= np.uint64(1) << np.uint64(x & 63)
    return fb


@njit(cache=True)
def enum_covers2(cov, candb, full, kmax, chosen0, nch0, av0, out, maxout, stats, forbb, pack=False):
    n = cov.shape[0] - 1
    W = cov.shape[1]
    Wc = candb.shape[1]
    D = kmax + 2
    chosen = np.zeros(D, dtype=np.int64)
    c1 = np.zeros((D, W), dtype=np.uint64)
    c2 = np.zeros((D, W), dtype=np.uint64)
    av = np.zeros((D, Wc), dtype=np.uint64)
    U = np.zeros(W, dtype=np.uint64)
    c1s = np.zeros(W, dtype=np.uint64)
    c2s = np.zeros(W, dtype=np.uint64)
    btime = np.zeros(D, dtype=np.int64)
    topg = np.zeros(D + 1, dtype=np.int64)
    ucl = np.zeros(Wc, dtype=np.uint64)
    one = np.uint64(1)
    mcov = 0
    for s in range(1, n + 1):
        cc = 0
        for w in range(W):
            cc += hwpopc(cov[s, w])
        if cc > mcov:
            mcov = cc
    nout = 0
    for i in range(nch0):
        s = chosen0[i]
        chosen[i] = s
        for w in range(W):
            c2[nch0, w] |= c1[nch0, w] & cov[s, w]
            c1[nch0, w] |= cov[s, w]
    for w in range(Wc):
        av[nch0, w] = av0[w]
    d = nch0
    entering = True
    while True:
        if entering:
            stats[0] += 1
            if stats.shape[0] > 2 + kmax - d:
                stats[2 + kmax - d] += 1
            unc = 0
            for w in range(W):
                U[w] = full[w] & ~c1[d, w]
                unc += hwpopc(U[w])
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
                a0 = -1
                for w in range(W):
                    if U[w] != 0:
                        a0 = w * 64 + np.int64(hwctz(U[w]))
                        break
                for wc in range(Wc):
                    x = candb[a0, wc] & av[d, wc]
                    while x != 0:
                        s = wc * 64 + np.int64(hwctz(x))
                        x &= x - one
                        cov_all = True
                        for w in range(W):
                            if U[w] & ~cov[s, w]:
                                cov_all = False
                                break
                        if not cov_all:
                            continue
                        red = False
                        for i in range(d):
                            t = chosen[i]
                            pv = np.uint64(0)
                            for w in range(W):
                                pv |= cov[t, w] & ~(c2[d, w] | (c1[d, w] & cov[s, w]))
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
                ok = False
            elif ok:
                # rarest uncovered time
                best = -1
                bestc = 1 << 30
                for w in range(W):
                    x = U[w]
                    while x != 0:
                        a = w * 64 + np.int64(hwctz(x))
                        x &= x - one
                        cnt = 0
                        for wc in range(Wc):
                            cnt += hwpopc(candb[a, wc] & av[d, wc])
                        if cnt < bestc:
                            bestc = cnt
                            best = a
                            if cnt == 0:
                                break
                    if bestc == 0:
                        break
                if bestc != 0 and pack:
                    # packing bound: greedily collect uncovered times whose available candidate sets are pairwise
                    # disjoint; each needs its own class, so more than r of them is infeasible.
                    for wc in range(Wc):
                        ucl[wc] = np.uint64(0)
                    npk = 0
                    for w in range(W):
                        x = U[w]
                        while x != 0:
                            a = w * 64 + np.int64(hwctz(x))
                            x &= x - one
                            disj = True
                            for wc in range(Wc):
                                if candb[a, wc] & av[d, wc] & ucl[wc]:
                                    disj = False
                                    break
                            if disj:
                                for wc in range(Wc):
                                    ucl[wc] |= candb[a, wc] & av[d, wc]
                                npk += 1
                                if npk > r:
                                    break
                        if npk > r:
                            break
                    if npk > r:
                        bestc = 0
                if bestc == 0:
                    ok = False
                elif r == 2:
                    for wc in range(Wc):
                        x = candb[best, wc] & av[d, wc]
                        while x != 0:
                            s = wc * 64 + np.int64(hwctz(x))
                            x &= x - one
                            if not ((av[d, s >> 6] >> np.uint64(s & 63)) & one):
                                continue
                            av[d, s >> 6] &= ~(one << np.uint64(s & 63))
                            # remainder must fit in one class (each class covers exactly mcov times)
                            rem = 0
                            for w in range(W):
                                rem += hwpopc(U[w] & ~cov[s, w])
                            if rem > mcov:
                                continue
                            for w in range(W):
                                c2s[w] = c2[d, w] | (c1[d, w] & cov[s, w])
                                c1s[w] = c1[d, w] | cov[s, w]
                            if rem == 0:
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
                                    continue
                            a0 = -1
                            for w in range(W):
                                y = full[w] & ~c1s[w]
                                if y != 0:
                                    a0 = w * 64 + np.int64(hwctz(y))
                                    break
                            stats[0] += 1
                            if a0 < 0:
                                if nout < maxout:
                                    out[nout, 0] = d + 1
                                    for i in range(d):
                                        out[nout, 1 + i] = chosen[i]
                                    out[nout, 1 + d] = s
                                nout += 1
                                continue
                            for wc2 in range(Wc):
                                y = candb[a0, wc2] & av[d, wc2] & ~forbb[s, wc2]
                                while y != 0:
                                    t = wc2 * 64 + np.int64(hwctz(y))
                                    y &= y - one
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
                                            pv |= cov[u, w] & ~(c2s[w] | (c1s[w] & cov[t, w]))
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
                    ok = False
                else:
                    for t in range(r):
                        topg[t] = 0
                    for wc in range(Wc):
                        x = av[d, wc]
                        while x != 0:
                            s = wc * 64 + np.int64(hwctz(x))
                            x &= x - one
                            g = 0
                            for w in range(W):
                                g += hwpopc(cov[s, w] & U[w])
                            if g > topg[r - 1]:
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
        # next branch at depth d: smallest available candidate of btime[d]
        a = btime[d]
        found = False
        while True:
            s = -1
            for wc in range(Wc):
                x = candb[a, wc] & av[d, wc]
                if x != 0:
                    s = wc * 64 + np.int64(hwctz(x))
                    break
            if s < 0:
                break
            av[d, s >> 6] &= ~(one << np.uint64(s & 63))
            for w in range(W):
                c2[d + 1, w] = c2[d, w] | (c1[d, w] & cov[s, w])
                c1[d + 1, w] = c1[d, w] | cov[s, w]
            red = False
            for i in range(d):
                t = chosen[i]
                pv = np.uint64(0)
                for w in range(W):
                    pv |= cov[t, w] & ~c2[d + 1, w]
                if pv == 0:
                    red = True
                    break
            if red:
                continue
            for wc in range(Wc):
                av[d + 1, wc] = av[d, wc] & ~forbb[s, wc]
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
