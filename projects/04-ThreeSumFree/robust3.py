# Robust structural MILP v2 for Conjecture 8.8.  Sides P (scale 1), N (scale s).  For each side:
#   x0 = inf of bottom, r = sup of bottom (bottom = side ∩ [x0, r], r <= l=(x0+2t/3)/3), e1 = left gap of outer,
#   holes split ha (2t/3,3t/4], hb (3t/4,8t/9], hc (8t/9,t];  pieces: bot, lk=(l,t/3], z1=(t/3,4t/9], z2=(4t/9,t/2], z3=(t/2,2t/3], out.
# Constraint families (each hand-provable; see NOTES):
#   LEN, MR2, LEAK, DIL, EDGE(Ruzsa), PI-BM (O_A - 3 bot_A avoids B-side), B2-BM (3 bot_A + bot_B avoids A-side),
#   MIDKILL, MR3, F, BOOT.
import sys
from ortools.linear_solver import pywraplp
TL=int(sys.argv[1]) if len(sys.argv)>1 else 600; K=float(sys.argv[2]) if len(sys.argv)>2 else 7/9
S=pywraplp.Solver.CreateSolver('SCIP'); S.SetTimeLimit(TL*1000); BIG=10.0
cnt=[0]
def nv(lo,hi,nm=''):
    cnt[0]+=1; return S.NumVar(lo,hi,nm or 'v%d'%cnt[0])
def bv(nm=''):
    cnt[0]+=1; return S.BoolVar(nm or 'b%d'%cnt[0])
def pos(expr):
    t_=nv(0,BIG); b_=bv(); S.Add(t_>=expr); S.Add(t_<=expr+BIG*(1-b_)); S.Add(t_<=BIG*b_); return t_
def seg_out(lo,hi,L,H):
    # exact |[lo,hi] \ [L,H]| assuming lo<=hi : = pos(min(hi,L)-lo) + pos(hi-max(lo,H))  -> use pos(L-lo) capped... approximate exactly:
    # |[lo,hi]\[L,H]| = pos( min(hi,L) - lo ) + pos( hi - max(lo,H) )
    m1=nv(-BIG,BIG); c1=bv(); S.Add(m1<=hi); S.Add(m1<=L); S.Add(m1>=hi-BIG*c1); S.Add(m1>=L-BIG*(1-c1))
    m2=nv(-BIG,BIG); c2=bv(); S.Add(m2>=lo); S.Add(m2>=H); S.Add(m2<=lo+BIG*c2); S.Add(m2<=H+BIG*(1-c2))
    return pos(m1-lo)+pos(hi-m2)

def ruz(mx,dx,my,dy):
    # lower bound var lb >= max(BM, Ruzsa) for mu(X+Y): BM mx+my; Ruzsa: if mx<=my: min(2mx+my, mx+dy) else min(2my+mx, my+dx)
    lb=nv(0,BIG); S.Add(lb>=mx+my)
    o=bv(); z1=bv(); z2=bv()
    S.Add(mx<=my+BIG*(1-o)); S.Add(my<=mx+BIG*o)
    S.Add(lb>=2*mx+my-BIG*z1-BIG*(1-o)); S.Add(lb>=mx+dy-BIG*(1-z1)-BIG*(1-o))
    S.Add(lb>=2*my+mx-BIG*z2-BIG*o); S.Add(lb>=my+dx-BIG*(1-z2)-BIG*o)
    return lb
s=nv(0.788,1.0,'s')
def side(nm,t):
    d=dict(t=t)
    for k in ('x0','r','e1','ha','hb','hc','bot','lk','z1','z2','z3'): d[k]=nv(0,1,nm+k)
    d['eps']=d['ha']+d['hb']+d['hc']; d['out']=t/3-d['eps']
    d['l']=(d['x0']+2*t/3)/3
    d['tot']=d['out']+d['bot']+d['lk']+d['z1']+d['z2']+d['z3']
    return d
P=side('P',1.0); N=side('N',s)
def pieces(D):
    t=D['t']
    return [(D['bot'],D['x0'],D['r']),(D['out'],2*t/3+D['e1'],t),(D['lk'],D['l'],t/3),(D['z1'],t/3,4*t/9),(D['z2'],4*t/9,t/2),(D['z3'],t/2,2*t/3)]

