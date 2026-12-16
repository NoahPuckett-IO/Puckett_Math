"""Small direct falsification tests and an integer reconstruction of the printed table."""
from itertools import combinations, product
from pathlib import Path
from subprocess import check_output
from sys import executable


base = Path(__file__).resolve().parent

def triples():
    for h in range(1, 13):
        c = (h+1)**2//2+1
        vals = [(c-h-1)*x+(c-h)*y+c*z
                for x,y,z in product(range(-h,h+1), repeat=3)
                if abs(x)+abs(y)+abs(z)==h]
        assert len(vals)==4*h*h+2
        assert len(set(v%(2*h*c+1) for v in vals))==len(vals)
        assert len(set(v%(2*h*c) for v in vals))<len(vals)

def disjoint():
    for n in range(1, 19):
        p = next((d for d in range(3,n+1,4) if n%d==0), None)
        size = n*(p+1)//(4*p) if p else n//4
        def valid(m):
            return {A for A in combinations(range(1,n),m)
                    if all((x+y)%n and (x+y)%n not in A for x in A for y in A)}
        assert not valid(size+1)
        best = valid(size)
        assert best
        if p:
            k=p//4
            assert best=={tuple(x for x in range(n) if k+1<=a*x%p<=2*k+1)
                          for a in range(1,p)}

def signed():
    for k in range(1,7):
        n=2*k
        for h in range(1,n,2):
            if h<k-1:
                continue
            size=n-1 if h==1 else max(h,k)
            def zero(A):
                totals={0}
                for x in A:
                    totals={(t+s*x)%n for t in totals for s in (-1,1)}
                return 0 in totals
            bad={A for A in combinations(range(n),h) if zero(A)}
            def avoids(A):
                return all(B not in bad for B in combinations(A,h))
            assert any(avoids(A) for A in combinations(range(n),size))
            assert not any(avoids(A) for A in combinations(range(n),size+1))

def table():
    rows={}
    for line in (base/'SignedSumsetDisagreement.md').read_text(encoding='utf8').splitlines():
        if not line.startswith('| ') or '/' not in line or not line[2].isdigit():
            continue
        _,pair,labels,lengths,_=line.split('|')
        p,q=map(int,pair.split(','))
        for h,value in zip(labels.split(','),lengths.split(','),strict=True):
            h=int(h.replace(chr(8722),'-'))
            M=p**(abs(h)+1)*q*q
            intervals=[]
            for i in range(1,abs(h)+1):
                T=p**i
                low=0 if i==abs(h) else 2*M//T
                high=min(M,2*p*M//T)
                for j in range(i+1):
                    for d in (p**j,p**j*q):
                        S=q*q if d%q or i==h else min(q*q,p*T)
                        unit=M//d
                        for left in range(unit,high,2*unit):
                            a=max(low,left+M//S)
                            b=min(high,left+unit)
                            if a<b:
                                intervals.append((a,b))
            end=total=0
            for a,b in sorted(intervals):
                total+=max(0,b-max(end,a))
                end=max(end,b)
            assert 2*total>M and value.strip()==f'{total}/{M}'
            rows[p,q,h]=value.strip()
    out=check_output([executable,str(base/'check_intervals.py')],text=True)
    assert len(rows)==len(out.splitlines())==28
    for line in out.splitlines():
        p,q,h,value=line.split()
        assert rows[int(p),int(q),int(h)]==value

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for test in triples,disjoint,signed,table:
        test()
        print(test.__name__, 'passed')
