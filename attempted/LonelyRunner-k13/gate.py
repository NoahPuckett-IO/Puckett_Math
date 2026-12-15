"""Prime gate driver: decide J(k,p) (up to persistent orbits) with the binary cascade.

usage: python gate.py k p [nproc] [levels]     levels default "2,2,2,2,2" (to level 32)
Prints a JSON summary line.  Persistent orbits are printed as canonical level-1 multisets.
"""
import sys, os, json, time, itertools
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lrc import cover_table, enum_covers, cascade_rows, fold, canon_set, popc
from cover2 import enum_covers2, class_bitsets, forb_bitsets
from numba import njit


@njit(cache=True)
def is_canonical(C, invf, p):
    """C sorted array of folded classes containing 1. True iff C is lexicographically <= every unit
    normalization s^{-1} C (s in C)."""
    s_ = C.shape[0]
    T = np.empty(s_, dtype=np.int64)
    for i in range(s_):
        s = C[i]
        if s == 1:
            continue
        u = invf[s]
        for j in range(s_):
            x = (u * C[j]) % p
            T[j] = x if 2 * x < p else p - x
        T.sort()
        for j in range(s_):
            if T[j] < C[j]:
                return False
            if T[j] > C[j]:
                break
    return True


def forb_table(p, c2):
    """forb[s] = classes y with fold(y/s) < c2 or fold(s/y) < c2 (forbidden partners of s in a canonical cover
    whose second element is c2)."""
    n = (p - 1) // 2
    F = max(0, 2 * (c2 - 1))
    forb = np.zeros((n + 1, F), dtype=np.int64)
    invs = [0] + [pow(j, -1, p) for j in range(1, max(c2, 2))]
    for s in range(1, n + 1):
        t = 0
        for j in range(1, c2):
            forb[s, t] = fold(s * j, p); t += 1
            forb[s, t] = fold(s * invs[j], p); t += 1
    return forb


def make_jobs(k, p, depth):
    """Jobs (c2, prefix, excluded).  c2 = second element of the canonical (lexmin) orbit representative; a
    canonical cover has every pairwise ratio fold(y/x) >= c2, so forbidden partners are excluded."""
    cov, cand, ncand, full = cover_table(k, p)
    n = (p - 1) // 2
    W = cov.shape[1]

    def covered(ch):
        c1 = np.zeros(W, dtype=np.uint64); c2_ = np.zeros(W, dtype=np.uint64)
        for s in ch:
            c2_ |= c1 & cov[s]; c1 |= cov[s]
        return c1, c2_

    def irredundant(ch):
        c1, c2_ = covered(ch)
        for s in ch:
            if not np.any(cov[s] & ~c2_):
                return False
        return True

    jobs = []
    for c2 in range(2, n + 1):
        if fold(pow(c2, -1, p), p) < c2:
            continue
        if not irredundant([1, c2]):
            continue
        forb = forb_table(p, c2)
        excl = {1, c2} | set(int(x) for x in forb[1]) | set(int(x) for x in forb[c2]) | set(range(2, c2))

        def rec(ch, excl, d):
            c1, _ = covered(ch)
            unc = [a for a in range(1, n + 1) if not (int(c1[a >> 6]) >> (a & 63)) & 1]
            if d == 0 or not unc or len(ch) >= k:
                jobs.append((c2, tuple(ch), frozenset(excl)))
                return
            best = min(unc, key=lambda a: sum(1 for j in range(ncand[a]) if int(cand[a, j]) not in excl))
            ex = set(excl)
            for j in range(ncand[best]):
                s = int(cand[best, j])
                if s in ex:
                    continue
                ch2 = ch + [s]
                if irredundant(ch2):
                    rec(ch2, ex | {s} | set(int(x) for x in forb[s]), d - 1)
                ex.add(s)
        rec([1, c2], excl, depth)
    return jobs


