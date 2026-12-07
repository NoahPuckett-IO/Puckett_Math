# Decide unresolved graphs exactly with CP-SAT (orientation criterion).
import sys, json
from ortools.sat.python import cp_model
def decide(k,P,tl=300):
    F=k*k-k; S=set(a*k+b*(k+1) for a in range(200) for b in range(200))
    verts=[(i,j) for i,p in enumerate(P) for j in range(p)]; n=len(verts)
    m=cp_model.CpModel(); out=[[] for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n):
            if verts[a][0]==verts[b][0]: continue
            x=m.NewBoolVar(''); out[a].append(x); out[b].append(x.Not())
    for a in range(n):
        d=len(out[a]); dom=[v for v in range(d+1) if v in S or v>=F]
        v=m.NewIntVarFromDomain(cp_model.Domain.FromValues(dom),''); m.Add(v==sum(out[a]))
    s=cp_model.CpSolver(); s.parameters.num_workers=4; s.parameters.max_time_in_seconds=tl
    r=s.Solve(m); return {cp_model.OPTIMAL:True,cp_model.FEASIBLE:True,cp_model.INFEASIBLE:False}.get(r,None)
L=json.load(open(sys.argv[1]))
res=[(k,P,decide(k,tuple(P))) for k,P in L]
for r in res: print(r,flush=True)
print('NOT decomposable:',[r for r in res if r[2] is False],' unknown:',[r for r in res if r[2] is None])
