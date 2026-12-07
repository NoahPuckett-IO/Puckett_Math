# Piece-based MILP relaxation for Conjecture 8.8 (valid for every measurable 3-sum-free A ⊆ [-1,1]).
# A = P ∪ (-N). Each side split into regions R (fixed), each piece W = A∩region has: measure m, inf lo, sup hi
# (signed coordinates), nonempty flag e. Extreme points lo,hi lie in cl(A) (limits of density points).
# For sets X,Y ⊆ A (pieces or points): A ∩ (X+Y)/3 = ∅ and A ∩ (3X-Y) = ∅ (up to null sets).
# Lower bounds: BM mu(X+Y) >= mu X + mu Y (pieces nonempty); Ruzsa for X=X: mu(X+X) >= min(3m, m+diam).
# Constraint for op T with hull [L,H]:  sum_W mu(W∩[L,H]) + mu(T∩[-1,1]) <= |[L,H]∩[-1,1]|,
# with mu(W∩[L,H]) >= m_W - (lo_W<L ? L-lo_W : 0) - (hi_W>H ? hi_W-H : 0)  (exact via binaries).
import sys, itertools
from ortools.linear_solver import pywraplp
cuts=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [0,1/3,2/3,1]
tl=int(sys.argv[2]) if len(sys.argv)>2 else 600
S=pywraplp.Solver.CreateSolver('SCIP'); S.SetTimeLimit(tl*1000)
INF=S.infinity(); BIG=12.0
pieces=[]   # dicts: name, sign, region (r0,r1) in absolute value, m, lo, hi (signed), e
for side,sg in (('P',1),('N',-1)):
    for k in range(len(cuts)-1):
        r0,r1=cuts[k],cuts[k+1]
        e=S.BoolVar(f'e_{side}{k}'); m=S.NumVar(0,r1-r0,f'm_{side}{k}')
        a=S.NumVar(r0,r1,f'a_{side}{k}'); b=S.NumVar(r0,r1,f'b_{side}{k}')   # absolute-value inf/sup
        S.Add(a<=b); S.Add(m<=b-a); S.Add(m<=(r1-r0)*e)
        lo= a if sg==1 else -b ; hi= b if sg==1 else -a
        pieces.append(dict(name=f'{side}{k}',sg=sg,r=(r0,r1),m=m,a=a,b=b,lo=lo,hi=hi,e=e))
s=S.NumVar(0,1,'s')
# normalization: sup P = 1 (top P piece nonempty with b=1); N ⊆ [0,s] with s<=1
topP=[p for p in pieces if p['name']==f'P{len(cuts)-2}'][0]
S.Add(topP['e']==1); S.Add(topP['b']==1)
for p in pieces:
    if p['sg']==-1: S.Add(p['b']<=s)
cnt=[0]
def maxpos(expr,name):
    # returns var t == max(0,expr) exactly
    t=S.NumVar(0,BIG,name); d=S.BoolVar(name+'d')
    S.Add(t>=expr); S.Add(t<=expr+BIG*(1-d)); S.Add(t<=BIG*d)
    return t
def add_op(L,H,meas_lb,acts,tag):
    # acts: list of nonempty-flag vars that must be 1 for the op to exist
    # RHS = |[L,H]∩[-1,1]| = min(H-L, H+1, 1-L, 2)  (upper-bound position: use R <= each)
    R=S.NumVar(0,2,tag+'R'); dl=S.BoolVar(tag+'Rd')   # R <= max(0, min(H-L,H+1,1-L,2))
    S.Add(R<=H-L+BIG*dl); S.Add(R<=H+1+BIG*dl); S.Add(R<=1-L+BIG*dl); S.Add(R<=BIG*(1-dl))
    # mu(T∩[-1,1]) >= meas_lb - max(0,-1-L) - max(0,H-1)
    o1=maxpos(-1-L,tag+'o1'); o2=maxpos(H-1,tag+'o2')
    lhs=maxpos(meas_lb-o1-o2,tag+'cl')
    for W in pieces:
        u1=maxpos(L-W['lo'],tag+W['name']+'u'); u2=maxpos(W['hi']-H,tag+W['name']+'v')
        # if W empty, m=0 and term is <=0: fine (valid lower bound of 0)
        lhs=lhs+maxpos(W['m']-u1-u2,tag+W['name']+'c')
    # enforce only if all acts are 1: lhs <= R + BIG*(#acts - sum acts)
    S.Add(lhs<=R+BIG*(len(acts)-sum(acts)))
    cnt[0]+=1
