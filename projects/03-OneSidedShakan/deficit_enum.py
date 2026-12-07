# Exhaustive search for the one-sided Shakan deficit D_h(A) = 4|A| + |A∩[0,h)| - #{w in 4A-A : w > -h}
# over all A ⊆ [0,S] with 0, S in A (max exactly S), for S = S0, S0+1, ...  (numba, multiprocessing, checkpointed)
# Records per S: max D for each (|A|, h) with an example set; every set with |A|>=5 and D>=7; any D>8 (counterexample).
# usage: python enum.py S0 Smax nproc
import sys, os, json, time
import numpy as np
from numba import njit
from multiprocessing import Pool

HS = np.array([0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 1000], dtype=np.int64)   # 1000 = "infinity" (two-sided)
NH = len(HS); NMAX = 64; K = 11          # jobs split on the elements of [1, K]
DEADLINE = float(os.environ.get('DEADLINE', '0'))
OUT = os.environ.get('ENUM_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs'))

@njit(cache=True)
def popc(x):
    x = x - ((x >> np.uint64(1)) & np.uint64(0x5555555555555555))
    x = (x & np.uint64(0x3333333333333333)) + ((x >> np.uint64(2)) & np.uint64(0x3333333333333333))
    x = (x + (x >> np.uint64(4))) & np.uint64(0x0F0F0F0F0F0F0F0F)
    return int((x * np.uint64(0x0101010101010101)) >> np.uint64(56))

@njit(cache=True)
def setbit(W, idx):
    W[idx >> 6] |= np.uint64(1) << np.uint64(idx & 63)

@njit(cache=True)
def count_above(W, lo):
    # number of set bits with index >= lo
    c = 0
    nw = W.shape[0]
    if lo <= 0:
        for k in range(nw): c += popc(W[k])
        return c
    w0 = lo >> 6
    for k in range(w0 + 1, nw): c += popc(W[k])
    if w0 < nw:
        c += popc(W[w0] & ~((np.uint64(1) << np.uint64(lo & 63)) - np.uint64(1)))
    return c

@njit(cache=True)
def leaf(S, A, n, W, nw, best, bestmask, hits, nh_hits, HS):
    # add S as max, evaluate D_h
    L = np.empty(nw, dtype=np.uint64)
    for k in range(nw): L[k] = W[k]
    off = S
    for t in range(n):
        setbit(L, 4 * S - A[t] + off)
        if 4 * A[t] - S > -off - 1: setbit(L, 4 * A[t] - S + off)
    setbit(L, 3 * S + off)
    m = n + 1
    mask = np.int64(0)
    for t in range(n): mask |= np.int64(1) << np.int64(A[t])
    mask |= np.int64(1) << np.int64(S)
    for hi in range(HS.shape[0]):
        h = HS[hi]
        if h > S + 1: h = S + 1
        below = 0
        for t in range(n):
            if A[t] < h: below += 1
        if S < h: below += 1
        P = count_above(L, off - h + 1)
        D = 4 * m + below - P
        if D > best[m, hi]:
            best[m, hi] = D; bestmask[m, hi] = mask
        if m >= 5 and D >= 7 and nh_hits[0] < hits.shape[0]:
            hits[nh_hits[0], 0] = mask; hits[nh_hits[0], 1] = h; hits[nh_hits[0], 2] = D; nh_hits[0] += 1

