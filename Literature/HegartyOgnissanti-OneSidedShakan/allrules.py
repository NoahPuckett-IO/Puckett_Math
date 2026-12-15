import sys
from collections import Counter
from irred2 import red as redA
from certify import cert
def ok(A): return redA(A) or cert(A)
if __name__=='__main__':
    S=int(sys.argv[1]); c=Counter(); ex={}
    def rec(A,i):
        if i>S:
            if len(A)>=5:
                r=ok(A); c[r is None]+=1
                if r is None: ex.setdefault(len(A),[]).append(list(A))
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1); print(dict(c))
    for k in sorted(ex): print(k,len(ex[k]),ex[k][:5])
