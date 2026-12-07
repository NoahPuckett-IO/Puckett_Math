"""Reproduce Dai–Li–Li–Yi (arXiv 2611.15110) Proposition 4.1: the averaged distortion sum for 9 | Q.

Float version (sanity reproduction, not a certificate). Paper's directed-rounding total: 0.999442814397167382.
Model (Section 4.1-4.2): branches mod 3; primes p >= 5 processed in order; X = tau(R) where R = prod q^{T_q},
P(T_q >= e) = c_q / q^e, D_q = T_q + 1. Stage bound (40):
    L_p <= c_p / (2(p-1)) * ( E(X - a_p)^+ + 2 E(X - a_p/2)^+ ),   a_p = delta_p (p-1),   c_p = 1/(1-delta_p).
For p <= 1e5 the distribution of the truncated X~ (multipliers D <= 10 kept, larger ones set to 1) is tracked on
7-smooth t <= 36000, and E(X-a)^+ <= EX - a + sum_{t<a} (a-t) P(X~ = t)  (eq. (18)).
For 1e5 < p <= 1e7: L_p <= (128/27) E X^3 / (p-1)^3 with c_p = 2. Tail p > 1e7: Lemma 2.10 with beta=15, l=13.
Usage: python repro_9divQ.py [table_overrides.json]
"""
import math
import sys

import numpy as np

# Table 2: (first prime, last prime, A_p)
TABLE2 = [(5, 5, 1), (7, 11, 2), (13, 19, 4), (23, 23, 6), (29, 31, 8), (37, 37, 9), (41, 43, 12), (47, 61, 16),
          (67, 67, 18), (71, 83, 24), (89, 113, 32), (127, 127, 40), (131, 157, 48), (163, 223, 64), (227, 233, 72),
          (239, 239, 80), (241, 293, 96), (307, 307, 120), (311, 419, 128), (421, 449, 144), (457, 457, 160),
          (461, 577, 192), (587, 587, 216), (593, 787, 256), (797, 859, 288), (863, 863, 320), (877, 1103, 384),
          (1109, 1117, 432), (1123, 1123, 480), (1129, 1493, 512), (1499, 1637, 576), (1657, 1667, 640),
          (1669, 2131, 768), (2137, 2153, 864), (2161, 2161, 960), (2179, 2843, 1024), (2851, 3163, 1152),
          (3167, 3209, 1280), (3217, 3217, 1296), (3221, 4099, 1536), (4111, 4153, 1728), (4157, 4157, 1792),
          (4159, 4177, 1920), (4201, 5443, 2048), (5449, 6053, 2304), (6067, 6151, 2560), (6163, 6163, 2592),
          (6173, 6173, 2880), (6197, 7879, 3072), (7883, 7993, 3456)]
H, DSTAR = 36000, 10


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]


def A_of(p):
    for lo, hi, A in TABLE2:
        if lo <= p <= hi: return A
    return None


def main():
    P = primes_upto(10 ** 7)
    P = P[P >= 5]
    # states: 7-smooth t <= H
    states = sorted({2 ** a * 3 ** b * 5 ** c * 7 ** d for a in range(16) for b in range(10) for c in range(7)
                     for d in range(6) if 2 ** a * 3 ** b * 5 ** c * 7 ** d <= H})
    idx = {t: i for i, t in enumerate(states)}
    tv = np.array(states, dtype=float)
    prob = np.zeros(len(states)); prob[idx[1]] = 1.0
    # transition index lists for d = 2..10
    trans = {d: [(idx[t], idx[t * d]) for t in states if t * d <= H] for d in range(2, DSTAR + 1)}
    trans = {d: (np.array([a for a, b in v]), np.array([b for a, b in v])) for d, v in trans.items()}
    M1 = M3 = 1.0
    S1 = S2 = S3 = 0.0
    for p in P:
        p = int(p)
        if p <= 100000:
            A = A_of(p)
            delta = A / (p - 1) if A is not None else 71 / 200
            c = 1 / (1 - delta)
            a = delta * (p - 1)
            def pos(aa):
                m = tv < aa
                return M1 - aa + float(np.sum((aa - tv[m]) * prob[m]))
            L = c / (2 * (p - 1)) * (pos(a) + 2 * pos(a / 2))
            S1 += L
            # update truncated distribution with D_p
            new = prob * (1 - c / p + c / p ** DSTAR)
            for d in range(2, DSTAR + 1):
                src, dst = trans[d]
                np.add.at(new, dst, prob[src] * (c * (p - 1) / p ** d))
            prob = new
        else:
            c = 2.0
            L = (128 / 27) * M3 / (p - 1) ** 3
            S2 += L
        M1 *= 1 + c / (p - 1)
        M3 *= 1 + c * (7 * p * p - 2 * p + 1) / (p - 1) ** 3
    b = len(P) + 1 - 1  # J = number of primes up to 1e7 (664579) including 2 and 3; paper uses J = 664579
    J = 664579; b = J - 1
    S3 = (128 / 27) * M3 / (b ** 2 * 13 ** 2 * 14)
    print(f"sum 5<=p<=1e5     : {S1:.15f}   (paper 0.995566393703960831)")
    print(f"sum 1e5<p<=1e7    : {S2:.15f}   (paper 0.003831404539065249)")
    print(f"tail p>1e7        : {S3:.15f}   (paper 0.000045016154141302)")
    print(f"TOTAL             : {S1 + S2 + S3:.15f}   (paper 0.999442814397167382)")


if __name__ == "__main__":
    main()
