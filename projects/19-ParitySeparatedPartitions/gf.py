# q_ed^ou(n) (BW convention): no part 1; even parts distinct and all smaller than every odd part; odd parts unrestricted (>=3).
# GF = 1/(q^3;q^2)_inf + sum_{j>=1} q^{2j} (-q^2;q^2)_{j-1} / (q^{2j+1};q^2)_inf
import sys
N=int(sys.argv[1])
def mul_inv_odd_from(a,N):  # 1/prod_{odd k>=a} (1-q^k) as list
    c=[0]*(N+1); c[0]=1
    for k in range(a,N+1,2):
        for i in range(k,N+1): c[i]+=c[i-k]
    return c
# p(n)
p=[0]*(N+1); p[0]=1
for k in range(1,N+1):
    for i in range(k,N+1): p[i]+=p[i-k]
# q_ed^ou via j-sum: maintain D_j = (-q^2;q^2)_{j-1} and O_j = 1/(q^{2j+1};q^2)_inf
q=mul_inv_odd_from(3,N)[:]   # j=0 term
D=[0]*(N+1); D[0]=1          # (-q^2;q^2)_{0}=1
O=mul_inv_odd_from(3,N)      # 1/(q^3;q^2) ; for j>=1 need 1/(q^{2j+1};q^2) = O_prev * (1-q^{2j-1})
for j in range(1,N//2+1):
    # O_j = O_{j-1}*(1-q^{2j-1}) except O_1 = 1/(q^3;q^2)
    if j>=2:
        k=2*j-1
        for i in range(N,k-1,-1): O[i]-=O[i-k]
    # term q^{2j} * D * O
    sh=2*j
    DO=[0]*(N+1-sh)
    for i,dv in enumerate(D[:N+1-sh]):
        if dv:
            for t in range(0,N+1-sh-i): DO[i+t]+=dv*O[t]
    for i in range(N+1-sh): q[i+sh]+=DO[i]
    # D_{j+1} = D_j * (1+q^{2j})
    k=2*j
    for i in range(N,k-1,-1): D[i]+=D[i-k]
import math
print('n q_ed^ou p(n/2) ratio')
for n in list(range(6,41,2))+[100,200,400,800,1200,1600,2000]:
    if n<=N: print(n,q[n],p[n//2],round(q[n]/p[n//2],5))
