"""Exact finite comparisons for SignedSumsetDisagreement.md. Python 3."""
from fractions import Fraction as F
from math import isqrt
from itertools import groupby

def primes(a,b):
    for x in range(a,b):
        if all(x % d for d in range(2,isqrt(x)+1)):
            yield x

def boundaries(p,q):
    R=p
    while q % (2*R)==1:
        R*=p
    g=0
    for j in range(2,p,2):
        v=F(j*q,R)%2
        if v>=1+F(1,q):
            g+=min(2-v,F(q,R))
    if not g:
        v=F((p-2)*q,R)%2
        if v>=1+F(2,q):
            g=min((v-1)/2,F(q,R*p if p==3 else R))
    return R,g

def residual(p,q):
    if F((p+1)*(q-1),4*p*q)>F(1,2*p)+F(p-1,2*q*q)+F(q-1,2*p*p):
        return
    R,g=boundaries(p,q)
    P,b=1,0
    while True:
        b+=1
        P*=p
        L=F(b*(p-1),2*q)
        r=F(q,P)
        if R<=P and g>L+r/2:
            return
        if P>=16*q:
            yield -b
            return
        if r>=F(6,5):
            if 2*r/3-(r+3)/q<=L+r/2:
                yield b
        else:
            assert R<=P
            if g<=L+r*(F(1,8)+F(1,2*q)):
                yield b

def length(p,q,h):
    # Sweep endpoint events instead of merging the ordered intervals.
    events=[]
    for i in range(1,abs(h)+1):
        T=p**i
        hi=min(F(1),F(2*p,T))
        lo=F(0) if i==abs(h) else F(2,T)
        for j in range(i+1):
            for t in (1,q):
                d=t*p**j
                S=q*q if t==1 or i==h else min(q*q,p*T)
                for k in range(1,int(hi*d)+1,2):
                    left=max(lo,F(k,d)+F(1,S))
                    right=min(hi,F(k+1,d))
                    if left<right:
                        events.extend([(left,1),(right,-1)])
    total=F(0)
    last=active=0
    for x,group in groupby(sorted(events),key=lambda e:e[0]):
        if active:
            total+=x-last
        active+=sum(sign for _,sign in group)
        last=x
    assert active==0
    M=p**(abs(h)+1)*q*q
    N=M*total
    assert N.denominator==1 and 2*N>M
    return str(N)+'/'+str(M)

def A(t):
    return t//2+max(0,t%2-1)

for x in {F(6,5)}|{F(a,b) for b in [2,3] for a in range(b+1,3*b+1)}:
    assert A(x)+A(3*x)-A(2*x)>=2*x/3

count=0
for p in primes(3,53):
    vals=[sum(min(m*p,2*p*p-2*p*(k*m%p)-2*k)
              for k in range(1,(p+1)//2) if 2*(k*m%p)>p)
          for m in range(2,p)]
    smallest=F(min(vals),p*p)
    assert smallest>={3:F(4,9),5:F(6,25),7:F(10,49)}.get(p,F(1,4))
    for q in primes(p+1,(200 if p<11 else 30)*p):
        for h in residual(p,q):
            print(p,q,h,length(p,q,h))
            count+=1
assert count==28
