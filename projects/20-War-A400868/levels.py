import random, sys
from show10 import get_cycle
def histories(c, k):
    """for each time t in cycle, the last-k result words of the two cards played (results of their previous k plays)."""
    P = len(c); T = P * (k + 2)
    played = []  # (time, card, won)
    for t in range(T):
        A, B = c[t % P]; x, y = A[0], B[0]
        played.append((t, x, x > y)); played.append((t, y, y > x))
    last = {}; H = {}
    for t, card, won in played:
        h = last.setdefault(card, [])
        if t >= P * (k + 1):
            H.setdefault(t % P, []).append(tuple(h[-k:]))
        h.append('W' if won else 'L')
    return H
def level_ok(c, k):
    P = len(c); H = histories(c, k)
    if P % (2 ** k): return False
    for r in range(2 ** k):
        s = set()
        for t in range(r, P, 2 ** k):
            a, b = H[t]
            if a != b: return False
            s.add(a)
        if len(s) != 1: return False
    return True
if __name__ == "__main__":
    rng = random.Random(1)
    for n in [6, 10, 12, 14, 18, 20, 28, 9, 11]:
        cnt = {}; found = 0
        for trial in range(20000):
            p = list(range(1, n + 1)); rng.shuffle(p)
            c = get_cycle(tuple(p[0::2]), tuple(p[1::2]))
            if not c: continue
            found += 1
            for k in (1, 2, 3):
                cnt[k] = cnt.get(k, 0) + level_ok(c, k)
            if found >= 25: break
        print(n, 'cycles', found, 'level-k structure counts', cnt); sys.stdout.flush()
