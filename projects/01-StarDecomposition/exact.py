# Exact decomposability check (orientation with outdegrees in S) for complete multipartite graphs via CP-SAT.
import sys, json, itertools, time
from ortools.sat.python import cp_model
k=int(sys.argv[1]); F=k*k-k
Svals=sorted({a*k+b*(k+1) for a in range(k+2) for b in range(k+2)} | set(range(F, 400)))
def decomposable(P, tl=30.0):
    verts=[(i,j) for i,p in enumerate(P) for j in range(p)]
    n=len(verts); m=cp_model.CpModel()
    out=[[] for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n):
            if verts[a][0]==verts[b][0]: continue
            x=m.NewBoolVar('')          # x=1: a->b
            out[a].append(x); out[b].append(x.Not())
    dom=cp_model.Domain.FromValues([s for s in Svals if s<=n])
    for a in range(n):
        d=m.NewIntVarFromDomain(dom,''); m.Add(d==sum(out[a]))
    # symmetry: within a part, outdegrees nonincreasing in index
    s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=tl
    st=s.Solve(m)
    return {cp_model.OPTIMAL:True,cp_model.FEASIBLE:True,cp_model.INFEASIBLE:False}.get(st,None)
if __name__=='__main__':
    L=json.load(open(sys.argv[2])); i0=int(sys.argv[3]); step=int(sys.argv[4])
    bad=[];unk=[]
    t=time.time()
    for idx in range(i0,len(L),step):
        r=decomposable(tuple(L[idx]))
        if r is False: bad.append(L[idx])
        if r is None: unk.append(L[idx])
    print('done',len(L[i0::step]),'nondecomposable',bad,'unknown',unk,'time',round(time.time()-t))
