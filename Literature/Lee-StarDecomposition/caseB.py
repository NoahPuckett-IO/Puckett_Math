# Case B analytic conditions: exists alpha in S∩[k,d1], integer mu in [0,n1] with
#   eta=alpha*mu/d1 >= k+1,  mu-eta >= k+1,  n1-eta >= 2k   (window radius k+1, centres >= 2k)
import sys
def inS(x,k): F=k*k-k; return x>=0 and (x>=F or (x%k)<=(x//k))
def caseB_ok(k,d1,n1):
    for alpha in range(k,d1+1):
        if not inS(alpha,k): continue
        if alpha>=d1: continue        # need mu-eta>0
        lo=max((k+1)*d1/alpha,(k+1)*d1/(d1-alpha))
        mu=int(-(-lo//1))
        if mu<=n1 and n1-alpha*mu/d1>=2*k: return True
    return False
if __name__=="__main__":
  for k in range(4,int(sys.argv[1])+1):
      F=k*k-k; fails=[]
      for d1 in range(k+2,4*k):
          for n1 in range(max(1,k*k-2*d1+1),F):
              if not caseB_ok(k,d1,n1): fails.append((d1,n1))
      print(k,'failing (d1,n1) pairs:',len(fails), fails[:8])
