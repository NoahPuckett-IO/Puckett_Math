"""Faster Erdős 647 witness search (same math as search.py, cache-friendly sieve).

Changes from search.py: the stage-1 sieve runs in SEG-sized segments that fit in cache and only uses
primes up to SIEVE_P = 10**4 (larger primes remove almost nothing and cost Python overhead; the extra
survivors are rejected by the same exact stage-2 screen). Coverage bookkeeping is identical: blocks of
BLOCK values of t starting at t = ceil(n_start / 720720), interleaved across workers.

Usage: python search2.py <worker_index> <num_workers> <log_dir> <n_start>
"""
import os
import sys
import time

import numpy as np

import search as base

M, K1 = base.M, base.K1
SIEVE_P = 10_000
SEG = 1 << 20
BLOCK = base.BLOCK  # 5e7, a multiple-free size; must stay divisible by SEG? (not required)

SIEVE_PRIMES = [p for p in base.SIEVE_PRIMES if p <= SIEVE_P]
ROOTS = []
for p in SIEVE_PRIMES:
    rs = sorted({pow((M // k) % p, -1, p) for k in K1})
    ROOTS.append((p, rs))


def sieve_block(t0, length):
    """Indices i in [0, length) with every forced form free of primes <= SIEVE_P."""
    out = []
    seg = np.empty(SEG, dtype=bool)
    for s in range(0, length, SEG):
        L = min(SEG, length - s)
        view = seg[:L]
        view[:] = True
        ts = t0 + s
        for p, rs in ROOTS:
            b = ts % p
            for r in rs:
                view[(r - b) % p :: p] = False
        nz = np.flatnonzero(view)
        if nz.size:
            out.extend((nz + s).tolist())
    return out


def main():
    w, W, logdir, n_start = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    os.makedirs(logdir, exist_ok=True)
    log = open(os.path.join(logdir, f"worker{w}.log"), "a", encoding="utf-8")
    t_first = -(-n_start // M)
    block, tested, surv, start = w, 0, 0, time.time()
    while True:
        t0 = t_first + block * BLOCK
        idx = sieve_block(t0, BLOCK)
        for i in idx:
            t = t0 + i
            res = base.screen(t)
            surv += 1
            if res is None:
                log.write(f"CANDIDATE t={t} n={M * t}\n")
                log.flush()
            elif res[0] == "shift" and res[1] >= 60:
                log.write(f"deep t={t} n={M * t} died at k={res[1]}\n")
                log.flush()
        tested += BLOCK
        el = time.time() - start
        log.write(
            f"block {block} t0={t0} n0={M * t0} sieved={len(idx)} total_t={tested} "
            f"survivors={surv} rate={tested / el:.3g} t/s\n"
        )
        log.flush()
        block += W


if __name__ == "__main__":
    main()
