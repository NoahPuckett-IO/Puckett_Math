import sys, importlib.util
from collections import Counter
spec = importlib.util.spec_from_file_location('en', __import__('os').path.join(__import__('os').path.dirname(__file__), 'permenum.py')); en = importlib.util.module_from_spec(spec)
sys.argv = ['x', '-1']; spec.loader.exec_module(en)
cores = Counter(); contig = Counter(); where = Counter()
for n in range(3, 12):
    for q in en.gen(n):
        if not en.avoids123(q): continue
        cs = [c for c in en.cycles(q) if len(c) == 3]
        if len(cs) != 1: continue
        a, b, c = sorted(cs[0])
        B0 = [x for x in range(a + 1, b) if a < q[x] < b]
        C0 = [x for x in range(b + 1, c) if b < q[x] < c]
        for S, lo, hi, nm in ((B0, a, b, 'B'), (C0, b, c, 'C')):
            if S:
                contig[(nm, S == list(range(S[0], S[-1] + 1)))] += 1
                where[(nm, 'atstart' if S[0] == lo + 1 else 'atend' if S[-1] == hi - 1 else 'mid')] += 1
        keep = [x for x in range(n) if x not in B0 and x not in C0]
        idx = {x: i for i, x in enumerate(keep)}
        core = tuple(idx[q[x]] for x in keep)
        cores[core] += 1
print('contiguous:', dict(contig)); print('position:', dict(where))
bysize = Counter(len(k) for k in cores)
print('distinct cores by size:', sorted(bysize.items()))
