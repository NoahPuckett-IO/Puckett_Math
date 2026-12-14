# Integral assignment phi(x) in {L(x), U(x)} (odd-part line neighbours), fibres must be cliques. Prefer L.
import sys, math
from ortools.sat.python import cp_model
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def op(x):
    a = 0
    while x % 2 == 0: x //= 2; a += 1
    return a, x
def run(n, allow_other=True):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    m = cp_model.CpModel(); v = {}
    for x in ev:
        a, mm = op(x)
        L, U = ((1 << a) - 1) * mm, ((1 << a) + 1) * mm
        opts = [o for o in od if adj(x, o)] if allow_other else [o for o in (L, U) if o <= n]
        for o in opts: v[(x, o)] = m.NewBoolVar('')
        m.AddExactlyOne(v[(x, o)] for o in opts)
    fib = {}
    for (x, o), lit in v.items(): fib.setdefault(o, []).append((x, lit))
    for o, lst in fib.items():
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                if not adj(lst[i][0], lst[j][0]): m.AddBoolOr([lst[i][1].Not(), lst[j][1].Not()])
    pen = []
    for (x, o), lit in v.items():
        a, mm = op(x); L, U = ((1 << a) - 1) * mm, ((1 << a) + 1) * mm
        pen.append((0 if o == L else 1 if o == U else 10) * lit)
    m.Minimize(sum(pen))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    r = s.Solve(m)
    st = s.StatusName(r)
    out = []
    if st in ('OPTIMAL', 'FEASIBLE'):
        for (x, o), lit in v.items():
            if s.Value(lit):
                a, mm = op(x); L, U = ((1 << a) - 1) * mm, ((1 << a) + 1) * mm
                out.append((x, a, mm, o, 'L' if o == L else 'U' if o == U else '*'))
    return st, sorted(out)
n = int(sys.argv[1])
st, out = run(n)
print(n, st, 'U-choices:', [(x, f'2^{a}*{m}', o) for x, a, m, o, t in out if t == 'U'])
print('  other:', [(x, f'2^{a}*{m}', o) for x, a, m, o, t in out if t == '*'])
