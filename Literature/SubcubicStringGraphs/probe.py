# Claw test of the enclosure obstruction. Gadget = random chords + claws on positions 0..N-1 (some empty).
# Terminals must be CHORDS that are ACCESSIBLE: there is an empty position s such that a probe chord (s, infinity)
# crosses that terminal and no other gadget bridge (so a wire can read it). We look for a projected relation on 3
# accessible terminals that is neither majority-closed (2-SAT) nor affine  => NP-hard local constraint.
import itertools, random, sys
from gadgets import solutions, non_majority
from port2 import port as port_pair

def crosses_probe(br, s):
    return any(p < s for p in br) and any(p > s for p in br)

def port(N, bridges, t):
    occ = {p for b in bridges for p in b}
    for s in range(N):
        if s in occ: continue
        hit = [i for i, b in enumerate(bridges) if crosses_probe(b, s)]
        if hit == [t]: return s
    return None

def affine(rel):
    rel = set(rel)
    return all(tuple(x ^ y ^ z for x, y, z in zip(a, b, c)) in rel for a in rel for b in rel for c in rel)

def inst(N, nch, ncl):
    pos = random.sample(range(N), 2 * nch + 3 * ncl); br = []
    for i in range(ncl): br.append(tuple(sorted(pos[3*i:3*i+3])))
    o = 3 * ncl
    for i in range(nch): br.append(tuple(sorted(pos[o+2*i:o+2*i+2])))
    return br

if __name__ == "__main__":
    random.seed(int(sys.argv[1])); trials = int(sys.argv[2]); maxcl = int(sys.argv[3])
    found = 0
    for tr in range(trials):
        ncl = random.randint(0, maxcl); nch = random.randint(3, 5)
        need = 2 * nch + 3 * ncl; N = need + random.randint(3, 6)
        br = inst(N, nch, ncl)
        ports = {t: port_pair(N, br, t) for t in range(len(br)) if len(br[t]) == 2}
        acc = [t for t, s in ports.items() if s is not None]
        if len(acc) < 3: continue
        sols = solutions(N, br)
        if not sols: continue
        tested = globals().setdefault("tested", [0]); tested[0] += 1
        for T in itertools.combinations(acc, 3):
            rel = {tuple(s[t] for t in T) for s in sols}
            if non_majority(rel) and not affine(rel):
                found += 1
                print("HIT N=", N, "bridges=", br, "terms=", T, "ports=", [ports[t] for t in T], "rel=", sorted(rel))
                break
        if found >= 3: break
    print("tested", globals().get("tested"), "done trials", trials, "maxclaws", maxcl, "found", found)
