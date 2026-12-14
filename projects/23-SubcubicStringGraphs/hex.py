# Twisted 6-cycle bridge: cycle vertices 0..5 = d,a,e,b,f,c (cycle edges subdivided, legs not). Legs a,b,c are never
# contracted (a chord straddling each forbids it). Fixes: contract legs L subset of {d,e,f}, |L|>=2 -> arc pieces.
# For each boundary (cyclic) order of the 6 legs, compute achievable pages (pi_a, pi_b, pi_c) of the pieces holding legs
# a,b,c, over all valid fixes. Want exactly NAE. Also require the unfixed bridge to be non-embeddable.
import itertools

NAMES = ['d', 'a', 'e', 'b', 'f', 'c']

def tree_ok(edges, leaves_pos):
    """tree given by edge list over nodes; leaves_pos: node->boundary position. Embeddable iff for every edge the
    leaves on each side are cyclically contiguous among all leaves."""
    allpos = sorted(leaves_pos.values()); n = len(allpos)
    adj = {}
    for u, v in edges: adj.setdefault(u, []).append(v); adj.setdefault(v, []).append(u)
    for u, v in edges:
        seen = {u}; st = [u]
        while st:
            x = st.pop()
            for y in adj[x]:
                if (x, y) in ((u, v), (v, u)) or y in seen: continue
                seen.add(y); st.append(y)
        side = sorted(leaves_pos[x] for x in seen if x in leaves_pos)
        idx = [allpos.index(p) for p in side]
        if not idx or len(idx) == n: continue
        # cyclically contiguous: number of "starts" == 1
        S = set(idx); starts = sum(1 for i in S if (i - 1) % n not in S)
        if starts != 1: return False
    return True

def in_closed_gap(A, B):
    A = sorted(set(A))
    for k in range(len(A)):
        lo, hi = A[k], A[(k + 1) % len(A)]
        ins = (lambda p: lo <= p <= hi) if lo < hi else (lambda p: p >= lo or p <= hi)
        if all(ins(p) for p in B): return True
    return False

def analyse(order):
    pos = {v: order.index(v) for v in range(6)}      # boundary position of leg of cycle vertex v
    # unfixed: cycle bridge embeddable iff boundary order is dihedral-equal to cycle order
    seq = [order[i] for i in range(6)]
    rots = [[(s + k) % 6 for k in range(6)] for s in range(6)] + [[(s - k) % 6 for k in range(6)] for s in range(6)]
    if any(seq == r for r in rots): return None, 'embeddable unfixed'
    rel = set(); detail = {}
    for L in [(0, 2), (0, 4), (2, 4), (0, 2, 4)]:
        pieces = []
        for k in range(len(L)):
            x, y = L[k], L[(k + 1) % len(L)]
            inner = []; c = (x + 1) % 6
            while c != y: inner.append(c); c = (c + 1) % 6
            # piece: path x - inner... - y, contracted ends are boundary points, inner vertices have legs
            nodes = ['B%d' % x] + ['w%d' % i for i in inner] + ['B%d' % y]
            edges = [(nodes[i], nodes[i + 1]) for i in range(len(nodes) - 1)] + [('w%d' % i, 'L%d' % i) for i in inner]
            lp = {'B%d' % x: pos[x], 'B%d' % y: pos[y]}
            for i in inner: lp['L%d' % i] = pos[i]
            if not tree_ok(edges, lp): pieces = None; break
            pieces.append(([pos[x], pos[y]] + [pos[i] for i in inner], set(inner)))
        if pieces is None: detail[L] = 'piece not embeddable'; continue
        k = len(pieces); got = set()
        for pages in itertools.product((0, 1), repeat=k):
            if any(pages[i] == pages[j] and not in_closed_gap(pieces[i][0], pieces[j][0]) for i in range(k) for j in range(i + 1, k)): continue
            pg = {}
            for (pts, inner), p in zip(pieces, pages):
                for v in inner: pg[v] = p
            got.add((pg[1], pg[3], pg[5]))
        detail[L] = sorted(got); rel |= got
    return rel, detail

NAE = {t for t in itertools.product((0, 1), repeat=3) if len(set(t)) == 2}
hits = 0
for perm in itertools.permutations(range(1, 6)):
    order = [0] + list(perm)
    rel, det = analyse(order)
    if rel is None: continue
    if rel == NAE:
        hits += 1
        if hits <= 5: print("NAE order (boundary, by cycle vertex):", [NAMES[v] for v in order], det)
print("orders giving exactly NAE:", hits)
