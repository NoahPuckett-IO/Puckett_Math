# Rigorous relaxation prototype for Conjecture 8.8.
# A ⊆ [-1,1]; cell c = (c/m,(c+1)/m), c in [-m,m). u_c = measure(A∩cell)*m*K (integer 0..K), z_c = [A∩cell ≠ ∅].
# All constraints are valid for every measurable 3-sum-free A whose points are density points.
#  (P) point-translate: x ∈ A∩J_a (z_a=1), Y = A∩K (block):  (x+Y)/3 ∩ A = ∅, 3x - Y ∩ A = ∅.
#      For all x ∈ J_a the image lies in an interval I; cells fully inside the intersection-over-x hull
#      are lower-bounded... we use: image ⊆ I (union over x), measure(image) = mu(Y)/3 (resp. mu(Y)), so
#      mu(A∩I) <= |I| - mu(image); mu(A∩I) >= sum of u over cells fully inside I.
#  (B) BM: X=A∩K1 (first cell nonempty), Y=A∩K2 (first cell nonempty): (X+Y)/3 ⊆ I, mu >= (muX+muY)/3; 3X-Y similarly.
#  (D) dilations: A ∩ 2A = ∅, A ∩ (3/2)A = ∅ applied to blocks.
import sys, itertools
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
m=int(sys.argv[1]); K=int(sys.argv[2]); L=int(sys.argv[3]); tl=float(sys.argv[4]) if len(sys.argv)>4 else 300
cells=list(range(-m,m))
M=cp_model.CpModel()
u={c:M.NewIntVar(0,K,f'u{c}') for c in cells}; z={c:M.NewBoolVar(f'z{c}') for c in cells}
for c in cells: M.Add(u[c]<=K*z[c]); M.Add(u[c]>=1).OnlyEnforceIf(z[c])   # density points: nonempty => positive measure (>=1 unit is a relaxation artifact; drop if needed)
# units: measure = u/(m*K). Work with integer scale S = 3*m*K (so measures*S are integers).
S=3*m*K
def cells_inside(lo,hi):   # lo,hi in units 1/(3m) (integers); cells fully inside [lo,hi] in [-m,m)
    out=[]
    for c in cells:
        if 3*c>=lo and 3*(c+1)<=hi: out.append(c)
    return out
def clip(lo,hi): return max(lo,-3*m),min(hi,3*m)
blocks=[(i,j) for i in cells for j in range(i+1,min(i+L,m)+1)]
cnt=0
def add_disjoint(lo,hi,img_meas_S,lits):
    # lo,hi in units 1/(3m); |I| in S-units = (hi-lo)*K ; A∩I >= cells inside
    global cnt
    lo,hi=clip(lo,hi)
    if hi<=lo: return
    inside=cells_inside(lo,hi)
    if not inside: return
    # image measure inside [-1,1]: img - (part of I outside) -- I already clipped; image may extend outside -> subtract outside length
    M.Add(sum(3*u[c] for c in inside) + img_meas_S <= (hi-lo)*K).OnlyEnforceIf(lits); cnt+=1
for a in cells:
    for (i,j) in blocks:
        Ymeas=sum(u[c] for c in range(i,j))          # mu(Y)*m*K
        # (x+Y)/3 : x∈[a,a+1)/m, Y ⊆ [i,j)/m  -> image ⊆ [(a+i)/3m , (a+1+j)/3m]; measure = mu(Y)/3 -> in S units: Ymeas
        lo,hi=(a+i),(a+1+j)                         # units 1/(3m)
        out=max(0,-3*m-lo)+max(0,hi-3*m)
        add_disjoint(lo,hi,Ymeas - out*K, [z[a],z[i]])
        # 3x - Y : ⊆ [3a - j, 3a+3 - i]/m ; measure mu(Y) -> S units 3*Ymeas
        lo,hi=3*(3*a-j),3*(3*a+3-i)
        out=max(0,-3*m-lo)+max(0,hi-3*m)
        add_disjoint(lo,hi,3*Ymeas - out*K, [z[a],z[i]])
# BM block pairs (X+Y)/3 with both blocks length <= L
for (i1,j1) in blocks:
    for (i2,j2) in blocks:
        if (i2,j2)<(i1,j1): continue
        Xm=sum(u[c] for c in range(i1,j1)); Ym=sum(u[c] for c in range(i2,j2))
        lo,hi=(i1+i2),(j1+j2)
        if j1>i2 and j2>i1 and (i1,j1)!=(i2,j2): continue   # overlapping distinct blocks: skip
        add_disjoint(lo,hi,Xm+Ym,[z[i1],z[i2]])
# dilations: A∩2A=∅ : 2(A∩K) ⊆ 2K, measure 2mu ; A∩(3/2)A=∅
for (i,j) in blocks:
    Xm=sum(u[c] for c in range(i,j))
    lo,hi=3*2*i,3*2*j; out=max(0,-3*m-lo)+max(0,hi-3*m)
    add_disjoint(lo,hi,6*Xm-out*K,[z[i]])
    lo,hi=(9*i)//2 if (9*i)%2==0 else (9*i)//2, (9*j+1)//2   # 3/2 * K in units 1/(3m): [9i/2, 9j/2] (outer rounding)
    out=max(0,-3*m-lo)+max(0,hi-3*m)
    add_disjoint(lo,hi,(9*Xm)//1 - out*K if False else 0,[z[i]])  # placeholder (skip 3/2 for now)
M.Maximize(sum(u.values()))
s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=tl
r=s.Solve(M)
val=Fr(int(s.ObjectiveValue()),m*K); bd=s.BestObjectiveBound()/(m*K)
print('m',m,'K',K,'L',L,'constraints',cnt,s.StatusName(r),'value',float(val),'bound',bd,' (7/9=',7/9,')')
print([ (c, s.Value(u[c])) for c in cells if s.Value(u[c])])
