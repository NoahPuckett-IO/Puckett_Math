import sys, random, itertools
from tg import tg
if sys.argv[1]=='ex':
    S=int(sys.argv[2]); bad=0
    def rec(A,i):
        global bad
        if i>S:
            if len(A)>=5 and tg(A) is None: bad+=1; print(A)
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1); print('uncovered',bad)
else:
    sys.argv=[sys.argv[0],sys.argv[2],sys.argv[3]]
    exec(open('cover_rand.py').read().split('for it in range(N):')[0].replace('from rules import rule as ok',''))
    fails=[]
    for it in range(N):
        A=sorted(set(gen()))
        if A[0]!=0: A=[0]+A
        if len(A)>=5 and tg(A) is None: fails.append(A)
    print('fails',len(fails),fails[:5])
