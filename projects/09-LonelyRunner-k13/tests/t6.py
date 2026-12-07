import sys,time; sys.path.insert(0,'.')
import numpy as np
import gate
from lrc import enum_covers, cover_table
from cover2 import enum_covers2, class_bitsets, forb_bitsets
for k,p in [(5,23),(7,41),(9,79),(10,101),(11,127),(12,149)]:
    cov,cand,ncand,full=cover_table(k,p); n=(p-1)//2
    candb=class_bitsets(cov,cand,ncand,n); Wc=candb.shape[1]
    jobs=gate.make_jobs(k,p,1)
    T1=T2=0; tot=0; bad=0; N1=N2=0
    for c2,prefix,excl in jobs:
        forb=gate.forb_table(p,c2); fb=forb_bitsets(forb,n)
        ch=np.zeros(k+1,dtype=np.int64); ch[:len(prefix)]=prefix
        ex=np.zeros(n+1,dtype=np.uint8)
        for s in excl: ex[s]=1
        av0=np.zeros(Wc,dtype=np.uint64)
        for s in range(1,n+1):
            if not ex[s]: av0[s>>6]|=np.uint64(1)<<np.uint64(s&63)
        out=np.zeros((3_000_000,k+1),dtype=np.int64); st=np.zeros(2,dtype=np.int64)
        t=time.time(); c=enum_covers(cov,cand,ncand,full,k,ch,len(prefix),ex,out,out.shape[0],st,forb); T1+=time.time()-t
        A={tuple(sorted(out[i,1:1+out[i,0]])) for i in range(c)}; N1+=st[0]
        out2=np.zeros((3_000_000,k+1),dtype=np.int64); st2=np.zeros(2,dtype=np.int64)
        t=time.time(); c2_=enum_covers2(cov,candb,full,k,ch,len(prefix),av0,out2,out2.shape[0],st2,fb,True); T2+=time.time()-t
        B={tuple(sorted(out2[i,1:1+out2[i,0]])) for i in range(c2_)}; N2+=st2[0]
        tot+=len(A)
        if A!=B or c!=len(A) or c2_!=len(B): bad+=1
    print(k,p,'covers',tot,'bad jobs',bad,'t_old %.2f t_new %.2f'%(T1,T2),'nodes',N1,N2,flush=True)
