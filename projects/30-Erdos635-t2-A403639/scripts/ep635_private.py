# Test: does every nonempty independent F (non-pow2 evens in [n]) contain an element with a private odd neighbour?
# (private = adjacent to that element and to no other element of F).  Search for a counterexample with CP-SAT.
import sys, math
from ortools.sat.python import cp_model
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def run(n, extra=None):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    NB = {e: [o for o in od if adj(e, o)] for e in ev}
    NO = {o: [e for e in ev if adj(e, o)] for o in od}
    m = cp_model.CpModel(); x = {e: m.NewBoolVar('') for e in ev}
    for i, e in enumerate(ev):
        for f in ev[i + 1:]:
            if adj(e, f): m.AddBoolOr([x[e].Not(), x[f].Not()])
    m.AddBoolOr(list(x.values()))
    for e in ev:
        for o in NB[e]:
            # if x[e] then some other neighbour of o is in F
            m.AddBoolOr([x[e].Not()] + [x[f] for f in NO[o] if f != e])
    if extra == 'min': m.Minimize(sum(x.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 300
    r = s.Solve(m)
    st = s.StatusName(r)
    return st, ([e for e in ev if s.Value(x[e])] if st in ('OPTIMAL', 'FEASIBLE') else None)
for n in [int(a) for a in sys.argv[1:]]:
    print(n, *run(n, 'min'), flush=True)