for d in (P,N):
    t=d['t']
    S.Add(d['ha']<=t/12); S.Add(d['hb']<=t*5/36); S.Add(d['hc']<=t/9)
    u=bv(); S.Add(d['ha']>=d['e1']-BIG*u); S.Add(d['ha']>=t/12-BIG*(1-u)); S.Add(d['e1']<=d['eps'])
    # LEN / MR2
    S.Add(d['x0']<=d['r']); S.Add(d['r']<=d['l']); S.Add(d['bot']<=d['r']-d['x0']); S.Add(d['bot']<=(2*d['r']-d['x0'])/4+0*t)
    # LEAK
    S.Add(d['lk']<=d['eps']/3); S.Add(d['lk']<=t/3-d['l'])
    # DIL
    S.Add(2*d['z1']<=d['ha']+d['hb']); S.Add(2*d['z2']<=d['hc']); S.Add(1.5*d['z2']<=d['ha']); S.Add(1.5*d['z3']<=d['hb']+d['hc'])
    S.Add(d['z1']<=t/9); S.Add(d['z2']<=t/18); S.Add(d['z3']<=t/6)
    # EDGE Ruzsa
    w=bv(); a=d['out']; b=(d['out']+t/3-d['e1'])/3
    S.Add(d['z2']+d['z3']<=2*t/9-a+BIG*w); S.Add(d['z2']+d['z3']<=2*t/9-b+BIG*(1-w))
    S.Add(a<=b+BIG*w); S.Add(b<=a+BIG*(1-w))
    # MR3, F (scaled)
    S.Add(d['tot']<=t/2-d['eps']/2-d['x0']/4); S.Add(d['tot']<=5*t/9-2*d['x0']/3)
for (A,B) in ((P,N),(N,P)):
    tA,tB=A['t'],B['t']
    # PI-BM: O_A - 3*bot_A ⊆ (2tA/3+e1A-3rA, tA-3x0A), measure >= outA + 3 botA (BM; bottom nonempty since x0 in closure)
    #        positive part must avoid B; B-pieces inside: botB on [x0B,rB], outB on [2tB/3+e1B, tB]
    L=2*tA/3+A['e1']-3*A['r']; H=tA-3*A['x0']
    insB=sum(pos(m-seg_out(a,b,L,H)) for (m,a,b) in pieces(B))
    # negative part of hull: length pos(-L); A has nothing in (0,x0A); A-bottom part inside mirror (0,-L): ignore (lower bound 0)
    S.Add(insB + ruz(A['out'],tA/3-A['e1'],3*A['bot'],3*(A['r']-A['x0'])) <= H-L)
    # B2-BM: 3*X1 + botB with X1 = botA ∩ [x0A, xi], xi=(tA - rB)/3 : hull [3x0A+x0B, tA]; A-out inside hull avoided
    xi=(tA-B['r'])/3
    a1=nv(0,1); a2=nv(0,1); S.Add(a1+a2==A['bot']); S.Add(a2<=pos(A['r']-xi))
    q=bv(); S.Add(a1<=q)   # if a1>0 then X1 nonempty
    Lh=3*A['x0']+B['x0']; Hh=tA
    insA=sum(pos(m-seg_out(a,b,Lh,Hh)) for (m,a,b) in pieces(A) if m is not A['bot'])
    S.Add(ruz(3*a1,3*(A['r']-A['x0']),B['bot'],B['r']-B['x0'])+insA<=Hh-Lh+BIG*(1-q))
    # MIDKILL: a point m of A in zone (lk,z1,z2,z3) kills B-bottom in ((2tB/3-m)/3,(tB-m)/3)
    zones=[('lk',A['l'],tA/3),('z1',tA/3,4*tA/9),('z2',4*tA/9,tA/2),('z3',tA/2,2*tA/3)]
    for key,mlo,mhi in zones:
        nz=bv(); S.Add(A[key]<=nz)
        vals=[]
        for mm in (mlo,mhi):
            Lw=(2*tB/3-mm)/3; Hw=(tB-mm)/3
            vals.append(seg_out(B['x0'],B['r'],Lw,Hw))
        ch=bv()
        S.Add(B['bot']<=vals[0]+B['eps']/3+BIG*(1-nz)+BIG*ch)
        S.Add(B['bot']<=vals[1]+B['eps']/3+BIG*(1-nz)+BIG*(1-ch))

