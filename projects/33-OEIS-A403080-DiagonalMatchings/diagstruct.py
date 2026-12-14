import sys, collections
sys.argv = ['x']
exec(open('diagmatch.py').read().split("for n in [int(a)")[0])
for n in (2, 3, 4):
    S = run(n)
    pat = collections.Counter()
    dirs = collections.Counter()
    for sol in S:
        cnt = collections.Counter()
        dd = []
        for c, d, g in sol:
            if not g: continue
            l1, l2 = c[1] - c[0], d[1] - d[0]
            odd, ev = (l1, l2) if l1 % 2 else (l2, l1)
            cnt[ev] += 1
            dd.append((odd, ev))
        pat[tuple(cnt[e] for e in range(-(2*n-2), 2*n-1, 2))] += 1
        dirs[tuple(sorted(dd))] += 0
    print('n', n, 'defects per even line d=-(2n-2)..(2n-2):')
    for k, v in sorted(pat.items()): print('   ', k, v)
