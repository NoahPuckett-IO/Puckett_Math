# direct check: E_n mod M via boustrophedon (Seidel-Entringer), then preperiod using known period d
import sys
from preperiod import s_of
def euler_mod(N,M):
    E=[1]; row=[1]
    for n in range(1,N+1):
        new=[0]
        for k in range(1,n+1):
            new.append((new[-1]+row[n-k])%M)
        row=new; E.append(row[-1])
    return E
def direct_s(p,r):
    M=p**r; from math import lcm
    d=p**(r-1)*lcm(p-1,4)
    E=euler_mod(r+2+d,M)
    s=0
    for n in range(r+2):
        if E[n]!=E[n+d]: s=n+1
    return s
for p,r in [(3,1),(3,2),(3,3),(5,2),(5,3),(5,4),(5,5),(7,2),(7,3),(17,2),(19,2),(3,5),(11,2)]:
    print(p,r,direct_s(p,r),s_of(p,r))
