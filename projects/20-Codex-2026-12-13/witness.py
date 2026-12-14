"""Self-contained witness for k(9,3) >= 61. No files or packages required."""

N = 60
S = {2, 3, 21, 22, 35, 36, 54, 55}


def check(steps):
    vertices = range(N)
    arcs = {(x, (x+s) % N) for x in vertices for s in steps}
    assert len(arcs) == N*len(steps)
    assert all((y,x) not in arcs for x,y in arcs)
    for x,y in arcs:
        for z in vertices:
            assert (y,z) not in arcs or (x,z) not in arcs

    # Count cliques in the graph of nonadjacency. Translating a chosen member
    # to zero reduces the enumeration. Every j-set has j choices of member.
    non = [{y for y in vertices if y != x and (x,y) not in arcs
            and (y,x) not in arcs} for x in vertices]
    counts = [0]*(N+1)
    def visit(available, size):
        counts[size] += 1
        while available:
            x = available.pop()
            visit(available & non[x],size+1)
    visit(non[0].copy(),1)
    assert all(c*N % j == 0 for j,c in enumerate(counts) if j)
    return [1]+[c*N//j for j,c in enumerate(counts) if c]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    expected = [1,60,1290,13040,68595,195300,298990,229020,68730]
    assert check(S) == expected
    assert len(check(S-{2})) > 9
    for extra in [58,4]:
        try:
            check(S|{extra})
        except AssertionError:
            continue
        raise AssertionError('Mutation should have failed')
    print('Passed. Independence polynomial coefficients:',expected)
