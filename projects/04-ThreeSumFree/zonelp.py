# Parametric zone LP for Conjecture 8.8.  Parameters a=inf P, b=inf N, s=sup N (sup P=1).
# Signed picture: P on (0,1], -N on [-s,0). Nothing in (-b,a).  Points a,1,-b,-s lie in cl(A).
# Valid constraints (A ∩ T = ∅ ⇒ sum of zone measures fully inside hull(T) + mu(T ∩ [-1,1]) <= |hull ∩ [-1,1]|):
#   point ops  T=(p+Z)/3 [mu=muZ/3], 3p-Z [muZ], 3Z-p [3muZ]   (p ∈ {a,1,-b,-s}, Z any block)
#   dilations  T=2Z [2muZ], (3/2)Z [1.5muZ]
#   BM on anchored blocks X,Y (nonempty since anchored at a point of cl A): (X+Y)/3 [(muX+muY)/3], 3X-Y [3muX+muY]
import sys, itertools
from fractions import Fraction as Fr
from ortools.linear_solver import pywraplp
def solve(a,b,s,level=1,verbose=False):
    a,b,s=Fr(a),Fr(b),Fr(s)
    pts=[a,Fr(1),-b,-s]
    base=set(pts)|{Fr(0),Fr(2,3),-Fr(2,3)*s}
    B=set(base)
    for _ in range(level):
        new=set()
        for p in pts:
            for q in B:
                for v in ((p+q)/3,3*p-q,3*q-p):
                    new.add(v)
        for q in list(B):
            for v in (2*q,q/2,Fr(3,2)*q,Fr(2,3)*q): new.add(v)
        B|=new
    B={x for x in B if -s<=x<=1}
    B|={Fr(0)}
    bps=sorted(B)
    zones=[(bps[i],bps[i+1]) for i in range(len(bps)-1) if not (bps[i]>=-b and bps[i+1]<=a)]
    # region constraints: nothing in (-b,a) handled by omission
    S=pywraplp.Solver.CreateSolver('GLOP')
    v=[S.NumVar(0,float(z[1]-z[0]),'') for z in zones]
    n=len(zones)
    def inside(lo,hi):
        return [i for i,(x,y) in enumerate(zones) if x>=lo and y<=hi]
    def blk_meas(i,j): return sum(v[k] for k in range(i,j))
    def add(lo,hi,meas_expr,coef,blk_hull_out=0):
        # T has hull [lo,hi], measure >= coef*meas_expr (linear); mu(T∩[-1,1]) >= coef*meas - |hull\[-1,1]|
        L,H=max(lo,Fr(-1)),min(hi,Fr(1))
        if H<=L: return 0
        out=(L-lo)+(hi-H)
        ins=inside(L,H)
        if not ins and True:
            S.Add(coef*meas_expr - float(out) <= float(H-L)); return 1
        S.Add(sum(v[k] for k in ins) + coef*meas_expr - float(out) <= float(H-L)); return 1
    cnt=0
    # blocks = consecutive zone ranges [i,j)
    blocks=[(i,j) for i in range(n) for j in range(i+1,n+1) if zones[j-1][1]-zones[i][0]<=Fr(2,3)+0*a]
    for (i,j) in blocks:
        lo,hi=zones[i][0],zones[j-1][1]; m=blk_meas(i,j)
        for p in pts:
            cnt+=add((p+lo)/3,(p+hi)/3,m,1/3)
            cnt+=add(3*p-hi,3*p-lo,m,1.0)
            cnt+=add(3*lo-p,3*hi-p,m,3.0)
        cnt+=add(2*lo,2*hi,m,2.0) if lo>=0 or hi<=0 else 0
        cnt+=add(Fr(3,2)*lo,Fr(3,2)*hi,m,1.5) if lo>=0 or hi<=0 else 0
    # anchored blocks: start or end at an anchor point
    idx={z[0]:i for i,z in enumerate(zones)}; idx_end={z[1]:i for i,z in enumerate(zones)}
    anch=[]
    for (i,j) in blocks:
        lo,hi=zones[i][0],zones[j-1][1]
        if lo in pts or hi in pts: anch.append((i,j))
    for (i1,j1),(i2,j2) in itertools.product(anch,anch):
        lo1,hi1=zones[i1][0],zones[j1-1][1]; lo2,hi2=zones[i2][0],zones[j2-1][1]
        m1,m2=blk_meas(i1,j1),blk_meas(i2,j2)
        if (i1,j1)<=(i2,j2):
            L,H=(lo1+lo2)/3,(hi1+hi2)/3; Lc,Hc=max(L,Fr(-1)),min(H,Fr(1))
            if Hc>Lc:
                ins=inside(Lc,Hc); S.Add(sum(v[k] for k in ins)+(m1+m2)/3 - float((Lc-L)+(H-Hc))<=float(Hc-Lc)); cnt+=1
        L,H=3*lo1-hi2,3*hi1-lo2; Lc,Hc=max(L,Fr(-1)),min(H,Fr(1))
        if Hc>Lc:
            ins=inside(Lc,Hc); S.Add(sum(v[k] for k in ins)+3*m1+m2 - float((Lc-L)+(H-Hc))<=float(Hc-Lc)); cnt+=1
    # self-anchored constraints: w = inf (or sup) of A∩I is a point of cl(A); A∩T_w(A∩J)=∅.
    def ovl(L,H,x,y): return max(Fr(0),min(H,y)-max(L,x))
    ops=[(lambda w,lo,hi:((w+lo)/3,(w+hi)/3),Fr(1,3)),(lambda w,lo,hi:(3*w-hi,3*w-lo),Fr(1)),(lambda w,lo,hi:(3*lo-w,3*hi-w),Fr(3))]
    Iblocks=[(i,j) for (i,j) in blocks if zones[j-1][1]-zones[i][0]<=Fr(1,2)]
    Jblocks=[(i,j) for (i,j) in blocks if zones[j-1][1]-zones[i][0]>=Fr(1,27)]
    for (i,j) in Iblocks:
        c,d=zones[i][0],zones[j-1][1]; mI=blk_meas(i,j)
        for (k,l) in Jblocks:
            lo,hi=zones[k][0],zones[l-1][1]; mJ=blk_meas(k,l)
            for f,coef in ops:
                for anchor in ('inf','sup'):
                    # candidate w values: endpoints and kinks
                    cands={c,d}
                    # kinks: L(w) or H(w) equals w, c or d  -- solve linear eqs by sampling slopes
                    for target in (c,d,None):
                        for side in (0,1):
                            # L(w)=alpha*w+beta ; find w with L(w)=target or L(w)=w
                            w0,w1=Fr(0),Fr(1)
                            L0=f(w0,lo,hi)[side]; L1=f(w1,lo,hi)[side]; al=L1-L0; be=L0
                            if target is None:
                                if al!=1:
                                    w=be/(1-al)
                                    if c<=w<=d: cands.add(w)
                            else:
                                if al!=0:
                                    w=(target-be)/al
                                    if c<=w<=d: cands.add(w)
                    best=None
                    for w in cands:
                        L,H=f(w,lo,hi)
                        if anchor=='inf': val=(d-w)+(H-L)-ovl(L,H,w,d)
                        else: val=(w-c)+(H-L)-ovl(L,H,c,w)
                        best=val if best is None else max(best,val)
                    if best< d-c+coef*(hi-lo):   # possibly nontrivial
                        S.Add(mI+float(coef)*mJ<=float(best)); cnt+=1
    S.Maximize(sum(v))
    st=S.Solve()
    val=S.Objective().Value()
    if verbose:
        print('a,b,s',a,b,s,'zones',n,'cons',cnt,'LP max',val,'7/9',7/9)
        for z,var in zip(zones,v):
            if var.solution_value()>1e-9: print('  ',float(z[0]),float(z[1]),round(var.solution_value(),4),'/',round(float(z[1]-z[0]),4))
    return val,n,cnt
if __name__=="__main__":
    a,b,s=sys.argv[1],sys.argv[2],sys.argv[3]
    print(solve(Fr(a),Fr(b),Fr(s),level=int(sys.argv[4]) if len(sys.argv)>4 else 1,verbose=True)[0])
