import random, sys
from show10 import get_cycle
n = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
while True:
    p = list(range(1, n + 1)); rng.shuffle(p)
    c = get_cycle(tuple(p[0::2]), tuple(p[1::2]))
    if c: break
P = len(c); W = ''.join('A' if s[0][0] > s[1][0] else 'B' for s in c); L = [len(s[0]) for s in c]
print('P', P); print('W', W); print('L', L)
# pick block start: t where L%4==0 class
for r in range(4):
    if all(L[t] % 4 == 0 for t in range(r, P, 4)): print('block-start class', r)
r0 = [r for r in range(4) if all(L[t] % 4 == 0 for t in range(r, P, 4))][0]
for t in range(r0, min(P, r0 + 48), 4):
    A, B = c[t]
    print(t, 'A', [A[i:i+4] for i in range(0, len(A), 4)], 'B', [B[i:i+4] for i in range(0, len(B), 4)], W[t:t+4])
