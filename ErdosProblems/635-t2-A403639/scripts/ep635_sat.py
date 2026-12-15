# Erdos 635 (t=2): S subset [n], no x<y in S with y-x>=2 and (y-x) | y.
# Graph: z~w iff gcd(z,w) = |z-w| >= 2.  Check alpha(G_n) and alpha(G_n minus powers of 2).
import sys, math
from ortools.sat.python import cp_model
def edges(n):
    E = []
    for z in range(1, n + 1):
        for d in range(2, z + 1):
            if z % d == 0 and z + d <= n: E.append((z, z + d))
    return E
def alpha(n, exclude=()):
    m = cp_model.CpModel()
    x = {v: m.NewBoolVar(f'x{v}') for v in range(1, n + 1) if v not in exclude}
    for a, b in edges(n):
        if a in x and b in x: m.AddBoolOr([x[a].Not(), x[b].Not()])
    m.Maximize(sum(x.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 60
    r = s.Solve(m)
    return int(s.ObjectiveValue()), s.StatusName(r)
P = {1 << k for k in range(0, 40)}
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for n in range(lo, hi + 1):
    L = n.bit_length() - 1
    f = (n + 1) // 2 + (L + 1) // 2
    a, st = alpha(n)
    b, st2 = alpha(n, exclude=P)
    flag = '' if (a == f and b == (n + 1) // 2) else '  <-- '
    print(n, 'alpha', a, 'formula', f, '| alpha without powers of 2:', b, 'ceil(n/2)', (n + 1) // 2, st, st2, flag, flush=True)
