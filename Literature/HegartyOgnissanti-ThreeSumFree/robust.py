# Robust structural MILP for Conjecture 8.8 (own-scale outers with holes).
# Every constraint below is a hand-provable inequality (see NOTES.md "Robust LP" section for the list).
# Side P (scale 1) and side N (scale s); N quantities are scaled copies, so we write constraints for a generic side
# with scale t and partner scale t'.
import sys
from ortools.linear_solver import pywraplp
S=pywraplp.Solver.CreateSolver('SCIP'); S.SetTimeLimit(int(sys.argv[1])*1000 if len(sys.argv)>1 else 600000)
BIG=10.0
s=S.NumVar(0.788,1.0,'s')
def side(name,t):
    d={}
    d['t']=t
    d['x0']=S.NumVar(0,1,name+'x0')            # inf of the low part (normalised units: actual = value)
    d['e1']=S.NumVar(0,1,name+'e1')            # left gap of outer: outer ⊆ [2t/3+e1, t]
    d['ha']=S.NumVar(0,1,name+'ha'); d['hb']=S.NumVar(0,1,name+'hb'); d['hc']=S.NumVar(0,1,name+'hc')  # holes in (2/3,3/4],(3/4,8/9],(8/9,1] (scaled)
    d['eps']=d['ha']+d['hb']+d['hc']             # total holes of outer (includes left gap e1)
    d['bot']=S.NumVar(0,1,name+'bot')          # mu(low part ∩ [x0, l]),  l=(x0+2t/3)/3
    d['lk']=S.NumVar(0,1,name+'lk')            # mu(low ∩ (l, t/3])
    d['z1']=S.NumVar(0,1,name+'z1'); d['z2']=S.NumVar(0,1,name+'z2'); d['z3']=S.NumVar(0,1,name+'z3')
    d['out']=t/3-d['eps']
    return d
P=side('P',1.0); N=side('N',s)
N['t']=s; N['out']=s/3-N['eps']
for d in (P,N):
    t=d['t']
    S.Add(d['ha']<=t/12+0*s); S.Add(d['hb']<=t*(8/9-3/4)); S.Add(d['hc']<=t/9)
    S.Add(d['e1']<=d['ha']+d['hb']+d['hc'])           # left gap counts as holes
    # holes in (2/3,3/4] include the left gap part up to 1/12
    # bottom length & MR2:  bot <= l - x0 = 2t/9 - 2x0/3 ;  bot <= (2l - x0)/4 = t/9 - x0/12
    S.Add(d['bot']<=2*t/9-2*d['x0']/3); S.Add(d['bot']<=t/9-d['x0']/12)
    S.Add(d['x0']<=t/3)
    # leak (l, t/3]: <= eps/3  (x0 + outer)/3
    S.Add(d['lk']<=d['eps']/3); S.Add(d['lk']<=t/9-d['x0']/3+0.0)
    # dilation charging (scaled): 2*Z1 ⊆ (2t/3, 8t/9], 2*Z2 ⊆ (8t/9, t], 1.5*Z2 ⊆ (2t/3,3t/4], 1.5*Z3 ⊆ (3t/4,t]
    S.Add(2*d['z1']<=d['ha']+d['hb']); S.Add(2*d['z2']<=d['hc']); S.Add(1.5*d['z2']<=d['ha']); S.Add(1.5*d['z3']<=d['hb']+d['hc'])
    S.Add(d['z1']<=t/9); S.Add(d['z2']<=t/18); S.Add(d['z3']<=t/6)
    # edge Ruzsa: z2+z3 <= 2t/9 - min(out, (out + t/3 - e1)/3)  -> two-case via binary
    w=S.BoolVar('w'+str(id(d)))
    S.Add(d['z2']+d['z3']<=2*t/9-d['out']+BIG*w); S.Add(d['z2']+d['z3']<=2*t/9-(d['out']+t/3-d['e1'])/3+BIG*(1-w))
    # the binary picks the min: enforce that the chosen branch is the smaller one
    S.Add(d['out']<=(d['out']+t/3-d['e1'])/3+BIG*w); S.Add((d['out']+t/3-d['e1'])/3<=d['out']+BIG*(1-w))