def add_tr(lo,hi,meas,D):
    # image (hull [lo,hi], measure >= meas) must avoid side D (domain [0,tD]); D-pieces inside hull counted.
    tD=D['t']
    Lc=nv(-BIG,BIG); c1=bv(); S.Add(Lc>=lo); S.Add(Lc>=0); S.Add(Lc<=lo+BIG*c1); S.Add(Lc<=0+BIG*(1-c1))
    Hc=nv(-BIG,BIG); c2=bv(); S.Add(Hc<=hi); S.Add(Hc<=tD); S.Add(Hc>=hi-BIG*c2); S.Add(Hc>=tD-BIG*(1-c2))
    img_in=meas-(Lc-lo)-(hi-Hc)
    ins=sum(pos(m-seg_out(a,b,Lc,Hc)) for (m,a,b) in pieces(D))
    gap=bv()  # if Hc<Lc constraint vacuous
    S.Add(Hc-Lc>=-BIG*gap); S.Add(Hc-Lc<=BIG*(1-gap))
    S.Add(ins+img_in<=Hc-Lc+BIG*gap)
for (A,B) in ((P,N),(N,P)):
    tA,tB=A['t'],B['t']
    for p in (A['x0'],A['r']):
        add_tr(3*p+2*tB/3+B['e1'],3*p+tB,B['out'],A)          # (3p + O_B) avoids A
        # (3p + W) avoids A for every non-outer piece W of B  (x=p in A, y = 3p+w, z = -w)
        for (mW,aW,bW) in pieces(B)[2:]+[pieces(B)[0]]:
            add_tr(3*p+aW,3*p+bW,mW,A)
        add_tr(2*tA/3+A['e1']-3*p,tA-3*p,A['out'],B)          # (O_A - 3p)^+ avoids B
        add_tr((2*tB/3+B['e1']-p)/3,(tB-p)/3,B['out']/3,B)    # (O_B - p)/3 avoids B
        add_tr((p+2*tA/3+A['e1'])/3,(p+tA)/3,A['out']/3,A)    # (p + O_A)/3 avoids A

# PdR Lemma 4 (scaled): if e1 + 2*e2 <= t/3 (e2 = eps - e1) then out+lk+z1+z2+z3 <= t/3
for d in (P,N):
    t=d['t']; c=bv()   # c=1: condition holds
    e2=d['eps']-d['e1']
    S.Add(d['e1']+2*e2<=t/3+BIG*(1-c)); S.Add(d['e1']+2*e2>=t/3-BIG*c)
    S.Add(d['out']+d['lk']+d['z1']+d['z2']+d['z3']<=t/3+BIG*(1-c))

# Unconditional upper-part bound (Ruzsa on T = upper part ⊆ [l,t]): mu(T) <= max(t/2 - l/3 - eps/2, t/2 - l/4 - 3eps/4)
for d in (P,N):
    t=d['t']; up=d['out']+d['lk']+d['z1']+d['z2']+d['z3']; c=bv()
    S.Add(up<=t/2-d['l']/3-d['eps']/2+BIG*c); S.Add(up<=t/2-d['l']/4-3*d['eps']/4+BIG*(1-c))

# Generic signed point-piece family: for a point sp in cl(A) (signed) and a piece W (signed [wl,wh], measure m):
#   (sp+W)/3, 3sp-W, 3W-sp avoid A.  Images may straddle 0: P pieces are counted on the positive side, N pieces
#   (signed [-b,-a]) on the negative side.  Domain of A is [-s,1].
def signed_pieces():
    out=[]
    for (m,a,b) in pieces(P): out.append((m,a,b))
    for (m,a,b) in pieces(N): out.append((m,-b,-a))
    return out
