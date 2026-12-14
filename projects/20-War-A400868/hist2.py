import sys, random
from collections import Counter
from show10 import get_cycle
from levels import histories
def run(n, k, seed, want):
    rng = random.Random(seed); found = 0
    for trial in range(300000):
        p = list(range(1, n + 1)); rng.shuffle(p)
        c = get_cycle(tuple(p[0::2]), tuple(p[1::2]))
        if not c: continue
        P = len(c); W = ''.join('A' if s[0][0] > s[1][0] else 'B' for s in c)
        runs = set(); cur = 1; Wr = W + W
        st = W.index('A' if W[0] == 'B' else 'B')
        Ws = W[st:] + W[:st]
        for a, b in zip(Ws, Ws[1:]):
            if a == b: cur += 1
            else: runs.add(cur); cur = 1
        runs.add(cur)
        H = histories(c, k); cnt = Counter()
        for t in range(P):
            A, B = c[t]; ha, hb = H[t]
            wh = ha if A[0] > B[0] else hb; lh = hb if A[0] > B[0] else ha
            cnt[(''.join(wh), ''.join(lh))] += 1
        print('n', n, 'P', P, 'runs', sorted(runs), 'winner-hist vs loser-hist', dict(cnt))
        found += 1
        if found >= want: break
run(int(sys.argv[1]), int(sys.argv[2]), 1, int(sys.argv[3]))
