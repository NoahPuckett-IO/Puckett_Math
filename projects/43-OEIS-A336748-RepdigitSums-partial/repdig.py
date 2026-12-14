import numpy as np, sys
LIM = int(sys.argv[1])
reps = sorted({d * int('1' * k) for k in range(1, 9) for d in range(1, 10) if d * int('1' * k) <= LIM})
INF = 99
r = np.full(LIM + 1, INF, dtype=np.int8); r[0] = 0
layer = np.zeros(LIM + 1, dtype=bool); layer[0] = True
seen = layer.copy()
t = 0
while not seen.all():
    t += 1
    nxt = np.zeros_like(layer)
    for p in reps:
        nxt[p:] |= layer[:LIM + 1 - p]
    nxt &= ~seen
    r[nxt] = t; seen |= nxt; layer = nxt
    first = int(np.argmax(nxt)) if nxt.any() else -1
    print('r =', t, 'first N =', first, 'count', int(nxt.sum()), flush=True)
np.save('repdig_r.npy', r)
