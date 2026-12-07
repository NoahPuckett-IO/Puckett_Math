# One-sided test: P ⊆ (0,1] 3-sum-free (x+y=3z), sup P = 1, inf P = p0. max mu(P ∩ [2/9+p0/3,1]) and max mu(P).
import sys
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
m=int(sys.argv[1])
def model(a):
    M=cp_model.CpModel(); X={i:M.NewBoolVar('') for i in range(m)}
    for x in range(m):
        for y in range(m):
            for z in range(y,m):
                if max(y+z,3*x)<min(y+z+2,3*x+3): M.AddBoolOr([X[c].Not() for c in {x,y,z}])
    M.Add(X[a]==1); [M.Add(X[i]==0) for i in range(a)]; M.Add(X[m-1]==1)
    return M,X
worst=Fr(0)
for a in range(1,m):
    w=Fr(2,9)+Fr(a,3*m); up=[i for i in range(m) if Fr(i,m)>=w]
    M,X=model(a); M.Maximize(sum(X[i] for i in up))
    s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=60
    r=s.Solve(M)
    if r not in (cp_model.OPTIMAL,cp_model.FEASIBLE): continue
    v=Fr(int(s.ObjectiveValue()),m)
    ch=[i for i in range(m) if s.Value(X[i])]
    if v>worst or a%6==0: print('p0',Fr(a,m),'maxU',v,float(v),s.StatusName(r),'set',[Fr(i,m) for i in ch][:3],'...',flush=True)
    worst=max(worst,v)
print('max over p0:',worst,float(worst))
