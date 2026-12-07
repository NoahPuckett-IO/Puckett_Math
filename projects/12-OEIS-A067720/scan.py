# For k <= K: phi(k^2+1) via sieve over primes q = 2 or q = 1 mod 4 (roots of x^2 = -1 mod q).
import numpy as np, sys, math
from numba import njit
K=int(sys.argv[1])
def primes_upto(N):
    s=np.ones(N+1,bool); s[:2]=False
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
P=primes_upto(K)
roots=[]
for q in P:
    q=int(q)
    if q==2: roots.append((2,1)); continue
    if q%4!=1: continue
    c=2
    while pow(c,(q-1)//2,q)!=q-1: c+=1
    r=pow(c,(q-1)//4,q); roots.append((q,r))
Q=np.array([a for a,_ in roots],np.int64); R=np.array([b for _,b in roots],np.int64)
@njit(cache=True)
def run(K,Q,R):
    rem=np.empty(K+1,np.int64); ph=np.ones(K+1,np.int64)
    for k in range(K+1): rem[k]=k*k+1
    for i in range(Q.shape[0]):
        q=Q[i]; r=R[i]
        starts=(r,q-r) if q>2 else (1,1)
        for t in range(2 if q>2 else 1):
            k=starts[t]
            while k<=K:
                x=rem[k]; e=0
                while x%q==0: x//=q; e+=1
                if e>0:
                    rem[k]=x; f=q-1
                    for _ in range(e-1): f*=q
                    ph[k]*=f
                k+=q
    for k in range(K+1):
        if rem[k]>1: ph[k]*=rem[k]-1
    return ph
phm=run(K,Q,R)
# phi(k+1) by sieve
phn=np.arange(K+2,dtype=np.int64)
for p in P:
    phn[p::p]-=phn[p::p]//p
isP=np.zeros(K+2,bool); isP[P]=True
ks=np.arange(K+1)
div=(ks>0)&(phm%np.maximum(ks,1)==0)
sol=np.nonzero(div & (phm==ks*phn[1:K+2]))[0]
print('solutions:',len(sol),' with k+1 composite:',[int(k) for k in sol if not isP[k+1]])
d=np.nonzero(div)[0]; d=d[d>0]
comp=d[~isP[d+1]]
print('k | phi(k^2+1): total',len(d),' with k+1 composite',len(comp))
# closeness: ratio phi(m)/k vs phi(k+1) for k+1 composite
r=phm[comp]//comp; diff=r-phn[comp+1]
print('min |phi(m)/k - phi(k+1)| over composite k+1:',np.sort(np.abs(diff))[:10])
idx=np.argsort(np.abs(diff))[:15]
for i in idx: print(int(comp[i]),int(r[i]),int(phn[comp[i]+1]))
