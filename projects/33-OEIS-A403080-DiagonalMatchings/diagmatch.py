# Perfect matchings of the 2n x 2n grid + diagonals (i,j)-(i+1,j+1) using exactly 2n grid edges (the minimum).
import sys
from functools import lru_cache
def run(n, show=0):
    N = 2 * n
    cells = [(i, j) for i in range(N) for j in range(N)]
    def nbrs(c):
        i, j = c
        for (a, b, g) in ((i, j + 1, 1), (i + 1, j, 1), (i + 1, j + 1, 0)):
            if a < N and b < N: yield (a, b), g
    sols = []
    used = set()
    cur = []
    def rec(k, grid):
        while k < len(cells) and cells[k] in used: k += 1
        if k == len(cells):
            if grid == 2 * n: sols.append(list(cur))
            return
        c = cells[k]
        for d, g in nbrs(c):
            if d in used: continue
            if grid + g > 2 * n: continue
            used.add(c); used.add(d); cur.append((c, d, g))
            rec(k + 1, grid + g)
            used.discard(c); used.discard(d); cur.pop()
    rec(0, 0)
    return sols
for n in [int(a) for a in sys.argv[1:]]:
    s = run(n)
    print('n', n, 'count', len(s))
    if n <= 3:
        for sol in s[:6]:
            print('  grid edges:', sorted((c, d) for c, d, g in sol if g))
