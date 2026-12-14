def port(N, bridges, t):
    occ = {p for b in bridges for p in b}
    free = [s for s in range(N) if s not in occ] + [N + 5]
    def cr(b, lo, hi):
        ins = [lo < p < hi for p in b]
        return any(ins) and not all(ins)
    for i, lo in enumerate(free):
        for hi in free[i+1:]:
            hit = [k for k, b in enumerate(bridges) if cr(b, lo, hi)]
            if hit == [t]: return (lo, hi)
    return None
