# HEURISTIC upper estimate of the gain from state-dependent density multipliers kappa_p(Z_p) (not rigorous).
import numpy as np, sys
from engine import PR, D_dist, D_moments
def run_ideal(opt='B', d5=0.0, delta=0.3, H=200000, P1=20000, DS=12, ideal=True):
    prob = np.zeros(H + 1); prob[1] = 1.0
    def mult_const(q, g):
        nonlocal prob
        dist = D_dist(q, g, DS); new = np.zeros(H + 1)
        new[1] += 1 - sum(dist.values())
        for d, v in dist.items():
            idx = np.arange(1, H // d + 1); new[idx * d] += v * prob[idx]
        prob = new
    mult_const(3, 2.0)
    D3 = D_dist(3, 2.0, 200); c5 = 1 / (1 - d5)
    if opt == 'A': L5 = c5 * sum(pr * max(d / 4 - d5, 0) for d, pr in D3.items()); g5 = c5
    else: L5 = c5 * sum(pr * max((d - 1) / 3 - d5, 0) for d, pr in D3.items()); g5 = c5 * 4 / 3
    mult_const(5, g5)
    t = np.arange(H + 1, dtype=float)
    S = L5
    for p in PR:
        if p < 11: continue
        if p > P1: break
        c = 1 / (1 - delta); a = delta * (p - 1)
        z = t / (p - 1)
        L = c / (p - 1) * float(np.sum(np.maximum(t - a, 0) * prob))  # ignores mass > H (estimate)
        S += L
        g = np.where(z < delta, 1 / (1 - np.minimum(z, 0.999)), c) if ideal else np.full(H + 1, c)
        new = np.zeros(H + 1)
        tailmass = g / p ** DS
        new[1] += float(np.sum(prob * tailmass))
        new += prob * (1 - g / p)
        for d in range(2, DS):
            idx = np.arange(1, H // d + 1)
            new[idx * d] += prob[idx] * g[idx] * (p - 1) / p ** d
        prob = new
    lost = 1 - prob.sum()
    return S, lost
for ideal in (False, True):
    print('ideal' if ideal else 'plain', run_ideal(ideal=ideal), flush=True)
