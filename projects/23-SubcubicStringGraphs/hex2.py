# General: k-cycle bridge (k=5..7), choose 3 "read" legs R (never contracted), others fixable. All boundary orders.
# Relation on pages of pieces holding R; report any relation not closed under majority and not affine.
import itertools, sys
from hex import tree_ok, in_closed_gap

def maj(a, b, c): return tuple(1 if x + y + z >= 2 else 0 for x, y, z in zip(a, b, c))
def xor3(a, b, c): return tuple(x ^ y ^ z for x, y, z in zip(a, b, c))
def closed(rel, f): return all(f(a, b, c) in rel for a in rel for b in rel for c in rel)

def relation(k, order, R):
    pos = {v: order.index(v) for v in range(k)}
    seq = list(order)
    rots = [[(s + t) % k for t in range(k)] for s in range(k)] + [[(s - t) % k for t in range(k)] for s in range(k)]
    if any(seq == r for r in rots): return None
    F = [v for v in range(k) if v not in R]
    rel = set()
    for m in range(2, len(F) + 1):
        for L in itertools.combinations(F, m):
            pieces = []
            for i in range(len(L)):
                x, y = L[i], L[(i + 1) % len(L)]
                inner = []; c = (x + 1) % k
                while c != y: inner.append(c); c = (c + 1) % k
                nodes = ['B%d' % x] + ['w%d' % j for j in inner] + ['B%d' % y]
                edges = [(nodes[j], nodes[j + 1]) for j in range(len(nodes) - 1)] + [('w%d' % j, 'L%d' % j) for j in inner]
                lp = {'B%d' % x: pos[x], 'B%d' % y: pos[y]}
                for j in inner: lp['L%d' % j] = pos[j]
                if x == y or not tree_ok(edges, lp): pieces = None; break
                pieces.append(([pos[x], pos[y]] + [pos[j] for j in inner], set(inner)))
            if pieces is None: continue
            n = len(pieces)
            for pages in itertools.product((0, 1), repeat=n):
                if any(pages[i] == pages[j] and not in_closed_gap(pieces[i][0], pieces[j][0]) for i in range(n) for j in range(i + 1, n)): continue
                pg = {}
                for (pts, inner), p in zip(pieces, pages):
                    for v in inner: pg[v] = p
                rel.add(tuple(pg[r] for r in R))
    return rel

found = 0
for k in (5, 6, 7):
    seen = 0
    for R in itertools.combinations(range(1, k), 3) if False else itertools.combinations(range(k), 3):
        if 0 not in R and k > 0: pass
        for perm in itertools.permutations(range(1, k)):
            order = [0] + list(perm)
            rel = relation(k, order, R)
            if not rel: continue
            seen += 1
            if not closed(rel, maj) and not closed(rel, xor3):
                found += 1
                if found <= 6: print("HIT k=%d R=%s order=%s rel=%s" % (k, R, order, sorted(rel)))
    print("k", k, "feasible cases", seen, "hits so far", found); sys.stdout.flush()
