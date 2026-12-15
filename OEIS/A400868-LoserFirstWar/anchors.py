import random, sys
from show10 import get_cycle
from gaptest import v2
n = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); want = int(sys.argv[3]); found = 0
for trial in range(400000):
    p = list(range(1, n + 1)); rng.shuffle(p)
    c = get_cycle(tuple(p[0::2]), tuple(p[1::2]), cap=400000)
    if not c: continue
    found += 1
    own_n = 0 if n in c[0][0] else 1
    M = max(c[0][1 - own_n]); gn = []; gM = []
    for A, B in c:
        piles = (A, B)
        if piles[own_n][0] == n: gn.append(len(piles[own_n]) + 1)
        if piles[1 - own_n][0] == M: gM.append(len(piles[1 - own_n]) + 1)
    print('cycle', found, 'P', len(c), 'M', M, 'gaps n', gn[:12], 'gaps M', gM[:12]); sys.stdout.flush()
    if found >= want: break
