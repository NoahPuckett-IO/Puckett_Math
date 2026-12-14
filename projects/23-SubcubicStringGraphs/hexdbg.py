import itertools, networkx as nx
from linkcheck import hexagon
from deg2gadgets import general_orders, cyc_canon
hyps, terms = hexagon()
target = cyc_canon([0,3,4,1,2,5])
for mids in itertools.product(range(3), repeat=6):
    S = nx.Graph(); S.add_nodes_from(terms)
    for h, m in zip(hyps, mids):
        for w in h:
            if w != h[m]: S.add_edge(h[m], w)
    if target in general_orders(S, terms):
        print("mids", mids, "edges", sorted(S.edges())); print("cycles", nx.cycle_basis(S)); break
