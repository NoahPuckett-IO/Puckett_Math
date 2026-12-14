from math import floor, sqrt
from fractions import Fraction
N = 200000
a = [0]*(N+1)
for n in range(1, N+1):
    a[n] = n - a[a[n-1]//3]
c = (sqrt(21)-3)/2
print('a(N)/N', a[N]/N, 'c', c)
# test Beatty-type forms floor(c*n + s)
import itertools
best = None
for s in [i/100 for i in range(-100, 101)]:
    bad = sum(1 for n in range(N+1) if a[n] != floor(c*n + s))
    if best is None or bad < best[0]: best = (bad, s)
print('best floor(c n + s):', best)
dev = [a[n] - c*n for n in range(N+1)]
print('min/max a(n)-cn', min(dev), max(dev))
d = [a[n]-a[n-1] for n in range(1, N+1)]
print('increments set', set(d))
# run structure of increments
s = ''.join(str(x) for x in d[:120]); print(s)
