import itertools
import networkx as nx
from deg2gadgets import general_orders, states_for, ALL_ORDERS
def states_of(hyps, terms):
    R = set()
    for mids in itertools.product(range(3), repeat=len(hyps)):
        S = nx.Graph(); S.add_nodes_from(terms)
        for h, m in zip(hyps, mids):
            for w in h:
                if w != h[m]: S.add_edge(h[m], w)
        R |= general_orders(S, terms)
    return states_for(R, tuple(range(6)))
T = list('abcdef')
print("equality gadget:", sorted(states_of([list('acf'), list('ade'), list('bce')], T)))
print("disjunction gadget:", sorted(states_of([list('acy'), list('exy'), list('abx'), list('dfy'), list('byz'), list('dxz')], T)))
