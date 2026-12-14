L = [2, 1]
while len(L) < 32: L.append(L[-1] + L[-2])
def mul(p, e):
    q = p + [0] * e
    for i in range(len(p)): q[i + e] -= p[i]
    return q
A = [1]
for n in range(1, 27): A = mul(A, L[n])
b = A[:L[27]]
for n in range(2, 25):
    R = L[n] - 3
    both = [(j, b[j], b[R - j]) for j in range(0, R + 1) if b[j] and b[R - j]]
    sgn = set(b[j] * b[R - j] for j, _, _ in both)
    print(n, 'L_n-3 =', R, '#both', len(both), 'products', sgn, both[:4])
