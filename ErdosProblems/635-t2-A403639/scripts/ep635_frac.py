# Fractional Hall certificate for Claim A: weights w(x,o) on even-odd edges with
#   sum_o w(x,o) = 1 for every non-pow2 even x <= n, and
#   for every odd o and every independent set I of evens adjacent to o: sum_{x in I} w(x,o) <= 1.
import sys, math, itertools
import highspy
import numpy as np
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def run(n):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    E = [(x, o) for x in ev for o in od if adj(x, o)]
    idx = {e: i for i, e in enumerate(E)}
    h = highspy.Highs(); h.setOptionValue('output_flag', False)
    inf = highspy.kHighsInf
    for _ in E: h.addVar(0, 1)
    for x in ev:
        cols = [idx[(x, o)] for o in od if (x, o) in idx]
        h.addRow(1, 1, len(cols), np.array(cols, dtype=np.int32), np.ones(len(cols)))
    nrows = 0
    for o in od:
        nb = [x for x in ev if (x, o) in idx]
        # enumerate maximal independent sets of nb (small)
        k = len(nb)
        for r in range(1, k + 1):
            pass
        best = []
        def rec(i, cur):
            if i == k:
                # maximal check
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
                h.addRow(-inf, 1, len(cols), np.array(cols, dtype=np.int32), np.ones(len(cols))); nrows += 1
    h.run()
    return h.getModelStatus(), h, E
for n in [int(a) for a in sys.argv[1:]]:
    st, h, E = run(n)
    print(n, h.modelStatusToString(st), flush=True)
