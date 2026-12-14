import random, sys
from war import step
def get_cycle(A, B, lf, cap=200000):
    seen = {}; path = []; st = (A, B)
    while st[0] and st[1] and st not in seen and len(path) < cap:
        seen[st] = len(path); path.append(st); st = step(*st, lf)
    if st in seen: return path[seen[st]:]
    return None
if __name__ != "__main__": raise SystemExit
lf = sys.argv[1] == "L"; rng = random.Random(5)
for n in range(3, 23):
    stats = {'cycles': 0, 'mixed_round_both_parities': 0, 'len': set()}
    for trial in range(3000 if n < 16 else 600):
        p = list(range(1, n + 1)); rng.shuffle(p)
        c = get_cycle(tuple(p[0::2]), tuple(p[1::2]), lf)
        if not c: continue
        stats['cycles'] += 1; P = len(c); stats['len'].add(P)
        W = ['A' if s[0][0] > s[1][0] else 'B' for s in c]
        ok = False
        for par in (0, 1):
            if P % 2 == 0 and all(W[(2 * k + par) % P] == W[(2 * k + par + 1) % P] for k in range(P // 2)): ok = True
        if not ok: stats['mixed_round_both_parities'] += 1
    print(n, stats['cycles'], 'cycles; with no same-winner round alignment:', stats['mixed_round_both_parities'], 'lengths', sorted(stats['len'])[:8])
    sys.stdout.flush()
