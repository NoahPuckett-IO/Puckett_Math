# Test split hypotheses: (U) mu(P∩[w,1])+mu(N∩[w,1]) <= 2/3 and (L) lower parts <= 1/9, w = 2/9 + tau/3, tau=min(p0,n0).
import sys
from fractions import Fraction as Fr
from explore import build, solve
m=int(sys.argv[1]); worstU=Fr(0); worstL=Fr(0)
for a in range(1,m):
    for b in range(1,m):
        tau=Fr(min(a,b),m); w=Fr(2,9)+tau/3
        res={}
        for kind in ('U','L'):
            M,X=build(m)
            M.Add(X[a]==1); [M.Add(X[i]==0) for i in range(0,a)]
            M.Add(X[-b-1]==1); [M.Add(X[-i-1]==0) for i in range(0,b)]
            M.Add(X[m-1]==1)
            up=[i for i in range(m) if Fr(i,m)>=w]
            if kind=='U': obj=sum(X[i] for i in up)+sum(X[-i-1] for i in up)
            else: obj=sum(X[i] for i in range(m) if i not in up)+sum(X[-i-1] for i in range(m) if i not in up)
            r=solve(M,X,m,tl=30,obj=obj)
            res[kind]=r
        if res['U'] is None: continue
        # recompute objective values
        def val(r,kind):
            # r[0] is total measure of the optimal set, not objective; recompute from intervals
            iv=[(Fr(x),Fr(y)) for x,y in r[2]]
            def meas(lo,hi):  # measure of A ∩ (±[lo,hi])
                s=Fr(0)
                for x,y in iv:
                    for (L,H) in ((lo,hi),(-hi,-lo)):
                        s+=max(Fr(0),min(y,H)-max(x,L))
                return s
            return meas(w,1) if kind=='U' else meas(0,w)
        U=val(res['U'],'U'); L=val(res['L'],'L')
        if U>worstU: worstU=U; print('newU',U,float(U),'p0',Fr(a,m),'n0',Fr(b,m),res['U'][2],flush=True)
        if L>worstL: worstL=L; print('newL',L,float(L),'p0',Fr(a,m),'n0',Fr(b,m),res['L'][2],flush=True)
print('max U',worstU,float(worstU),' max L',worstL,float(worstL))
