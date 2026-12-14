# For independent F of non-pow2 evens in [n], minimize |N_O(F)| - |F| (Hall surplus); list tight/near-tight F.
import sys, math
from ortools.sat.python import cp_model
def run(n, need_size):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    adj = lambda z, w: abs(z - w) >= 2 and math.gcd(z, w) == abs(z - w)
    m = cp_model.CpModel()
    x = {e: m.NewBoolVar(f'x{e}') for e in ev}
    y = {o: m.NewBoolVar(f'y{o}') for o in od}
    for i, e in enumerate(ev):
        for f in ev[i + 1:]:
            if adj(e, f): m.AddBoolOr([x[e].Not(), x[f].Not()])
        for o in od:
            if adj(e, o): m.AddImplication(x[e], y[o])
    m.Add(sum(x.values()) >= need_size)
    m.Minimize(sum(y.values()) - sum(x.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 60
    r = s.Solve(m)
    F = [e for e in ev if s.Value(x[e])]
    N = [o for o in od if s.Value(y[o])]
    return s.ObjectiveValue(), F, N
for n in [int(a) for a in sys.argv[1:]]:
    for k in (1, 2, 3, 4, 6):
        v, F, N = run(n, k)
        print(n, 'size>=', k, 'min surplus', v, 'F', F, 'N', N, flush=True)
