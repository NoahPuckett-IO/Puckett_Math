# Which evens can appear in a maximum independent set of G'_N (no powers of 2 >= 2)?  Which odds are essential?
import sys, math
from ortools.sat.python import cp_model
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def alpha(N, force_in=(), force_out=()):
    pw = {1 << k for k in range(1, 40)}
    V = [v for v in range(1, N + 1) if v not in pw]
    m = cp_model.CpModel(); x = {v: m.NewBoolVar('') for v in V}
    for i, a in enumerate(V):
        for b in V[i + 1:]:
            if adj(a, b): m.AddBoolOr([x[a].Not(), x[b].Not()])
    for v in force_in: m.Add(x[v] == 1)
    for v in force_out: m.Add(x[v] == 0)
    m.Maximize(sum(x.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8
    r = s.Solve(m)
    return int(s.ObjectiveValue()) if s.StatusName(r) == 'OPTIMAL' else None
for N in [int(a) for a in sys.argv[1:]]:
    A = (N + 1) // 2
    pw = {1 << k for k in range(1, 40)}
    evens_ok = [e for e in range(2, N + 1, 2) if e not in pw and alpha(N, force_in=[e]) == A]
    nonessential_odds = [o for o in range(1, N + 1, 2) if alpha(N, force_out=[o]) == A]
    print(N, 'evens in some max set:', evens_ok)
    print('   odds NOT essential:', nonessential_odds, flush=True)
