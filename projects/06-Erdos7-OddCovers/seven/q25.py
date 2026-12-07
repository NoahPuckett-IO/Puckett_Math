# 25 | Q attempt: v5(Q)=1, branch on 4 classes mod 5 (Lemma 2.7, lambda* = 1/4): L_p <= c[(3/4)E(H-d)^+ + (1/4)E(2H-d)^+], H = X/(p-1)
from engine import *
import sys
def tot(delta_of, H=36000, P1=10 ** 5):
    e = Engine(H=H, DSTAR=10); S = 0.0; S2 = 0.0
    z = np.linspace(1e-3, 5, 200000); d = 0.5; K = float(np.max((0.75 * np.maximum(z - d, 0) + 0.25 * np.maximum(2 * z - d, 0)) / z ** 3)) * (1 + 1e-6)
    for p in PR:
        if p == 2 or p == 5: continue
        d = delta_of(p); c = 1 / (1 - d)
        if p <= P1:
            a = d * (p - 1)
            L = c / (p - 1) * (0.75 * e.Epos(a) + 0.5 * e.Epos(a / 2))
            S += L
            e.mult(D_dist(p, c, 11), *D_moments(p, c))
        else:
            # (3/4)(z-d)^+ + (1/4)(2z-d)^+ <= K z^3 ; K = max over z
            S2 += c * K * e.M3 / (p - 1) ** 3
            m1, m3 = D_moments(p, c); e.M1 *= m1; e.M3 *= m3
    return S, S2, S + S2
sys.path.insert(0,'..'); import repro_9divQ as r9
def paper(p):
    A = r9.A_of(p); return A / (p - 1) if A is not None else (71 / 200 if p <= 10 ** 5 else 0.5)
for d3 in (0.25, 0.4, 0.5):
    print('d3', d3, tot(lambda p, d3=d3: d3 if p == 3 else paper(p)), flush=True)
