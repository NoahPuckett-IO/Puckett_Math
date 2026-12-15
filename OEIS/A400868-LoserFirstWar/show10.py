import random
from war import step
def get_cycle(A, B, lf=True, cap=200000):
    seen = {}; path = []; st = (A, B)
    while st[0] and st[1] and st not in seen and len(path) < cap:
        seen[st] = len(path); path.append(st); st = step(*st, lf)
    return path[seen[st]:] if st in seen else None
if __name__ == "__main__":
  pass
def _main():
    rng = random.Random(3); n = 10
    while True:
        p = list(range(1, n + 1)); rng.shuffle(p)
        c = get_cycle(tuple(p[0::2]), tuple(p[1::2]))
        if not c: continue
        P = len(c); W = ['A' if s[0][0] > s[1][0] else 'B' for s in c]
        same = any(all(W[(2*k+par) % P] == W[(2*k+par+1) % P] for k in range(P//2)) for par in (0, 1))
        if same: continue
        par = 0 if len(c[0][0]) % 2 == 0 else 1
        for t in range(par, P, 2):
            A, B = c[t]
            print(t, 'A', [A[i:i+2] for i in range(0, len(A), 2)], 'B', [B[i:i+2] for i in range(0, len(B), 2)], W[t] + W[(t+1) % P])
        break
if __name__=="__main__": _main()
