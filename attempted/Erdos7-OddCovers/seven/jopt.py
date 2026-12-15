import numpy as np, json, sys
from sqf import run, table1, P
TF = (0.9991545255520151 - 0.9955827083207476) / 171432783.61513776
SP = {4: 7 / 6}
K = 3000
def base_j(k):
    d = table1(k, P[k - 1])
    if d == 0.5 or d == 0: return None
    return int(round(np.log2(d * P[k - 1])))
J = {k: base_j(k) for k in range(3, 501)}
def dl(k, p):
    if k <= 2: return 0.0
    j = J.get(k, None)
    if k > 500 or j is None: return 0.5
    return min(0.5, 2.0 ** j / p) if j >= 0 else 0.0
def f():
    tot, R, _, _ = run(dl, special=SP, upto=K, tail=False); return tot + R * TF
best = f(); print('start', best, flush=True)
for sweep in range(3):
    for k in range(3, 120):
        cur = J[k]
        for cand in [None, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8]:
            if cand == cur: continue
            if cand is not None and 2.0 ** cand / P[k - 1] > 0.5: continue
            J[k] = cand; v = f()
            if v < best - 1e-9: best, cur = v, cand
        J[k] = cur
    print('sweep', sweep, best, {k: J[k] for k in range(3, 40)}, flush=True)
json.dump({str(k): J[k] for k in J}, open('jopt_m7.json', 'w'))
