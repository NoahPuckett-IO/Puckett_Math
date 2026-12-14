# Gadget search in the pinch model (criterion from pinch.py, assumed). Cycle positions 0..N-1, some empty.
# Chords single edges. For each (K, M) the graph Eff is built; all proper 2-colourings collected; relation on 3
# probe-accessible terminal chords. Report relations neither majority- nor affine-closed.
import itertools, random, sys
import networkx as nx
LAMINAR = True
from pinch import cross
from port2 import port

def relation(N, ch, T):
    k = len(ch); idx = {}
    for i, (a, b) in enumerate(ch): idx[a] = i; idx[b] = i
    C = [[i != j and cross(ch[i], ch[j]) for j in range(k)] for i in range(k)]
    cyc = [(p, (p + 1) % N) for p in range(N) if p in idx and (p + 1) % N in idx and idx[p] != idx[(p + 1) % N]]
    rel = set()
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
                    if not nx.is_bipartite(H): continue
                    comps = list(nx.connected_components(H))
                    col0 = {}
                    for comp in comps:
                        s = next(iter(comp)); col0.update(nx.bipartite.color(H.subgraph(comp)))
                    cid = {v: ci for ci, comp in enumerate(comps) for v in comp}
                    for flips in itertools.product((0, 1), repeat=len({cid[t] for t in T})):
                        fm = dict(zip(sorted({cid[t] for t in T}), flips))
                        rel.add(tuple(col0[t] ^ fm[cid[t]] for t in T))
    return rel

def maj(a, b, c): return tuple(1 if x + y + z >= 2 else 0 for x, y, z in zip(a, b, c))
def xor3(a, b, c): return tuple(x ^ y ^ z for x, y, z in zip(a, b, c))
def closed(rel, f): return all(f(a, b, c) in rel for a in rel for b in rel for c in rel)

if __name__ == "__main__":
    random.seed(int(sys.argv[1])); trials = int(sys.argv[2]); tested = found = 0
    for tr in range(trials):
        k = random.randint(4, 6); N = 2 * k + random.randint(4, 7)
        pts = random.sample(range(N), 2 * k)
        ch = [tuple(sorted(pts[2 * i:2 * i + 2])) for i in range(k)]
        acc = [i for i in range(k) if port(N, [list(c) for c in ch], i) is not None]
        if len(acc) < 3: continue
        tested += 1
        for T in itertools.combinations(acc, 3):
            rel = relation(N, ch, T)
            if rel and not closed(rel, maj) and not closed(rel, xor3):
                found += 1; print("HIT N=%d ch=%s T=%s rel=%s" % (N, ch, T, sorted(rel))); sys.stdout.flush(); break
        if found >= 3: break
    print("tested", tested, "found", found)
