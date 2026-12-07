# Outer-full subproblem: A contains +-(2/3,1); maximize inner measure. Also list alternative optima.
import sys
from fractions import Fraction as Fr
from explore import build, solve
from ortools.sat.python import cp_model
m=int(sys.argv[1]); M,X=build(m)
for i in range(2*m//3,m): M.Add(X[i]==1); M.Add(X[-i-1]==1)
r=solve(M,X,m,tl=600); print('m',m,'max total',r[0],float(r[0]),r[1]); print(r[2])
# second-best: forbid the found inner pattern structure? report max with P-inner forced empty
M2,X2=build(m)
for i in range(2*m//3,m): M2.Add(X2[i]==1); M2.Add(X2[-i-1]==1)
for i in range(0,2*m//3): M2.Add(X2[-i-1]==0)
r=solve(M2,X2,m,tl=600); print('one-sided inner (N_in empty):',r[0]-Fr(2,3),float(r[0]-Fr(2,3)),r[2])
