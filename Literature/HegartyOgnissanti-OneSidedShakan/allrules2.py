# hypothesis: D(X) <= f(X), f = 4 if X (with 0) is an AP, else min(8,|X|+4)
import sys
from collections import Counter
from irred2 import red as redA
def isap(X): return len(X)<=2 or len(set(X[k+1]-X[k] for k in range(len(X)-1)))==1
def f(X): return 4 if isap(X) else min(8,len(X)+4)
def cert2(A):
    n=len(A); target=8
    for i in range(1,n):
        a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=[x-ap for x in A[i:]]
        low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
        if a<=3*g:
            if f(L)+f(V)-ng<=target: return 'G'
        elif f(L)+f(V)+(a-3*g)-len(L)<=target: return "G'"
        if f(L)+(4-kg)*(len(V)-1)+4-ng<=target: return 'T1'
    return None
def ok(A): return redA(A) or cert2(A)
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
    for k in sorted(ex): print(k,len(ex[k]),ex[k][:6])
