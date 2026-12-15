import random, sys
from show10 import get_cycle
n = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
for trial in range(400000):
    p = list(range(1, n + 1)); rng.shuffle(p)
    c = get_cycle(tuple(p[0::2]), tuple(p[1::2]))
    if not c: continue
    P = len(c); W = ''.join('A' if s[0][0] > s[1][0] else 'B' for s in c)
    if 'ABA' in W + W[:2] or 'BAB' in W + W[:2] or n % 2:
        L = [len(s[0]) for s in c]
        print('P', P); print(W[:120]); print(L[:120])
        for t in range(0, 24):
            A, B = c[t]; print(t, A, '|', B, W[t])
        break
