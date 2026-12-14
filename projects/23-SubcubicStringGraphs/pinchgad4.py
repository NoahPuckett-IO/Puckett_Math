# Laminar-criterion gadget search with ISOLATED probes: compact random gadget, then 3-blocks of free positions inserted
# into a random subset of gaps; probes use block middles only.
import itertools, random, sys
from pinchgad import relation, closed, maj, xor3
from pinch import cross

def gen(k, extra, nblocks):
    M = 2 * k + extra
    pts = random.sample(range(M), 2 * k)
    ch = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
    gaps = set(random.sample(range(M), nblocks))      # insert a block after position g
    seq = []; mids = []
    for p in range(M):
        seq.append(p)
        if p in gaps: seq += ['f', 'm', 'f']
    pos = {t: i for i, t in enumerate(seq) if isinstance(t, int)}
    mids = [i for i, t in enumerate(seq) if t == 'm']
    return len(seq), [tuple(sorted((pos[a], pos[b]))) for a, b in ch], mids

def probes_for(N, ch, T, mids):
    used = set(); out = []
    for t in T:
        got = None
        for lo, hi in itertools.combinations([m for m in mids if m not in used], 2):
            P = (lo, hi)
            if [i for i, c in enumerate(ch) if cross(P, c)] == [t] and not any(cross(P, q) for q in out):
                got = P; break
        if got is None: return None
        out.append(got); used |= set(got)
    return out

if __name__ == "__main__":
    random.seed(int(sys.argv[1])); trials = int(sys.argv[2]); tested = found = 0
    for tr in range(trials):
        k = random.randint(4, 6); N, ch, mids = gen(k, random.randint(0, 2), random.randint(5, 8))
        for T in itertools.combinations(range(k), 3):
            pr = probes_for(N, ch, T, mids)
            if pr is None: continue
            tested += 1
            rel = relation(N, ch + pr, tuple(range(k, k + 3)))
            if rel and not closed(rel, maj) and not closed(rel, xor3):
                found += 1; print("HIT N=%d ch=%s probes=%s T=%s rel=%s" % (N, ch, pr, T, sorted(rel))); sys.stdout.flush()
            break
        if found >= 3: break
    print("tested", tested, "found", found)
