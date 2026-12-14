# S1(n): every independent F of non-pow2 evens <= n that contains an element with >= 2 odd neighbours <= n
#        has |N(F)| >= |F| + 1.   Minimize surplus under that condition.
import sys, math
from ortools.sat.python import cp_model
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def run(n):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    NB = {e: [o for o in od if adj(e, o)] for e in ev}
    m = cp_model.CpModel()
    x = {e: m.NewBoolVar('') for e in ev}; y = {o: m.NewBoolVar('') for o in od}
    for i, e in enumerate(ev):
        for f in ev[i + 1:]:
            if adj(e, f): m.AddBoolOr([x[e].Not(), x[f].Not()])
        for o in NB[e]: m.AddImplication(x[e], y[o])
    m.AddBoolOr([x[e] for e in ev if len(NB[e]) >= 2])
    m.Minimize(sum(y.values()) - sum(x.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    r = s.Solve(m)
    return s.StatusName(r), s.ObjectiveValue(), [e for e in ev if s.Value(x[e])]
for n in [int(a) for a in sys.argv[1:]]:
    print(n, *run(n), flush=True)
