# Lower-bound landscape for Conjecture 8.8 (Hegarty-Ognissanti): max measure of a 3-sum-free A in [-1,1].
# Cells (open) of width 1/m covering [-1,1]; a choice of cells is valid iff no open-cell triple admits 3x=y+z.
# Any feasible cell set is a genuine 3-sum-free set (lower bound). Usage: python cells.py m [timelimit] [sym]
import sys
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
m=int(sys.argv[1]); tl=float(sys.argv[2]) if len(sys.argv)>2 else 600; sym=len(sys.argv)>3 and sys.argv[3]=='sym'
cells=list(range(-m,m))          # cell i = (i/m,(i+1)/m)
M=cp_model.CpModel(); X={i:M.NewBoolVar(f'c{i}') for i in cells}
if sym:
    for i in cells: M.Add(X[i]==X[-i-1])
cnt=0
for x in cells:
    lo3,hi3=3*x,3*x+3          # 3*cell in units 1/m: (3x,3x+3)
    for y in cells:
        for z in cells:
            if z<y: continue
            lo,hi=y+z,y+z+2
            if max(lo,lo3)<min(hi,hi3):
                lits=list({x,y,z}); M.AddBoolOr([X[c].Not() for c in lits]); cnt+=1
M.Maximize(sum(X.values()))
s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=tl
r=s.Solve(M)
chosen=[i for i in cells if s.Value(X[i])]
# merge into intervals
iv=[];
for i in chosen:
    if iv and iv[-1][1]==i: iv[-1][1]=i+1
    else: iv.append([i,i+1])
print('m',m,'constraints',cnt,'status',s.StatusName(r),'best measure',Fr(len(chosen),m),float(Fr(len(chosen),m)),'bound',s.BestObjectiveBound()/m, '7/9=',7/9)
print('intervals:',[(str(Fr(a,m)),str(Fr(b,m))) for a,b in iv])
