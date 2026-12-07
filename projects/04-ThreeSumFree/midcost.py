import sys
from fractions import Fraction as Fr
from explore import build, solve
m=int(sys.argv[1])
mid=[i for i in range(m//3,2*m//3)]+[-i-1 for i in range(m//3,2*m//3)]
for k in range(1,9):
    M,X=build(m); M.Add(sum(X[i] for i in mid)>=k)
    r=solve(M,X,m,tl=240)
    print('mid cells >=',k,'(',float(Fr(k,m)),') max total',r[0],round(float(r[0]),4),'loss',round(7/9-float(r[0]),4),r[2],flush=True)
