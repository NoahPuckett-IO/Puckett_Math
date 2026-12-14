"""Small independent witnesses and census checks. Python 3.10+."""
from pathlib import Path
from math import prod
from itertools import combinations, combinations_with_replacement, product
import re

assert __debug__
root = Path(__file__).resolve().parent


def table(rad):
    def add(x,y):
        value,place=0,1
        for m in rad:
            value+=place*((x% m+y% m)%m)
            x//=m
            y//=m
            place*=m
        return value
    R=range(prod(rad))
    return [[add(x,y) for y in R] for x in R]


def admissible(A,mode,add):
    if mode=='APfree':
        return all(add[x][z]!=add[y][y] for x,z in combinations(A,2)
                   for y in A if y!=x and y!=z)
    pairs=combinations if mode=='weak' else combinations_with_replacement
    sums=[add[x][y] for x,y in pairs(A,2)]
    return len(sums)==len(set(sums))


def additive():
    keys=set()
    for file in ['survey.txt','survey45.txt']:
        for line in (root/file).read_text().splitlines():
            a,b,label,size,raw=line.split()
            rad=int(a),int(b)
            A=set(map(int,raw.split(',')))
            G=set(range(prod(rad)))
            assert len(A)==int(size) and A<=G and (rad,label) not in keys
            keys.add((rad,label))
            add=table(rad)
            if label=='difference':
                assert all(any(add[x][g] in A for x in A) for g in G)
            elif label in ('sum','restricted'):
                assert {add[x][y] for x in A for y in A if label=='sum' or x!=y}==G
            else:
                mode=label.removesuffix('Sat')
                assert admissible(A,mode,add)
                if mode!=label:
                    assert all(not admissible(A|{x},mode,add) for x in G-A)
    assert len(keys)==54
    print('Checked',len(keys),'additive witnesses')


def schur():
    # Fix the color order by the least unused element.
    for rad in [(16,),(2,8),(4,4),(2,2,4),(2,2,2,2)]:
        add=table(rad)
        U=frozenset(range(1,16))
        valid={frozenset(A) for A in combinations(U,5)
               if all(add[x].index(0) in A for x in A)
               and all(add[x][y] not in A for x in A for y in A)}
        hits=[(A,B,U-A-B) for A in valid if 1 in A for B in valid
              if min(U-A) in B and not A&B and U-A-B in valid]
        print('K16',rad,len(hits),'partitions')


def triangle():
    def types(N,m=1):
        if N==1:
            yield ()
        for r in range(2,N+1):
            if N%r==0 and r%m==0:
                for tail in types(N//r,r):
                    yield (r,)+tail
    seen={}
    wins=set()
    for line in (root/'triangle.txt').read_text().splitlines()[1:]:
        if line.startswith('FOUND'):
            t,n,f,s=re.fullmatch(r'FOUND t=(\d+) n=(\d+) group=([0-9x]+): (.*)',line).groups()
            t,n=int(t),int(n)
            rad=tuple(map(int,f.split('x')))
            wins.add((t,n,rad))
            S=set(map(int,s.split(',')))
            add=table(rad)
            A=[{row[x] for x in S} for row in add]
            assert all(i not in A[i] and all(i in A[j] and not A[i]&A[j] for j in A[i]) for i in range(n))
            # No independent t-set, using include/exclude with a fixed pivot.
            mask=[sum(1<<j for j in A[i]) for i in range(n)]
            def has(p,r):
                if p.bit_count()<r:return False
                if r<=1:return True
                v=(p&-p).bit_length()-1
                q=p^(1<<v)
                return has(q&~mask[v],r-1) or has(q,r)
            assert not has(((1<<n)-2)&~mask[0],t-1)
        else:
            t,n,f,count,hit=line.split()
            key=int(t),int(n),tuple(map(int,f.split('x')))
            assert key not in seen
            seen[key]=int(hit)
    bounds={10:(38,44),11:(45,49),12:(48,58),13:(57,70)}
    assert set(seen)=={(k,n,r) for k,(lo,hi) in bounds.items() for n in range(lo,hi+1) for r in types(n)}
    assert {key for key in seen if seen[key]}==wins
    assert {k for k,n,r in wins}==set(bounds) and all(n==bounds[k][0] for k,n,r in wins)
    print('Checked',len(wins),'triangle-free graphs in',len(seen),'group records')


def fibers():
    for rad in [(9,),(3,3)]:
        add=table(rad)
        doubles=[add[x][x] for x in range(9)]
        caps=[A for A in combinations(range(9),4) if admissible(A,'APfree',add)]
        assert all({doubles.index(add[x][y]) for x,y in combinations(A,2)}==set(range(9))-set(A) for A in caps)
        base,extra=({1,4},{0,3,6}) if rad==(9,) else ({3,4},{0,1,2})
        for z in extra:
            assert all(doubles.index(add[x][y]) not in base|extra for x,y in combinations(base|{z},2))
        print('Midpoint-complete 4-sets',rad,len(caps))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    additive()
    schur()
    fibers()
    triangle()
