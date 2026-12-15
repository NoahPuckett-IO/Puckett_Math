# Search small "spine + bridges" instances (single-path model of a subcubic graph with planarizing matchings)
# for a projected side-relation on 3 terminal bridges that is NOT closed under majority (=> not 2-SAT expressible).
# Model: positions 0..N-1 on a line (spine). Bridges: chords (2 attachments) or claws (3 attachments, centre joined
# directly to its attachments). Moves (all in one matching):
#   merge (i,i+1): identify consecutive spine positions i and i+1;
#   split claw at attachment a: contract the centre into a, so the claw becomes 2 independent chords from a.
# Each final bridge goes to the top or bottom page; same-page bridges must not conflict.
# Conflict of bridges A, B (attachment sets on the line, after merging): B has attachments in two different open
# gaps of A (or vice versa), or they share >= 3 attachments (only for claws).
import itertools, random, sys

def conflict(A, B):
    A = sorted(set(A)); B = sorted(set(B))
    if len(set(A) & set(B)) >= 3: return True
    def splits(A, B):
        # is there a pair of points of B lying in different gaps of A (strictly inside gaps, outside A)?
        gaps = set()
        for b in B:
            if b in A: continue
            g = sum(1 for a in A if a < b)          # gap index; gaps 0 and len(A) are the same (outer) gap
            if g == len(A): g = 0
            gaps.add(g)
        return len(gaps) >= 2
    return splits(A, B) or splits(B, A)

def solutions(N, bridges):
    """yield (sides tuple over original bridges, ...) for every feasible configuration; claws that split report the
    side of their first sub-chord (and both sub-chords are free)."""
    endpoints = {}
    for bi, br in enumerate(bridges):
        for p in br: endpoints[p] = bi
    # candidate matching edges: spine (i,i+1) with both endpoints used; claw split (centre, a)
    spine = [(i, i + 1) for i in range(N - 1) if i in endpoints and i + 1 in endpoints and endpoints[i] != endpoints[i+1]]
    splits = [(bi, a) for bi, br in enumerate(bridges) if len(br) == 3 for a in br]
    res = set()
    cands = [('m', e) for e in spine] + [('s', s) for s in splits]
    for r in range(len(cands) + 1):
        for M in itertools.combinations(cands, r):
            used = []; ok = True; split_of = {}
            for kind, x in M:
                if kind == 'm': used += list(x)
                else:
                    if x[0] in split_of: ok = False; break
                    split_of[x[0]] = x[1]; used.append(x[1]); used.append(('c', x[0]))
            if not ok or len(used) != len(set(used)): continue
            rep = list(range(N))
            for kind, x in M:
                if kind == 'm': rep[x[1]] = x[0]
            final = []   # (orig bridge index, attachment set)
            for bi, br in enumerate(bridges):
                att = [rep[p] for p in br]
                if bi in split_of:
                    a = rep[split_of[bi]]
                    for p in br:
                        if p != split_of[bi]: final.append((bi, (a, rep[p])))
                else: final.append((bi, tuple(att)))
            k = len(final)
            conf = [[conflict(final[i][1], final[j][1]) for j in range(k)] for i in range(k)]
            for sides in itertools.product((0, 1), repeat=k):
                if any(conf[i][j] and sides[i] == sides[j] for i in range(k) for j in range(i + 1, k)): continue
                # side of original bridge = side of its first piece
                orig = {}
                for (bi, _), s in zip(final, sides): orig.setdefault(bi, s)
                res.add(tuple(orig[bi] for bi in range(len(bridges))))
    return res

def maj(a, b, c): return tuple(1 if x + y + z >= 2 else 0 for x, y, z in zip(a, b, c))

def non_majority(rel):
    rel = set(rel)
    for a in rel:
        for b in rel:
            for c in rel:
                if maj(a, b, c) not in rel: return (a, b, c)
    return None

def random_instance(N, nchords, nclaws):
    pos = list(range(N)); random.shuffle(pos)
    need = 2 * nchords + 3 * nclaws
    if need > N: return None
    pos = pos[:need]; br = []
    for i in range(nclaws): br.append(tuple(sorted(pos[3*i:3*i+3])))
    off = 3 * nclaws
    for i in range(nchords): br.append(tuple(sorted(pos[off+2*i:off+2*i+2])))
    return br

if __name__ == "__main__":
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    mode = sys.argv[2] if len(sys.argv) > 2 else 'chords'
    found = 0
    for trial in range(4000):
        if mode == 'chords':
            nc = random.randint(3, 6); N = 2 * nc; br = random_instance(N, nc, 0)
        else:
            ncl = random.randint(1, 2); nc = random.randint(1, 4); N = 2 * nc + 3 * ncl; br = random_instance(N, nc, ncl)
        sols = solutions(N, br)
        if not sols: continue
        for T in itertools.combinations(range(len(br)), 3):
            rel = {tuple(s[t] for t in T) for s in sols}
            w = non_majority(rel)
            if w:
                found += 1
                print("NON-2SAT:", mode, "N=", N, "bridges=", br, "terminals=", T, "rel=", sorted(rel), "witness=", w)
                break
        if found >= 5: break
    print("done", mode, "found", found)
