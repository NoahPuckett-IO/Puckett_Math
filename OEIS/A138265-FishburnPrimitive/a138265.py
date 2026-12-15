from fractions import Fraction
N = 30
data = [1,1,1,2,5,16,61,271,1372,7795,49093,339386,2554596,20794982,182010945,1704439030,17003262470,179956375215,2014505001189,23774009293836,295019574771083]
def mul(a, b):
    c = [0]*N
    for i, ai in enumerate(a):
        if ai:
            for j in range(N-i): c[i+j] += ai*b[j]
    return c
# y = 1/(1+x) as series
y = [(-1)**k for k in range(N)]
def pw(a, e):
    r = [1] + [0]*(N-1)
    for _ in range(e): r = mul(r, a)
    return r
# P_n = prod_{i=1..n} (1 - y^i); note 1 - y^i = O(x), so P_n = O(x^n)
G = [0]*N; G[0] = 1
Pn = [1] + [0]*(N-1)
known = [1] + [0]*(N-1)
for n in range(0, N):
    t = mul(pw(y, n+1), Pn)
    G = [g + n*u for g, u in zip(G, t)]
    if n: known = [a + b for a, b in zip(known, Pn)]
    yi = pw(y, n+1)
    Pn = mul(Pn, [(1 if k == 0 else 0) - yi[k] for k in range(N)])
print('Bala g.f. matches data:', G[:21] == data, ' known sum P_n matches:', known[:21] == data)
