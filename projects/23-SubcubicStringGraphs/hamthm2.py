import random, sys
from hamthm import build, brute, criterion
random.seed(int(sys.argv[1])); T = int(sys.argv[2])
# Mobius ladders with subdivided rungs: cycle 2r, chords i <-> i+r
for r in (3, 4, 5):
    ch = [(i, i + r) for i in range(r)]
    print("Mobius r=%d brute=%s criterion=%s" % (r, brute(build(2 * r, ch)), criterion(2 * r, ch))); sys.stdout.flush()
agree = dis = yes = no = 0
for t in range(T):
    k = random.randint(4, 5); n = 2 * k + random.randint(0, 1)
    pts = random.sample(range(n), 2 * k)
    chords = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
    c = criterion(n, chords); b = brute(build(n, chords))
    yes += b; no += (not b)
    if b == c: agree += 1
    else: dis += 1; print("DISAGREE", n, chords, b, c)
print("dense: agree %d disagree %d (planarizable %d, not %d)" % (agree, dis, yes, no))
