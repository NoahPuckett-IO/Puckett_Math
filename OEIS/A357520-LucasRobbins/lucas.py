# A_n = prod_{k=1..n} (1 - x^{L_k}), L_1=1, L_2=3, L_3=4, ...  ; full product = (1-x^2) * A_inf
L = [2, 1]
while len(L) < 30: L.append(L[-1] + L[-2])
def mul(p, e):
    q = p + [0] * e
    for i in range(len(p)): q[i + e] -= p[i]
    return q
A = [1]
for n in range(1, 26):
    A = mul(A, L[n])
    print(n, 'L_n', L[n], 'deg', len(A) - 1, 'coef range', min(A), max(A))
B = A[:L[26]]
print('A_inf range on [0,L_26):', min(B), max(B))
full = mul(B, 2)[:len(B)]
print('full range', min(full), max(full))
print('A_inf first 60', B[:60])
