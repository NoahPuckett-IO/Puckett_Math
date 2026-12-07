from mpmath import mp, mpf, sqrt, exp, pi
mp.dps=40
C=4/sqrt(pi)*exp(-mpf(1)/2)
def core(N): return (sqrt(N/2)+mpf(1)/2+1/(4*sqrt(2*N)))*exp(1/sqrt(2*N))
def F_even(N): return C*sqrt(N)*core(N)/(N-1)          # n=2m, N=n+1
def F_odd(N):  return C*core(N)*exp(1/N)/sqrt(N)        # n=2m+1, N=n+1
print('limit',C/sqrt(2))
for n in [1000,1500,1800,1900,2000,2100,2500,3000]:
    N=mpf(n+1); f=F_even(N) if n%2==0 else F_odd(N)
    print(n, mp.nstr(f,8))
# monotonic decrease check on a grid (both are decreasing for large N); find first n where both <1 from then on
last_bad=0
for n in range(400,20001):
    N=mpf(n+1); f=F_even(N) if n%2==0 else F_odd(N)
    if f>=1: last_bad=n
print('last n with bound >= 1:', last_bad)
