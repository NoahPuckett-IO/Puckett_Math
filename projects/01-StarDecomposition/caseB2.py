# Refined Case-B sufficient condition, per (k,d1,n1,n2):
# alpha in S, k<=alpha<d1; integer mu<=n1; eta=alpha*mu/d1;
# need eta>=k+1, mu-eta>=k+1, and every centre C_w = n1-eta+D_w/2 >= k, D_w>=d1-n2.
import sys
def inS(x,k): F=k*k-k; return x>=0 and (x>=F or (x%k)<=(x//k))
def ok2(k,d1,n1,n2):
    for alpha in range(k,d1):
        if not inS(alpha,k): continue
        lo=max((k+1)*d1/alpha,(k+1)*d1/(d1-alpha))
        mu=int(-(-lo//1))
        if mu<=n1 and n1-alpha*mu/d1+(d1-n2)/2>=k: return True
    return False
def fails(k,dlo,dhi):
    F=k*k-k; out=[]
    for d1 in range(dlo,dhi):
        for n1 in range(max(1,k*k-2*d1+1),F):
            for n2 in range(1,min(n1,n1+2*d1-k*k)+1):
                if not ok2(k,d1,n1,n2): out.append((d1,n1,n2))
    return out
if __name__=="__main__":
    for k in range(4,int(sys.argv[1])+1):
        f=fails(k,k+2,4*k+4)
        print(k,len(f),f[:12],flush=True)