def no_throttle():
    """Windows: opt this process out of EcoQoS power throttling (per-process flag, own process only)."""
    if os.name != 'nt':
        return
    try:
        import ctypes
        from ctypes import wintypes

        class PPT(ctypes.Structure):
            _fields_ = [('Version', wintypes.ULONG), ('ControlMask', wintypes.ULONG), ('StateMask', wintypes.ULONG)]
        st = PPT(1, 1, 0)   # PROCESS_POWER_THROTTLING_EXECUTION_SPEED controlled, state off
        k32 = ctypes.windll.kernel32
        k32.SetProcessInformation(k32.GetCurrentProcess(), 4, ctypes.byref(st), ctypes.sizeof(st))
    except Exception:
        pass


_G = {}

def _init(k, p, levels):
    no_throttle()
    cov, cand, ncand, full = cover_table(k, p)
    n = (p - 1) // 2
    invf = np.zeros(n + 1, dtype=np.int64)
    for s in range(1, n + 1):
        invf[s] = pow(s, -1, p)
    _G.update(candb=class_bitsets(cov, cand, ncand, n))
    _G.update(k=k, p=p, cov=cov, cand=cand, ncand=ncand, full=full, invf=invf,
              levels=np.array(levels, dtype=np.int64))


def run_job(job):
    k, p = _G['k'], _G['p']
    cov, cand, ncand, full, invf = _G['cov'], _G['cand'], _G['ncand'], _G['full'], _G['invf']
    n = (p - 1) // 2
    c2, prefix, excl = job
    forb = forb_table(p, c2)
    chosen0 = np.zeros(k + 1, dtype=np.int64)
    chosen0[:len(prefix)] = prefix
    excl0 = np.zeros(n + 1, dtype=np.uint8)
    for s in excl:
        excl0[s] = 1
    fbb = forb_bitsets(forb, n)
    Wc = _G['candb'].shape[1]
    av0 = np.zeros(Wc, dtype=np.uint64)
    for s in range(1, n + 1):
        if not excl0[s]:
            av0[s >> 6] |= np.uint64(1) << np.uint64(s & 63)
    maxout = 2_000_000
    stats = np.zeros(2, dtype=np.int64)
    t0 = time.time()
    while True:
        out = np.zeros((maxout, k + 1), dtype=np.int64)
        cnt = enum_covers2(cov, _G['candb'], full, k, chosen0, len(prefix), av0, out, maxout, stats, fbb, os.environ.get("LRC_PACK") == "1")
        if cnt <= maxout:
            break
        maxout = cnt + 10
        stats[:] = 0
    tgen = time.time() - t0
    sizes = {}
    rows = []
    ncanon = 0
    for i in range(cnt):
        s_ = int(out[i, 0])
        C = np.sort(out[i, 1:1 + s_])
        sizes[s_] = sizes.get(s_, 0) + 1
        if not is_canonical(C, invf, p):
            continue
        ncanon += 1
        if s_ == k:
            rows.append(C)
        else:
            for ext in itertools.combinations_with_replacement(range(1, n + 1), k - s_):
                rows.append(np.concatenate([C, np.array(ext, dtype=np.int64)]))
    t1 = time.time()
    surv_rows = []
    nrows = len(rows)
    died_hist = {}
    if rows:
        R = np.array(rows, dtype=np.int64)
        survive, died = cascade_rows(R, p, k + 1, _G['levels'], 5_000_000)
        for d in died:
            died_hist[int(d)] = died_hist.get(int(d), 0) + 1
        for r in range(R.shape[0]):
            if died[r] < 0:
                surv_rows.append((tuple(int(x) for x in R[r]), int(survive[r])))
    tcas = time.time() - t1
    return dict(nodes=int(stats[0]), sizes=sizes, ncanon=ncanon, nrows=nrows, died=died_hist,
                surv=surv_rows, tgen=tgen, tcas=tcas)


def _run_idx(ij):
    i, job = ij
    return i, run_job(job)


