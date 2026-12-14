from random import Random
from itertools import combinations
def seek(N,k,tries):
    rng=Random(N)
    U=(1<<N)-1
    def rot(v,t):return ((v<<t)|(v>>(N-t)))&U
    def bad(P,r):
        while P.bit_count()>=r:
            if r==1:return True
            b=P&-P
            P-=b
            if bad(P&adj[b.bit_length()-1],r-1):return True
        return False
    best=999
    for it in range(tries):
        S=0;A=U-1
        if N%2==0:A^=1<<(N//2)
        L=list(range(1,N));rng.shuffle(L)
        for x in L:
            if not A>>x&1:continue
            S|=1<<x
            A&=~(rot(S,x)|rot(S,N-x)|1<<(N-x)|1<<x)
            for y in range(x,2*N,N):
                if y%2==0:A&=~(1<<(y//2))
            for y in range(1,N):
                if S>>y&1:A&=~(1<<((x-y)%N))
        if S.bit_count()<k-2:continue
        C=U-1-S
        for x in L:
            if S>>x&1:C&=~(1<<(N-x))
        adj=[rot(C,x) for x in range(N)]
        if not bad(C,k-1):
            print(N,k,it,sorted(x for x in L if S>>x&1),flush=True);return
    print('miss',N,k,flush=True)
if __name__=='__main__':
    for k,N in [(9,55),(10,65),(11,75),(8,47),(7,39),(9,53),(10,61),(12,85)]:
        seek(N,k,12000)
