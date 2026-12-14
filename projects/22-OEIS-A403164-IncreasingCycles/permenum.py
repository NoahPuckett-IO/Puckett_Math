# Enumerate 123-avoiding perms with all cycles increasing; print structure stats (light: n <= 11).
import sys
from itertools import combinations
def cycles(p):
    n = len(p); seen = [0]*n; cs = []
    for s in range(n):
        if seen[s]: continue
        c = []; x = s
        while not seen[x]: seen[x] = 1; c.append(x); x = p[x]
        cs.append(c)
    return cs
def avoids123(p):
    import bisect
    # longest increasing subsequence < 3
    m1 = 10**9; m2 = 10**9
    for v in p:
        if v > m2: return False
        if v > m1: m2 = min(m2, v)
        else: m1 = v
    return True
def gen(n):
    # build perms whose cycles are fixed pts, 2-cycles, increasing 3-cycles (others contain 123)
    p = [None]*n
    def rec():
        try: s = p.index(None)
        except ValueError:
            yield tuple(p); return
        p[s] = s; yield from rec(); p[s] = None
        free = [x for x in range(s+1, n) if p[x] is None]
        for a in free:
            p[s] = a; p[a] = s; yield from rec(); p[s] = p[a] = None
        for a, b in combinations(free, 2):
            p[s] = a; p[a] = b; p[b] = s; yield from rec(); p[s] = p[a] = p[b] = None
    yield from rec()
from collections import Counter
for n in range(0, int(sys.argv[1]) + 1):
    good = [q for q in gen(n) if avoids123(q)]
    st = Counter()
    for q in good:
        cs = cycles(q)
        st[(sum(len(c)==1 for c in cs), sum(len(c)==3 for c in cs))] += 1
    print(n, len(good), dict(sorted(st.items())))
