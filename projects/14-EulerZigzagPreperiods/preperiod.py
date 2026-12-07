# Preperiod s(p^r) of Euler zigzag numbers mod p^r via the exponential-mode decomposition
#   sec z + tan z = -i + 2/(e^{iz}-i) = -i + sum_k 2(-1)^k (e^{iz}-1)^k/(1-i)^{k+1}
# E_n == -i[n=0] + sum_{j<K} c_j (i j)^n  (mod p^r),  c_j = 2(-1)^j sum_{k=j}^{K-1} C(k,j)(1-i)^{-k-1}
# nilpotent part N_n = -i[n=0] + sum_{p|j} c_j (ij)^n ; s = 1 + max{n : N_n != 0 mod p^r}
import sys
from math import comb
def gmul(a,b,M): return ((a[0]*b[0]-a[1]*b[1])%M,(a[0]*b[1]+a[1]*b[0])%M)
def gadd(a,b,M): return ((a[0]+b[0])%M,(a[1]+b[1])%M)
def gpow(a,e,M):
    r=(1,0)
    while e:
        if e&1: r=gmul(r,a,M)
        a=gmul(a,a,M); e>>=1
    return r
def vfact(k,p):
    v=0;q=p
    while q<=k: v+=k//q; q*=p
    return v
def s_of(p,r):
    M=p**r
    K=0
    while vfact(K,p)<r: K+=1
    inv2=pow(2,-1,M); u=((1*inv2)%M,(1*inv2)%M)   # (1-i)^{-1} = (1+i)/2
    upow=[(1,0)]
    for _ in range(K+1): upow.append(gmul(upow[-1],u,M))
    c={}
    for j in range(0,K,p):
        acc=(0,0)
        for k in range(j,K):
            t=gmul(upow[k+1],(comb(k,j)%M,0),M); acc=gadd(acc,t,M)
        sg=2 if j%2==0 else -2
        c[j]=((sg*acc[0])%M,(sg*acc[1])%M)
    last=-1
    for n in range(0,r+2):
        N=(0,M-1) if n==0 else (0,0)   # -i at n=0
        for j,cj in c.items():
            if j==0:
                if n==0: N=gadd(N,cj,M)
                continue
            N=gadd(N,gmul(cj,gpow((0,j%M),n,M),M),M)
        if N!=(0,0): last=n
    return last+1
if __name__=='__main__':
    P=[3,5,7,11,13,17,19,23,29,31,37,41,43,47]
    R=int(sys.argv[1])
    for p in P:
        row=[s_of(p,r) for r in range(1,R+1)]
        bad=[(r,row[r-1]) for r in range(1,R+1) if row[r-1]!=r]
        print(p,row if p<8 else '', 'deviations', bad)
