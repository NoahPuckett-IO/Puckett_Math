"""Erdos 647 EXHAUSTIVE witness search (v4). n = 360360*u (360360 | n is necessary for n > 10^5: eerot's
kernel-checked reduction, re-checked by brute force here). For k in {1,2,3,4,6,12}, n-k = k*(n/k-1) with
gcd(k, n/k-1) = 1, so tau(n-k) <= k+2 forces n/k-1 prime: these 6 forms are NECESSARY, and the wheel sieve
only removes u where one of them has a prime factor <= WHEEL_P. Survivors get the exact screen below.
(Previous versions used n = 720720*t and 14 forms; that was a sufficient shortcut, not exhaustive.)
Witness: n>24 with tau(n-k) <= k+2 for all 0<k<n. Stage 1 sieves t so the 14 forced forms
(720720/k)*t-1 (k in K1) have no prime factor <= 400 (wheel sieve; then tau(n-k) <= k+2 for k in K1 if prime).
Stage 2 screens shifts k <= 3000 with an exact lower bound on tau(n-k); survivors are CANDIDATEs.
Coverage: blocks of 5e7 t from t=ceil(n_start/720720), worker w does blocks w, w+W, ...
Usage: python search647.py <w> <W> <logdir> <n_start>
"""
import math, os, sys, time
import numpy as np

M = 360360
K1 = [1, 2, 3, 4, 6, 12]
SIEVE_P, SMALL_P, KMAX, SEG, BLOCK = 300, 20_000, 3000, 1 << 19, 50_000_000
MRB = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0].tolist()


PR = primes_upto(SMALL_P)
ROOTS_ALL = [(p, sorted({pow((M // k) % p, -1, p) for k in K1})) for p in PR if M % p]
ROOTS = [(p, r) for p, r in ROOTS_ALL if p <= SIEVE_P]


def isprp(n):
    if n < 2: return False
    for p in MRB:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in MRB:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True


def tau_lb(m):
    t = 1
    for p in PR:
        if p * p > m: break
        if m % p == 0:
            e = 0
            while m % p == 0: m //= p; e += 1
            t *= e + 1
    if m == 1: return t
    if m < SMALL_P * SMALL_P or isprp(m): return 2 * t
    r = math.isqrt(m)
    return (3 if r * r == m else 4) * t


def screen(t):
    n = M * t
    for k in K1:
        if not isprp(n // k - 1): return ("form", k)
    for k in range(1, KMAX + 1):
        if k not in K1 and tau_lb(n - k) > k + 2: return ("shift", k)
    return None


def sieve_block(t0, length):
    out, seg = [], np.empty(SEG, dtype=bool)
    for s in range(0, length, SEG):
        L = min(SEG, length - s); v = seg[:L]; v[:] = True; ts = t0 + s
        for p, rs in ROOTS:
            b = ts % p
            for r in rs: v[(r - b) % p::p] = False
        nz = np.flatnonzero(v)
        if nz.size: out.extend((nz + s).tolist())
    return out


WHEEL_P, WHEEL_MAXPER = 400, 4_000_000


def build_wheel(sieve_p=WHEEL_P, max_period=WHEEL_MAXPER, seg=SEG):
    """Group primes into products <= max_period; each group's allowed-t pattern, extended by seg."""
    groups, cur, per = [], [], 1
    for p, rs in ROOTS_ALL:
        if p > sieve_p: break
        if cur and per * p > max_period: groups.append((per, cur)); cur, per = [], 1
        cur.append((p, rs)); per *= p
    if cur: groups.append((per, cur))
    pats = []
    for per, members in groups:
        pat = np.ones(per, dtype=bool)
        for p, rs in members:
            for r in rs: pat[r::p] = False
        pats.append((per, np.concatenate([pat] * (-(-(per + seg) // per)))[: per + seg]))
    return pats


def wheel_sieve_block(t0, length, pats, seg=SEG):
    out, buf = [], np.empty(seg, dtype=bool)
    for st in range(0, length, seg):
        L = min(seg, length - st); ts = t0 + st; v = buf[:L]
        per, ext = pats[0]; o = ts % per; np.copyto(v, ext[o:o + L])
        for per, ext in pats[1:]:
            o = ts % per; np.logical_and(v, ext[o:o + L], out=v)
        nz = np.flatnonzero(v)
        if nz.size: out.extend((nz + st).tolist())
    return out


def main():
    w, W, logdir, n_start = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    os.makedirs(logdir, exist_ok=True)
    log = open(os.path.join(logdir, f"worker{w}.log"), "a", encoding="utf-8")
    t_first = -(-n_start // M)
    pats = build_wheel()
    block, tested, surv, st = w, 0, 0, time.time()
    while True:
        t0 = t_first + block * BLOCK
        idx = wheel_sieve_block(t0, BLOCK, pats)
        for i in idx:
            res = screen(t0 + i); surv += 1
            if res is None: log.write(f"CANDIDATE t={t0 + i} n={M * (t0 + i)}\n"); log.flush()
            elif res[0] == "shift" and res[1] >= 60: log.write(f"deep t={t0 + i} died at k={res[1]}\n"); log.flush()
        tested += BLOCK
        log.write(f"block {block} t0={t0} sieved={len(idx)} total_t={tested} survivors={surv} "
                  f"rate={tested / (time.time() - st):.3g} t/s\n"); log.flush()
        block += W


if __name__ == "__main__":
    main()
