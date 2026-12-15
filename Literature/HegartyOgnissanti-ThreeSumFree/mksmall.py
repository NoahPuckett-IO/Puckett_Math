# genuine grid sets with small elements (for validating robust families in the small-a regime)
import sys, json
from explore import build, solve
m=int(sys.argv[1]); out=[]
for ka,kb in [tuple(map(int,x.split(","))) for x in sys.argv[2:]]:
    M,X=build(m)
    M.Add(X[m-1]==1)                                  # sup P = 1
    M.Add(X[ka]==1); M.Add(X[-kb-1]==1)               # P has cell (ka/m,..), N has cell (kb/m,..)
    r=solve(M,X,m,tl=60)
    if r: print(ka,kb,r[0],r[1],r[2],flush=True); out.append(r[2])
json.dump(out,open('vsets3.json','w'))
