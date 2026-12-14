# Count 123-avoiders with exactly one increasing 3-cycle (a<b<c) by block sizes
# A=[1,a), B=(a,b), C=(b,c), D=(c,n].  Also two-3-cycle shapes.
import sys, importlib.util
from collections import Counter, defaultdict
spec = importlib.util.spec_from_file_location('en', __import__('os').path.join(__import__('os').path.dirname(__file__), 'permenum.py')); en = importlib.util.module_from_spec(spec)
sys.argv = ['x', '-1']; spec.loader.exec_module(en)
N = int(sys.argv_n) if False else 11
tab = Counter(); two = Counter(); pairs = Counter()
for n in range(3, N + 1):
    for q in en.gen(n):
        if not en.avoids123(q): continue
        cs = [c for c in en.cycles(q) if len(c) == 3]
        if len(cs) == 1:
            a, b, c = sorted(cs[0])
            key = (a, b - a - 1, c - b - 1, n - 1 - c)
            tab[key] += 1
            blk = lambda x: 'A' if x < a else 'B' if x < b else 'C' if x < c else 'D'
            for x in range(n):
                if x in (a, b, c): continue
                y = q[x]
                if x <= y: pairs[blk(x) + blk(y)] += 1
        elif len(cs) == 2:
            two[(n, tuple(sorted(tuple(sorted(c)) for c in cs)))] += 1
print('pair types seen:', dict(pairs))
for k in sorted(tab): print(k, tab[k])
print('two 3-cycles:')
for k in sorted(two): print(k, two[k])
