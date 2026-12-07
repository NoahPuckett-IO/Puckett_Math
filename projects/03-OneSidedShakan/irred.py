# irreducible under C-independent reductions:
#  Top(i):  delta <= (4-k_g)(|V|-1)+4-n_g <= 0            -> D(A) <= D(L)
#  Bot(i):  a<=3g, |L|<=4, D(L)<=|L|+4 :  D(A) <= D(Vhat) + |L|+4 - n_g  -> need |L|+4-n_g <= 0
#  FD direct (h=0 worst): D <= 4 + sum_j |A∩(0,m_j/4]|  <= 8
import sys
from collections import Counter
def red(A):
    n=len(A)
    for i in range(1,n):
        a,ap=A[i-1],A[i]; g=ap-a; Vs=n-i
        low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
        if (4-kg)*(Vs-1)+4-ng<=0: return 'top'
        if a<=3*g and i<=4 and i+4-ng<=0: return 'bot'
    cl={}
    for x in A: cl.setdefault(x%4,x)
    if len(cl)==4 and 4+sum(sum(1 for x in A if 0<x and 4*x<=m) for m in cl.values())<=8: return 'fd'
    return None
if __name__=="__main__":
    S=int(sys.argv[1]); c=Counter(); ex={}
  def D(A,h=0):
      W=set(4*a-b for a in A for b in A); return 4*len(A)+sum(a<h for a in A)-sum(w>-h for w in W)
  mx=Counter()
  def rec(A,i):
      if i>S:
          if len(A)>=5:
              r=red(A); c[r]+=1
              if r is None:
                  ex.setdefault(len(A),[]).append(list(A)); mx[len(A)]=max(mx[len(A)],max(D(A,h) for h in (0,1,2,4,8,30)))
          return
      rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
  rec([0],1); print(dict(c))
  for k in sorted(ex): print(k,len(ex[k]),'maxD',mx[k],ex[k][:3])
