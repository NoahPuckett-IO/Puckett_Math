# For each A ⊆ [0,S] (0 in A) and h: is some residue class r "peelable", i.e. N_r >= T_r = 4|A_r| + |A_r ∩ [0,h)|?
# N_r = #{w in 4A - A_r : w > -h}.  Report non-peelable sets (with >=2 classes).
import sys
from collections import Counter
S=int(sys.argv[1]); H=int(sys.argv[2])
cnt=Counter(); ex={}
def rec(A,i):
    if i>S:
        cls={}
        for a in A: cls.setdefault(a%4,[]).append(a)
        if len(cls)<2: return
        for h in range(H+1):
            ok=False
            for r,Ar in cls.items():
                N=len(set(w for w in (4*a-b for a in A for b in Ar) if w>-h))
                T=4*len(Ar)+sum(b<h for b in Ar)
                if N>=T: ok=True; break
            if not ok:
                W=set(4*a-b for a in A for b in A)
                D=4*len(A)+sum(a<h for a in A)-sum(w>-h for w in W)
                key=(len(A),D); cnt[key]+=1; ex.setdefault(key,(h,list(A)))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for k in sorted(cnt): print(k,cnt[k],ex[k])