# Pi-kills: x0_P >= (1 - 2s/3 - eps)/3 ; x0_N >= (s - 2/3 - eps)/3   (eps = eps_P + eps_N)
E=P['eps']+N['eps']
S.Add(P['x0']>=(1-2*s/3-E)/3); S.Add(N['x0']>=(s-2/3-E)/3)
# cross BM (B2 type), robust:  3*bot_P(low part X1) + bot_N <= (2/3 - 3x0P - x0N)^+ + eps_P  ... with X2 escape:
# For each side define split: X1 measure a1, X2 measure a2 with a1+a2=bot.  a2 <= (x0P + lN - 1/3)/3 + eps_P (robust)
for (A_,B_,tA,tB) in ((P,N,1.0,s),(N,P,s,1.0)):
    a1=S.NumVar(0,1,''); a2=S.NumVar(0,1,'')
    S.Add(a1+a2==A_['bot'])
    lB=(B_['x0']+2*tB/3)/3
    S.Add(a2<=(A_['x0']+lB-tA/3)/3+A_['eps']+0.0)
    S.Add(a2>=0)
    # 3 a1 + bot_B <= max(0, 2tA/3 - 3x0A - x0B) + eps_A   (needs a1's set nonempty: if a1=0 the inequality may fail -> relax with binary)
    q=S.BoolVar(''); S.Add(a1<=q)
    g=S.NumVar(0,BIG,''); S.Add(g>=2*tA/3-3*A_['x0']-B_['x0'])
    # g must equal max(0, .): upper-bound it
    gb=S.BoolVar(''); S.Add(g<=2*tA/3-3*A_['x0']-B_['x0']+BIG*gb); S.Add(g<=BIG*(1-gb))
    S.Add(3*a1+B_['bot']<=g+A_['eps']+BIG*(1-q))

K=float(sys.argv[2]) if len(sys.argv)>2 else 7/9
for d in (P,N):
    t=d['t']
    tot_side=d['out']+d['bot']+d['lk']+d['z1']+d['z2']+d['z3']
    # MR3 (scaled): mu(side) <= t/2 - eps/2 - x0/4
    S.Add(tot_side<=t/2-d['eps']/2-d['x0']/4)
    # F (scaled): mu(side) <= 5t/9 - 2 x0/3   (x0 <= t/3)
    S.Add(tot_side<=5*t/9-2*d['x0']/3)
# bootstrap: inner parts lie in [-2/3,2/3]
inner=P['bot']+N['bot']+P['lk']+N['lk']+P['z1']+P['z2']+P['z3']+N['z1']+N['z2']+N['z3']
S.Add(inner<=K*2/3)

def pos(expr,nm):
    t_=S.NumVar(0,BIG,nm); b_=S.BoolVar(nm+'b'); S.Add(t_>=expr); S.Add(t_<=expr+BIG*(1-b_)); S.Add(t_<=BIG*b_); return t_
cntk=[0]
for (A_,B_) in ((P,N),(N,P)):
    tA,tB=A_['t'],B_['t']
    lA=(A_['x0']+2*tA/3)/3
    zones=[('lk',lA,tA/3,lambda: (tA/3-lA)),('z1',tA/3,4*tA/9,None),('z2',4*tA/9,tA/2,None),('z3',tA/2,2*tA/3,None)]
    for key,mlo,mhi,_ in zones:
        nz=S.BoolVar('nz'+key); S.Add(A_[key]<=nz)          # zone mass>0 => nz=1
        vals=[]
        for mm in (mlo,mhi):
            cntk[0]+=1
            u=pos((2*tB/3-mm)/3-B_['x0'],'u%d'%cntk[0]); v=pos((B_['x0']-tB/3+mm)/3,'v%d'%cntk[0])
            vals.append(u+v)
        # bot_B <= max(vals) + eps_B/3   when nz
        ch=S.BoolVar('ch'+key)
        S.Add(B_['bot']<=vals[0]+B_['eps']/3+BIG*(1-nz)+BIG*ch)
        S.Add(B_['bot']<=vals[1]+B_['eps']/3+BIG*(1-nz)+BIG*(1-ch))
# left gap e1 lives in the lowest hole band
for d in (P,N):
    t=d['t']; u=S.BoolVar('')
    S.Add(d['ha']>=d['e1']-BIG*u); S.Add(d['ha']>=t/12-BIG*(1-u))
tot=P['out']+N['out']+P['bot']+N['bot']+P['lk']+N['lk']+P['z1']+P['z2']+P['z3']+N['z1']+N['z2']+N['z3']
S.Maximize(tot)
st=S.Solve()
print('status',st,'max total',S.Objective().Value(),'bound',S.Objective().BestBound(),'7/9=',7/9)
for nm,d in (('P',P),('N',N)):
    print(nm,{k:round(v.solution_value(),4) for k,v in d.items() if hasattr(v,'solution_value')})
print('s',s.solution_value())
