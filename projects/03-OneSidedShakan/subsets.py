import sys, itertools
import rules
src=open('rules.py').read()
ALL=['FD','T1','G','Bot',"G'",'chain']
def make(keep):
    def r(A):
        n=len(A)
        if rules.isap(A): return 'AP'
        cl=rules.classes(A); f=rules.f
        if 'FD' in keep and len(cl)==4:
            mins=[min(x for x in A if x%4==j) for j in range(4)]
            if 4+sum(sum(1 for x in A if 0<x and 4*x<=m) for m in mins)<=8: return 'FD'
        for i in range(1,n):
            a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=A[i:]; Vh=[x-ap for x in V]
            low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
            d1=(4-kg)*(len(V)-1)+4-ng
            if 'T1' in keep and (d1<=0 or f(L)+d1<=8): return 'T1'
            if a<=3*g:
                if 'G' in keep and f(L)+f(Vh)-ng<=8: return 'G'
                if 'Bot' in keep and i<=4 and len(L)+4-ng<=0: return 'Bot'
            elif "G'" in keep and f(L)+f(Vh)+(a-3*g)-len(L)<=8: return "G'"
        if 'chain' in keep:
            return rules.rule(A) if rules.rule(A)=='chain' else None
        return None
    return r
S=int(sys.argv[1]); sets=[]
def rec(A,i):
    if i>S:
        if len(A)>=5: sets.append(list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for keep in [('T1','G'),('T1','G','chain'),('FD','T1','G'),('T1','G',"G'"),('FD','T1','G','chain'),('T1','G','Bot',"G'")]:
    r=make(keep); bad=[A for A in sets if r(A) is None]
    print(keep,'uncovered',len(bad),bad[:3])
