# add chain-top: for cut (a,a'), V=A[i:], class j: count_j >= |V|+|B_j|-1-loss_j,
#   loss_j = min over (v_idx, b in B_j) with V[v_idx]-b >= a+1 of v_idx + #{b' in B_j: b'>b}; (0 if no exit)
import sys
from collections import Counter
from irred import red as red1
def chain_top(A,i):
    a=A[i-1]; V=A[i:]; tot=0
    cl={}
    for x in A: cl.setdefault(x%4,[]).append((x-x%4)//4)
    for j,B in cl.items():
        B=sorted(B); best=None
        for vi,v in enumerate(V):
            # largest b with v-b>=a+1
            cand=[k for k,b in enumerate(B) if v-b>=a+1]
            if cand:
                k=max(cand); loss=vi+(len(B)-1-k)
                best=loss if best is None else min(best,loss)
        if best is not None: tot+=max(0,len(V)+len(B)-1-best)
    return 4*len(V)-tot
def red(A):
    r=red1(A)
    if r: return r
    for i in range(1,len(A)):
        if chain_top(A,i)<=0: return 'chain'
    return None
if __name__=='__main__':
    S=int(sys.argv[1]); c=Counter(); ex={}
    def rec(A,i):
        if i>S:
            if len(A)>=5:
                r=red(A); c[r]+=1
                if r is None: ex.setdefault(len(A),[]).append(list(A))
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1); print(dict(c))
    for k in sorted(ex): print(k,len(ex[k]),ex[k][:4])
