# Explorer: max mu(A) over grid-cell 3-sum-free A in [-1,1] with side conditions.
# A = P u (-N); cell i>=0 : (i/m,(i+1)/m) in P ; cell -i-1 : (-(i+1)/m,-i/m) i.e. N-cell i.
import sys, itertools
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
def build(m):
    cells=list(range(-m,m)); M=cp_model.CpModel(); X={i:M.NewBoolVar(f'c{i}') for i in cells}
    for x in cells:
        lo3,hi3=3*x,3*x+3
        for y in cells:
            for z in cells:
                if z<y: continue
                if max(y+z,lo3)<min(y+z+2,hi3): M.AddBoolOr([X[c].Not() for c in {x,y,z}])
    return M,X
def solve(M,X,m,tl=120,obj=None):
    M.Maximize(sum(X.values()) if obj is None else obj)
    s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=tl
    r=s.Solve(M)
    if r not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return None
    ch=[i for i in X if s.Value(X[i])]
    iv=[]
    for i in sorted(ch):
        if iv and iv[-1][1]==i: iv[-1][1]=i+1
        else: iv.append([i,i+1])
    return Fr(len(ch),m), s.StatusName(r), [(str(Fr(a,m)),str(Fr(b,m))) for a,b in iv]
if __name__=="__main__":
    m=int(sys.argv[1]); mode=sys.argv[2]
    if mode=='p0n0':   # table of max measure given inf P = p0, inf N = n0 (cell indices), sup P = 1
        step=int(sys.argv[3]) if len(sys.argv)>3 else 4
        for a in range(0,m*2//3,step):
            row=[]
            for b in range(a,m*2//3,step):
                M,X=build(m)
                M.Add(X[a]==1); [M.Add(X[i]==0) for i in range(0,a)]
                M.Add(X[-b-1]==1); [M.Add(X[-i-1]==0) for i in range(0,b)]
                M.Add(X[m-1]==1)
                r=solve(M,X,m,tl=60)
                row.append((b, float(r[0]) if r else None))
            print('p0=',Fr(a,m),[(str(Fr(b,m)),round(v,4) if v else v) for b,v in row],flush=True)
