# Twisted-cycle gadget v2. B = 4-cycle w1..w4 (cycle edges subdivided), legs w_i - s_i NOT subdivided, legs on C in order
# s1, s2, s4, s3 (twisted). B is fixed only by contracting two legs: one of {s1,s2} and one of {s3,s4}.
# X = (xa, xb): xa just before s1, xb in gap (s1,s2)  -> needs merge (xa,s1) if on B's page.
# X'= (xc, xd): xc in gap (s1,s2), xd just after s2  -> needs merge (s2,xd) if on B's page.  X, X' disjoint.
# Forcers (subdivided chords): Z => X=B, Z2 => X'=B, W => X=X'. Claim NAE(X,B,X'): any two forcers -> not planarizable.
import itertools, sys
import networkx as nx

def build(forcers, twisted=True):
    seq = ['Zq', '|', 'xa', 's1', '|', 'Zp', '|', 'Wp', '|', 'xb', '|', 'xc', '|', 'Wq', '|', 'Z2p', '|', 's2', 'xd', '|',
           ('s4' if twisted else 's3'), '|', 'Z2q', '|', ('s3' if twisted else 's4'), '|']
    seq = [t for t in seq if not (t[0] in 'ZW' and t[:-1] not in forcers)]
    out = []
    for t in seq:
        if t == '|' and out and out[-1] == '|': continue
        out.append(t)
    if out[0] == '|' and out[-1] == '|': out.pop()
    G = nx.Graph(); names = [t if t != '|' else 'pad%d' % i for i, t in enumerate(out)]
    for i in range(len(names)): G.add_edge(names[i], names[(i + 1) % len(names)])
    for i in range(1, 5):
        j = i % 4 + 1
        G.add_edge('w%d' % i, 'm%d%d' % (i, j)); G.add_edge('m%d%d' % (i, j), 'w%d' % j)
        G.add_edge('w%d' % i, 's%d' % i)
    def chord(u, v): G.add_edge(u, u + v + '_mid'); G.add_edge(u + v + '_mid', v)   # subdivided chord
    chord('xa', 'xb'); chord('xc', 'xd')
    for f in forcers: chord(f + 'p', f + 'q')
    return G

def all_planarizing(G):
    E = [e for e in G.edges() if G.degree(e[0]) == 3 and G.degree(e[1]) == 3]
    wins = []
    for r in range(len(E) + 1):
        for M in itertools.combinations(E, r):
            vs = [v for e in M for v in e]
            if len(vs) != len(set(vs)): continue
            H = G.copy()
            for u, v in M: H = nx.contracted_nodes(H, u, v, self_loops=False)
            if nx.check_planarity(H)[0]: wins.append(sorted(tuple(sorted(e)) for e in M))
    return E, wins

if __name__ == "__main__":
    for twisted in (True, False):
        print("TWISTED" if twisted else "CONTROL (untwisted)")
        for fs in [(), ('Z',), ('Z2',), ('W',), ('Z', 'Z2'), ('Z', 'W'), ('Z2', 'W'), ('Z', 'Z2', 'W')]:
            E, w = all_planarizing(build(fs, twisted))
            print("  forcers %-16s matchable=%d -> %s" % (fs, len(E), ("YES e.g. " + str(min(w, key=len))) if w else "NO"))
    G = build((), True)
    for e in [('xa', 'xb'), ('xc', 'xd')]:
        G.remove_edge(e[0], e[0] + e[1] + '_mid'); G.remove_node(e[0] + e[1] + '_mid')
    E, w = all_planarizing(G)
    print("C+B alone, minimal planarizing matchings:", sorted({tuple(m) for m in w if not any(set(o) < set(m) for o in w)}))
