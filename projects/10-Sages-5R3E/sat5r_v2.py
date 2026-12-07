# 5R3E, stronger model: symbol-count index per seating, AllDifferent per view group (6 seatings).
import itertools, sys, json
from ortools.sat.python import cp_model
S=5; n=int(sys.argv[1]); workers=int(sys.argv[2]); tl=float(sys.argv[3])
NONE=-1
def views_of(seat):
    return [(x,(seat[j-1] if j>0 else NONE, seat[j+1] if j<S-1 else NONE)) for j,x in enumerate(seat)]
seatings=list(itertools.permutations(range(S)))
allviews=sorted({xv for s in seatings for xv in views_of(s)})
m=cp_model.CpModel()
y={(xv,c):m.NewBoolVar('') for xv in allviews for c in range(n)}
for xv in allviews: m.AddExactlyOne(y[xv,c] for c in range(n))
code={}
for si,s in enumerate(seatings):
    cnt=[sum(y[xv,c] for xv in views_of(s)) for c in range(n)]
    v=m.NewIntVar(0,(S+1)**(n-1),'')
    m.Add(v==sum(cnt[c]*(S+1)**c for c in range(n-1))); code[si]=v
groups={}
for si,s in enumerate(seatings):
    for xv in views_of(s): groups.setdefault(xv,[]).append(si)
for xv,g in groups.items(): m.AddAllDifferent([code[si] for si in g])
# symbol symmetry breaking (value precedence on view order): symbol c can be used only if c-1 used earlier
used=[[m.NewBoolVar('') for c in range(n)] for _ in allviews]
for i,xv in enumerate(allviews):
    for c in range(n):
        if i==0: m.Add(used[i][c]==y[xv,c])
        else: m.AddBoolOr([used[i-1][c],y[xv,c]]).OnlyEnforceIf(used[i][c]); m.AddImplication(used[i-1][c],used[i][c]); m.AddImplication(y[xv,c],used[i][c])
    for c in range(1,n):
        prev=used[i-1][c-1] if i>0 else None
        if prev is None: m.Add(y[xv,c]==0)
        else: m.AddImplication(y[xv,c],prev)
s=cp_model.CpSolver(); s.parameters.num_workers=workers; s.parameters.max_time_in_seconds=tl
st=s.Solve(m); print('status',s.StatusName(st),'time',round(s.WallTime()),flush=True)
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    f={xv:[c for c in range(n) if s.Value(y[xv,c])][0] for xv in allviews}
    ok=all(len({tuple(sorted(f[v] for v in views_of(seatings[si]))) for si in g})==len(g) for g in groups.values())
    print('independent check',ok)
    json.dump({f'{x}|{L}|{R}':c for (x,(L,R)),c in f.items()},open(f'protocol_5R{n}E.json','w'))
