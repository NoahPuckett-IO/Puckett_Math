# Re-decide CP-SAT 'unknown' graphs from cpsat_all_v3.json with more workers/time and within-part symmetry breaking.
import json, sys
from ortools.sat.python import cp_model
def decide(k,P,tl=3600,workers=8):
    F=k*k-k
    def inS(x): return x>=F or (x%k)<=(x//k)
    verts=[(i,j) for i,p in enumerate(P) for j in range(p)]; n=len(verts)
    m=cp_model.CpModel(); out=[[] for _ in range(n)]; degv=[]
    for a in range(n):
        for b in range(a+1,n):
            if verts[a][0]==verts[b][0]: continue
            x=m.NewBoolVar(''); out[a].append(x); out[b].append(x.Not())
    for a in range(n):
        d=len(out[a]); dom=[v for v in range(d+1) if inS(v)]
        v=m.NewIntVarFromDomain(cp_model.Domain.FromValues(dom),''); m.Add(v==sum(out[a])); degv.append(v)
    for a in range(n-1):   # vertices in the same part are interchangeable
        if verts[a][0]==verts[a+1][0]: m.Add(degv[a]>=degv[a+1])
    s=cp_model.CpSolver(); s.parameters.num_workers=workers; s.parameters.max_time_in_seconds=tl
    r=s.Solve(m); return {cp_model.OPTIMAL:True,cp_model.FEASIBLE:True,cp_model.INFEASIBLE:False}.get(r,None)
L=json.load(open(sys.argv[1]))
res=[]
for k,P,_ in L:
    r=decide(k,tuple(P)); res.append((k,P,r)); print(k,P,r,flush=True)
print('NOT decomposable:',[x for x in res if x[2] is False],'unknown:',[x for x in res if x[2] is None])
