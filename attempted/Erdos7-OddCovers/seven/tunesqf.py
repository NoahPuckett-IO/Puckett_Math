import sys, json, numpy as np
from multiprocessing import Pool
from sqf import run, table1, P
SPECIAL = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {"4": 7 / 6}
SPECIAL = {int(k): v for k, v in SPECIAL.items()}
TAG = sys.argv[2] if len(sys.argv) > 2 else 'm7'
KMAX = 3000
# groups of prime indices 3..KMAX
edges = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 20, 23, 27, 31, 36, 42, 49, 57, 66, 77, 90, 105, 122, 142, 166, 193, 225,
         262, 305, 355, 413, 481, 560, 700, 900, 1200, 1600, 2200, KMAX + 1]
G = list(zip(edges[:-1], [e - 1 for e in edges[1:]]))
# reference tail factor: beyond KMAX contribution ~ R_KMAX * TF (from m>=10 full run: (0.9991545-0.9955827)/171432783.6)
TF = (0.9991545255520151 - 0.9955827083207476) / 171432783.61513776
def mk(x):
    def d(k, p):
        if k <= 2: return 0.0
        for (lo, hi), v in zip(G, x):
            if lo <= k <= hi: return v * 1.0
        return 0.5
    return d
def f(x):
    if any(v < 0 or v > 0.5 for v in x): return 9.0
    tot, R, _, _ = run(mk(x), special=SPECIAL, upto=KMAX, tail=False)
    return tot + R * TF
if __name__ == '__main__':
    x = [min(0.5, table1(lo, P[lo - 1])) for lo, hi in G]
    best = f(x); step = 0.02
    with Pool(int(__import__('os').environ.get('NPROC', '15'))) as pool:
        while step > 2e-4:
            cands = []
            for i in range(len(x)):
                for sg in (1, -1):
                    n = x[:]; n[i] += sg * step; cands.append(n)
            vals = pool.map(f, cands)
            order = np.argsort(vals); improved = False
            for j in order[:3]:  # greedy: accept best, then try combining
                if vals[j] < best - 1e-9:
                    best, x = vals[j], cands[j]; improved = True; break
            if not improved: step /= 2
            print(round(best, 6), step, flush=True)
            json.dump({'G': G, 'x': x, 'best': best, 'special': SPECIAL}, open(f'tunesqf_{TAG}.json', 'w'))
