import sys, itertools, time
sys.path.insert(0, '.')
import numpy as np
from lrc import *
def rows_level1(k,p):
    n=(p-1)//2
    covers,_=all_minimal_covers(k,p)
    rows=set()
    for C in covers:
        for ext in itertools.combinations_with_replacement(range(1,n+1),k-len(C)):
            rows.add(canon_set(tuple(C)+ext,p))
    return sorted(rows)
def brute_lifts(w,L,c,p,k):
    res=[]
    for digs in itertools.product(range(c),repeat=k):
        wl=[w[i]+digs[i]*L*p for i in range(k)]
        if brute_improper(wl,c*L,p,k): res.append(tuple(wl))
    return sorted(res)
bad=0;tot=0
for k,p,c in [(4,11,2),(4,13,2),(4,13,5),(5,13,2),(5,13,3),(5,17,2),(5,17,3),(6,17,2),(6,19,7),(6,23,2),(7,19,2),(7,23,2)]:
    rows=rows_level1(k,p)
    for r in rows:
        w=np.array(r,dtype=np.int64)
        out,cnt=lift_set(w.reshape(1,-1),1,c,p,k+1,100000)
        mine=sorted(tuple(int(x) for x in row) for row in out)
        br=brute_lifts(r,1,c,p,k)
        tot+=1
        if mine!=br: bad+=1; print('MISMATCH',k,p,c,r,len(mine),len(br))
    print(k,p,c,len(rows),'ok so far',tot-bad,'/',tot)
# two-step 1->2->4 vs direct 1->4
for k,p in [(4,13),(5,13),(5,17),(6,17)]:
    for r in rows_level1(k,p):
        w=np.array(r,dtype=np.int64).reshape(1,-1)
        s2,_=lift_set(w,1,2,p,k+1,100000); s4,_=lift_set(s2,2,2,p,k+1,100000)
        d4,_=lift_set(w,1,4,p,k+1,100000)
        a=sorted(map(tuple,s4.tolist())); b=sorted(map(tuple,d4.tolist()))
        if a!=b: print('2step mismatch',k,p,r,len(a),len(b)); bad+=1
print('done bad',bad)
