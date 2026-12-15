# Same as pinchgad.py (laminar pinch criterion) but the 3 probe chords are ADDED to the instance and the relation is
# read on the probes (pages of probes = negated pages of terminals). Probes must be pairwise non-crossing and each
# must cross exactly its terminal among all chords.
import itertools, random, sys
from pinchgad import relation, closed, maj, xor3
from pinch import cross

def find_probes(N, ch, T):
    occ = {p for c in ch for p in c}; probes = []
    for t in T:
        free = [s for s in range(N) if s not in occ]
        ok = None
        for lo, hi in itertools.combinations(free, 2):
            P = (lo, hi)
            iso = all(((x + d) % N) not in occ for x in P for d in (-1, 1)) and abs(P[0] - P[1]) % N not in (1, N - 1)
            if iso and [i for i, c in enumerate(ch) if cross(P, c)] == [t] and not any(cross(P, q) for q in probes):
                ok = P; break
        if ok is None: return None
        probes.append(ok); occ |= set(ok)
    return probes

if __name__ == "__main__":
    random.seed(int(sys.argv[1])); trials = int(sys.argv[2]); tested = found = 0
    for tr in range(trials):
        k = random.randint(4, 6); N = 2 * k + random.randint(9, 13)
        pts = random.sample(range(N), 2 * k)
        ch = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
        for T in itertools.combinations(range(k), 3):
            pr = find_probes(N, ch, T)
            if pr is None: continue
            tested += 1
            full = ch + pr
            rel = relation(N, full, tuple(range(k, k + 3)))
            if rel and not closed(rel, maj) and not closed(rel, xor3):
                found += 1; print("HIT N=%d ch=%s probes=%s T=%s rel=%s" % (N, ch, pr, T, sorted(rel))); sys.stdout.flush()
            break
        if found >= 3: break
    print("tested", tested, "found", found)