@njit(cache=True)
def run_job(S, prefix_mask, K, HS, NMAX):
    nw = (5 * S + 1) // 64 + 2
    best = np.full((NMAX, HS.shape[0]), -10**9, dtype=np.int64)
    bestmask = np.zeros((NMAX, HS.shape[0]), dtype=np.int64)
    hits = np.zeros((4096, 3), dtype=np.int64); nh = np.zeros(1, dtype=np.int64)
    off = S
    # build prefix set: 0 plus elements of [1,K] in prefix_mask (only those < S)
    A = np.zeros(S + 2, dtype=np.int64); n = 1; A[0] = 0
    Wst = np.zeros((S + 3, nw), dtype=np.uint64)
    setbit(Wst[0], off)  # 4*0-0 = 0
    for x in range(1, min(K, S - 1) + 1):
        if (prefix_mask >> x) & 1:
            # add x to A
            for k in range(nw): Wst[0, k] = Wst[0, k]
            for t in range(n):
                setbit(Wst[0], 4 * x - A[t] + off)
                if 4 * A[t] - x + off >= 0: setbit(Wst[0], 4 * A[t] - x + off)
            setbit(Wst[0], 3 * x + off)
            A[n] = x; n += 1
    n0 = n
    start = min(K, S - 1) + 1
    # iterative DFS over subsets of [start, S-1]
    nxt = np.zeros(S + 3, dtype=np.int64)
    depth = 0; nxt[0] = start
    leaf(S, A, n, Wst[0], nw, best, bestmask, hits, nh, HS)
    while depth >= 0:
        x = nxt[depth]
        if x > S - 1:
            depth -= 1
            if depth >= 0: n -= 1
            continue
        nxt[depth] = x + 1
        # child: add x
        for k in range(nw): Wst[depth + 1, k] = Wst[depth, k]
        for t in range(n):
            setbit(Wst[depth + 1], 4 * x - A[t] + off)
            if 4 * A[t] - x + off >= 0: setbit(Wst[depth + 1], 4 * A[t] - x + off)
        setbit(Wst[depth + 1], 3 * x + off)
        A[n] = x; n += 1
        leaf(S, A, n, Wst[depth + 1], nw, best, bestmask, hits, nh, HS)
        depth += 1; nxt[depth] = x + 1
    return best, bestmask, hits[:nh[0]]

def job(args):
    S, pm = args
    b, bm, hits = run_job(S, pm, K, HS, NMAX)
    return pm, b.tolist(), bm.tolist(), hits.tolist()

def main():
    S0, Smax, nproc = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    os.makedirs(OUT, exist_ok=True)
    for S in range(S0, Smax + 1):
        res_path = os.path.join(OUT, 'enum_S%d.json' % S)
        if os.path.exists(res_path): continue
        kk = min(K, S - 1)
        jobs = [(S, pm << 1) for pm in range(1 << kk)]
        ck = os.path.join(OUT, 'enum_ckpt_S%d.jsonl' % S)
        done = {}
        if os.path.exists(ck):
            for ln in open(ck).read().splitlines():
                try: d = json.loads(ln); done[d['pm']] = d
                except Exception: pass
        todo = [j for j in jobs if j[1] not in done]
        t0 = time.time()
        with Pool(nproc) as pool, open(ck, 'a') as fh:
            for pm, b, bm, hits in pool.imap_unordered(job, todo, chunksize=1):
                d = dict(pm=pm, best=b, bestmask=bm, hits=hits)
                fh.write(json.dumps(d) + '\n'); fh.flush(); done[pm] = d
                for hh in hits:
                    if hh[2] > 8: print('COUNTEREXAMPLE', S, hh, flush=True)
                if DEADLINE and time.time() > DEADLINE:
                    print('deadline reached during S=%d (%d/%d jobs done)' % (S, len(done), len(jobs)), flush=True)
                    pool.terminate(); sys.exit(0)
        # aggregate
        best = [[-10**9] * NH for _ in range(NMAX)]; ex = [[0] * NH for _ in range(NMAX)]; hits = []
        for d in done.values():
            for m in range(NMAX):
                for hi in range(NH):
                    if d['best'][m][hi] > best[m][hi]: best[m][hi] = d['best'][m][hi]; ex[m][hi] = d['bestmask'][m][hi]
            hits += d['hits']
        tomask = lambda mk: [i for i in range(S + 1) if (mk >> i) & 1]
        summ = dict(S=S, H=HS.tolist(), wall=time.time() - t0,
                    maxD={m: best[m] for m in range(NMAX) if best[m][0] > -10**9},
                    example={m: [tomask(ex[m][hi]) for hi in range(NH)] for m in range(NMAX) if best[m][0] > -10**9},
                    overall_max=max(max(r) for r in best),
                    counterexamples=[[tomask(h[0]), h[1], h[2]] for h in hits if h[2] > 8],
                    high_n5plus=[[tomask(h[0]), h[1], h[2]] for h in hits][:500])
        json.dump(summ, open(res_path, 'w'))
        print('S', S, 'overall max D', summ['overall_max'], 'counterexamples', len(summ['counterexamples']),
              'D>=7 with |A|>=5:', len(hits), 'wall %.0fs' % summ['wall'], flush=True)

if __name__ == '__main__':
    main()
