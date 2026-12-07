import sys,time,random; sys.path.insert(0,'.')
import numpy as np, gate
from cover2 import enum_covers2, forb_bitsets
k,p,ns=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
jobs=gate.make_jobs(k,p,1); gate._init(k,p,[2]); G=gate._G; n=(p-1)//2
random.seed(3); tot=np.zeros(2+k+1,dtype=np.int64); T=0
for c2,prefix,excl in random.sample(jobs,ns):
    forb=gate.forb_table(p,c2); fb=forb_bitsets(forb,n); Wc=G['candb'].shape[1]
    av0=np.zeros(Wc,dtype=np.uint64)
    for s in range(1,n+1):
        if s not in excl: av0[s>>6]|=np.uint64(1)<<np.uint64(s&63)
    ch=np.zeros(k+1,dtype=np.int64); ch[:len(prefix)]=prefix
    out=np.zeros((2_000_000,k+1),dtype=np.int64); st=np.zeros(2+k+1,dtype=np.int64)
    t=time.time(); enum_covers2(G['cov'],G['candb'],G['full'],k,ch,len(prefix),av0,out,out.shape[0],st,fb); T+=time.time()-t
    tot+=st
print('time %.1f nodes %d'%(T,tot[0])); print('by r:',{r:int(tot[2+r]) for r in range(k+1) if tot[2+r]})
