# Abstract solver: cycle frame, twisted 4-cycle bridge B (legs in boundary order s1,s2,s4,s3, cycle edges subdivided,
# legs unsubdivided) + subdivided chords. Moves: contract a set L of B-legs (consumes those slots), frame merges (i,i+1)
# between endpoints of different objects (consumes both slots). B with |L|>=2 splits into arc-pieces between consecutive
# contracted cycle vertices; a piece with 2 internal vertices (path a-u-v-b) must have {a,s_u} cyclically contiguous.
# Pages: two objects conflict unless one's point set lies in a closed gap of the other (correct rule for trees).
# Search: random layouts, 3 probe-accessible chord terminals, relation neither majority- nor affine-closed.
import itertools, random, sys

def in_closed_gap(A, B, N):
    A = sorted(set(A))
    if len(A) == 1: return True
    for k in range(len(A)):
        lo, hi = A[k], A[(k + 1) % len(A)]
        def inside(p):
            if lo < hi: return lo <= p <= hi
            return p >= lo or p <= hi
        if all(inside(p) for p in B): return True
    return False

def conflict(A, B, N):
    return not in_closed_gap(A, B, N)

def contiguous(pair, pts):
    # are the two points of `pair` adjacent in the cyclic order of the 4 points pts?
    s = sorted(pts); i, j = s.index(pair[0]), s.index(pair[1])
    return (i - j) % 4 in (1, 3)

def b_pieces(spos, L):
    """spos: dict i->position of s_i (i=1..4, B cycle 1-2-3-4-1). L: sorted contracted indices. Return list of point
    sets, or None if some piece cannot embed."""
    if len(L) < 2: return None
    pieces = []
    cyc = [1, 2, 3, 4]
    Ls = [c for c in cyc if c in L]
    for k in range(len(Ls)):
        a, b = Ls[k], Ls[(k + 1) % len(Ls)]
        inner = []; c = a % 4 + 1
        while c != b: inner.append(c); c = c % 4 + 1
        pts = [spos[a], spos[b]] + [spos[c] for c in inner]
        if len(inner) == 2:
            if not contiguous((spos[a], spos[inner[0]]), pts): return None
        pieces.append(pts)
    return pieces

def solutions(N, spos, chords, want_detail=False):
    owner = {}
    for i, p in spos.items(): owner[p] = ('B', i)
    for ci, (u, v) in enumerate(chords): owner[u] = ('C', ci); owner[v] = ('C', ci)
    frame = [(i, (i + 1) % N) for i in range(N) if i in owner and (i + 1) % N in owner
             and owner[i][0] + str(owner[i][1] if owner[i][0] == 'C' else '') != owner[(i + 1) % N][0] + str(owner[(i + 1) % N][1] if owner[(i + 1) % N][0] == 'C' else '')]
    res = set()
    for r in range(2, 5):
        for L in itertools.combinations([1, 2, 3, 4], r):
            pcs = b_pieces(spos, L)
            if pcs is None: continue
            used0 = {spos[i] for i in L}
            fr = [e for e in frame if e[0] not in used0 and e[1] not in used0]
            for m in range(len(fr) + 1):
                for M in itertools.combinations(fr, m):
                    vs = [x for e in M for x in e]
                    if len(vs) != len(set(vs)): continue
                    rep = list(range(N))
                    for a, b in M: rep[b] = a          # identify b into a (positions consecutive)
                    objs = [('B', [rep[p] for p in pc]) for pc in pcs] + [('C%d' % ci, [rep[u], rep[v]]) for ci, (u, v) in enumerate(chords)]
                    k = len(objs)
                    conf = [[i != j and conflict(objs[i][1], objs[j][1], N) for j in range(k)] for i in range(k)]
                    for sides in itertools.product((0, 1), repeat=k):
                        if any(conf[i][j] and sides[i] == sides[j] for i in range(k) for j in range(i + 1, k)): continue
                        res.add(tuple(sides[len(pcs) + ci] for ci in range(len(chords))))
    return res

def port(N, objs_pts, t):
    occ = {p for pts in objs_pts for p in pts}
    free = [s for s in range(N) if s not in occ]
    def cr(pts, lo, hi):
        ins = [lo < p < hi for p in pts]
        return any(ins) and not all(ins)
    for i, lo in enumerate(free):
        for hi in free[i + 1:]:
            hit = [k for k, pts in enumerate(objs_pts) if cr(pts, lo, hi)]
            if hit == [t]: return (lo, hi)
    return None

def maj(a, b, c): return tuple(1 if x + y + z >= 2 else 0 for x, y, z in zip(a, b, c))
def closed(rel, f): return all(f(a, b, c) in rel for a in rel for b in rel for c in rel)

if __name__ == "__main__":
    if sys.argv[1] == 'validate':
        # twist2.py layout, compressed: positions of Zq.. removed (no forcers): xa s1 | xb | xc | s2 xd | s4 | s3 |
        seq = ['xa', 's1', '|', 'xb', '|', 'xc', '|', 's2', 'xd', '|', 's4', '|', 's3', '|']
        pos = {t: i for i, t in enumerate(seq) if t != '|'}; N = len(seq)
        spos = {i: pos['s%d' % i] for i in range(1, 5)}
        for tw in (True, False):
            sp = dict(spos)
            if not tw: sp[3], sp[4] = spos[4], spos[3]
            print("twisted" if tw else "untwisted", "relation on (X,X'):", sorted(solutions(N, sp, [(pos['xa'], pos['xb']), (pos['xc'], pos['xd'])])))
        sys.exit()
    random.seed(int(sys.argv[1])); trials = int(sys.argv[2]); tested = 0; found = 0
    for tr in range(trials):
        nch = random.randint(3, 5); N = 4 + 2 * nch + random.randint(6, 10)
        while True:
            sp = sorted(random.sample(range(N), 4))
            if all((sp[(k + 1) % 4] - sp[k]) % N > 1 for k in range(4)): break
        spos = {1: sp[0], 2: sp[1], 4: sp[2], 3: sp[3]}
        rest = [p for p in range(N) if p not in sp]
        if len(rest) < 2 * nch: continue
        pts = random.sample(rest, 2 * nch)
        chords = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(nch)]
        objs = [sp] + [list(c) for c in chords]
        acc = [ci for ci in range(nch) if port(N, objs, ci + 1) is not None]
        if len(acc) < 3: continue
        sols = solutions(N, spos, chords)
        if not sols: continue
        tested += 1
        for T in itertools.combinations(acc, 3):
            rel = {tuple(s[t] for t in T) for s in sols}
            if not closed(rel, maj) and not closed(rel, lambda a, b, c: tuple(x ^ y ^ z for x, y, z in zip(a, b, c))):
                found += 1
                print("HIT N=%d B=%s chords=%s terms=%s rel=%s" % (N, spos, chords, T, sorted(rel)))
                break
        if found >= 3: break
    print("tested", tested, "found", found)
