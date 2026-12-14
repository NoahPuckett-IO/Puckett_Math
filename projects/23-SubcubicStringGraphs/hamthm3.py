import random, sys, time
from hamthm import build, brute, criterion
random.seed(int(sys.argv[1])); want = int(sys.argv[2]); got = 0; t0 = time.time()
while got < want:
    k = random.randint(5, 6); n = 2 * k + random.randint(0, 1)
    pts = random.sample(range(n), 2 * k)
    chords = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
    if criterion(n, chords): continue
    got += 1; b = brute(build(n, chords))
    print("criterion=False n=%d chords=%s brute=%s  (%.0fs)" % (n, chords, b, time.time() - t0)); sys.stdout.flush()
