# joint tuning: initial deltas (order fixed) + group deltas for the rest range (replacing Table 2)
import sys, json, time
from multiprocessing import Pool
from nine import spec
from minmod import total, table_delta
ORDER = tuple(int(x) for x in sys.argv[1].split(','))
G = [(17, 23), (29, 47), (53, 97), (101, 199), (211, 499), (503, 997), (1009, 1999), (2003, 4999), (5003, 9999), (10007, 10 ** 5)]
def mk(gd):
    def dl(p):
        for (lo, hi), d in zip(G, gd):
            if lo <= p <= hi: return d
        return table_delta(p)
    return dl
def f(x):
    n = len(ORDER); ds, gd = x[:n], x[n:]
    if any(d < 0 or d > 0.5 for d in x): return 9.0
    return total([spec(p, d) for p, d in zip(ORDER, ds)], delta_rest=mk(gd))[1]
if __name__ == '__main__':
    start = json.load(open(sys.argv[2]))['ds'] if len(sys.argv) > 2 else [1 / 16, 0.05, 0.15, 0.15, 0.15]
    gd0 = []
    for lo, hi in G:  # start from table values at group midpoints
        gd0.append(table_delta(lo) if table_delta(lo) else 0.3)
    x = list(start) + gd0
    with Pool(15) as pool:
        best = f(x); step = 0.02
        while step > 0.001:
            cands = []
            for i in range(len(x)):
                for sg in (1, -1):
                    n = x[:]; n[i] += sg * step; cands.append(n)
            vals = pool.map(f, cands)
            j = min(range(len(vals)), key=vals.__getitem__)
            if vals[j] < best - 1e-7: best, x = vals[j], cands[j]
            else: step /= 2
            print(round(best, 6), step, [round(v, 4) for v in x], flush=True)
            json.dump({'order': ORDER, 'x': x, 'best': best, 'G': G}, open('tune9all_%s.json' % '_'.join(map(str, ORDER)), 'w'))
