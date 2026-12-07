# Exchange curve: outer measure fixed to 2/3 - j/m (j holes, any position), maximize inner measure.
import sys
from fractions import Fraction as Fr
from explore import build, solve
m=int(sys.argv[1]); J=int(sys.argv[2])
outer=[i for i in range(2*m//3,m)]+[-i-1 for i in range(2*m//3,m)]
for j in range(0,J+1):
    M,X=build(m); M.Add(sum(X[i] for i in outer)==len(outer)-j)
    inner=[i for i in X if i not in outer]
    r=solve(M,X,m,tl=300,obj=sum(X[i] for i in inner))
    tot=r[0]; inn=tot-Fr(len(outer)-j,m)
    print('holes',Fr(j,m),'max inner',inn,round(float(inn),4),'gain over 1/9:',round(float(inn-Fr(1,9)),4),'total',round(float(tot),4),r[1],r[2],flush=True)
