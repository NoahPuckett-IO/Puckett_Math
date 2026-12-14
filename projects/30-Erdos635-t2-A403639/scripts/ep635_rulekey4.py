import sys, math
src = open('ep635_rulekey.py').read()
head = src.split("n = int(sys.argv[1])")[0]
exec(head)
n = int(sys.argv[1])
def nbrs(x): return [o for o in range(1, n + 1, 2) if adj(x, o)]
NBc = {x: nbrs(x) for x in range(2, n + 1, 2)}
K = {
 'reach,x': lambda x: (max(NBc[x]), x),
 'reach,-x': lambda x: (max(NBc[x]), -x),
 'minnb,x': lambda x: (min(NBc[x]), x),
 'minnb,-x': lambda x: (min(NBc[x]), -x),
 '-reach,x': lambda x: (-max(NBc[x]), x),
 'reach-x': lambda x: (max(NBc[x]) - x, x),
 'x-minnb': lambda x: (x - min(NBc[x]), x),
}
for k in sys.argv[2:]:
    b = run(n, K[k]); print(n, k, 'OK' if not b else 'FAIL ' + str(b), flush=True)
