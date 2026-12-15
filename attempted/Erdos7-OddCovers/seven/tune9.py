import sys, json, time
from multiprocessing import Pool
from nine import run
ORDER = tuple(int(x) for x in sys.argv[1].split(','))
def f(ds):
    if any(d < 0 or d > 0.5 for d in ds): return 9.0
    return run(ORDER, ds)[1]
if __name__ == '__main__':
    ds = [1 / 16 if p == 3 else (0.05 if p == 5 else 0.15) for p in ORDER]
    with Pool(int(__import__("os").environ.get("NPROC","14"))) as pool:
        best = f(ds); step = 0.04
        while step > 0.002:
            cands = []
            for i in range(len(ds)):
                for sg in (1, -1):
                    n = ds[:]; n[i] += sg * step; cands.append(n)
            vals = pool.map(f, cands)
            j = min(range(len(vals)), key=vals.__getitem__)
            if vals[j] < best - 1e-7: best, ds = vals[j], cands[j]
            else: step /= 2
            print(round(best, 6), step, [round(x, 4) for x in ds], flush=True)
    json.dump({'order': ORDER, 'ds': ds, 'best': best}, open('tune9_%s.json' % '_'.join(map(str, ORDER)), 'w'))
