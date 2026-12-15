from mpmath import mp, mpf, binomial, pi, log
mp.dps = 40
N = 3000
c = [binomial(3*k, k)**2 for k in range(N + 1)]
# cube root of power series: g^3 = f, g0 = 1;  use g' * 3 f = g f'  recurrence
g = [mpf(0)] * (N + 1); g[0] = mpf(1)
f = [mpf(x) for x in c]
for n in range(1, N + 1):
    # 3 f g' = f' g  ->  sum_{j} 3 f_{n-j} j g_j = sum_j (n-j) f_{n-j} g_j  (coefficient of x^{n-1})
    s = 0
    for j in range(0, n):
        s += ((n - j) - 3 * j) * f[n - j] * g[j]
    g[n] = s / (3 * n * f[0])
exact = [int(round(float(x))) for x in g[:12]]
print('first terms', exact)
for n in (100, 300, 1000, 3000):
    pred = mpf(3)**(6*n - mpf(2)/3) / (pi**(mpf(1)/3) * n * mpf(2)**(4*n + mpf(2)/3) * log(n)**(mpf(2)/3))
    print(n, float(g[n] / pred))
