exec(open('checks5.py').read().split('# ---- partitions helpers')[0])
data = [1,2,3,4,6,8,10,14,18,22,29,36,44,56,68,82,101,122,146,176,210,248,296,350,410,484,566,660,772,896]
om = [0]*N; P = poly({0: 1})
for n in range(0, 10):
    P = mul(P, poly({0: 1, 2*n+1: -1}))
    om = add(om, mul(poly({2*n*(n+1): 1}), mul(inv(P), inv(P))))
print('omega def matches data:', om[:30] == data)
W = [0]*N; P = poly({0: 1})
for n in range(0, N):
    P = mul(P, poly({0: 1, 2*n+1: -1}))
    W = add(W, mul(poly({n: 1}), inv(P)))
print('sum q^n/(q;q^2)_{n+1} = omega:', W == om)
B = poly({0: 1}); P = poly({0: 1})
for n in range(0, N//3 + 1):
    P = mul(P, poly({0: 1, 2*n+1: -1}))
    B = add(B, mul(poly({3*n+1: 1}), inv(P)))
B = mul(B, inv(poly({0: 1, 1: -1})))
print('Bala g.f. = omega:', B == om)
