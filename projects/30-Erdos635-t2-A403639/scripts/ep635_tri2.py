# Triangle cover with a preference: maximize the number of odds whose choice matches a candidate rule.
import sys, math
from ortools.sat.python import cp_model
def spf(o):
    p = 3
    while p * p <= o:
        if o % p == 0: return p
        p += 2
    return o
RULES = {
 'big': lambda o: o // spf(o) if spf(o) < o else o,        # largest proper divisor (prime: o itself)
 'small': lambda o: spf(o),                                  # smallest prime factor
}
def run(n, rule):
    pw = {1 << k for k in range(40)}
    ev = [e for e in range(2, n + 1, 2) if e not in pw]
    m = cp_model.CpModel(); ch = {}
    cov = {e: [] for e in ev}
    for o in range(3, n + 1, 2):
        lits = []
        for d in range(3, o + 1, 2):
            if o % d: continue
            v = m.NewBoolVar(''); ch[(o, d)] = v; lits.append(v)
            for e in (o - d, o + d):
                if e in cov: cov[e].append(v)
        m.AddAtMostOne(lits)
    for e in ev: m.AddBoolOr(cov[e])
    good = [ch[(o, RULES[rule](o))] for o in range(3, n + 1, 2) if (o, RULES[rule](o)) in ch]
    m.Maximize(sum(good))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 60
    r = s.Solve(m)
    sol = {o: d for (o, d), v in ch.items() if s.Value(v)}
    dev = {o: d for o, d in sol.items() if d != RULES[rule](o)}
    unused = [o for o in range(3, n + 1, 2) if o not in sol]
    return s.StatusName(r), dev, unused
n = int(sys.argv[1])
for rule in sys.argv[2:]:
    st, dev, unused = run(n, rule)
    print(n, rule, st, 'deviations:', len(dev), sorted(dev.items())[:40])
    print('   unused odds:', unused[:40], flush=True)
