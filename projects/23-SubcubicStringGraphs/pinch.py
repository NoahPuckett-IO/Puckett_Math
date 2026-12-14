# Cubic-Hamiltonian model: cycle 0..n-1 + single-edge chords (ends distinct).
# CONJECTURED criterion: planarizable iff there are a pinch set K (subset of chords) and a matching M of cycle edges
# joining ends of distinct chords, with M disjoint from ends of K, such that the graph
#   Eff(K,M): X--Y iff [cross_C(X,Y) XOR #(e in K crossing both X and Y)] = 1 and M has no edge joining ends of X and Y
# is bipartite. (Pinched chords stay as virtual vertices.)
# Compare against brute force over all matchings of G (networkx planarity).
import itertools, random, sys
import networkx as nx
LAMINAR = True
from hamthm import build, brute

def cross(x, y):
    (a, b), (c, d) = sorted(x), sorted(y)
    return (a < c < b < d) or (c < a < d < b)

def criterion(n, ch, want_witness=False):
    k = len(ch); idx = {}
    for i, (a, b) in enumerate(ch): idx[a] = i; idx[b] = i
    C = [[i != j and cross(ch[i], ch[j]) for j in range(k)] for i in range(k)]
    cyc = [(p, (p + 1) % n) for p in range(n) if p in idx and (p + 1) % n in idx and idx[p] != idx[(p + 1) % n]]
    for r in range(k + 1):
        for K in itertools.combinations(range(k), r):
            if LAMINAR and any(C[a][b] for a in K for b in K): continue
            Kends = {p for e in K for p in ch[e]}
            avail = [e for e in cyc if e[0] not in Kends and e[1] not in Kends]
            base = {}
            for i, j in itertools.combinations(range(k), 2):
                t = sum(1 for e in K if C[e][i] and C[e][j])
                base[(i, j)] = (C[i][j] ^ (t % 2)) == 1
            for m in range(len(avail) + 1):
                for M in itertools.combinations(avail, m):
                    vs = [v for e in M for v in e]
                    if len(vs) != len(set(vs)): continue
                    res = {tuple(sorted((idx[a], idx[b]))) for a, b in M}
                    H = nx.Graph(); H.add_nodes_from(range(k))
                    H.add_edges_from(p for p, v in base.items() if v and p not in res)
                    if nx.is_bipartite(H): return (K, M) if want_witness else True
    return None if want_witness else False

if __name__ == "__main__":
    random.seed(int(sys.argv[1])); T = int(sys.argv[2]); kmin, kmax = int(sys.argv[3]), int(sys.argv[4])
    agree = dis = yes = no = 0
    for t in range(T):
        k = random.randint(kmin, kmax); n = 2 * k + random.randint(0, 1)
        pts = random.sample(range(n), 2 * k)
        ch = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
        c = criterion(n, ch); b = brute(build(n, ch, 0))
        yes += b; no += (not b)
        if b == c: agree += 1
        else: dis += 1; print("DISAGREE n=%d chords=%s brute=%s crit=%s" % (n, ch, b, c)); sys.stdout.flush()
    print("agree %d disagree %d (planarizable %d, not %d)" % (agree, dis, yes, no))