def ruzsa(mx,dx,my,dy,name,scale):
    # returns var lb with lb >= scale*max(BM, Ruzsa) where Ruzsa: if mu A<=mu B: mu(A+B) >= min(2muA+muB, muA+diamB)
    lb=S.NumVar(0,BIG,name+'lb'); S.Add(lb>=scale*(mx+my))
    o=S.BoolVar(name+'o'); z1=S.BoolVar(name+'z1'); z2=S.BoolVar(name+'z2')
    S.Add(mx<=my+BIG*(1-o)); S.Add(my<=mx+BIG*o)
    # o=1: A=X smaller: lb >= scale*min(2mx+my, mx+dy)
    S.Add(lb>=scale*(2*mx+my)-BIG*z1-BIG*(1-o)); S.Add(lb>=scale*(mx+dy)-BIG*(1-z1)-BIG*(1-o))
    S.Add(lb>=scale*(2*my+mx)-BIG*z2-BIG*o); S.Add(lb>=scale*(my+dx)-BIG*(1-z2)-BIG*o)
    return lb
points=[]
for W in pieces:
    points.append(dict(name=W['name']+'lo',x=W['lo'],e=W['e'])); points.append(dict(name=W['name']+'hi',x=W['hi'],e=W['e']))
# piece-piece ops
for X in pieces:
    for Y in pieces:
        acts=[X['e'],Y['e']]
        if X['name']<=Y['name']:
            # (X+Y)/3
            if X is Y:
                # Ruzsa: mu((X+X)/3) >= min(m, (m+diam)/3); diam = b-a
                z=S.BoolVar('rz'+X['name']); lb=S.NumVar(0,BIG,'lb'+X['name'])
                S.Add(lb<=X['m']+BIG*z); S.Add(lb<=(X['m']+X['b']-X['a'])/3+BIG*(1-z))
                # lb must be <= min(...): choose z so that lb <= the smaller; solver may pick either -> make lb<=both? no: min is the valid bound
                S.Add(lb<=X['m']); S.Add(lb<=(X['m']+X['b']-X['a'])/3)
                # and lb >= min(...) : lb >= m - BIG*z' etc
                S.Add(lb>=X['m']-BIG*(1-z)); S.Add(lb>=(X['m']+X['b']-X['a'])/3-BIG*z)
                meas=lb
            else:
                meas=ruzsa(X['m'],X['b']-X['a'],Y['m'],Y['b']-Y['a'],'R1'+X['name']+Y['name'],scale=1/3)
            add_op((X['lo']+Y['lo'])/3,(X['hi']+Y['hi'])/3,meas,acts,'T1'+X['name']+Y['name'])
        # 3X - Y  (sets 3X: measure 3m, diam 3d ; -Y: m, d)
        meas=ruzsa(3*X['m'],3*(X['b']-X['a']),Y['m'],Y['b']-Y['a'],'R2'+X['name']+Y['name'],scale=1.0)
        add_op(3*X['lo']-Y['hi'],3*X['hi']-Y['lo'],meas,acts,'T2'+X['name']+Y['name'])
# point-piece ops
for pt in points:
    for Y in pieces:
        acts=[pt['e'],Y['e']]
        add_op((pt['x']+Y['lo'])/3,(pt['x']+Y['hi'])/3,Y['m']/3,acts,'Q1'+pt['name']+Y['name'])
        add_op(3*pt['x']-Y['hi'],3*pt['x']-Y['lo'],Y['m'],acts,'Q2'+pt['name']+Y['name'])
        add_op(3*Y['lo']-pt['x'],3*Y['hi']-pt['x'],3*Y['m'],acts,'Q3'+pt['name']+Y['name'])
# dilations A∩2A=∅, A∩(3/2)A=∅ on pieces
for X in pieces:
    add_op(2*X['lo'],2*X['hi'],2*X['m'],[X['e']],'D2'+X['name'])
    add_op(1.5*X['lo'],1.5*X['hi'],1.5*X['m'],[X['e']],'D3'+X['name'])
S.Maximize(sum(W['m'] for W in pieces))
print('ops',cnt[0],'vars',S.NumVariables(),'cons',S.NumConstraints(),flush=True)
st=S.Solve()
print('status',st,'obj',S.Objective().Value(),'bound',S.Objective().BestBound(),'7/9=',7/9)
for W in pieces:
    print(W['name'],'e',round(W['e'].solution_value()),'m',round(W['m'].solution_value(),4),'[',round(W['a'].solution_value(),4),',',round(W['b'].solution_value(),4),']')
print('s',s.solution_value())
