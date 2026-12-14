import random, sys
from show10 import get_cycle
from gaptest import v2
n = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); want = int(sys.argv[3]); found = 0
for trial in range(400000):
    p = list(range(1, n + 1)); rng.shuffle(p)
    c = get_cycle(tuple(p[0::2]), tuple(p[1::2]), cap=400000)
    if not c: continue
    found += 1; gs = set()
    W = ''.join('A' if s[0][0] > s[1][0] else 'B' for s in c)
    for A, B in c:
        if A[0] == n: gs.add(len(A) + 1)
        elif B[0] == n: gs.add(len(B) + 1)
    print('cycle', found, 'P', len(c), 'gaps', sorted(gs), 'v2', sorted({v2(g) for g in gs}), 'oddruns', ('ABA' in W+W[:2]) or ('BAB' in W+W[:2])); sys.stdout.flush()
    if found >= want: break
