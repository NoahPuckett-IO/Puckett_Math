# Case-B condition v3 per (k,d1,n1,n2). beta = max(0, k+1 - (d1-n2)/4) (Lemma 2 on R, delta_R = d1-n2).
# Need: eta>=beta, mu-eta>=beta, mu<=n1, centres n1-eta+(d1-n2)/2 >= k.  mu=0 allowed (then eta=0).
import sys
def inS(x,k): F=k*k-k; return x>=0 and (x>=F or (x%k)<=(x//k))
def ok3(k,d1,n1,n2):
    beta=max(0.0,k+1-(d1-n2)/4)
    if beta==0 and n1+(d1-n2)/2>=k: return True
    for alpha in range(k,d1):
        if not inS(alpha,k): continue
        lo=max(beta*d1/alpha,beta*d1/(d1-alpha))
        mu=max(1,int(-(-lo//1)))
        if mu<=n1 and n1-alpha*mu/d1+(d1-n2)/2>=k: return True
    return False
def fails(k,dlo,dhi):
    F=k*k-k; out=[]
    for d1 in range(dlo,dhi):
        for n1 in range(max(1,k*k-2*d1+1),F):
            for n2 in range(1,min(n1,d1,n1+2*d1-k*k)+1):
                if not ok3(k,d1,n1,n2): out.append((d1,n1,n2))
    return out
if __name__=="__main__":
    for k in range(4,int(sys.argv[1])+1):
        f=fails(k,k+2,4*k+4)
        print(k,len(f),f[:10],f[-3:],flush=True)
