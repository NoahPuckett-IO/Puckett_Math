# Verify sum_{n>=1} q^{3n} prod_{k>=2n}(1-q^k) = sum_{m>=2} eps_m q^{floor((m^2+m+8)/4)}, eps_m=+1 iff m%4 in (1,2)
N = 500
S = [0] * (N + 1)
n = 1
while 3 * n <= N:
    P = [0] * (N + 1); P[3 * n] = 1
    k = 2 * n
    while k <= N:
        for i in range(N, k - 1, -1): P[i] -= P[i - k]
        k += 1
    S = [a + b for a, b in zip(S, P)]
    n += 1
R = [0] * (N + 1)
m = 2
while (m * m + m + 8) // 4 <= N:
    R[(m * m + m + 8) // 4] += 1 if m % 4 in (1, 2) else -1
    m += 1
print('identity holds to q^%d:' % N, S == R)
