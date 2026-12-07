# Counterexample / extremal search for the one-sided Shakan deficit on LARGE sets (beyond exhaustive range).
# Maximises max_h D_h(A) over A ⊆ [0, smax], 0 in A, |A| >= 5, by simulated annealing with structured restarts.
# Logs every new record per size n, any D >= 8 with |A| >= 5 (would beat everything seen), any D > 8 (counterexample).
# usage: python anneal.py nproc deadline_epoch outdir
import sys, os, time, json, random
import numpy as np
from numba import njit
from multiprocessing import Pool

HS = np.array([0, 1, 2, 3, 4, 6, 8, 12, 16, 32, 64, 10**9], dtype=np.int64)

@njit(cache=True)
def maxD(A, n, buf):
    # A sorted, A[0] = 0; returns max over h in HS of D_h(A)
    s = A[n - 1]; off = s; size = 5 * s + 1
    for k in range(size): buf[k] = 0
    for i in range(n):
        for j in range(n):
            buf[4 * A[i] - A[j] + off] = 1
    # cnt_gt[t] = #{w > t}; compute suffix counts lazily for the needed thresholds
    best = -10**9
    for hi in range(HS.shape[0]):
        h = HS[hi]
        if h > s + 1: h = s + 1
        lo = off - h + 1           # indices >= lo  <=>  w > -h
        P = 0
        for k in range(max(lo, 0), size): P += buf[k]
        below = 0
        for i in range(n):
            if A[i] < h: below += 1
        D = 4 * n + below - P
        if D > best: best = D
    return best

def evaluate(A, buf):
    a = np.array(sorted(set(A)), dtype=np.int64)
    return maxD(a, len(a), buf)

def seed(rng, smax):
    t = rng.random()
    if t < 0.2:   # random
        s = rng.randint(20, smax); n = rng.randint(5, min(60, s)); return [0] + rng.sample(range(1, s + 1), n - 1)
    if t < 0.4:   # multi-scale APs
        A = [0]; x = 0
        for _ in range(rng.randint(2, 5)):
            d = rng.randint(1, 40); m = rng.randint(1, 10); A += [x + d * k for k in range(1, m + 1)]; x = A[-1]
        return A
    if t < 0.6:   # dilates/unions of {0,1,4,5}-type cores
        c = rng.choice([[0, 1, 4, 5], [0, 3, 12, 15], [0, 2, 8, 10], [0, 1, 4], [0, 1]])
        A = []
        for _ in range(rng.randint(1, 4)):
            d = rng.randint(1, 30); o = rng.randint(0, 200); A += [o + d * x for x in c]
        A = sorted(set(A)); A = [x - A[0] for x in A]; return A
    if t < 0.8:   # periodic with holes
        m = rng.randint(2, 40); R = list(set(rng.sample(range(4), rng.randint(1, 4)) + [0]))
        A = [x for x in range(4 * m) if x % 4 in R]
        for _ in range(rng.randint(0, 6)):
            if len(A) > 6: A.remove(rng.choice(A[1:]))
        return A
    # sparse bottom + dense block
    A = [0] + rng.sample(range(1, 60), rng.randint(1, 4)); b = rng.randint(60, smax // 2)
    return A + [b + x for x in rng.sample(range(80), rng.randint(3, 30))]

def mutate(A, rng, smax):
    A = list(A); s = max(A); t = rng.random()
    if t < 0.3 and len(A) < 120:
        A.append(rng.randint(1, min(smax, int(s * 1.3) + 5)))
    elif t < 0.55 and len(A) > 5:
        A.remove(rng.choice(A[1:]))
    elif t < 0.85:
        i = rng.randrange(1, len(A)); A[i] = max(1, A[i] + rng.choice([-3, -2, -1, 1, 2, 3]))
    else:
        k = rng.choice([2, 3]); A = [x * k for x in A] + [rng.randint(1, s * k)]
    A = sorted(set(x for x in A if 0 <= x <= smax))
    if not A or A[0] != 0: A = [0] + A
    return A

def worker(args):
    wid, deadline, outdir = args
    rng = random.Random(1000 + wid * 7919 + int(time.time()))
    buf = np.zeros(5 * 4096 + 10, dtype=np.int64); smax = 4000
    rec = {}; log = open(os.path.join(outdir, 'anneal_w%d.log' % wid), 'a')
    iters = 0
    while time.time() < deadline:
        A = seed(rng, smax)
        if len(A) < 5: continue
        cur = evaluate(A, buf); T = 2.0
        for step in range(4000):
            B = mutate(A, rng, smax)
            if len(B) < 5 or max(B) > smax: continue
            v = evaluate(B, buf); iters += 1
            if v >= cur or rng.random() < np.exp((v - cur) / T):
                A, cur = B, v
                n = len(A)
                if cur > rec.get(n, -10**9):
                    rec[n] = cur
                    log.write(json.dumps(dict(n=n, D=int(cur), A=A[:200], t=time.time())) + '\n'); log.flush()
                if cur > 8 or (cur >= 8 and n >= 5):
                    log.write('FLAG ' + json.dumps(dict(n=n, D=int(cur), A=A)) + '\n'); log.flush()
            T = max(0.05, T * 0.999)
    json.dump(dict(records=rec, iters=iters), open(os.path.join(outdir, 'anneal_w%d_final.json' % wid), 'w'))
    return wid, rec, iters

if __name__ == '__main__':
    nproc, deadline, outdir = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    os.makedirs(outdir, exist_ok=True)
    with Pool(nproc) as p:
        for wid, rec, iters in p.imap_unordered(worker, [(w, deadline, outdir) for w in range(nproc)]):
            print('worker', wid, 'iters', iters, 'max by n', {k: rec[k] for k in sorted(rec)}, flush=True)
