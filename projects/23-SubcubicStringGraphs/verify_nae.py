# Ground-truth check of a candidate NAE gadget (from pinchgad2.py) with networkx, no criterion involved.
# 1. Expand: insert free pads on both sides of every probe end (gives forcers room).
# 2. Forcers: EQ(a,b) = chord crossing exactly probes a,b. NEQ(a,b) = chord A crossing only probe a plus chord B
#    crossing exactly A and probe b (then pb = A = not pa).
# 3. For each pattern class (all equal; exactly one differs, 3 ways) build gadget+probes+forcers and test whether some
#    matching planarizes (edges at degree-2 vertices skipped: contracting them is a homeomorphism).
import itertools, sys
import networkx as nx

def cross(x, y):
    (a, b), (c, d) = sorted(x), sorted(y)
    return (a < c < b < d) or (c < a < d < b)

def expand(N, ch, probes, pad=2):
    ends = {p for pr in probes for p in pr}
    newpos = {}; seq = []
    for p in range(N):
        if p in ends: seq += ['pad'] * pad + [p] + ['pad'] * pad
        else: seq.append(p)
    for i, t in enumerate(seq):
        if t != 'pad': newpos[t] = i
    m = lambda c: tuple(sorted((newpos[c[0]], newpos[c[1]])))
    return len(seq), [m(c) for c in ch], [m(c) for c in probes]

def find_chord(N, chords, want, occ):
    free = [s for s in range(N) if s not in occ]
    for lo, hi in itertools.combinations(free, 2):
        if {i for i, c in enumerate(chords) if cross((lo, hi), c)} == set(want): return (lo, hi)
    return None

def planarizable(N, chords):
    G = nx.Graph()
    for i in range(N): G.add_edge(('c', i), ('c', (i + 1) % N))
    for a, b in chords: G.add_edge(('c', a), ('c', b))
    E = [e for e in G.edges() if G.degree(e[0]) == 3 and G.degree(e[1]) == 3]
    def rec(i, used, M):
        if i == len(E):
            H = G
            for u, v in M: H = nx.contracted_nodes(H, u, v, self_loops=False, copy=True)
            return nx.check_planarity(H)[0]
        if rec(i + 1, used, M): return True
        u, v = E[i]
        if u in used or v in used: return False
        return rec(i + 1, used | {u, v}, M + [E[i]])
    return rec(0, frozenset(), [])

if __name__ == "__main__":
    N0 = 19; ch0 = [(2, 15), (0, 12), (6, 13), (4, 17), (7, 8)]; pr0 = [(1, 3), (5, 14), (16, 18)]
    N, ch, pr = expand(N0, ch0, pr0)
    base = ch + pr; P = [len(ch), len(ch) + 1, len(ch) + 2]
    print("expanded N=%d chords=%s probes=%s" % (N, ch, pr)); sys.stdout.flush()
    print("gadget+probes alone planarizable:", planarizable(N, base)); sys.stdout.flush()
    tests = {'all equal (expect NO)': [('EQ', 0, 1), ('EQ', 1, 2)],
             'p0 differs (expect YES)': [('NEQ', 0, 1), ('EQ', 1, 2)],
             'p1 differs (expect YES)': [('NEQ', 1, 0), ('EQ', 0, 2)],
             'p2 differs (expect YES)': [('NEQ', 2, 0), ('EQ', 0, 1)]}
    for name, spec in tests.items():
        chords = list(base); occ = {p for c in chords for p in c}; ok = True
        for kind, a, b in spec:
            if kind == 'EQ':
                z = find_chord(N, chords, [P[a], P[b]], occ)
                if z is None: ok = False; break
                chords.append(z); occ |= set(z)
            else:
                A = find_chord(N, chords, [P[a]], occ)
                if A is None: ok = False; break
                chords.append(A); occ |= set(A)
                B = find_chord(N, chords, [len(chords) - 1, P[b]], occ)
                if B is None: ok = False; break
                chords.append(B); occ |= set(B)
        if not ok: print(name, ": could not place forcers"); continue
        print(name, ": forcers", chords[len(base):], "-> planarizable =", planarizable(N, chords)); sys.stdout.flush()
