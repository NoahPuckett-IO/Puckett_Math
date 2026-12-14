import random, sys, time
from pinch import criterion
from hamthm import build, brute
random.seed(int(sys.argv[1])); want = int(sys.argv[2]); got = 0; t0 = time.time(); tried = 0
while got < want and time.time() - t0 < 1500:
    k = random.randint(7, 8); n = 2 * k
    pts = random.sample(range(n), 2 * k)
    ch = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
    tried += 1
    if criterion(n, ch): continue
    got += 1; b = brute(build(n, ch, 0))
    print("crit=False n=%d ch=%s brute=%s (%.0fs, tried %d)" % (n, ch, b, time.time() - t0, tried)); sys.stdout.flush()
print("done tried", tried, "negatives", got)
