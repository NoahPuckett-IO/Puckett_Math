# cut rules with a size-dependent hypothesis F; target F(A)
import sys
from rules import isap, classes
FN={1:4,2:6,3:7,4:8,5:7,6:7}
def F(X):
    if isap(X): return 4 if (len(X)==1 or len(X)>=4) else 6
    return FN.get(len(X),6)
def rule(A):
    n=len(A); T=F(A)
    if isap(A): return 'AP'
    cl=classes(A)
    if len(cl)==4:
        mins=[min(x for x in A if x%4==j) for j in range(4)]
        if 4+sum(sum(1 for x in A if 0<x and 4*x<=m) for m in mins)<=T: return 'FD'
    for i in range(1,n):
        a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=A[i:]; Vh=[x-ap for x in V]
        low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
        d1=(4-kg)*(len(V)-1)+4-ng
        if F(L)+d1<=T: return 'T1'
        if a<=3*g:
            if F(L)+F(Vh)-ng<=T: return 'G'
        elif F(L)+F(Vh)+(a-3*g)-len(L)<=T: return "G'"
        tot=0
        for j,B in cl.items():
            B=sorted(B); best=None
            for vi,v in enumerate(V):
                ks=[k for k,b in enumerate(B) if v-b>=a+1]
                if ks:
                    loss=vi+(len(B)-1-max(ks)); best=loss if best is None else min(best,loss)
            if best is not None: tot+=max(0,len(V)+len(B)-1-best)
        if F(L)+4*len(V)-tot<=T: return 'chain'
    return None
if __name__=='__main__':
    S=int(sys.argv[1]); from collections import Counter; c=Counter(); bad={}
    def rec(A,i):
        if i>S:
            if len(A)>=5:
                r=rule(A); c[r]+=1
                if r is None: bad.setdefault(len(A),[]).append(list(A))
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1); print(dict(c))
    for k in sorted(bad): print(k,len(bad[k]),bad[k][:4])
