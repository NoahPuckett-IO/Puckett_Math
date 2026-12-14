import itertools, sys
from collections import deque, Counter
def step(A, B, loser_first=True):
    x, y = A[0], B[0]; A, B = A[1:], B[1:]
    if x > y: A = A + ((y, x) if loser_first else (x, y))
    else: B = B + ((x, y) if loser_first else (y, x))
    return A, B
def find_cycles(n, loser_first=True):
    cycles = {}  # canonical state -> cycle (list of states)
    oncycle = set(); dead = set()
    for perm in itertools.permutations(range(1, n + 1)):
        for k in range(1, n):
            st = (perm[:k], perm[k:])
            if st in oncycle or st in dead: continue
            path = []; idx = {}
            while st[0] and st[1] and st not in idx and st not in oncycle and st not in dead:
                idx[st] = len(path); path.append(st); st = step(*st, loser_first)
            if st in idx:
                cyc = path[idx[st]:]
                for s in cyc: oncycle.add(s)
                cycles[min(cyc)] = cyc
                for s in path[:idx[st]]: dead.add(s)
            else:
                for s in path: dead.add(s)
    return list(cycles.values())
if __name__ == "__main__":
    lf = sys.argv[2] == 'L'
    for n in range(2, int(sys.argv[1]) + 1):
        cs = find_cycles(n, lf)
        print(n, 'cycles', len(cs), 'lengths', Counter(len(c) for c in cs)); sys.stdout.flush()
