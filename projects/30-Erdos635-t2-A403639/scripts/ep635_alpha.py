# Test the sufficient condition: for every non-power-of-2 even x <= n,
#   sum over odd neighbours o <= n of 1/alpha(G[N_even(o) cap [1,n]]) >= 1.
# If true for n, then every independent set of evens E has |N(E)| >= |E| (discharging).
import sys, math
from fractions import Fraction as Fr
from functools import lru_cache
def odd_divs(m):
    return [d for d in range(3, m + 1, 2) if m % d == 0]
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def alpha(vs):
    vs = list(vs); best = 0
    k = len(vs)
    for mask in range(1 << k):
        S = [vs[i] for i in range(k) if mask >> i & 1]
        if len(S) <= best: continue
        if all(not adj(S[i], S[j]) for i in range(len(S)) for j in range(i + 1, len(S))): best = len(S)
    return best
def check(n, verbose=False):
    A = {}
    for o in range(3, n + 1, 2):
        N = sorted({o + s * d for d in odd_divs(o) for s in (1, -1) if 2 <= o + s * d <= n})
        A[o] = (alpha(N), N)
    bad = []
    for x in range(6, n + 1, 2):
        m = x
        while m % 2 == 0: m //= 2
        if m == 1: continue
        tot = Fr(0)
        for d in odd_divs(m):
            for o in (x - d, x + d):
                if 1 <= o <= n and o in A: tot += Fr(1, A[o][0])
        if tot < 1: bad.append((x, tot))
    return bad
for n in [int(a) for a in sys.argv[1:]]:
    b = check(n); print(n, 'bad', len(b), b[:12], flush=True)
