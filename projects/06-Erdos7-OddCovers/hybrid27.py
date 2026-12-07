"""Hybrid bound for 27 | Q (odd distinct coverings), extending Dai–Li–Li–Yi's 9 | Q argument.

Assume v_3(Q) = 2. Branch on the two residue classes mod 3 left by the class mod 3; on branch r write x = 3t + r.
Reduced moduli on a branch: m (from 3∤m, shared by both branches), m (from 3m on its branch), 3m (from 9m on its
branch). The single pure class mod 9 becomes a pure class mod 3 on one branch; condition it away, so the inner
3-digit has gamma_3 = 3/2 (used on both branches). With I = 1{T_3 = 1}, P(I = 1) = 1/2, and H = tau(R')/(p-1):
  S_A <= H,  X3_1 + X3_2 <= H,  X9_1 + X9_2 <= I*H.
Worst vertex of the convexity step: all on one branch, so the averaged stage bound is
  L_p <= c_p/(p-1) * [ (1/4)E(3X-a)^+ + (1/4)E(2X-a)^+ + (1/2)E(X-a)^+ ],  a = delta_p (p-1),  X = tau(R').
Same comparison distribution and recursions as the 9 | Q proof (primes p >= 5, gamma_p = c_p).
Usage: python hybrid27.py            -> total with the paper's deltas, then a coordinate-descent retune of A_p
"""
import json
import sys

import numpy as np

import repro_9divQ as r

P = r.primes_upto(10 ** 7); P = P[P >= 5]
PS = [int(p) for p in P if p <= 100000]
STATES = sorted({2 ** a * 3 ** b * 5 ** c * 7 ** d for a in range(16) for b in range(10) for c in range(7)
                 for d in range(6) if 2 ** a * 3 ** b * 5 ** c * 7 ** d <= r.H})
IDX = {t: i for i, t in enumerate(STATES)}
TV = np.array(STATES, float)
TRANS = {d: (np.array([IDX[t] for t in STATES if t * d <= r.H]), np.array([IDX[t * d] for t in STATES if t * d <= r.H]))
         for d in range(2, 11)}
WEIGHTS = {"hybrid27": [(3, 0.25), (2, 0.25), (1, 0.5)], "depth1": [(2, 0.5), (1, 0.5)]}


def tail_K(w):
    z = np.linspace(1e-4, 6, 400000)
    f = sum(c * np.maximum(k * z - 0.5, 0) for k, c in w)
    return float(np.max(f / z ** 3)) * (1 + 1e-7)


def total(delta_of, mode="hybrid27"):
    w = WEIGHTS[mode]
    K = tail_K(w)
    prob = np.zeros(len(STATES)); prob[IDX[1]] = 1.0
    M1 = M3 = 1.0; S = 0.0
    for p in P:
        p = int(p)
        if p <= 100000:
            delta = delta_of(p); c = 1 / (1 - delta); a = delta * (p - 1)
            for k, cw in w:
                m = k * TV < a
                S += c / (p - 1) * cw * (k * M1 - a + float(np.sum((a - k * TV[m]) * prob[m])))
            new = prob * (1 - c / p + c / p ** 10)
            for d in range(2, 11):
                s, t = TRANS[d]; np.add.at(new, t, prob[s] * (c * (p - 1) / p ** d))
            prob = new
        else:
            c = 2.0; S += c * K * M3 / (p - 1) ** 3
        M1 *= 1 + c / (p - 1); M3 *= 1 + c * (7 * p * p - 2 * p + 1) / (p - 1) ** 3
    S += 2 * K * M3 / (664578 ** 2 * 13 ** 2 * 14)
    return S


def paper_delta(p):
    A = r.A_of(p)
    return A / (p - 1) if A is not None else 71 / 200


if __name__ == "__main__":
    print("depth1 check (should be ~0.9994428):", round(total(paper_delta, "depth1"), 7))
    print("hybrid27 with paper deltas:", round(total(paper_delta, "hybrid27"), 6))
