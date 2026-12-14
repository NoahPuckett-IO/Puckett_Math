# Validate the pinch criterion around the NAE gadget: gadget + 0..2 random extra chords on free/inserted positions.
import random, sys, time
from pinch import criterion
from hamthm import build, brute
G0 = [(0, 12), (8, 16), (3, 6), (2, 10), (5, 13), (4, 15)]; N0 = 17
random.seed(int(sys.argv[1])); T = int(sys.argv[2]); t0 = time.time(); agree = dis = yes = no = 0
for t in range(T):
    extra = random.randint(1, 2); N = N0 + random.randint(0, 3)
    occ = {p for c in G0 for p in c}
    free = [p for p in range(N) if p not in occ]
    if len(free) < 2 * extra: continue
    pts = random.sample(free, 2 * extra)
    ch = G0 + [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(extra)]
    c = criterion(N, ch); b = brute(build(N, ch, 0))
    yes += b; no += (not b)
    if b == c: agree += 1
    else: dis += 1; print("DISAGREE N=%d ch=%s brute=%s crit=%s" % (N, ch, b, c))
    sys.stdout.flush()
print("agree %d disagree %d (yes %d, no %d) %.0fs" % (agree, dis, yes, no, time.time() - t0))
