# max deficit d(A) = 4|A| - #{w in 4A-A : w>0} over A ⊆ [0,S], 0 ∈ A (DFS adding elements in increasing order)
import sys
S=int(sys.argv[1])
best={}   # max deficit by max element
ex={}
def dfs(A,mask,last):
    d=4*len(A)-bin(mask).count('1')
    m=A[-1]
    if d>best.get(m,-99): best[m]=d; ex[m]=list(A)
    for x in range(last+1,S+1):
        nm=mask
        for a in A:
            nm|=1<<(4*x-a)
            if 4*a>x: nm|=1<<(4*a-x)
        nm|=1<<(3*x)
        A.append(x); dfs(A,nm,x); A.pop()
dfs([0],0,0)
run=-99
for m in sorted(best):
    run=max(run,best[m]); print(m,best[m],run,ex[m])
