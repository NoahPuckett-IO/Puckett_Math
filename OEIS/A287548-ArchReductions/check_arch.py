"""Reproduce the small ballot coefficients and check by direct reduction."""
from math import comb


def counts(r):
    out = [0]*(r+1)

    def visit(i, stack, labels):
        if i == 2*r:
            out[len(stack)//2] += 1
            return
        v = min(i, 2*r-1-i)
        visit(i+1, stack+[v], labels)
        if stack:
            a, b = labels[v], labels[stack[-1]]
            if a != b:
                visit(i+1, stack[:-1], [a if t == b else t for t in labels])

    visit(0, [], list(range(r)))
    return out


def arches(n):
    if n == 0:
        yield ""
    for i in range(n):
        for a in arches(i):
            for b in arches(n-1-i):
                yield "("+a+")"+b


def survives(word, r):
    for _ in range(r):
        depth = 0
        cuts = [0]
        for i, c in enumerate(word):
            depth += 1 if c == "(" else -1
            if not depth:
                cuts.append(i+1)
        if len(cuts) < 3:
            return False
        a = word[1:cuts[1]-1]
        b = word[cuts[1]:cuts[-2]]
        c = word[cuts[-2]+1:-1]
        word = a+"("+b+")"+c
    return True


def catalan(n):
    return comb(2*n, n)//(n+1)


for r in range(6):
    row = counts(r)
    coeff = [0]*(r+1)
    for j, weight in enumerate(row):
        for h in range(j+1):
            coeff[r-j+h] += weight*(-1)**h*comb(2*j-h, h)
    print(r, row, coeff)
    for n in range(r+1, 10):
        assert sum(survives(w, r) for w in arches(n)) == sum(
            c*catalan(n-i) for i, c in enumerate(coeff))
