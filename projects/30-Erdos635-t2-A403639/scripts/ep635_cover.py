# Does a cover exist: every non-power-of-2 even in [n] is put in a group of 1 or 2 evens (2 = adjacent evens),
# each group assigned to a distinct odd adjacent to all its members?  (Implies Claim A.)
import sys
from ortools.sat.python import cp_model
def adj(z, w):
    import math
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def run(n):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    nb = {e: [o for o in od if adj(e, o)] for e in ev}
    m = cp_model.CpModel(); groups = []
    for e in ev:
        for o in nb[e]: groups.append(((e,), o))
    for i, e in enumerate(ev):
        for f in ev[i + 1:]:
            if adj(e, f):
                for o in set(nb[e]) & set(nb[f]): groups.append(((e, f), o))
    y = [m.NewBoolVar('') for _ in groups]
    for e in ev: m.AddExactlyOne(y[i] for i, g in enumerate(groups) if e in g[0])
    for o in od: m.AddAtMostOne(y[i] for i, g in enumerate(groups) if g[1] == o)
    # prefer singletons (fewer triangles)
    m.Minimize(sum(y[i] for i, g in enumerate(groups) if len(g[0]) == 2))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    r = s.Solve(m)
    st = s.StatusName(r)
    tri = [(g[0], g[1]) for i, g in enumerate(groups) if st in ('OPTIMAL', 'FEASIBLE') and s.Value(y[i]) and len(g[0]) == 2]
    return st, tri
for n in [int(a) for a in sys.argv[1:]]:
    st, tri = run(n); print(n, st, 'triangles needed:', len(tri), tri[:12], flush=True)
