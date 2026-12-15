# Extended band d1 in [4k,4k+3] for 4<=k<=11, same method as residual.py
import sys, json
from caseB import caseB_ok
def parts(n,maxp):
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for r in parts(n-p,p): yield (p,)+r
bad=[]
for k in range(4,12):
    ns={}; sys.argv=['rec.py',str(k)]; exec(open('rec.py').read().split("if __name__")[0],ns)
    F=k*k-k; cnt=0
    for d1 in range(4*k,4*k+4):
        for n1 in range(max(1,k*k-2*d1+1),F):
            if caseB_ok(k,d1,n1): continue
            n2max=min(n1, n1+2*d1-k*k)
            if n2max<1: continue
            for R in parts(d1,n2max):
                P=(n1,)+R; cnt+=1
                if 2*sum(P)-P[0]-P[1]<k*k: continue
                if not ns['solve'](P,0): bad.append((k,P))
    print('k',k,'checked',cnt,'unresolved',len(bad),flush=True)
json.dump(bad,open('residual2_unresolved.json','w')); print(bad[:30])
