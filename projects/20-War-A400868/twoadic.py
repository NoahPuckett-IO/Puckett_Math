import random, sys
from rounds import get_cycle
lf = sys.argv[1] == 'L'; rng = random.Random(11)
for n in [6, 10, 12, 14, 18, 20, 24, 28]:
    res = {}
    found = 0
    for trial in range(4000):
        p = list(range(1, n + 1)); rng.shuffle(p)
        c = get_cycle(tuple(p[0::2]), tuple(p[1::2]), lf)
        if not c: continue
        found += 1
        P = len(c); L = [len(s[0]) for s in c]
        for j in range(1, 5):
            M = 2 ** j
            if P % M: res.setdefault(j, []).append('P%')
            # is L(t) mod M constant on each residue class t mod M?
            ok = all(len({L[t] % M for t in range(r, P, M)}) == 1 for r in range(M))
            # and is there a class where L == 0 mod M?
            z = any(all(L[t] % M == 0 for t in range(r, P, M)) for r in range(M))
            res.setdefault(j, []).append((ok, z))
        if found >= 30: break
    print(n, 'cycles', found, {j: (sum(1 for x in v if x != 'P%' and x[0]), sum(1 for x in v if x != 'P%' and x[1]), len(v)) for j, v in res.items()})
    sys.stdout.flush()