def add_signed(lo,hi,meas):
    Lc=nv(-BIG,BIG); c1=bv(); S.Add(Lc>=lo); S.Add(Lc>=-s); S.Add(Lc<=lo+BIG*c1); S.Add(Lc<=-s+BIG*(1-c1))
    Hc=nv(-BIG,BIG); c2=bv(); S.Add(Hc<=hi); S.Add(Hc<=1); S.Add(Hc>=hi-BIG*c2); S.Add(Hc>=1-BIG*(1-c2))
    img_in=meas-(Lc-lo)-(hi-Hc)
    ins=sum(pos(m-seg_out(a,b,Lc,Hc)) for (m,a,b) in signed_pieces())
    gap=bv(); S.Add(Hc-Lc>=-BIG*gap); S.Add(Hc-Lc<=BIG*(1-gap))
    S.Add(ins+img_in<=Hc-Lc+BIG*gap)
for sp in (P['x0'], -N['x0']):
    for (m,wl,wh) in signed_pieces():
        add_signed((sp+wl)/3,(sp+wh)/3,m/3)
        add_signed(3*sp-wh,3*sp-wl,m)
        add_signed(3*wl-sp,3*wh-sp,3*m)
# BOOT
inner=sum(d[k] for d in (P,N) for k in ('bot','lk','z1','z2','z3'))
S.Add(inner<=K*2/3)
# BOOT2 (multiscale windows): W = A cap [-v,u] is 3-sum-free with sup(W cap P) <= u, sup(-W cap N) <= v, hence
#   mu(W) <= K*max(u,v)  (K = kappa*, bootstrap)   and each side of W obeys scaled MR3 (<= u/2 - x0/4) and PdR.
def emax(e1,e2):
    m=nv(-BIG,BIG); z=bv(); S.Add(m>=e1); S.Add(m>=e2); S.Add(m<=e1+BIG*z); S.Add(m<=e2+BIG*(1-z)); return m
def windows(D):
    t=D['t']; ks=['bot','lk','z1','z2','z3']
    ws=[(D['r'],['bot']),(t/3,['bot','lk']),(4*t/9,['bot','lk','z1']),(t/2,['bot','lk','z1','z2']),(2*t/3,ks)]
    return [(u,sum(D[k] for k in kk)) for (u,kk) in ws]
for D in (P,N):
    for (u,m) in windows(D):
        S.Add(m<=u/2-D['x0']/4)
        S.Add(m<=0.43503*u)
for (u,mP) in windows(P)+[(1.0,None)]:
    for (v,mN) in windows(N)+[(s,None)]:
        if mP is None and mN is None: continue
        S.Add((P['tot'] if mP is None else mP)+(N['tot'] if mN is None else mN)<=K*emax(u,v))

import os, json as _json
if os.environ.get('FIXFILE'):
    _fx=_json.load(open(os.environ['FIXFILE']))
    S.Add(s==_fx['s'])
    for nm,d in (('P',P),('N',N)):
        for k in ('x0','r','e1','ha','hb','hc','bot','lk','z1','z2','z3'):
            S.Add(d[k]>=_fx[nm+k]-1e-7); S.Add(d[k]<=_fx[nm+k]+1e-7)
# regime split: AR="alo,ahi" bounds x0_P, BR="blo,bhi" bounds x0_N/s (each cell solved separately)
if os.environ.get('AR'):
    lo_,hi_=map(float,os.environ['AR'].split(',')); S.Add(P['x0']>=lo_); S.Add(P['x0']<=hi_)
if os.environ.get('BR'):
    lo_,hi_=map(float,os.environ['BR'].split(',')); S.Add(N['x0']>=lo_*s); S.Add(N['x0']<=hi_*s)
S.Maximize(P['tot']+N['tot'])
st=S.Solve()
print('status',st,'max',S.Objective().Value(),'bound',S.Objective().BestBound(),'7/9',7/9)
for nm,d in (('P',P),('N',N)):
    print(nm,{k:round(d[k].solution_value(),4) for k in ('x0','r','e1','ha','hb','hc','bot','lk','z1','z2','z3')},'out',round(d['t'].solution_value()/3 if hasattr(d['t'],'solution_value') else 1/3,4))
print('s',s.solution_value())
