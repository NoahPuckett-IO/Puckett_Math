# Can each odd o pick at most one divisor d>=3 (triangle {o-d, o, o+d}) so that all non-pow2 evens <= n are covered?
import sys, math
from ortools.sat.python import cp_model
def run(n):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    m = cp_model.CpModel(); ch = {}
    cov = {e: [] for e in ev}
    for o in range(3, n + 1, 2):
        lits = []
        for d in range(3, o + 1, 2):
            if o % d: continue
            v = m.NewBoolVar(f'{o}_{d}'); ch[(o, d)] = v; lits.append(v)
            for e in (o - d, o + d):
                if e in cov: cov[e].append(v)
        m.AddAtMostOne(lits)
    for e in ev: m.AddBoolOr(cov[e])
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    r = s.Solve(m)
    st = s.StatusName(r)
    sol = {o: d for (o, d), v in ch.items() if st in ('OPTIMAL', 'FEASIBLE') and s.Value(v)}
    return st, sol
for n in [int(a) for a in sys.argv[1:]]:
    st, sol = run(n)
    print(n, st, flush=True)
