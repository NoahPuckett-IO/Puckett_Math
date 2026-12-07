from math import lgamma, exp, log, sqrt, comb
import sys
def lR(n,a):
    return log(n)+log(n-2*a+1)-log(n-a)+lgamma(n+1)-lgamma(a+1)-lgamma(n-a+1)+lgamma(n-1)-lgamma(a)-lgamma(n-a)-(lgamma(2*n-1)-2*lgamma(n))
def rho(n):
    best=-1e9;ba=0
    a0=max(1,int(n/2-3*sqrt(n)))
    for a in range(a0,(n+1)//2):
        if 2*a>=n: break
        v=lR(n,a)
        if v>best: best,ba=v,a
    return exp(best),ba
for n in [100,300,400,495,496,500,600,800,1000,2000,5000,10**4,10**5,10**6,10**7]:
    r,a=rho(n); print(n,round(r,6),a,round((n/2-a)/sqrt(n),4), round((1-r)*sqrt(n),4))
