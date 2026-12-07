# Lemma O test: complete multipartite R with delta(R) >= q+2 has an orientation with no outdegree == q.
import itertools
from ortools.sat.python import cp_model
def feasible(P,q):
    verts=[(i,j) for i,p in enumerate(P) for j in range(p)]; n=len(verts)
    m=cp_model.CpModel(); out=[[] for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n):
            if verts[a][0]==verts[b][0]: continue
            x=m.NewBoolVar(''); out[a].append(x); out[b].append(x.Not())
    for a in range(n):
        d=len(out[a]); dom=[v for v in range(d+1) if v!=q]
        v=m.NewIntVarFromDomain(cp_model.Domain.FromValues(dom),''); m.Add(v==sum(out[a]))
    s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=20
    return s.Solve(m) in (cp_model.OPTIMAL,cp_model.FEASIBLE)
def parts(n,maxp):
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for r in parts(n-p,p): yield (p,)+r
bad=[]; tested=0
for M in range(2,13):
    for P in parts(M,M):
        if len(P)<2: continue
        delta=M-P[0]
        for q in range(0,delta-1):
            tested+=1
            if not feasible(P,q): bad.append((P,q)); print('FAIL',P,q,flush=True)
print('tested',tested,'fails',bad)
