"""Independently check positive certificates and quotient by group automorphisms."""
from itertools import product
from math import prod
from functools import cache
from pathlib import Path


def group(rad):
    N=prod(rad)
    def coords(x):
        return tuple(x//prod(rad[:i])%r for i,r in enumerate(rad))
    def idx(z):
        return sum((t%r)*prod(rad[:i]) for i,(t,r) in enumerate(zip(z,rad)))
    points=list(map(coords,range(N)))
    plus=[[idx([a+b for a,b in zip(x,y)]) for y in points] for x in points]
    images=[[p for p in points if all((r*t)%s==0 for t,s in zip(p,rad))] for r in rad]
    autos=[]
    for cols in product(*images):
        f=[idx([sum(a*b for a,b in zip(row,x)) for row in zip(*cols)]) for x in points]
        if len(set(f))==N:
            autos.append(f)
    return plus,autos


def polynomial(plus,S):
    N=len(plus)
    out=[{row[s] for s in S} for row in plus]
    for x,row in enumerate(out):
        assert x not in row
        for y in row:
            assert x not in out[y] and row.isdisjoint(out[y])
    closed=[(1<<i)+sum(1<<j for j in range(N) if j in out[i] or i in out[j]) for i in range(N)]
    # Deletion recurrence: sets avoiding the pivot, plus sets containing it.
    @cache
    def poly(mask):
        if not mask:
            return (1,)
        v=(mask&-mask).bit_length()-1
        a=list(poly(mask^(1<<v)))
        b=poly(mask&~closed[v])
        if len(a)==len(b):
            a.append(0)
        for i,t in enumerate(b):
            a[i+1]+=t
        return tuple(a)
    result=poly((1<<N)-1)
    poly.cache_clear()
    return result


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    rows=Path(__file__).with_name('results.txt').read_text().splitlines()[1:]
    seen=set()
    signatures={}
    presentations={}
    totals={}
    for row in rows:
        k,N,fac,tested,hits,reps,*raw=row.split()
        k,N=int(k),int(N)
        key=(k,N,fac)
        assert key not in seen
        seen.add(key)
        totals[k]=totals.get(k,0)+int(tested)
        assert bool(int(hits))==bool(raw)
        assert int(reps)==(len(raw[0].split(';')) if raw else 0)
        if not raw:
            continue
        assert N=={6:28,7:36,8:45,9:60}[k]
        rad=tuple(map(int,fac.split('x')))
        plus,autos=group(rad)
        def canon(S):
            return min(tuple(sorted(f[x] for x in S)) for f in autos)
        sets={canon(tuple(map(int,z.split(',')))) for z in raw[0].split(';')}
        presentations[k]=presentations.get(k,0)+len(sets)
        print(k,fac,len(sets),'classes')
        for S in sorted(sets):
            P=polynomial(plus,S)
            assert len(P)==int(k)
            signatures.setdefault((k,P),[]).append((rad,S))
            print(S,P)
        if N==60:
            W=(2,3,21,22,35,36,54,55)
            assert canon(W) in sets and len(polynomial(plus,W))==9
    # Independently generate all invariant-factor lists by appending a multiple.
    def decompositions(limit,prefix=()):
        if len(prefix):
            yield prod(prefix),'x'.join(map(str,prefix))
        for j in range(2,limit+1):
            if not prefix or j%prefix[-1]==0:
                yield from decompositions(limit//j,prefix+(j,))
    expected={(k,n,fac) for k,lo,hi in [(6,28,33),(7,36,45),(8,45,59),(9,60,75)]
              for n,fac in decompositions(hi) if n>=lo}
    assert seen==expected, ('records missing or unexpected',seen^expected)
    assert presentations=={6:2,7:6,8:3,9:1}
    # Equal independence polynomials alone would not certify isomorphism.
    for (k,P),items in signatures.items():
        if len(items)==1:
            continue
        assert len(items)==2
        (rad,S),(cyc,T)=sorted(items,key=lambda z:-len(z[0]))
        assert len(cyc)==1 and rad==(2,cyc[0]//2)
        N=cyc[0]
        plus,_=group(rad)
        f=[(x//2+N//2*((x%2+x//4)%2))%N for x in range(N)]
        assert sorted(f)==list(range(N))
        for x in range(N):
            assert {f[plus[x][s]] for s in S}=={(f[x]+t)%N for t in T}
    counts=[sum(a==k for a,p in signatures) for k in range(6,10)]
    assert counts==[1,5,3,1]
    print('Digraph classes:',counts)
    print(len(seen),'rows;',totals,'total',sum(totals.values()))
