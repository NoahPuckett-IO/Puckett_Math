# Independent verification: decide EVERY graph in the v3-failing quadruples (k=4..8) by exact CP-SAT,
# without using rec.py. Output: counts of decomposable / not / unknown.
import sys, json, os
from multiprocessing import Pool
from caseB3 import ok3
def parts(n,maxp):
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for r in parts(n-p,p): yield (p,)+r
def decide(k,P,tl=600):
    from ortools.sat.python import cp_model
    F=k*k-k
    def inS(x): return x>=F or (x%k)<=(x//k)
    verts=[(i,j) for i,p in enumerate(P) for j in range(p)]; n=len(verts)
    m=cp_model.CpModel(); out=[[] for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n):
            if verts[a][0]==verts[b][0]: continue
            x=m.NewBoolVar(''); out[a].append(x); out[b].append(x.Not())
    for a in range(n):
        d=len(out[a]); dom=[v for v in range(d+1) if inS(v)]
        if not dom: return False
        v=m.NewIntVarFromDomain(cp_model.Domain.FromValues(dom),''); m.Add(v==sum(out[a]))
    # symmetry: vertices within a part are interchangeable -> order their out-degrees
    s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=tl
    r=s.Solve(m)
    return {cp_model.OPTIMAL:True,cp_model.FEASIBLE:True,cp_model.INFEASIBLE:False}.get(r,None)
def work(t):
    k,d1,n1,n2=t; res=[]
    for R in parts(d1-n2,n2):
        P=(n1,n2)+R
        r=decide(k,P)
        if r is not True: res.append((k,P,r))
    return t,res
if __name__=="__main__":
    ks=[int(x) for x in sys.argv[1].split(',')]; tasks=[]
    for k in ks:
        F=k*k-k
        for d1 in range(k+2,4*k+4):
            for n1 in range(max(1,k*k-2*d1+1),F):
                for n2 in range(1,min(n1,n1+2*d1-k*k)+1):
                    if not ok3(k,d1,n1,n2): tasks.append((k,d1,n1,n2))
    print('tasks',len(tasks),flush=True); bad=[]; done=0
    with Pool(int(os.environ.get('NP','12'))) as pool:
        for t,res in pool.imap_unordered(work,tasks,chunksize=4):
            done+=1; bad+=res
            if res or done%100==0: print('done',done,'/',len(tasks),'bad',bad,flush=True)
    json.dump(bad,open('cpsat_all_v3.json','w'))
    print('FINISHED tasks',len(tasks),'non-decomposable or unknown:',bad,flush=True)
