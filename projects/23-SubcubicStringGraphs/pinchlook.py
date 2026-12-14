import sys, networkx as nx
from hamthm import build, matchings
def all_min(G, cap=6):
    best = None; out = []
    for M in matchings(G):
        H = G
        for u, v in M: H = nx.contracted_nodes(H, u, v, self_loops=False, copy=True)
        if nx.check_planarity(H)[0]:
            out.append(M)
    m = min(len(M) for M in out); return [M for M in out if len(M) == m][:cap], len(out)
for r in (5, 6):
    ch = [(i, i + r) for i in range(r)]
    G = build(2 * r, ch, 0)
    mins, tot = all_min(G)
    print("r=%d planarizing matchings total %d; minimum size %d examples:" % (r, tot, len(mins[0])))
    for M in mins: print("   ", sorted(M))
