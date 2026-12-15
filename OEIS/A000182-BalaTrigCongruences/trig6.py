"""Exact sequences from trigonometric e.g.f.s and tests of Bala's conjectures."""
from math import comb, gcd
import sys
NN = 2 * 260 + 3

def ratio_series(num_fn, den):  # f * D = num, D = sum den[k] x^{2k}/(2k)!, den[0] = 1
    f = [0] * NN
    for N in range(NN):
        s = num_fn(N)
        for k in range(1, N // 2 + 1):
            s -= comb(N, 2 * k) * den(k) * f[N - 2 * k]
        f[N] = s
    return f

odd_sign = lambda N, c: ((-1) ** ((N - 1) // 2) * c ** N) if N % 2 else 0
tanS = ratio_series(lambda N: odd_sign(N, 1), lambda k: (-1) ** k)              # tan x
A000182 = [None] + [tanS[2 * n - 1] for n in range(1, NN // 2)]                # offset 1
A002105 = [None] + [A000182[n] // 2 ** (n - 1) for n in range(1, NN // 2)]
s464 = ratio_series(lambda N: odd_sign(N, 1), lambda k: (-4) ** k)               # sin x / cos 2x
A000464 = [s464[2 * n + 1] for n in range(NN // 2 - 1)]                         # offset 0
s439 = ratio_series(lambda N: (odd_sign(N, 2) // 2) if N % 2 else 0, lambda k: (-9) ** k)  # sin 2x/(2 cos 3x)
A002439 = [s439[2 * n + 1] for n in range(NN // 2 - 1)]                          # offset 0
c436 = ratio_series(lambda N: (-1) ** (N // 2) if N % 2 == 0 else 0, lambda k: (-9) ** k)  # cos x / cos 3x
A000436 = [c436[2 * n] for n in range(NN // 2)]                                  # offset 0
# A002114: e.g.f. 1/(2(2cos x - 1)) even powers; h_N = [N=0]/2 - 2 sum_{k>=1} (-1)^k C(N,2k) h_{N-2k}; use 2h
h2 = [0] * NN
for N in range(0, NN, 2):
    s = 1 if N == 0 else 0
    for k in range(1, N // 2 + 1):
        s -= 2 * (-1) ** k * comb(N, 2 * k) * h2[N - 2 * k]
    h2[N] = s
A002114 = [None] + [h2[2 * n] // 2 for n in range(1, NN // 2)]  # h2 = 2h; data starts a(1)=1

print('data A000182', A000182[1:7]); print('data A002105', A002105[1:7]); print('data A000464', A000464[:6])
print('data A002439', A002439[:6]); print('data A000436', A000436[:6]); print('data A002114', A002114[1:7])

def phi(m): return sum(1 for t in range(1, m + 1) if gcd(t, m) == 1)
def eventual(seq, m):
    r = [x % m for x in seq]
    L = len(r)
    for P in range(1, 120):
        for s0 in range(0, 40):
            if all(r[i] == r[i + P] for i in range(s0, L - P)):
                return P, s0
    return None, None

M = range(2, 201)
for name, seq in (('A000182', A000182[1:]), ('A002105', A002105[1:]), ('A000464(n>=1)', A000464[1:]),
                  ('A002439', A002439), ('A000436', A000436), ('A002114', A002114[1:])):
    bad, pre = [], {}
    for m in M:
        P, s0 = eventual(seq, m)
        if P is None or phi(m) % P: bad.append((m, P))
        else: pre[m] = s0
    nonpure = [(m, pre[m]) for m in pre if pre[m] > 0]
    print(f'{name}: period | phi(m) all m<=200: {not bad} {bad[:4]}; max pre-period {max(pre.values())}; non-pure moduli (first 8): {nonpure[:8]}')

# Gauss congruences for shifts
def gauss(seq, off, shifts, name, exc=()):
    fails = []
    for i in shifts:
        for p in (2, 3, 5, 7, 11, 13):
            r = 1
            while p ** r <= 200:
                for n in range(1, 200):
                    a, b = n * p ** r + i, n * p ** (r - 1) + i
                    if a - off >= len(seq): break
                    if (seq[a - off] - seq[b - off]) % p ** r:
                        fails.append((i, p, n, r))
                r += 1
    print(f'{name} Gauss fails (i,p,n,r):', fails[:12], 'count', len(fails))

gauss(A000182[1:], 1, [0], 'A000182 i=0')
gauss(A000182[1:], 1, range(1, 6), 'A000182 i>=1')
gauss(A000464, 0, range(0, 6), 'A000464 i>=0')
gauss(A002439, 0, range(0, 6), 'A002439 i>=0')
gauss(A000436, 0, [0], 'A000436 i=0')
gauss(A002114[1:], 1, [0], 'A002114 i=0')
