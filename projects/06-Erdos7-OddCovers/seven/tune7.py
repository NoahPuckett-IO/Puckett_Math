from engine import *
import sys, json, time
GROUPS = [(11, 13), (17, 23), (29, 47), (53, 97), (101, 199), (211, 499), (503, 997), (1009, 4999), (5003, 10 ** 5), (10 ** 5 + 1, 10 ** 7)]
def total(opt, d5, ds, H=36000, P1=10 ** 5, DS=10):
    def dl(p):
        for (lo, hi), d in zip(GROUPS, ds):
            if lo <= p <= hi: return d
        return ds[-1]
    e = Engine(H=H, DSTAR=DS)
    e.mult(D_dist(3, 2.0, DS + 1), *D_moments(3, 2.0))
    c5 = 1 / (1 - d5)
    D3 = D_dist(3, 2.0, 200)
    if opt == 'A':
        L5 = c5 * sum(pr * max(d / 4 - d5, 0) for d, pr in D3.items()); g5 = c5
    else:
        L5 = c5 * sum(pr * max((d - 1) / 3 - d5, 0) for d, pr in D3.items()); g5 = c5 * 4 / 3
    e.mult(D_dist(5, g5, DS + 1), *D_moments(5, g5))
    S, S2, S3, T = run(e, [p for p in PR if p >= 11], dl, P1=P1, tail_delta=ds[-1])
    return L5 + T
opt = sys.argv[1]
d5 = 0.2 if opt == 'A' else 0.0
ds = [0.3] * len(GROUPS)
best = total(opt, d5, ds); print(opt, 'start', best, flush=True)
step = 0.05
while step > 0.004:
    improved = False
    for i in range(-1, len(GROUPS)):
        for sgn in (1, -1):
            if i == -1:
                nd5 = min(max(d5 + sgn * step, 0), 0.5); v = total(opt, nd5, ds)
                if v < best - 1e-7: best, d5, improved = v, nd5, True
            else:
                nds = ds[:]; nds[i] = min(max(nds[i] + sgn * step, 0.01), 0.5); v = total(opt, d5, nds)
                if v < best - 1e-7: best, ds, improved = v, nds, True
    print(opt, 'step', step, round(best, 6), round(d5, 3), [round(x, 3) for x in ds], flush=True)
    if not improved: step /= 2
json.dump({'opt': opt, 'd5': d5, 'ds': ds, 'best': best}, open(f'tune7_{opt}.json', 'w'))
