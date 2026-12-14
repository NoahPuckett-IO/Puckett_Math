import numpy as np, itertools
from functools import lru_cache
r = np.load('repdig_r.npy')
A = [0, 1, 10, 21, 320, 2219, 32218, 332217, 3332216]
def digits(M):  # positions 0.. of M
    return [int(ch) for ch in str(M)[::-1]]
def mincost(m, u):
    # m: digits at positions 1..P (list index 0 -> position 1); place x_k>=0 (k=1..P-1 moves from k+1 to k), sum u
    P = len(m)
    best = [10**9]
    @lru_cache(maxsize=None)
    def go(k, left, xprev):
        # decide x_k for position k (1-based index k), xprev = x_{k-1}
        if k == P:  # top position: x_P = 0
            if left: return 10**9
            c = m[k-1] - xprev
            return 10**9 if c < 0 else -(-c // 9)
        res = 10**9
        for x in range(left + 1):
            c = m[k-1] + 10 * x - xprev
            if c < 0: continue
            res = min(res, -(-c // 9) + go(k + 1, left - x, x))
        return res
    return go(1, u, 0)
def construct(N, tries=1):
    best = 10**9
    C = N % 10; found = 0
    while found < tries and C < 9 * 30 + 200:
        M = 9 * N + C; s = sum(digits(M))
        if C >= s:
            u = (C - s) // 9
            m = digits(M)[1:]
            best = min(best, mincost(m, u)); found += 1
        C += 10
    return best
bad = 0
for N in range(1, 400000):
    n = max(i for i in range(len(A)) if A[i] <= N)
    c1 = construct(N, 1)
    if c1 != r[N]:
        bad += 1
        if bad <= 15: print('N', N, 'r', r[N], 'C0-construction', c1, 'with 3 Cs', construct(N, 3))
print('mismatches C0-only:', bad)
