import sys
from fractions import Fraction as Fr
from explore import build, solve
m=int(sys.argv[1])
for j in [m, m-2, m-4, m-6, m-9, m-12, m-18, m-24]:
    s=Fr(j,m)
    if (2*j)%3: continue
    M,X=build(m)
    for i in range(2*m//3,m): M.Add(X[i]==1)
    for i in range(2*j//3,j): M.Add(X[-i-1]==1)
    for i in range(j,m): M.Add(X[-i-1]==0)
    r=solve(M,X,m,tl=200)
    print('s',s,round(float(s),3),'g(s)',r[0],round(float(r[0]),4),'7/9-g',round(7/9-float(r[0]),4),r[2],flush=True)
