# Does a subgraph using only edges x ~ x*(k+1)/k for k in K already force alpha <= ceil(n/2) (powers of 2 removed)?
import sys, math
from ortools.sat.python import cp_model
def alpha(n, K):
    pw = {1 << k for k in range(1, 40)}
    V = [v for v in range(1, n + 1) if v not in pw]
    Vs = set(V)
    m = cp_model.CpModel(); x = {v: m.NewBoolVar('') for v in V}
    for v in V:
        for k in K:                      # v = g*k, w = g*(k+1), g >= 2
            if v % k == 0 and v // k >= 2:
                w = v // k * (k + 1)
                if w in Vs: m.AddBoolOr([x[v].Not(), x[w].Not()])
    m.Maximize(sum(x.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 60
    r = s.Solve(m)
    return int(s.ObjectiveValue()), s.StatusName(r)
Ks = {'1,2,3': [1, 2, 3], '1..4': [1, 2, 3, 4], '1..5': [1, 2, 3, 4, 5], '1..7': list(range(1, 8)), 'odd k + 1': [1] + list(range(2, 200, 2))}
for n in [int(a) for a in sys.argv[1:]]:
    print(n, 'ceil(n/2)=', (n + 1) // 2, {name: alpha(n, K) for name, K in Ks.items()}, flush=True)
