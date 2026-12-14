# End-to-end check of the TWISTED-CYCLE NAE gadget for subcubic string graphs (G string <=> some matching M has G/M planar).
# Frame: one cycle C. Bridge B: 4-cycle w1 w2 w3 w4 with every edge subdivided (m-vertices), legs w_i -> s_i, where the
# legs appear on C in the order s1,s2,s4,s3 (twisted). Chords X=(xe,xx), Y=(yy,ye) with xe,s1,s2 consecutive on C and
# s4,s3,ye consecutive. Forcing chords: Z (=> X=B), Z2 (=> Y=B), W (=> X=Y). Claim: NAE(X,B,Y), so any two forcers => fail.
# Matchings: an edge at a degree-2 vertex never matters (contracting it is a homeomorphism), so only edges between
# vertices of degree 3 are enumerated -> at most 2^12 cases. Planarity checked by networkx.
import itertools, sys
import networkx as nx

def build(forcers, twisted=True):
    seq = ['xe', 's1', 's2', '|', 'Zp', '|', 'Wp', '|', 'xx', '|', 'yy', '|', 'Wq', '|', 'Z2p', '|',
           ('s4' if twisted else 's3'), ('s3' if twisted else 's4'), 'ye', '|', 'Z2q', '|', 'Zq', '|']
    seq = [t for t in seq if not (t[0] in 'ZW' and t.rstrip('pq') not in forcers)]
    # collapse double pads
    out = []
    for t in seq:
        if t == '|' and out and out[-1] == '|': continue
        out.append(t)
    G = nx.Graph(); names = []
    for i, t in enumerate(out):
        names.append(t if t != '|' else 'pad%d' % i)
    n = len(names)
    for i in range(n): G.add_edge(names[i], names[(i + 1) % n])
    for i in range(1, 5):                       # B: subdivided 4-cycle + legs
        j = i % 4 + 1
        G.add_edge('w%d' % i, 'm%d%d' % (i, j)); G.add_edge('m%d%d' % (i, j), 'w%d' % j)
        G.add_edge('w%d' % i, 's%d' % i)
    G.add_edge('xe', 'xx'); G.add_edge('yy', 'ye')
    for f in forcers: G.add_edge(f + 'p', f + 'q')
    return G

def planarizable(G):
    E = [e for e in G.edges() if G.degree(e[0]) == 3 and G.degree(e[1]) == 3]
    wins = []
    for r in range(len(E) + 1):
        for M in itertools.combinations(E, r):
            vs = [v for e in M for v in e]
            if len(vs) != len(set(vs)): continue
            H = G.copy()
            for u, v in M: H = nx.contracted_nodes(H, u, v, self_loops=False)
            if nx.check_planarity(H)[0]: wins.append(M)
        if wins: return wins            # smallest planarizing matchings
    return []

if __name__ == "__main__":
    for twisted in (True, False):
        print("twisted" if twisted else "CONTROL (untwisted B)")
        for fs in [(), ('Z',), ('Z2',), ('W',), ('Z', 'Z2'), ('Z', 'W'), ('Z2', 'W'), ('Z', 'Z2', 'W')]:
            G = build(fs, twisted)
            w = planarizable(G)
            print("  forcers", fs, "->", ("planarizable, e.g. " + str(sorted(w[0]))) if w else "NOT planarizable")
    # key lemma: C + B alone needs frame merge (s1,s2) or (s4,s3)
    G = build((), True); G.remove_edge('xe', 'xx'); G.remove_edge('yy', 'ye')
    E = [e for e in G.edges() if G.degree(e[0]) == 3 and G.degree(e[1]) == 3]
    bad = []
    for r in range(len(E) + 1):
        for M in itertools.combinations(E, r):
            vs = [v for e in M for v in e]
            if len(vs) != len(set(vs)): continue
            H = G.copy()
            for u, v in M: H = nx.contracted_nodes(H, u, v, self_loops=False)
            if nx.check_planarity(H)[0]:
                S = {frozenset(e) for e in M}
                if frozenset(('s1', 's2')) not in S and frozenset(('s4', 's3')) not in S: bad.append(M)
    print("C+B planarizing matchings avoiding both fix-merges:", bad)
