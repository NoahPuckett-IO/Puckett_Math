import sys,time; sys.path.insert(0,'.')
import numpy as np
import gate
from lrc import all_minimal_covers, canon_set, enum_covers
def new_canon(k,p):
    jobs=gate.make_jobs(k,p,1); gate._init(k,p,[2])
    G=gate._G; n=(p-1)//2; res=set(); nodes=0
    for c2,prefix,excl in jobs:
        forb=gate.forb_table(p,c2)
        ch=np.zeros(k+1,dtype=np.int64); ch[:len(prefix)]=prefix
        ex=np.zeros(n+1,dtype=np.uint8)
        for s in excl: ex[s]=1
        out=np.zeros((2_000_000,k+1),dtype=np.int64); st=np.zeros(2,dtype=np.int64)
        cnt=enum_covers(G['cov'],G['cand'],G['ncand'],G['full'],k,ch,len(prefix),ex,out,out.shape[0],st,forb)
        nodes+=st[0]
        for i in range(cnt):
            C=np.sort(out[i,1:1+out[i,0]])
            if gate.is_canonical(C,G['invf'],p): res.add(tuple(int(x) for x in C))
    return res,nodes
for k,p in [(4,17),(5,23),(6,29),(7,31),(7,41),(8,43),(9,53),(9,79),(10,101)]:
    t=time.time(); old,on=all_minimal_covers(k,p); oldc={canon_set(c,p) for c in old}
    t1=time.time()-t; t=time.time()
    new,nn=new_canon(k,p); t2=time.time()-t
    print(k,p,'orbits old',len(oldc),'new',len(new),'equal',oldc==new,'nodes old',on,'new',nn,'t %.1f %.1f'%(t1,t2),flush=True)
