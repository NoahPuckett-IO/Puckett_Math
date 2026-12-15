"""Run prime gates for a fixed k over a list of primes; write runs/k{k}_p{p}.json with the gate summary and the
terminal-level result of every persistent orbit.

usage: python campaign.py k nproc p1 p2 ...
A gate is CLOSED when every persistent orbit has unresolved == 0 at the terminal level.
"""
import sys, os, json, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import gate
from final import final_orbit
from lrc import all_minimal_covers


def _fin(args):
    k, p, rep = args
    try:
        return final_orbit(k, p, rep)
    except Exception as e:
        return dict(rep=list(rep), error=repr(e), unresolved=-1)


def run(k, p, nproc):
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', 'k%d_p%d.json' % (k, p))
    if os.path.exists(out):
        d = json.load(open(out))
        if d.get('status'):
            return d
    t0 = time.time()
    small = []
    if p < 199:   # above this kappa >= k-1 in every case seen; the precheck is single-threaded, so skip it
        small, _ = all_minimal_covers(k, p, kmax=k - int(os.environ.get("LRC_SKIPGAP", "3")))
    if small:
        d = dict(k=k, p=p, status='SKIPPED_SMALL_KAPPA', kappa=min(len(c) for c in small), nrows=0,
                 persistent_orbits=0, tgen=0, tcas=0)
        json.dump(d, open(out, 'w'))
        return d
    # job split depth: finer split = better load balance (identical results; tests/split_test.py).
    # A prime with an existing checkpoint keeps the split it was started with, so resume stays exact.
    split = int(os.environ.get('LRC_SPLIT', '2'))
    ck = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', 'ckpt_k%d_p%d.jsonl' % (k, p))
    if os.path.exists(ck):
        try:
            split = int(json.loads(open(ck).readline())['split'])
        except Exception:
            pass
    agg, orbits = gate(k, p, nproc, split=split)
    print('# gate done, %d persistent orbits; terminal level...' % len(orbits), file=sys.stderr, flush=True)
    reps = sorted(orbits)
    if len(reps) <= 4:
        fin = [_fin((k, p, rep)) for rep in reps]
    else:
        fin = []
        t1 = time.time()
        with Pool(nproc) as pool:
            for i, f in enumerate(pool.imap_unordered(_fin, [(k, p, rep) for rep in reps], chunksize=4)):
                fin.append(f)
                if i % 200 == 0:
                    print('# terminal %d/%d t=%.0fs unresolved=%d' % (i, len(reps), time.time() - t1,
                          sum(1 for g in fin if g.get('unresolved', -1) != 0)), file=sys.stderr, flush=True)
    agg['final'] = fin
    unresolved = sum(1 for f in fin if f.get('unresolved', -1) != 0)
    uses_ng = sum(1 for f in fin if f.get('neargcd', 0) > 0)
    agg['status'] = 'GATE_CLOSED' if unresolved == 0 else 'GATE_OPEN'
    agg['claim'] = ('J(k,p) empty' if uses_ng == 0 else 'divisibility via shift lemma') if unresolved == 0 else None
    agg['total_wall'] = time.time() - t0
    json.dump(agg, open(out, 'w'))
    return agg


if __name__ == '__main__':
    k = int(sys.argv[1]); nproc = int(sys.argv[2])
    for p in [int(x) for x in sys.argv[3:]]:
        a = run(k, p, nproc)
        print(k, p, a['status'], 'kappa', a['kappa'], 'rows', a['nrows'], 'persist', a['persistent_orbits'],
              'wall %.0f' % a.get('total_wall', 0), 'cpu_gen %.0f cpu_cas %.0f' % (a['tgen'], a['tcas']), flush=True)
