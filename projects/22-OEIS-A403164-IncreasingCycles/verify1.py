# Count single-3-cycle perms from the structural characterization and compare with brute force c1(n).
from math import comb
from itertools import permutations
from functools import lru_cache
def av123(p):
    m1 = m2 = 10**9
    for v in p:
        if v > m2: return False
        if v > m1: m2 = min(m2, v)
        else: m1 = v
    return True
Q = 12
avs = {q: [p for p in permutations(range(q)) if av123(p)] for q in range(0, 9)}
def M(q, j):   # 123-avoiders of size q whose entries at positions j..q-1 (0-based) are decreasing
    return sum(all(p[i] > p[i + 1] for i in range(j, q - 1)) for p in avs[q])
cat = lambda q: comb(2 * q, q) // (q + 1)
def N(p, q):
    if p == 0: return cat(q)
    return sum(comb(p - 1 + q - j, q - j) * M(q, j) for j in range(q + 1))
def count_r0(n, p_pos_only=False):
    tot = 0
    for p in range(0, n):
        if p_pos_only and p == 0: continue
        for q in range(0, 9):
            for beta in range(0, n):
                for gamma in range(p, n):
                    if 3 + beta + p + q + gamma + q == n:
                        tot += comb(gamma, p) * N(p, q)
    return tot
c1 = [0,0,0,1,2,6,12,28,54,115,218,447,844,1703,3222,6457]
for n in range(3, 16):
    r0 = count_r0(n); both0 = r0 - count_r0(n, True)
    print(n, 2 * r0 - both0, c1[n])
