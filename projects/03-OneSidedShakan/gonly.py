import sys
from rules import isap
def Gcut(A,i):
    a,ap=A[i-1],A[i]; g=ap-a; V=A[i:]; Vh=[x-ap for x in V]
    if a>3*g: return False
    return isap(Vh) or sum(1 for x in V if x<4*g)>=min(4,len(V))
def T1(A,i):
    from rules import f
    n=len(A); a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=A[i:]
    low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
    d1=(4-kg)*(len(V)-1)+4-ng
    return d1<=0 or f(L)+d1<=8
def cov(A,mode):
    n=len(A)
    if isap(A): return True
    if any(Gcut(A,i) for i in range(1,n)): return True
    if mode>=1 and T1(A,n-1): return True
    if mode>=2 and any(T1(A,i) for i in range(1,n)): return True
    return False
S=int(sys.argv[1]); from collections import Counter; c=Counter(); ex={}
def rec(A,i):
    if i>S:
        if len(A)>=5:
            for m in (0,1,2):
                if not cov(A,m): c[m]+=1; ex.setdefault(m,[]).append(list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1); print(dict(c))
for m in ex: print(m, ex[m][:6])
