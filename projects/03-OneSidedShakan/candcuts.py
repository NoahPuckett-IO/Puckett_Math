import sys
from rules import isap
from strat import cutok
def cands(A,which):
    n=len(A); gaps=[A[i]-A[i-1] for i in range(1,n)]; G=max(gaps)
    C=set()
    if 'bot' in which: C|={1,2}
    if 'top' in which: C|={n-1,n-2}
    if 'max' in which: C|={i for i in range(1,n) if A[i]-A[i-1]==G}
    if 'elig_max' in which:
        el=[i for i in range(1,n) if A[i-1]<=3*(A[i]-A[i-1])]
        if el: gm=max(A[i]-A[i-1] for i in el); C|={i for i in el if A[i]-A[i-1]==gm}
    if 'elig_all' in which: C|={i for i in range(1,n) if A[i-1]<=3*(A[i]-A[i-1])}
    return [i for i in C if 1<=i<n]
S=int(sys.argv[1]); from collections import Counter; c=Counter(); ex={}
tests=[('bot','top','max'),('bot','top','max','elig_max'),('bot','top','elig_all'),('top','elig_all'),('bot','top','max','elig_all')]
def rec(A,i):
    if i>S:
        if len(A)>=5 and not isap(A):
            for t in tests:
                if not any(cutok(A,j) for j in cands(A,t)): c[t]+=1; ex.setdefault(t,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for t in tests: print(t,c[t],ex.get(t))
