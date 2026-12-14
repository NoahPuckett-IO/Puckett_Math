import random, sys
from collections import Counter
from show10 import get_cycle
from gaptest import v2
rng = random.Random(7)
for n in range(5, 23):
    stats = Counter(); found = 0; nonconst = 0
    for trial in range(30000 if n < 16 else 8000):
        p = list(range(1, n + 1)); rng.shuffle(p)
        c = get_cycle(tuple(p[0::2]), tuple(p[1::2]), cap=400000)
        if not c: continue
        found += 1
        own = 0 if n in c[0][0] else 1
        M = max(c[0][1 - own]); gn = set(); gM = set()
        for st in c:
            if st[own][0] == n: gn.add(len(st[own]) + 1)
            if st[1 - own][0] == M: gM.add(len(st[1 - own]) + 1)
        if len(gn) > 1 or len(gM) > 1: nonconst += 1; continue
        a, b = min(gn), min(gM); stats[(a + b - n - 2 ** v2(n))] += 1
        if found >= 60: break
    print(n, 'cycles', found, 'nonconstant', nonconst, 'gA+gB-n-2^v distribution', dict(stats)); sys.stdout.flush()
