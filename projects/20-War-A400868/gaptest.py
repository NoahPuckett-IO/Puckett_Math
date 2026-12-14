import random, sys
from show10 import get_cycle
def v2(x):
    v = 0
    while x % 2 == 0: x //= 2; v += 1
    return v
def _main():
    rng = random.Random(int(sys.argv[1]))
    for n in [6, 10, 12, 14, 18, 20, 22, 24, 26, 28, 30, 36, 40, 44, 48]:
        bad = 0; found = 0; gapv = set()
        tries = 30000 if n <= 20 else 6000
        for trial in range(tries):
            p = list(range(1, n + 1)); rng.shuffle(p)
            c = get_cycle(tuple(p[0::2]), tuple(p[1::2]), cap=400000)
            if not c: continue
            found += 1
            P = len(c)
            for t in range(P):
                A, B = c[t]
                if A[0] == n: g = len(A) + 1
                elif B[0] == n: g = len(B) + 1
                else: continue
                gapv.add(v2(g))
                if v2(g) < v2(n): bad += 1
            if found >= 40: break
        print(n, 'v2(n)=', v2(n), 'cycles', found, 'violations', bad, 'v2(gaps) seen', sorted(gapv)); sys.stdout.flush()
if __name__=="__main__": _main()
