# Count 123-avoiders with cycles = fixed pts, 2-cycles, increasing 3-cycles; split by number of 3-cycles.
import sys
sys.setrecursionlimit(10000)
def run(n):
    p = [-1] * n; used = [False] * n
    cnt = [0, 0, 0, 0]
    def ok_cycles():
        t = 0
        for s in range(n):
            x = p[s]
            if x == s: continue
            y = p[x]
            if y == s: continue
            z = p[y]
            if z != s: return -1
            if s < x < y: 
                if s == min(s, x, y): t += 1
            else:
                if s == min(s, x, y): return -1
        return t
    def dfs(i, m1, m2):
        if i == n:
            t = ok_cycles()
            if t >= 0: cnt[t] += 1
            return
        for v in range(min(n - 1, m2 - 1), -1, -1):
            if used[v]: continue
            # local cycle pruning: if v < i it closes/continues a cycle started earlier
            if v < i:
                # v already has image p[v]; chain must have length <= 3 and be consistent
                w = p[v]
                if w != i:
                    # i.e. v -> w -> ... -> i -> v ; need w -> i  (3-cycle v,w,i) with v<w<i (increasing) 
                    if w >= i or p[w] != i or not (v < w): continue
            used[v] = True; p[i] = v
            dfs(i + 1, min(m1, v), m2 if v < m1 else min(m2, v))
            used[v] = False; p[i] = -1
    dfs(0, n + 1, n + 1)
    return cnt
for n in range(0, int(sys.argv[1]) + 1):
    c = run(n); print(n, sum(c), c[0], c[1], c[2], c[3], flush=True)
