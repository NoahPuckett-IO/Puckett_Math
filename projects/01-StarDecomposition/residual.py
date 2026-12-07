# Exact check of all graphs in the Case-B failing (k,d1,n1) triples for 4<=k<=10.
import sys, json
from caseB import caseB_ok
def parts(n,maxp):
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for r in parts(n-p,p): yield (p,)+r
sys.argv=['x','4']
import importlib
tot=0; bad=[]
for k in range(4,11):
    sys.argv=['rec.py',str(k)]
    src=open('rec.py').read().split("if __name__")[0]
    ns={}; exec(src,ns)
    F=k*k-k; cnt=0
    for d1 in range(k+2,4*k):
        for n1 in range(max(1,k*k-2*d1+1),F):
            if caseB_ok(k,d1,n1): continue
            n2max=min(n1, n1+2*d1-k*k)
            if n2max<1: continue
            for R in parts(d1,n2max):
                P=(n1,)+R; cnt+=1
                if not ns['solve'](P,0): bad.append((k,P))
    print('k',k,'graphs checked',cnt,'unresolved so far',len(bad),flush=True)
    tot+=cnt
print('total',tot,'unresolved',bad[:40]); json.dump(bad,open('residual_unresolved.json','w'))
