# a_r(n) = coefficients of T_{2r}(q)/(q;q)_inf, T_{2r} = sum_k (-1)^k (6k+1)^{2r} q^{k(3k+1)/2}. gcd over n>=1.
from math import gcd
N = 400
p = [0] * (N + 1); p[0] = 1                     # partition numbers via Euler pentagonal recurrence
for n in range(1, N + 1):
    s, k = 0, 1
    while True:
        g1, g2 = k * (3 * k - 1) // 2, k * (3 * k + 1) // 2
        if g1 > n: break
        sg = 1 if k % 2 else -1
        s += sg * p[n - g1]
        if g2 <= n: s += sg * p[n - g2]
        k += 1
    p[n] = s
for r in range(1, 9):
    T = [0] * (N + 1)
    for k in range(-40, 41):
        e = k * (3 * k + 1) // 2
        if 0 <= e <= N: T[e] += (1 if k % 2 == 0 else -1) * (6 * k + 1) ** (2 * r)
    a = [sum(T[j] * p[n - j] for j in range(n + 1)) for n in range(N + 1)]
    G = 0
    for v in a[1:]: G = gcd(G, v)
    v2 = (r & -r).bit_length() - 1; v3 = 0; rr = r
    while rr % 3 == 0: rr //= 3; v3 += 1
    print('T_%d' % (2 * r), 'a(0..4)=', a[:5], 'gcd n>=1:', G, ' predicted 24*2^v2(r)*3^v3(r) =', 24 * 2 ** v2 * 3 ** v3)
