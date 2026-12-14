# Report the full menu of state relations realized by degree-2 gadgets with h hyperedges (up to relabeling),
# flagging those not closed under majority and not affine.
import itertools, sys
import networkx as nx
from deg2gadgets import configs, build, tree_orders, general_orders, states_for, ALL_ORDERS
def maj(a, b, c): return tuple(1 if x + y + z >= 2 else 0 for x, y, z in zip(a, b, c))
def xor3(a, b, c): return tuple(x ^ y ^ z for x, y, z in zip(a, b, c))
def closed(rel, f): return all(f(a, b, c) in rel for a in rel for b in rel for c in rel)
hmin, hmax = int(sys.argv[1]), int(sys.argv[2])
menu = {}
for G, tc, free in configs(hmin, hmax):
    hyp, term = build(G, tc, free)
    is_tree = G.number_of_edges() == G.number_of_nodes() - 1
    R = set(); nodes = list(G)
    for mids in itertools.product(range(3), repeat=len(nodes)):
        S = nx.Graph()
        for v, m in zip(nodes, mids):
            for w in hyp[v]:
                if w != hyp[v][m]: S.add_edge(hyp[v][m], w)
        R |= tree_orders(S, term) if is_tree else general_orders(S, term)
        if len(R) == len(ALL_ORDERS): break
    for lab in itertools.permutations(range(6)):
        st = frozenset(states_for(R, lab))
        if st and st not in menu: menu[st] = (list(G.edges()), tc, lab)
bad = {s: w for s, w in menu.items() if not closed(s, maj) and not closed(s, xor3)}
print("h=%d..%d distinct relations %d, non-2SAT&non-affine %d" % (hmin, hmax, len(menu), len(bad)))
for s, w in list(bad.items())[:8]: print("  ", sorted(s), "witness", w)
sizes = sorted(len(s) for s in menu); print("relation sizes:", sizes)
