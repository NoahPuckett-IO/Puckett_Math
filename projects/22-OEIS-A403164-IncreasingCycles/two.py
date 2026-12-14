import sys, importlib.util
from collections import Counter
spec = importlib.util.spec_from_file_location('en', __import__('os').path.join(__import__('os').path.dirname(__file__), 'permenum.py')); en = importlib.util.module_from_spec(spec)
sys.argv = ['x', '-1']; spec.loader.exec_module(en)
orders = Counter(); types = Counter()
for n in range(6, 12):
    for q in en.gen(n):
        if not en.avoids123(q): continue
        cs = sorted(tuple(sorted(c)) for c in en.cycles(q) if len(c) == 3)
        if len(cs) != 2: continue
        (a, b, c), (a2, b2, c2) = cs
        lab = sorted([(a, 'a'), (b, 'b'), (c, 'c'), (a2, "a'"), (b2, "b'"), (c2, "c'")])
        orders[' '.join(l for _, l in lab)] += 1
        # block types of the remaining 2-cycles/fixed points relative to the six special elements
        sp = sorted([a, b, c, a2, b2, c2])
        gap = lambda x: sum(s < x for s in sp)
        for x in range(n):
            if x in sp: continue
            y = q[x]
            if x <= y: types[(gap(x), gap(y))] += 1
print(orders); print(sorted(types.items()))
