import itertools, sys, pickle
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
        if st and st not in menu: menu[st] = (list(G.edges()), dict(tc), lab)
pickle.dump(menu, open('menu_h%d_%d.pkl' % (hmin, hmax), 'wb'))
for s, w in sorted(menu.items(), key=lambda kv: (len(kv[0]), sorted(kv[0]))):
    tag = ('2SAT ' if closed(s, maj) else '') + ('AFF' if closed(s, xor3) else '')
    print(len(s), tag, sorted(''.join(map(str, t)) for t in s))
