# Test simple explicit weightings: x = 2^a m, lower L=(2^a-1)m, upper U=(2^a+1)m.
# Pattern P1: w(x,L)=w(x,U)=1/2 if U<=n else w(x,L)=1.
# Report, for each odd o, the max over independent sets I of evens of the load on o.
import sys, math
from fractions import Fraction as Fr
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def op(x):
    a = 0
    while x % 2 == 0: x //= 2; a += 1
    return a, x
def maxload(items):   # items: list of (x, weight); max weight independent subset
    best = Fr(0)
    k = len(items)
    def rec(i, cur, val):
        nonlocal best
        if val > best: best = val
        if i == k: return
        x, w = items[i]
        if all(not adj(x, z) for z in cur): rec(i + 1, cur + [x], val + w)
        rec(i + 1, cur, val)
    rec(0, [], Fr(0)); return best
def run(n, pattern):
    pw = {1 << k for k in range(40)}
    load = {}
    for x in range(2, n + 1, 2):
        if x in pw: continue
        a, m = op(x)
        L, U = ((1 << a) - 1) * m, ((1 << a) + 1) * m
        for o, w in pattern(n, x, a, m, L, U):
            load.setdefault(o, []).append((x, w))
    bad = []
    for o, items in sorted(load.items()):
        ml = maxload(items)
        if ml > 1: bad.append((o, ml, items))
    return bad
def P1(n, x, a, m, L, U):
    return [(L, Fr(1, 2)), (U, Fr(1, 2))] if U <= n else [(L, Fr(1))]
for n in [int(t) for t in sys.argv[1:]]:
    bad = run(n, P1)
    print(n, 'P1 overloaded odds:', len(bad), [(o, str(v), [(x, str(w)) for x, w in it]) for o, v, it in bad[:6]], flush=True)
