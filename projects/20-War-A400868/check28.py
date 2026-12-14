import random, sys
from show10 import get_cycle
from levels import level_ok, histories
n = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); want = int(sys.argv[3])
found = 0
for trial in range(200000):
    p = list(range(1, n + 1)); rng.shuffle(p)
    c = get_cycle(tuple(p[0::2]), tuple(p[1::2]))
    if not c: continue
    found += 1
    P = len(c); W = ''.join('A' if s[0][0] > s[1][0] else 'B' for s in c)
    runs = []; i = 0
    Wr = W[W.index('A' if W[0]=='B' else 'B'):] + W[:W.index('A' if W[0]=='B' else 'B')]
    cur = 1
    for a, b in zip(Wr, Wr[1:]):
        if a == b: cur += 1
        else: runs.append(cur); cur = 1
    runs.append(cur)
    print('cycle', found, 'P', P, 'level1', level_ok(c, 1), 'level2', level_ok(c, 2), 'level3', level_ok(c, 3), 'runs', sorted(set(runs)))
    if found >= want: break
