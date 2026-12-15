# Theorem A check: for N=4, a representation F_k(m)=4F_k(n), m>=n+k must satisfy
#   (m+1)^k/(k!(m+k)^{pi(k)}) <= L <= (D+k-1)^{2k-1} * prod_{k<p<2k} p /(2k-1)!,   D=m-n <= (4^{1/k}-1)(n+k)
# and n+k >= k/(4^{1/k}-1).  Find, for each k, the range of m where the inequality FAILS (=> no solution there).
from math import lgamma, log, isqrt
def primes(n):
    s=bytearray([1])*(n+1); s[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
P=primes(10**5)
import bisect
def pi(x): return bisect.bisect_right(P,x)
def ok(k,m):   # True if inequality allows a solution at this m (cannot exclude)
    rho=4**(1/k)
    # largest D allowed: from (m+k)/(n+k) <= rho  -> n+k >= (m+k)/rho -> D=m-n <= m+k - (m+k)/rho
    D=(m+k)*(1-1/rho)
    lhs=k*log(m+1)-lgamma(k+1)-pi(k)*log(m+k)
    rhs=(2*k-1)*log(D+k-1)+sum(log(p) for p in P if k<p<2*k)-lgamma(2*k)
    return lhs<=rhs
for k in [5,7,9,10,11,13,14,16,20,30,50,100,200,500,1000]:
    rho=4**(1/k); nmin=k/(rho-1)-k; mmin=int(nmin)+k
    # scan m upward from mmin to find first m where ok() becomes True
    m=mmin; step=1
    while not ok(k,m) and m<10**30: m=int(m*1.01)+1
    print(k,'m_min ~',mmin,' excluded up to ~',m, ' ratio m/k^3 =',round(m/k**3,3))
