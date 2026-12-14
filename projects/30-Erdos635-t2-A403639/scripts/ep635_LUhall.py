# Hall using only the two odd-part-line neighbours L(x)=(2^a-1)m, U(x)=(2^a+1)m (U only if <= n).
import sys, math
from ortools.sat.python import cp_model
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def op(x):
    a = 0
    while x % 2 == 0: x //= 2; a += 1
    return a, x
def run(n):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    NB = {}
    for e in ev:
        a, m = op(e); NB[e] = [o for o in (((1 << a) - 1) * m, ((1 << a) + 1) * m) if o <= n]
    od = sorted({o for e in ev for o in NB[e]})
    m = cp_model.CpModel(); x = {e: m.NewBoolVar('') for e in ev}; y = {o: m.NewBoolVar('') for o in od}
    for i, e in enumerate(ev):
        for f in ev[i + 1:]:
            if adj(e, f): m.AddBoolOr([x[e].Not(), x[f].Not()])
        for o in NB[e]: m.AddImplication(x[e], y[o])
    m.Add(sum(x.values()) >= 1)
    m.Minimize(sum(y.values()) - sum(x.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    r = s.Solve(m)
    F = [e for e in ev if s.Value(x[e])]
    return s.StatusName(r), s.ObjectiveValue(), F
for n in [int(a) for a in sys.argv[1:]]:
    st, v, F = run(n)
    print(n, st, 'min surplus (L/U only):', v, F if v < 0 else '', flush=True)
