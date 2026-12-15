# Fractional Hall weights: find a solution preferring weight on the odd-part line neighbours, print the exceptions.
import sys, math
import highspy, numpy as np
from fractions import Fraction
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def op(x):
    a = 0
    while x % 2 == 0: x //= 2; a += 1
    return a, x
def run(n):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    E = [(x, o) for x in ev for o in od if adj(x, o)]
    idx = {e: i for i, e in enumerate(E)}
    h = highspy.Highs(); h.setOptionValue('output_flag', False)
    inf = highspy.kHighsInf
    cost = []
    for (x, o) in E:
        a, m = op(x)
        line = o in (((1 << a) - 1) * m, ((1 << a) + 1) * m)
        h.addVar(0, 1); cost.append(0.0 if line else 1.0)
    h.changeColsCost(len(E), np.arange(len(E), dtype=np.int32), np.array(cost))
    for x in ev:
        cols = [idx[(x, o)] for o in od if (x, o) in idx]
        h.addRow(1, 1, len(cols), np.array(cols, dtype=np.int32), np.ones(len(cols)))
    for o in od:
        nb = [x for x in ev if (x, o) in idx]; k = len(nb); best = []
        def rec(i, cur):
            if i == k:
                for y in nb:
                    if y not in cur and all(not adj(y, z) for z in cur): return
                best.append(list(cur)); return
            x = nb[i]
            if all(not adj(x, z) for z in cur): rec(i + 1, cur + [x])
            rec(i + 1, cur)
        rec(0, [])
        for I in best:
            if len(I) >= 2:
                cols = [idx[(x, o)] for x in I]
                h.addRow(-inf, 1, len(cols), np.array(cols, dtype=np.int32), np.ones(len(cols)))
    h.run()
    sol = h.getSolution().col_value
    print(n, h.modelStatusToString(h.getModelStatus()), 'off-line weight', round(h.getInfo().objective_function_value, 4))
    for x in ev:
        a, m = op(x)
        ws = [(o, round(sol[idx[(x, o)]], 3)) for o in od if (x, o) in idx and sol[idx[(x, o)]] > 1e-6]
        L, U = ((1 << a) - 1) * m, ((1 << a) + 1) * m
        tag = ''.join('L' if o == L else 'U' if o == U else '*' for o, w in ws)
        if '*' in tag or len(ws) > 1: print('  ', x, f'(2^{a}*{m})', ws, tag)
for n in [int(t) for t in sys.argv[1:]]: run(n)
