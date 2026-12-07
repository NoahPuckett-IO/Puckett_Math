"""Wheel sieve for search647: precomputed periodic patterns per group of primes, one AND per group per segment."""
import numpy as np

import search647 as s


def build_groups(sieve_p, max_period, seg):
    groups, cur, per = [], [], 1
    for p, rs in s.ROOTS_ALL:
        if p > sieve_p:
            break
        if cur and per * p > max_period:
            groups.append((per, cur)); cur, per = [], 1
        cur.append((p, rs)); per *= p
    if cur:
        groups.append((per, cur))
    pats = []
    for per, members in groups:
        pat = np.ones(per, dtype=bool)
        for p, rs in members:
            for r in rs:
                pat[r::p] = False
        ext = np.concatenate([pat] * (-(-(per + seg) // per)))[: per + seg]
        pats.append((per, ext))
    return pats


def sieve_block(t0, length, pats, seg):
    out = []
    buf = np.empty(seg, dtype=bool)
    for st in range(0, length, seg):
        L = min(seg, length - st)
        ts = t0 + st
        per, ext = pats[0]
        o = ts % per
        v = buf[:L]
        np.copyto(v, ext[o : o + L])
        for per, ext in pats[1:]:
            o = ts % per
            np.logical_and(v, ext[o : o + L], out=v)
        nz = np.flatnonzero(v)
        if nz.size:
            out.extend((nz + st).tolist())
    return out
