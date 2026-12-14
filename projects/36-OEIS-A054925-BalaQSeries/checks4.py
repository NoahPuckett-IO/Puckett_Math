from math import factorial, ceil
from fractions import Fraction
# A398180
N = 14
T = {}
for n in range(1, N+1):
    T[(n,1)] = 1
    for k in range(2, n+1):
        T[(n,k)] = (n-1)*sum(T.get((n-i,k-1),0) for i in range(1,n))
c=[0]
for n in range(1,N+2): c.append(n*c[-1]+1)        # A002627
b=[n*c[n]+1 for n in range(N+1)]                  # A193657
D=[1,0]
for n in range(2,N+3): D.append((n-1)*(D[-1]+D[-2]))
a255=[1,1]
for n in range(2,N): a255.append(n*a255[-1]+(n-1)*a255[-2])
H=lambda m: sum(Fraction(1,k) for k in range(1,m+1))
ok=True
for n in range(1,N+1):
    ok &= T[(n,n)]==factorial(n-1)
    ok &= sum(T[(n,k)] for k in range(1,n+1))==b[n-1]
    if n>=2: ok &= T[(n,2)]==(n-1)**2
    if n>=2: ok &= T[(n,n-1)]==factorial(n-1)*(1+H(n-2))
for n in range(0,N-3):
    ok &= sum(T[(n+3,k)]*(-1)**(n+k) for k in range(1,n+4))==a255[n]
    ok &= a255[n]==D[n+1]+D[n]
print('A398180 all five:', ok)
# A054925 / Bala identity, q-series to order M
M=400
def mul(a,b):
    out=[0]*M
    for i,x in enumerate(a):
        if x:
            for j in range(M-i): out[i+j]+=x*b[j]
    return out
S=[0]*M
for n in range(0, M):
    if 3*n>=M: break
    P=[0]*M; P[3*n]=1
    for k in range(2*n+1, M):
        f=[0]*M; f[0]=1; f[k]=-1; P=mul(P,f)
    S=[x+y for x,y in zip(S,P)]
pred=[0]*M; k=0
while ceil(k*(k+1)/4)<M:
    pred[ceil(k*(k+1)/4)] += 1 if k%4 in (0,3) else -1; k+=1
print('A054925 identity to q^%d:'%M, S==pred)
# A401496 closed forms
def a(n): return 1+sum(2**((3*(k-1))//2) for k in range(1,n))
print('A401496:', [a(n) for n in range(1,15)])
print('  8a(n-2)-4:', all(a(n)==8*a(n-2)-4 for n in range(3,40)),
      ' even/odd:', all(a(2*k)==(10*8**(k-1)+4)//7 and (10*8**(k-1)+4)%7==0 for k in range(1,20)),
      all(a(2*k+1)==(3*8**k+4)//7 and (3*8**k+4)%7==0 for k in range(1,20)))
# gf x(1-2x)(1+3x)/((1-x)(1-8x^2))
num=[0,1,1,-6]; den=[1,-1,-8,8]; g=[0]*20
for i in range(20):
    s=(num[i] if i<4 else 0)-sum(den[j]*g[i-j] for j in range(1,4) if i-j>=0); g[i]=s
print('  gf:', g[1:15]==[a(n) for n in range(1,15)])
