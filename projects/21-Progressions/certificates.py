"""Exact singleton-cover certificates. Standard Python 3.10+, no optimizer."""
from itertools import combinations
from functools import cache

W = {
 7: [(1,2,4)],
 17: [(1,2,4),(8,15,16),(1,2,9),(13,15,16)],
 23: [(1,4,6,13),(2,8,9,12),(3,4,16,18),(1,6,9,13)],
 31: [(1,2,4,8,16),(15,23,27,29,30)],
 41: [(1,10,16,18,37),(2,20,32,33,36),(4,23,25,31,40),(5,8,9,21,39)],
 43: [(1,2,4,8,11,22),(8,16,21,32,41,42),(21,27,35,39,41,42),(1,11,22,27,35,39)],
 47: [(1,4,18,25,42),(2,9,21,36,37),(3,8,12,27),(6,14,16,17,24),(7,12,28,32,34)],
 79: [(1,65,67,73),(1,2,13,26),(4,8,52,55),(5,19,42,72),(9,25,38,44),(10,23,31,51),(11,18,45,64),(16,32,50,62),(20,40,46,76),(21,22,36,49)],
 97: [(1,75,79,89),(2,24,53,54),(3,16,36,66),(8,18,22,96),(6,11,35,49),(31,61,81,94),(32,72,88,93),(43,44,73,95),(12,47,64,70),(48,62,86,91),(4,9,25,65),(27,33,50,85)]
}

def supports(p):
    unseen=set(range(1,p))
    orbits=[]
    while unseen:
        x=min(unseen)
        orbit=set()
        while x not in orbit:
            orbit.add(x)
            x=2*x%p
        unseen-=orbit
        orbits.append(orbit)
    for n in range(1,len(orbits)):
        for chosen in combinations(orbits,n):
            U={0}.union(*chosen)
            if len({(x+y)%p for x in U for y in U})==p:
                yield U

def maximal(p,U):
    adj={x:{y for y in U if x!=y and (x+y)%p not in U} for x in U-{0}}
    def visit(A,P,X):
        if not P and not X:
            yield A
            return
        while P:
            v=P.pop()
            yield from visit(A|{v},P&adj[v],X&adj[v])
            X.add(v)
    return list(visit(set(),set(adj),set()))

def bits(A):
    return sum(1<<x for x in A)

def covers(p,C):
    return C|{(x+y)%p for x,y in combinations(C,2)}

def cheaper(p,U,C,budget):
    # Every cost w covers w+1 vertices of U and at most w(w+1)/2 outer labels.
    v=bits(U-{0})
    options=[(bits(covers(p,c)),len(c)-1) for c in C]
    small=min(w for f,w in options)
    large=max(w for f,w in options)
    assert small>=1
    by={x:[(f,w) for f,w in options if f>>x&1] for x in range(1,p)}
    @cache
    def possible(need,r):
        if not need:return True
        if (need&v).bit_count()*small>r*(small+1):return False
        if (need&~v).bit_count()*2>r*(large+1):return False
        pivot=min((x for x in by if need>>x&1),key=lambda x:len(by[x]))
        return any(w<=r and possible(need&~f,r-w) for f,w in by[pivot])
    return possible((1<<p)-2,budget)

def check(p,witness):
    assert all(p%i for i in range(2,p))
    U={0}.union(*witness)
    assert {2*x%p for x in U}==U and len(U)<p
    d=sum(len(c)-1 for c in witness)
    winners=maximal(p,U)
    assert all(set(c) in winners for c in witness)
    assert set().union(*(covers(p,set(c)) for c in witness))==set(range(1,p))
    count=0
    for T in supports(p):
        assert not cheaper(p,T,maximal(p,T),d-1)
        count+=1
    assert count
    return count,d

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    print('prime supports delta m minimum')
    for p,w in W.items():
        n,d=check(p,w)
        m=1<<(p.bit_length()-1)
        print(p,n,d,m,m+min(m,d),flush=True)
