"""Check maximality using endpoints and middles directly, without clique search."""
from itertools import combinations
from certificates import W


def verify(h,F):
    U=set().union(*F)
    midpoint=lambda x,y: ((x+y)*pow(2,-1,h))%h
    D={midpoint(x,y) for A in F for x,y in combinations(A,2)}
    assert not U&D
    for A in F:
        for x in set(range(h))-set(A)-D:
            assert any(midpoint(x,y) in U for y in A), (h,x,A)
    return sum(map(len,F))


def construct(p,a,m):
    h=p**a
    q=h//p
    b=(h-q)//2
    assert m>=b
    if m>=h:
        return [(i%h,) for i in range(m)]
    if q==1:
        pairs=[(i,h-i) for i in range(1,b+1)]
        return pairs+[pairs[0]]*(m-b)
    if m==b or (h,m)==(9,4):
        pairs=[((1+p*i)%h,(-1+p*i)%h) for i in range(q)]
        assert p==3
        return pairs+[pairs[0]]*(m-b)
    if h==9:
        return [(1,5),(4,2),(7,8),(1,2)]+[(0,)]*(m-4)
    F=[]
    for j in range(1,(p+1)//2):
        for i in range(q):
            t=i
            if p==3:
                step=q//9
                if i%step==0:
                    t=step*(1,0,2,4,6,3,5,7,8)[i//step]
            else:
                swap=1 if j==1 else 2
                if i in (0,swap):t=swap-i
            F.append((j+p*i,(-j+p*t)%h))
    K=[0,h//3,2*h//3] if p==3 else [0]
    assert m-b>=len(K)
    return F+[(K[i%len(K)],) for i in range(m-b)]


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for p,C in W.items():
        m=1<<(p.bit_length()-1)
        assert verify(p,C+[(0,)]*(m-len(C)))==m+sum(len(c)-1 for c in C)
    tests=0
    for p in (3,5,11,13,19,29,37):
        for a in range(1,7):
            h=p**a
            if h>750:break
            b=(h-h//p)//2
            assert len({pow(2,i,h) for i in range(2*b)})==2*b
            for r in range(h.bit_length()+1):
                m=2**r
                if m<b:continue
                expected=m if m>=h else 2*m if a==1 else m+b+(h==9)
                assert verify(h,construct(p,a,m))==expected,(p,a,m)
                tests+=1
    print(tests,'prime-power tests and',len(W),'cover witnesses passed')
