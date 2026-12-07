# Parallel exact residual check: Case-B failing (k,d1,n1) triples, bands d1 in [k+2,4k+3].
# Usage: python par_residual.py OUT.json k1,k2,... [d1lo_mult]  ; tasks = (k,d1,n1)
import sys, json, os
from multiprocessing import Pool
from caseB import caseB_ok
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
    k,d1,n1=t; ns=getns(k); bad=[]; cnt=0
    n2max=min(n1, n1+2*d1-k*k)
    for R in parts(d1,n2max):
        P=(n1,)+R; cnt+=1
        if not ns['solve'](P,0): bad.append((k,P))
    ns['solve'].cache_clear() if hasattr(ns['solve'],'cache_clear') else None
    return t,cnt,bad
if __name__=="__main__":
    out=sys.argv[1]; ks=[int(x) for x in sys.argv[2].split(',')]
    lo=sys.argv[3] if len(sys.argv)>3 else 'all'
    tasks=[]
    for k in ks:
        F=k*k-k
        d1r=range(4*k,4*k+4) if lo=='ext' else range(k+2,4*k) if lo=='base' else range(k+2,4*k+4)
        for d1 in d1r:
            for n1 in range(max(1,k*k-2*d1+1),F):
                if caseB_ok(k,d1,n1): continue
                if min(n1,n1+2*d1-k*k)<1: continue
                tasks.append((k,d1,n1))
    print('tasks',len(tasks),flush=True)
    bad=[]; tot=0; done=0
    with Pool(int(os.environ.get('NP','14'))) as pool:
        for t,cnt,b in pool.imap_unordered(work,tasks):
            done+=1; tot+=cnt; bad+=b
            if b or done%20==0: print('done',done,'/',len(tasks),'graphs',tot,'last',t,'unres',len(bad),flush=True)
            json.dump(bad,open(out,'w'))
    print('FINISHED graphs',tot,'unresolved',len(bad),flush=True)
