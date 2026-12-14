# H1: the largest odd in N(F) has exactly one neighbour in F.   H2: the smallest odd in N(F) has exactly one.
import sys, math
from ortools.sat.python import cp_model
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def test(n, which):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    NO = {o: [e for e in ev if adj(e, o)] for o in od}
    fails = []
    for o in od:
        if len(NO[o]) < 2: continue
        m = cp_model.CpModel(); x = {e: m.NewBoolVar('') for e in ev}
        for i, e in enumerate(ev):
            for f in ev[i + 1:]:
                if adj(e, f): m.AddBoolOr([x[e].Not(), x[f].Not()])
        m.Add(sum(x[e] for e in NO[o]) >= 2)
        others = [p for p in od if (p > o if which == 'max' else p < o)]
        for p in others:
            for e in NO[p]: m.Add(x[e] == 0)
        s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 30
        r = s.Solve(m)
        if s.StatusName(r) in ('OPTIMAL', 'FEASIBLE'):
            fails.append((o, [e for e in ev if s.Value(x[e])]))
            if len(fails) >= 3: break
    return fails
for n in [int(a) for a in sys.argv[1:]]:
    for w in ('max', 'min'):
        print(n, w, test(n, w), flush=True)
