# check: for complete multipartite H, min over Y of e(Y,Y^c)/min(|Y|,|Y^c|) >= delta(H)/2 ?
import itertools, random
def ratio(P):
    M=sum(P); best=1e18
    for ys in itertools.product(*[range(p+1) for p in P]):
        Y=sum(ys); U=M-Y
        if Y==0 or U==0: continue
        e=sum(y*(U-(p-y)) for y,p in zip(ys,P))
        best=min(best,e/min(Y,U))
    return best
random.seed(1); worst=9
for _ in range(3000):
    r=random.randint(2,5); P=sorted([random.randint(1,9) for _ in range(r)],reverse=True)
    if sum(P)>30: continue
    d=sum(P)-P[0]; q=ratio(P)/(d/2)
    if q<worst: worst=q; print(P,'ratio/(delta/2)=',round(q,4))
