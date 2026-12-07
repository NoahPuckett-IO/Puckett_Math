"""Erdős 647 witness search: n = 720720*t with the 14 forced linear forms prime.

A witness is n > 24 with tau(n-k) <= k+2 for every 0 < k < n (equivalently max_{m<n} m+tau(m) <= n+2).
Step R2 of the site's reduction: for k in K1, if (720720/k)*t - 1 is prime then tau(n-k) <= k+2 automatically.
Stage 1 sieves t so all 14 forms have no prime factor <= SIEVE_P. Stage 2 screens every other shift k <= KMAX
with an exact lower bound on tau(n-k): small-prime factorization plus a Miller-Rabin test on the cofactor.
A survivor of stage 2 is logged as a CANDIDATE (it still needs the full check of shifts up to n^(1/6) and certificates).

Usage: python search.py <worker_index> <num_workers> <log_dir> [n_start, default 10**24]
"""
import math
import os
import sys
import time

import numpy as np

M = 720720  # 2^4 * 3^2 * 5 * 7 * 11 * 13
K1 = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24]
SIEVE_P = 100_000
KMAX = 3000
SMALL_P = 20_000
BLOCK = 50_000_000
N_START = 10**24


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i :: i] = False
    return np.nonzero(s)[0].tolist()


PRIMES = primes_upto(max(SIEVE_P, SMALL_P))
SIEVE_PRIMES = [p for p in PRIMES if M % p and p <= SIEVE_P]
SMALL = [p for p in PRIMES if p <= SMALL_P]
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_probable_prime(n):
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def tau_lower_bound(m):
    """Exact tau of the SMALL_P-smooth part times a lower bound for the rough cofactor."""
    t = 1
    for p in SMALL:
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            t *= e + 1
    if m == 1:
        return t
    if m < SMALL_P * SMALL_P or is_probable_prime(m):
        return 2 * t  # m is prime (no factor <= SMALL_P and m < SMALL_P^2), or a probable prime
    r = math.isqrt(m)
    if r * r == m:
        return 3 * t  # square of a rough number: at least 3 divisors
    return 4 * t  # composite, not a square, all factors > SMALL_P: at least 4 divisors


def screen(t):
    n = M * t
    for k in K1:
        if not is_probable_prime(n // k - 1):
            return ("form", k)
    for k in range(1, KMAX + 1):
        if k in K1:
            continue
        if tau_lower_bound(n - k) > k + 2:
            return ("shift", k)
    return None


def main():
    w, W, logdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    n_start = int(sys.argv[4]) if len(sys.argv) > 4 else N_START
    os.makedirs(logdir, exist_ok=True)
    log = open(os.path.join(logdir, f"worker{w}.log"), "a", encoding="utf-8")
    t_first = -(-n_start // M)
    roots = []
    for p in SIEVE_PRIMES:
        rs = set()
        for k in K1:
            c = (M // k) % p
            rs.add(pow(c, -1, p))
        roots.append((p, sorted(rs)))
    block = w
    tested = surv = 0
    start = time.time()
    while True:
        t0 = t_first + block * BLOCK
        alive = np.ones(BLOCK, dtype=bool)
        for p, rs in roots:
            base = t0 % p
            for r in rs:
                alive[(r - base) % p :: p] = False
        idx = np.nonzero(alive)[0]
        for i in idx.tolist():
            t = t0 + i
            res = screen(t)
            surv += 1
            if res is None:
                log.write(f"CANDIDATE t={t} n={M * t}\n")
                log.flush()
            elif res[0] == "shift" and res[1] >= 60:
                log.write(f"deep t={t} n={M * t} died at k={res[1]}\n")
                log.flush()
        tested += BLOCK
        elapsed = time.time() - start
        log.write(
            f"block {block} t0={t0} n0={M * t0} sieved={len(idx)} total_t={tested} "
            f"survivors={surv} rate={tested / elapsed:.3g} t/s\n"
        )
        log.flush()
        block += W


if __name__ == "__main__":
    main()
