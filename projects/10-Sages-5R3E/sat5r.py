# 5 sages in a row, E-version (no seat labels). Protocol f[x][(L,R)] -> symbol in range(n).
import itertools, sys
from ortools.sat.python import cp_model
S=5; n=int(sys.argv[1]); workers=int(sys.argv[2]) if len(sys.argv)>2 else 4
NONE=-1
def views_of(seat):
    out=[]
    for j,x in enumerate(seat):
        L=seat[j-1] if j>0 else NONE; R=seat[j+1] if j<S-1 else NONE
        out.append((x,(L,R)))
    return out
seatings=list(itertools.permutations(range(S)))
allviews=sorted({xv for s in seatings for xv in views_of(s)})
m=cp_model.CpModel()
y={(xv,c):m.NewBoolVar('') for xv in allviews for c in range(n)}
for xv in allviews: m.AddExactlyOne(y[xv,c] for c in range(n))
cnt={}
for si,s in enumerate(seatings):
    for c in range(n-1):
        v=m.NewIntVar(0,S,''); m.Add(v==sum(y[xv,c] for xv in views_of(s))); cnt[si,c]=v
groups={}
for si,s in enumerate(seatings):
    for xv in views_of(s): groups.setdefault(xv,[]).append(si)
pairs=0
for xv,g in groups.items():
    for a,b in itertools.combinations(g,2):
        bs=[]
        for c in range(n-1):
            bb=m.NewBoolVar(''); 
            m.Add(cnt[a,c]!=cnt[b,c]).OnlyEnforceIf(bb); bs.append(bb)
        m.AddBoolOr(bs); pairs+=1
# symbol-permutation symmetry: first view of sage 0 gets symbol 0
m.Add(y[allviews[0],0]==1)
print('views',len(allviews),'pairs',pairs,'groupsize',{len(g) for g in groups.values()})
sol=cp_model.CpSolver(); sol.parameters.num_workers=workers; sol.parameters.max_time_in_seconds=float(sys.argv[3]) if len(sys.argv)>3 else 600
st=sol.Solve(m); print('status',sol.StatusName(st),'time',sol.WallTime())
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    f={xv:[c for c in range(n) if sol.Value(y[xv,c])][0] for xv in allviews}
    import json; json.dump({f'{x}|{L}|{R}':c for (x,(L,R)),c in f.items()},open(f'protocol_5R{n}E.json','w'))
    # independent check
    ok=True
    for xv,g in groups.items():
        ms=[tuple(sorted(f[v] for v in views_of(seatings[si]))) for si in g]
        if len(set(ms))!=len(ms): ok=False
    print('independent check:',ok)
