import sys
from rules import isap, f
def cutok(A,i):
    n=len(A); a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=A[i:]; Vh=[x-ap for x in V]
    low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
    d1=(4-kg)*(len(V)-1)+4-ng
    if d1<=0 or f(L)+d1<=8: return 'T1'
    if a<=3*g and f(L)+f(Vh)-ng<=8: return 'G'
    return None
def strategies(A):
    n=len(A); gaps=[A[i]-A[i-1] for i in range(1,n)]
    G=max(gaps); iG=[i for i in range(1,n) if A[i]-A[i-1]==G]
    res={}
    res['ends']=bool(cutok(A,n-1) or cutok(A,1))
    res['ends+firstmax']=res['ends'] or bool(cutok(A,iG[0]))
    res['ends+anymax']=res['ends'] or any(cutok(A,i) for i in iG)
    res['ends+allmax+nbrs']=res['ends+anymax'] or any(cutok(A,j) for i in iG for j in (i-1,i+1) if 1<=j<n)
    return res
S=int(sys.argv[1]); from collections import Counter; c=Counter(); ex={}
def rec(A,i):
    if i>S:
        if len(A)>=5 and not isap(A):
            for k,v in strategies(A).items():
                if not v: c[k]+=1; ex.setdefault(k,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1); print(dict(c)); print(ex)
