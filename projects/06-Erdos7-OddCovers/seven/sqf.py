"""DLLY Section 6.2 squarefree recursion (float). k-th prime p_k; a_k = eta_k/(p_k(1-delta_k)).
L_k <= c_k*eta_k/p_k * E(2^S - excl_k - p_k delta_k/eta_k)^+ ."""
import numpy as np, math, sys
sys.path.insert(0, '..')
from engine import PR
N = 10 ** 6
from engine import primes_upto
P = np.array(primes_upto(16_000_000)[:N + 5], dtype=float)

def table1(k, p):
    if k <= 2: return 0.0
    for lo, hi, num in [(3, 4, 1), (5, 8, 4), (9, 12, 8), (13, 20, 16), (21, 33, 32), (34, 56, 64), (57, 96, 128),
                        (98, 166, 256), (173, 292, 512), (310, 500, 1024)]:
        if lo <= k <= hi: return num / p
    return 0.5

def run(delta_of, special=None, S=48, upto=N, tail=True):
    """special: dict k -> eta (reference measure on complement of 0 mod p_k). excl: empty subset excluded at k=3,4
    (moduli 5,7 < 10) -- for the special prime the empty subset IS the special modulus, also excluded."""
    special = special or {}
    u = np.zeros(S + 1); u[0] = 1.0
    M = R = 1.0; tot = 0.0
    pw = 2.0 ** np.arange(S + 1)
    for k in range(1, upto + 1):
        p = P[k - 1]; d = delta_of(k, p); eta = special.get(k, 1.0)
        c = 1 / (1 - d); a = eta * c / p
        if k >= 3:
            ex = 1.0 if k in (3, 4) else 0.0
            A = ex + p * d / eta
            # E(2^S - A)^+ = M - A + sum_{2^s<A} (A-2^s) u_s
            m = pw < A
            L = a * (M - A + float(np.sum((A - pw[m]) * u[m])))
            tot += L
        nu = u * (1 - a); nu[1:] += a * u[:-1]; u = nu
        M *= 1 + a; R *= 1 + 7 * a
    tl = 2 * R / (6075 * upto ** 2) if tail else 0.0
    return tot, R, tl, tot + tl

if __name__ == '__main__':
    print('m>=10 paper table:', run(table1), 'paper 0.999106529736774014 R 145782367956.37 total 0.999154523931985987')
