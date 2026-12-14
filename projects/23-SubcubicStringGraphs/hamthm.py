# Verify THEOREM: G = cycle C (positions 0..n-1) + chords (paths of length >= 2, disjoint ends).
# G has a planarizing matching  <=>  H = crossing graph of chords minus "adjacent" crossing pairs is bipartite.
# Brute force: ALL matchings of G (cycle edges, chord edges), networkx planarity of G/M.
import itertools, random, sys
import networkx as nx

def build(n, chords, sub=1):
    G = nx.Graph()
    for i in range(n): G.add_edge(('c', i), ('c', (i + 1) % n))
    for k, (a, b) in enumerate(chords):
        path = [('c', a)] + [('m', k, j) for j in range(sub)] + [('c', b)]
        for u, v in zip(path, path[1:]): G.add_edge(u, v)
    return G

def matchings(G):
    E = list(G.edges())
    def rec(i, used, cur):
        if i == len(E): yield list(cur); return
        yield from rec(i + 1, used, cur)
        u, v = E[i]
        if u not in used and v not in used:
            cur.append(E[i]); used.add(u); used.add(v)
            yield from rec(i + 1, used, cur)
            cur.pop(); used.discard(u); used.discard(v)
    yield from rec(0, set(), [])

def brute(G):
    for M in matchings(G):
        H = G
        for u, v in M:
            if u in H and v in H: H = nx.contracted_nodes(H, u, v, self_loops=False, copy=True)
        if nx.check_planarity(H)[0]: return True
    return False

def cross(x, y):
    (a, b), (c, d) = sorted(x), sorted(y)
    return (a < c < b < d) or (c < a < d < b)

def criterion(n, chords):
    H = nx.Graph(); H.add_nodes_from(range(len(chords)))
    for i, j in itertools.combinations(range(len(chords)), 2):
        if not cross(chords[i], chords[j]): continue
        adj = any((p - q) % n in (1, n - 1) for p in chords[i] for q in chords[j])
        if not adj: H.add_edge(i, j)
    return nx.is_bipartite(H)

if __name__ == "__main__":
    random.seed(int(sys.argv[1])); T = int(sys.argv[2]); sub = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    agree = dis = 0; yes = no = 0
    for t in range(T):
        n = random.randint(7, 10); k = random.randint(3, min(5, n // 2))
        pts = random.sample(range(n), 2 * k)
        chords = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
        c = criterion(n, chords); b = brute(build(n, chords, sub))
        yes += b; no += (not b)
        if b == c: agree += 1
        else: dis += 1; print("DISAGREE n=%d chords=%s brute=%s criterion=%s" % (n, chords, b, c))
    print("sub=%d agree %d disagree %d (planarizable %d, not %d)" % (sub, agree, dis, yes, no))
