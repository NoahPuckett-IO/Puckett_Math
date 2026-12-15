# f(a): max mu(P) for 3-sum-free P ⊆ [a,1], sup P = 1 (one-sided). Grid m.
import sys
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
m=int(sys.argv[1])
base=[]
for x in range(m):
    for y in range(m):
        for z in range(y,m):
            if max(y+z,3*x)<min(y+z+2,3*x+3): base.append({x,y,z})
for a in range(m//12, m//3+1):
    M=cp_model.CpModel(); X={i:M.NewBoolVar('') for i in range(m)}
    for c in base: M.AddBoolOr([X[i].Not() for i in c])
    for i in range(a): M.Add(X[i]==0)
    M.Add(X[a]==1); M.Add(X[m-1]==1)
    M.Maximize(sum(X.values()))
    s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=60
    r=s.Solve(M)
    if r not in (cp_model.OPTIMAL,cp_model.FEASIBLE): print('a',Fr(a,m),'infeasible'); continue
    ch=[i for i in range(m) if s.Value(X[i])]; iv=[]
    for i in ch:
        if iv and iv[-1][1]==i: iv[-1][1]=i+1
        else: iv.append([i,i+1])
    v=Fr(len(ch),m); print('a',Fr(a,m),round(float(Fr(a,m)),4),'f',v,round(float(v),4),'<=7/18' if v<=Fr(7,18) else '>7/18',[(str(Fr(p,m)),str(Fr(q,m))) for p,q in iv],flush=True)
