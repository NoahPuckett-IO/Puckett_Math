import sys
from war import find_cycles
for n in (5, 7, 9):
    cs = find_cycles(n, True)
    shown = 0
    for c in cs:
        if len(c) != n - 1: continue
        bal = [s for s in c if len(s[0]) == (n - 1) // 2]
        if not bal: continue
        print('n', n, 'cycle len', len(c))
        for A, B in c: print('    ', A, '|', B)
        shown += 1
        if shown >= 2: break
