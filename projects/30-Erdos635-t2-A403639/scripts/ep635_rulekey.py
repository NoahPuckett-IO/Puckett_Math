# For a key function, test: in every nonempty independent F, does the key-maximal element have a private odd neighbour?
import sys, math
from ortools.sat.python import cp_model
def adj(z, w):
    d = abs(z - w); return d >= 2 and math.gcd(z, w) == d
def op(x):
    a = 0
    while x % 2 == 0: x //= 2; a += 1
    return a, x
KEYS = {
  'x': lambda x: (x,),
  'oddpart': lambda x: (op(x)[1], x),
  '-oddpart': lambda x: (-op(x)[1], x),
  'lower': lambda x: (x - op(x)[1], x),
  'upper': lambda x: (x + op(x)[1], x),
  '-v2': lambda x: (-op(x)[0], x),
  'v2': lambda x: (op(x)[0], x),
  '-x': lambda x: (-x,),
}
def run(n, key):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    od = list(range(1, n + 1, 2))
    NB = {e: [o for o in od if adj(e, o)] for e in ev}
    NO = {o: [e for e in ev if adj(e, o)] for o in od}
    bad = []
    for e in ev:
        m = cp_model.CpModel(); x = {f: m.NewBoolVar('') for f in ev}
        m.Add(x[e] == 1)
        for f in ev:
            if key(f) > key(e) or adj(e, f): m.Add(x[f] == 0)
        for i, f in enumerate(ev):
            for g in ev[i + 1:]:
                if adj(f, g): m.AddBoolOr([x[f].Not(), x[g].Not()])
        for o in NB[e]:
            m.AddBoolOr([x[f] for f in NO[o] if f != e])
        s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 60
        r = s.Solve(m)
        if s.StatusName(r) in ('OPTIMAL', 'FEASIBLE'):
            bad.append((e, [f for f in ev if s.Value(x[f])]))
            if len(bad) >= 2: break
    return bad
n = int(sys.argv[1])
for k in sys.argv[2:]:
    b = run(n, KEYS[k])
    print(n, k, 'OK' if not b else 'FAIL ' + str(b), flush=True)

def _deg(x, n):
    return sum(1 for o in range(1, n + 1, 2) if adj(x, o))
def _lpf(x):
    while x % 2 == 0: x //= 2
    p, best = 3, 1
    while p * p <= x:
        while x % p == 0: best = p; x //= p
        p += 2
    return max(best, x)
def _spf(x):
    while x % 2 == 0: x //= 2
    p = 3
    while p * p <= x:
        if x % p == 0: return p
        p += 2
    return x
