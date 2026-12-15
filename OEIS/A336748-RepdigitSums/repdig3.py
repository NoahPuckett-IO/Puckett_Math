exec(open('repdig2.py').read().split('bad = 0')[0])
A = [0, 1, 10, 21, 320, 2219, 32218, 332217, 3332216]
for n in (6, 7, 8):
    fails = []
    for N in range(A[n-1], A[n]):
        c = construct(N, 1)
        if c > n - 1:
            fails.append(N)
    print('n', n, 'N in [a(n-1), a(n)) where least-C fails:', len(fails), fails[:12])
    two = [N for N in fails if construct(N, 2) > n - 1]
    print('    still failing with 2 Cs:', len(two), two[:12])
