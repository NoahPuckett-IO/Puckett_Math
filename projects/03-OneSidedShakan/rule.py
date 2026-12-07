# Proved bounds at a gap (a=A[i-1], a'=A[i], g=a'-a), L=A[:i], V=A[i:]:
#  T1: delta <= (4-k_g)(|V|-1) + 4 - n_g           (n_g=|A∩[0,4g)|, k_g = residues of A∩[0,4g))
#  T2: t=a-3g; if t<=0: delta <= 8 - |L| - |V∩[a',4g)| ; else delta <= 8 - |L| + t     (induction on V)
import sys, random, itertools
def ok(A):
    n=len(A)
    for i in range(1,n):
        a,ap=A[i-1],A[i]; g=ap-a; V=n-i; Lsz=i
        low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
        if (4-kg)*(V-1)+4-ng<=0: return 'T1'
        t=a-3*g
        b= 8-Lsz-sum(1 for x in A[i:] if x<4*g) if t<=0 else 8-Lsz+t
        if b<=0: return 'T2'
    return None
if sys.argv[1]=='ex':
    S=int(sys.argv[2]); fails=[]
    from collections import Counter; c=Counter()
    def rec(A,i):
        if i>S:
            if len(A)>=5:
                r=ok(A); c[r]+=1
                if r is None: fails.append(list(A))
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1); print(dict(c)); print(fails[:20])
if sys.argv[1]=='sz':
    S=int(sys.argv[2]); from collections import Counter; c=Counter(); ex={}
    def rec(A,i):
        if i>S:
            if len(A)>=5 and ok(A) is None: c[len(A)]+=1; ex.setdefault(len(A),list(A))
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1); print(sorted(c.items())); print(ex)
if sys.argv[1]=='rand':
    random.seed(int(sys.argv[2])); from collections import Counter; c=Counter(); ex={}
    for it in range(int(sys.argv[3])):
        t=random.random()
        if t<0.4:
            s=random.randint(30,3000); n=random.randint(9,60); A=[0]+random.sample(range(1,s+1),n)
        elif t<0.7:
            m=random.randint(3,80); R=list(set(random.sample(range(4),random.randint(1,4))+[0]))
            A=[x for x in range(4*m) if x%4 in R]
            for _ in range(random.randint(0,8)):
                if len(A)>9: A.remove(random.choice(A[1:]))
            if random.random()<0.5: A=A+[A[-1]+random.randint(1,4*m)]
        else:
            nb=random.randint(1,6); A=[0]+random.sample(range(1,40),nb-1)
            base=random.randint(41,5000); w=random.randint(8,120)
            A=A+[base+x for x in random.sample(range(w),random.randint(8,min(w,40)))]
        A=sorted(set(A))
        if len(A)<9: continue
        if ok(A) is None: c[len(A)]+=1; ex.setdefault(len(A),A[:25])
    print('fails by size',sorted(c.items())); print(list(ex.items())[:5])