def gate(k, p, nproc=16, levels=(2, 2, 2, 2, 2), split=1, verbose=True):
    t0 = time.time()
    jobs = make_jobs(k, p, split)
    agg = dict(nodes=0, sizes={}, ncanon=0, nrows=0, died={}, tgen=0.0, tcas=0.0)
    surv = []
    # checkpointing: every finished job is appended to runs/ckpt_k{k}_p{p}.jsonl; a restart reloads them and
    # runs only the missing jobs.  Aggregation is order-independent, so results are identical.
    ck=os.path.join(os.path.dirname(os.path.abspath(__file__)),'runs','ckpt_k%d_p%d.jsonl'%(k,p))
    tag=dict(njobs=len(jobs), levels=list(levels), split=split)
    done={}
    ok=False
    if os.path.exists(ck):
        with open(ck) as fh:
            lines=fh.read().splitlines()
        try:
            ok = json.loads(lines[0]) == tag
        except Exception:
            ok = False
        if ok:
            for ln in lines[1:]:
                try:
                    d=json.loads(ln); done[d['i']]=d['res']
                except Exception:
                    pass   # truncated last line from an interruption
    if not ok:
        with open(ck,'w') as fh: fh.write(json.dumps(tag)+chr(10))
    def _merge(res):
        agg['nodes'] += res['nodes']; agg['ncanon'] += res['ncanon']; agg['nrows'] += res['nrows']
        agg['tgen'] += res['tgen']; agg['tcas'] += res['tcas']
        for s_, c in res['sizes'].items():
            agg['sizes'][int(s_)] = agg['sizes'].get(int(s_), 0) + c
        for d, c in res['died'].items():
            agg['died'][int(d)] = agg['died'].get(int(d), 0) + c
        surv.extend((tuple(r), c) for r, c in res['surv'])
    for i,res in done.items(): _merge(res)
    todo=[(i,j) for i,j in enumerate(jobs) if i not in done]
    if verbose and done:
        print('# resumed %d/%d jobs from checkpoint' % (len(done), len(jobs)), file=sys.stderr, flush=True)
    with Pool(nproc, initializer=_init, initargs=(k, p, list(levels))) as pool, open(ck,'a') as fh:
        for ji, (i, res) in enumerate(pool.imap_unordered(_run_idx, todo, chunksize=1)):
            ji += len(done)
            if verbose and (ji % max(1, len(jobs) // 20) == 0):
                print('# job %d/%d  t=%.0fs nodes=%d rows=%d' % (ji, len(jobs), time.time() - t0,
                      agg['nodes'], agg['nrows']), file=sys.stderr, flush=True)
            res = dict(res, sizes={str(a): b for a, b in res['sizes'].items()},
                       died={str(a): b for a, b in res['died'].items()},
                       surv=[[list(r), c] for r, c in res['surv']])
            fh.write(json.dumps(dict(i=i, res=res)) + chr(10)); fh.flush(); os.fsync(fh.fileno())
            _merge(res)
    orbits = {}
    for row, cnt in surv:
        c = canon_set(row, p)
        orbits.setdefault(c, []).append(cnt)
    agg.update(k=k, p=p, jobs=len(jobs), wall=time.time() - t0, levels=list(levels),
               kappa=min(agg['sizes']) if agg['sizes'] else None,
               persistent_rows=len(surv), persistent_orbits=len(orbits),
               orbit_list=[list(o) for o in sorted(orbits)][:50])
    agg['sizes'] = {str(a): b for a, b in sorted(agg['sizes'].items())}
    agg['died'] = {str(a): b for a, b in sorted(agg['died'].items())}
    return agg, orbits


if __name__ == '__main__':
    k = int(sys.argv[1]); p = int(sys.argv[2])
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 16
    levels = tuple(int(x) for x in sys.argv[4].split(',')) if len(sys.argv) > 4 else (2, 2, 2, 2, 2)
    agg, orbits = gate(k, p, nproc, levels)
    print(json.dumps(agg))
