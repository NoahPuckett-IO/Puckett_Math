# Test an explicit injection for Claim A (Erdos 635, t=2).
# e = 2^a m (m odd >= 3). lower(e) = (2^a - 1) m, upper(e) = (2^a + 1) m.
# Rule: in each class {e in E : lower(e) = o}, the element with the smallest a goes to o, the rest go to upper(e).
# Search (CP-SAT) for an independent set E of non-power-of-2 evens where the rule is not injective.
import sys
from ortools.sat.python import cp_model
def odd_part(e):
    a = 0
    while e % 2 == 0: e //= 2; a += 1
    return a, e
def run(n):
    ev = [e for e in range(2, n + 1, 2) if odd_part(e)[1] > 1]
    info = {e: odd_part(e) for e in ev}
    low = {e: ((1 << info[e][0]) - 1) * info[e][1] for e in ev}
    up = {e: ((1 << info[e][0]) + 1) * info[e][1] for e in ev}
    m = cp_model.CpModel()
    x = {e: m.NewBoolVar(f'x{e}') for e in ev}
    evs = set(ev)
    for z in ev:                      # independence among evens: gk, g(k+1)
        for g in range(2, z + 1):
            if z % g == 0 and z + g in evs: m.AddBoolOr([x[z].Not(), x[z + g].Not()])
    cls = {}
    for e in ev: cls.setdefault(low[e], []).append(e)
    # isLow[e] <-> x[e] and no x[e'] in class with smaller a (larger e')
    isLow, isUp = {}, {}
    for e in ev:
        bigger = [f for f in cls[low[e]] if f > e]
        isLow[e] = m.NewBoolVar(''); isUp[e] = m.NewBoolVar('')
        m.AddBoolAnd([x[e]] + [x[f].Not() for f in bigger]).OnlyEnforceIf(isLow[e])
        m.AddBoolOr([x[e].Not()] + [x[f] for f in bigger]).OnlyEnforceIf(isLow[e].Not())
        m.AddBoolAnd([x[e], isLow[e].Not()]).OnlyEnforceIf(isUp[e])
        m.AddBoolOr([x[e].Not(), isLow[e]]).OnlyEnforceIf(isUp[e].Not())
    # image values: count per odd value must be <= 1 ; also upper image must be <= n when used
    img = {}
    for e in ev:
        img.setdefault(low[e], []).append(isLow[e])
        img.setdefault(up[e], []).append(isUp[e])
        if up[e] > n: m.Add(isUp[e] == 0).OnlyEnforceIf(isUp[e])  # placeholder
    viol = []
    for o, lits in img.items():
        if len(lits) > 1:
            v = m.NewBoolVar('')
            m.Add(sum(lits) >= 2).OnlyEnforceIf(v)
            viol.append(v)
    over = [isUp[e] for e in ev if up[e] > n]
    m.AddBoolOr(viol + over)
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    r = s.Solve(m)
    if s.StatusName(r) in ('OPTIMAL', 'FEASIBLE'):
        E = [e for e in ev if s.Value(x[e])]
        bad = [(e, 'low' if s.Value(isLow[e]) else 'up', low[e] if s.Value(isLow[e]) else up[e]) for e in E]
        return 'COUNTEREXAMPLE', bad
    return s.StatusName(r), None
for n in [int(a) for a in sys.argv[1:]]:
    st, bad = run(n)
    print(n, st, bad if bad is None else [b for b in bad if sum(1 for c in bad if c[2] == b[2]) > 1 or b[2] > n], flush=True)
