# Degree-2 gadget relations via KERNELS (much cheaper than 3^h support enumeration).
# Facts used (proved in notes section 13): a degree-2 3-port gadget = subcubic graph F with 6 dangling terminal ends;
# realizable boundary orders = union over matchings M of F of disc-embeddability of F/M (CEF). Suppressing degree-2
# vertices only makes the suppressed edge non-contractible (contracting onto a degree-2 vertex is topologically trivial).
# So gadget = kernel K (all nodes degree 3 counting terminal ends) + a set C of contractible kernel edges.
import itertools, random, sys, pickle
import networkx as nx
from deg2gadgets import general_orders, states_for, ALL_ORDERS

def maj(a, b, c): return tuple(1 if x + y + z >= 2 else 0 for x, y, z in zip(a, b, c))
def closed(rel, f): return all(f(a, b, c) in rel for a in rel for b in rel for c in rel)

def random_kernel(h, rng):
    stubs = []
    # place 6 terminal ends, at most 2 per node
    while True:
        cnt = [0] * h
        for _ in range(6): cnt[rng.randrange(h)] += 1
        if max(cnt) <= 2: break
    for v in range(h): stubs += [v] * (3 - cnt[v])
    rng.shuffle(stubs)
    edges = [(stubs[i], stubs[i + 1]) for i in range(0, len(stubs), 2)]
    if any(u == v for u, v in edges): return None
    G = nx.MultiGraph(); G.add_nodes_from(range(h)); G.add_edges_from(edges)
    if not nx.is_connected(G): return None
    return edges, cnt

def key_of(edges, cnt, h):
    G = nx.Graph()
    for i, (u, v) in enumerate(edges): G.add_edge(u, ('m', i)); G.add_edge(('m', i), v)
    for v in range(h):
        for j in range(cnt[v]): G.add_edge(v, ('t', v, j))
    for n in G: G.nodes[n]['l'] = 'k' if isinstance(n, int) else n[0]
    return nx.weisfeiler_lehman_graph_hash(G, node_attr='l', iterations=5)

def matchings(edges):
    out = [()]
    def rec(i, used, cur):
        for j in range(i, len(edges)):
            u, v = edges[j]
            if u in used or v in used: continue
            m = cur + (j,); out.append(m); rec(j + 1, used | {u, v}, m)
    rec(0, frozenset(), ()); return out

def orders_for(edges, cnt, h, M):
    rep = list(range(h))
    for j in M:
        u, v = edges[j]; rep[v] = u
    S = nx.Graph(); terms = []
    for i, (u, v) in enumerate(edges):
        if i in M: continue
        S.add_edge(rep[u], ('m', i)); S.add_edge(('m', i), rep[v])
    for v in range(h):
        for j in range(cnt[v]): t = ('t', v, j); S.add_edge(rep[v], t); terms.append(t)
    return terms, general_orders(S, terms)

if __name__ == "__main__":
    import time; T0=time.time(); h = int(sys.argv[1]); samples = int(sys.argv[2]); budget = float(sys.argv[3]) if len(sys.argv)>3 else 1e9; rng = random.Random(1)
    seen = set(); menu = {}; nk = 0
    for _ in range(samples):
        if time.time()-T0 > budget: break
        r = random_kernel(h, rng)
        if r is None: continue
        edges, cnt = r; k = key_of(edges, cnt, h)
        if k in seen: continue
        seen.add(k); nk += 1
        Ms = matchings(edges); per = {}
        for M in Ms:
            terms, O = orders_for(edges, cnt, h, M); per[M] = O
        # every downward-closed contractible set C: relation = union over matchings inside C
        simple = [j for j, (u, v) in enumerate(edges) if sum(1 for e in edges if set(e) == {u, v}) == 1 or True]
        rels = set()
        for mask in range(1 << len(edges)):
            R = set()
            for M, O in per.items():
                if all(mask >> j & 1 for j in M): R |= O
            rels.add(frozenset(R))
        for R in rels:
            for lab in itertools.permutations(range(6)):
                st = frozenset(states_for(R, lab))
                if st and st not in menu:
                    menu[st] = (edges, cnt, lab)
                    if not closed(st, maj):
                        print("NON-MAJORITY:", sorted(''.join(map(str, t)) for t in st), "kernel", edges, cnt, "lab", lab); sys.stdout.flush()
    pickle.dump(menu, open('kmenu_h%d.pkl' % h, 'wb'))
    print("h", h, "kernels", nk, "relations", len(menu), "non-majority", sum(1 for s in menu if not closed(s, maj)))
