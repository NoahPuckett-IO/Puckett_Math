# Fix a genuine 3-sum-free interval-union set into the piece MILP; it must be feasible.
import sys, os, json
from fractions import Fraction as Fr
ivs=json.loads(os.environ['IVS']); cuts=[0,1/3,2/3,1]
def piece_data(side):
    sg=1 if side=='P' else -1; out={}
    for k in range(3):
        r0,r1=cuts[k],cuts[k+1]; segs=[]
        for a,b in ivs:
            a,b=float(Fr(a)),float(Fr(b))
            if sg==-1: a,b=-b,-a
            lo,hi=max(a,r0),min(b,r1)
            if hi>lo+1e-12: segs.append((lo,hi))
        if segs: out[f'{side}{k}']=(min(s[0] for s in segs),max(s[1] for s in segs),sum(s[1]-s[0] for s in segs))
    return out
data={**piece_data('P'),**piece_data('N')}
src=open('piecemilp.py',encoding='utf-8').read()
fix='\nfor W in pieces:\n    d=DATA.get(W["name"])\n    if d:\n        S.Add(W["e"]==1); S.Add(W["a"]==d[0]); S.Add(W["b"]==d[1]); S.Add(W["m"]==d[2])\n    else: S.Add(W["e"]==0)\n'
src=src.replace("S.Maximize(sum(W['m'] for W in pieces))", fix+"S.Maximize(sum(W['m'] for W in pieces))")
exec(compile(src,'pm','exec'),{'DATA':data,'__name__':'x','sys':type('s',(),{'argv':['x','0,0.3333333333,0.6666666667,1','120']})})
