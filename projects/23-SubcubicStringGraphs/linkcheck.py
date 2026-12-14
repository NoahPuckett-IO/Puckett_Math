# Reverse-direction certificate (Lemma 5.13 of arXiv 2612.15782) for a gadget:
# for every FORBIDDEN state and every minimal support (each hyperedge -> 2-edge path), there must be terminals p,q,r,s
# in this cyclic order with vertex-disjoint p-r and q-s paths. Also re-derives the realizable states.
import itertools
import networkx as nx
from deg2gadgets import general_orders, states_for, cyc_canon

def state_seq(bits, lab):
    seq = []
    for p, b in zip(((0, 1), (2, 3), (4, 5)), bits):
        seq += [lab[p[0]], lab[p[1]]] if b == 0 else [lab[p[1]], lab[p[0]]]
    return seq

def crossing_linkage(S, order_terms):
    n = len(order_terms)
    for i, j, k, l in itertools.combinations(range(n), 4):
        p, q, r, s = order_terms[i], order_terms[j], order_terms[k], order_terms[l]
        for path in nx.all_simple_paths(S, p, r):
            if q in path or s in path: continue
            H = S.copy(); H.remove_nodes_from(path)
            if q in H and s in H and nx.has_path(H, q, s): return True
    return False

def certify(hyps, terms, lab):
    supports = []
    for mids in itertools.product(range(3), repeat=len(hyps)):
        S = nx.Graph(); S.add_nodes_from(terms)
        for h, m in zip(hyps, mids):
            for w in h:
                if w != h[m]: S.add_edge(h[m], w)
        supports.append(S)
    R = set()
    for S in supports: R |= general_orders(S, terms)
    realizable = states_for(R, lab)
    report = {}
    for bits in itertools.product((0, 1), repeat=3):
        if bits in realizable: report[bits] = 'realizable'; continue
        seq = [terms[t] for t in state_seq(bits, lab)]
        report[bits] = 'forbidden+certified' if all(crossing_linkage(S, seq) for S in supports) else 'forbidden-NOT-certified'
    return report

def hexagon():
    hyps = []; terms = ['t%d' % i for i in range(6)]
    for i in range(6):
        hyps.append(['s%d%d' % (min(i, (i - 1) % 6), max(i, (i - 1) % 6)), 's%d%d' % (min(i, (i + 1) % 6), max(i, (i + 1) % 6)), terms[i]])
    return hyps, terms

if __name__ == "__main__":
    hyps, terms = hexagon()
    print("hexagon equality gadget, hyperedges:", hyps)
    for k, v in certify(hyps, terms, (0, 3, 1, 4, 2, 5)).items(): print("  state", ''.join(map(str, k)), v)
