# Conjecture B search (OR3 pattern) on kernels, using two facts:
#  (Mono) O(M) is monotone in M: contracting an edge of a disc-embedded graph keeps the embedding, so orders only grow.
#  Pattern at order o with port pairing: flips o1,o2,o3 realizable under contractible set C, o not.
#  WLOG C = M1 u M2 u M3 (Mi a minimal realizer of oi); C must not contain two parallel kernel edges (F simple).
# Also checks (LemmaP): for a single matching M, the state set of O(M) under each port pairing is a subcube.
import itertools, random, sys, time
import networkx as nx
from kernel import random_kernel, key_of, matchings
from deg2gadgets import general_orders, cyc_canon, ALL_ORDERS

def build(edges, cnt, h, M):
    rep = list(range(h))
    for j in M:
        u, v = edges[j]; rep[v] = u
    S = nx.Graph(); terms = []
    for i, (u, v) in enumerate(edges):
        if i in M: continue
        S.add_edge(rep[u], ('m', i)); S.add_edge(('m', i), rep[v])
    for v in range(h):
        for j in range(cnt[v]): t = ('t', v, j); S.add_edge(rep[v], t); terms.append(t)
    return S, terms

def orders(edges, cnt, h, M):
    S, terms = build(edges, cnt, h, M)
    H = S.copy()
    for t in terms: H.add_edge('z', t)
    if not nx.check_planarity(H)[0]: return frozenset()
    return frozenset(general_orders(S, terms))

def pairings_and_states(o):
    """o canonical cyclic order (tuple of 6 terminal indices). Yield (o, [o1,o2,o3]) for both adjacent pairings."""
    for off in (0, 1):
        seq = list(o[off:]) + list(o[:off])
        flips = []
        for i in range(3):
            s = seq[:]; s[2 * i], s[2 * i + 1] = s[2 * i + 1], s[2 * i]; flips.append(cyc_canon(s))
        yield off, flips

def minimal(fam):
    fam = sorted(fam, key=len); out = []
    for m in fam:
        if not any(set(x) <= set(m) for x in out): out.append(m)
    return out

def analyse(edges, cnt, h, stats):
    par = {}
    for j, (u, v) in enumerate(edges): par.setdefault(frozenset((u, v)), []).append(j)
    bad_pairs = [set(js) for js in par.values() if len(js) > 1]
    Ms = matchings(edges)
    O = {M: orders(edges, cnt, h, M) for M in Ms}
    # Lemma P check
    for M, os_ in O.items():
        for o in os_:
            for off, flips in pairings_and_states(o):
                seq = list(o[off:]) + list(o[:off])
                st = set()
                for bits in itertools.product((0, 1), repeat=3):
                    s = seq[:]
                    for i, b in enumerate(bits):
                        if b: s[2 * i], s[2 * i + 1] = s[2 * i + 1], s[2 * i]
                    if cyc_canon(s) in os_: st.add(bits)
                free = [any(x[i] != y[i] for x in st for y in st) for i in range(3)]
                if len(st) != 2 ** sum(free): stats['lemmaP_fail'] += 1; print("LemmaP FAIL", edges, cnt, M, o, sorted(st))
    real = {}
    for M, os_ in O.items():
        for o in os_: real.setdefault(o, []).append(M)
    mins = {o: minimal(f) for o, f in real.items()}
    for o in ALL_ORDERS:
        for off, flips in pairings_and_states(o):
            if not all(f in mins for f in flips): continue
            for M1 in mins[flips[0]]:
                for M2 in mins[flips[1]]:
                    for M3 in mins[flips[2]]:
                        C = set(M1) | set(M2) | set(M3)
                        if any(p <= C for p in bad_pairs): continue
                        if any(set(N) <= C for N in mins.get(o, [])): continue
                        print("OR3 PATTERN!", edges, cnt, "order", o, "off", off, "M", M1, M2, M3); sys.stdout.flush()
                        stats['pattern'] += 1; return

if __name__ == "__main__":
    h = int(sys.argv[1]); budget = float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(seed); T0 = time.time(); seen = set()
    stats = {'kernels': 0, 'pattern': 0, 'lemmaP_fail': 0}
    while time.time() - T0 < budget:
        r = random_kernel(h, rng)
        if r is None: continue
        k = key_of(r[0], r[1], h)
        if k in seen: continue
        seen.add(k); stats['kernels'] += 1
        analyse(r[0], r[1], h, stats)
        if stats['kernels'] % 25 == 0: print("progress", stats, round(time.time() - T0)); sys.stdout.flush()
    print("FINAL h", h, stats)
