# Exact check of all graphs failing caseB3 (v3) for given k, d1 in [k+2,4k+3]; enumerate R with largest part exactly n2.
import sys, json, os
from multiprocessing import Pool
from caseB3 import ok3
def parts(n,maxp):
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for r in parts(n-p,p): yield (p,)+r
_NS={}
def getns(k):
    if k not in _NS:
        ns={}; sys.argv=['rec.py',str(k)]; exec(open('rec.py').read().split("if __name__")[0],ns); _NS[k]=ns
    return _NS[k]
def work(t):
    k,d1,n1,n2=t; ns=getns(k); bad=[]; cnt=0
    for R in parts(d1-n2,n2):
        P=(n1,n2)+R; cnt+=1
        if not ns['solve'](P,0): bad.append((k,P))
    ns['solve'].cache_clear()
    return t,cnt,bad
if __name__=="__main__":
    out=sys.argv[1]; ks=[int(x) for x in sys.argv[2].split(',')]
    tasks=[]
    for k in ks:
        F=k*k-k
        for d1 in range(k+2,4*k+4):
            for n1 in range(max(1,k*k-2*d1+1),F):
                for n2 in range(1,min(n1,n1+2*d1-k*k)+1):
                    if not ok3(k,d1,n1,n2): tasks.append((k,d1,n1,n2))
    tasks.sort(key=lambda t:-t[1])
    print('tasks',len(tasks),flush=True)
    bad=[]; tot=0; done=0
    with Pool(int(os.environ.get('NP','14'))) as pool:
        for t,cnt,b in pool.imap_unordered(work,tasks):
            done+=1; tot+=cnt; bad+=b
            if b or done%100==0: print('done',done,'/',len(tasks),'graphs',tot,'last',t,'unres',len(bad),flush=True)
            json.dump(bad,open(out,'w'))
    print('FINISHED graphs',tot,'unresolved',len(bad),flush=True)
