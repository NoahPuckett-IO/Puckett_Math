# Criterion (proved bound): some consecutive pair a<a' (gap g) with V = A∩[a',s] satisfies
#   |A∩[0,4g)| >= (4-k_g)(|V|-1) + 4,  k_g = #residues mod 4 of A∩[0,4g).
import sys, random, itertools
def crit(A):
    n=len(A)
    for i in range(1,n):
        g=A[i]-A[i-1]; V=n-i
        low=[a for a in A if a<4*g]; k=len(set(a%4 for a in low))
        if len(low)>=(4-k)*(V-1)+4: return True
    return False
mode=sys.argv[1]
fails=[]
if mode=='ex':
    S=int(sys.argv[2])
    def rec(A,i):
        if i>S:
            if len(A)>=5 and not crit(A): fails.append(list(A))
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1)
    print('fails',len(fails)); print(fails[:15])
