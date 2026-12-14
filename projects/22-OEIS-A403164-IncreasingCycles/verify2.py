from math import comb
from itertools import permutations
def av123(p):
    m1 = m2 = 10**9
    for v in p:
        if v > m2: return False
        if v > m1: m2 = min(m2, v)
        else: m1 = v
    return True
avs = {m: [p for p in permutations(range(m)) if av123(p)] for m in range(0, 10)}
def Z(P, R, q):
    m = P + q + R; tot = 0
    for h in avs[m]:
        pos = [h.index(v) for v in range(P)]
        if any(pos[i] < pos[i + 1] for i in range(P - 1)): continue      # values 0..P-1 must appear decreasingly
        tail = h[m - R:]
        if any(v < P for v in tail): continue
        if any(tail[i] < tail[i + 1] for i in range(R - 1)): continue
        tot += 1
    return tot
c2 = [0,0,0,0,0,0,1,2,8,14,41,68,179,290,731,1172]
core = {}
for P in range(5):
    for R in range(5):
        for q in range(5):
            if P + R + q <= 9: core[(P, R, q)] = Z(P, R, q)
def K2(t):   # number of cores with P+q+R+s13+s35 = t (core size 6+2t)
    tot = 0
    for (P, R, q), z in core.items():
        rest = t - P - R - q
        if rest < 0: continue
        for s13 in range(rest + 1):
            s35 = rest - s13
            tot += z * comb(s13 + R, s13) * comb(s13 + s35, s13) * comb(P + s35, P)
    return tot
k2 = {6 + 2 * t: K2(t) for t in range(0, 5)}
print('core counts', k2, ' expected C(2k-3,k-3):', {2 * k: comb(2 * k - 3, k - 3) for k in range(3, 8)})
for n in range(6, 16):
    v = sum(k2.get(s, 0) * (n - s + 1) for s in range(6, n + 1))
    print(n, v, c2[n])
print('Z table (P,R,q):', {k: v for k, v in core.items() if sum(k) <= 4})
