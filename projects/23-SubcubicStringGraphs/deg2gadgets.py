# Search for DEGREE-2 gadgets for the planar-support reduction framework of arXiv 2612.15782 (Construction 4.2).
# A gadget: linear 3-uniform hypergraph; 6 terminals a..f, each in exactly ONE gadget hyperedge; internal vertices in
# <= 2 hyperedges. Encoded by a simple graph F (nodes = hyperedges, edges = shared internal vertices, max deg 3); the
# 3 - deg(v) free slots of node v hold terminals or private vertices.
# State s1s2s3: terminals on a disc boundary, ports P1=(a,b),P2=(c,d),P3=(e,f) consecutive and in that clockwise order;
# bit 0 iff p1 immediately follows p0.  Realizable state = some support (each hyperedge -> 2-edge path) embeds in the
# disc in that order.  Wanted: EQUALITY gadget (exactly two complementary states) and CLAUSE gadget (exactly 7 states).
import itertools, sys
import networkx as nx
from networkx.generators.atlas import graph_atlas_g

def cyc_canon(seq):
    n = len(seq); best = None
    for s in (list(seq), list(reversed(seq))):
        i = s.index(0); r = tuple(s[i:] + s[:i])
        if best is None or r < best: best = r
    return best

ALL_ORDERS = sorted({cyc_canon((0,) + p) for p in itertools.permutations(range(1, 6))})

def tree_orders(S, term):
    """S a tree; terminals term[0..5]. Return set of canonical cyclic orders realizable in a disc."""
    out = set()
    splits = []
    for u, v in S.edges():
        H = S.copy(); H.remove_edge(u, v)
        side = nx.node_connected_component(H, u)
        A = frozenset(i for i, t in enumerate(term) if t in side)
        if 0 < len(A) < 6: splits.append(A)
    for o in ALL_ORDERS:
        pos = {t: k for k, t in enumerate(o)}
        ok = True
        for A in splits:
            idx = sorted(pos[i] for i in A); S_ = set(idx)
            if sum(1 for k in S_ if (k - 1) % 6 not in S_) != 1: ok = False; break
        if ok: out.add(o)
    return out

def general_orders(S, term):
    out = set()
    for o in ALL_ORDERS:
        H = S.copy(); z = ('z',)
        for k in range(6):
            H.add_edge(term[o[k]], term[o[(k + 1) % 6]]); H.add_edge(z, term[o[k]])
        if nx.check_planarity(H)[0]: out.add(o)
    return out

def states_for(R, lab):
    # lab: label index (a=0..f=5) -> terminal index
    st = set()
    for bits in itertools.product((0, 1), repeat=3):
        seq = []
        for p, b in zip(((0, 1), (2, 3), (4, 5)), bits):
            seq += [lab[p[0]], lab[p[1]]] if b == 0 else [lab[p[1]], lab[p[0]]]
        if cyc_canon(seq) in R: st.add(bits)
    return st

def configs(hmin, hmax):
    for G in graph_atlas_g():
        h = G.number_of_nodes()
        if h < hmin or h > hmax or not nx.is_connected(G) or max(dict(G.degree()).values()) > 3: continue
        free = {v: 3 - G.degree(v) for v in G}
        if sum(free.values()) < 6: continue
        nodes = list(G)
        for tcount in itertools.product(*[range(free[v] + 1) for v in nodes]):
            if sum(tcount) != 6: continue
            yield G, dict(zip(nodes, tcount)), free

def build(G, tc, free):
    """hyperedges as vertex lists; terminals list."""
    hyp = {v: [] for v in G}; term = []
    for u, v in G.edges(): x = ('s', u, v); hyp[u].append(x); hyp[v].append(x)
    for v in G:
        for i in range(tc[v]): t = ('t', v, i); hyp[v].append(t); term.append(t)
        for i in range(free[v] - tc[v]): hyp[v].append(('p', v, i))
    return hyp, term

if __name__ == "__main__":
    hmin, hmax = int(sys.argv[1]), int(sys.argv[2])
    seen = set(); ncfg = 0; hitsE = hitsD = 0
    for G, tc, free in configs(hmin, hmax):
        hyp, term = build(G, tc, free)
        is_tree = G.number_of_edges() == G.number_of_nodes() - 1
        R = set(); nodes = list(G)
        for mids in itertools.product(range(3), repeat=len(nodes)):
            S = nx.Graph()
            for v, m in zip(nodes, mids):
                vs = hyp[v]; c = vs[m]
                for w in vs:
                    if w != c: S.add_edge(c, w)
            R |= tree_orders(S, term) if is_tree else general_orders(S, term)
            if len(R) == len(ALL_ORDERS): break
        ncfg += 1
        key = (G.number_of_nodes(), tuple(sorted(G.degree())), frozenset(R))
        if key in seen: continue
        seen.add(key)
        for lab in itertools.permutations(range(6)):
            st = states_for(R, lab)
            if len(st) == 2:
                s, t = sorted(st)
                if all(x != y for x, y in zip(s, t)):
                    hitsE += 1
                    if hitsE <= 3: print("EQUALITY-type: F edges", list(G.edges()), "terminals per node", tc, "labels->terminal", lab, "states", sorted(st)); sys.stdout.flush()
                    break
            if len(st) == 7:
                hitsD += 1
                if hitsD <= 3: print("CLAUSE-type: F edges", list(G.edges()), "terminals per node", tc, "labels->terminal", lab, "states", sorted(st)); sys.stdout.flush()
                break
    print("configs", ncfg, "distinct", len(seen), "equality hits", hitsE, "clause hits", hitsD)
