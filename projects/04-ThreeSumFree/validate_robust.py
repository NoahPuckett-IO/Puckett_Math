# Validity check for robust2.py: plug the exact parameters of GENUINE 3-sum-free sets (interval unions, normalised
# sup P = 1) into the MILP; it must be feasible (else some constraint is false).
import sys, json, subprocess, os
from fractions import Fraction as Fr
def params(ivs):
    # ivs: list of (a,b) Fractions, signed; returns dict per side
    M=max(max(abs(a),abs(b)) for a,b in ivs)
    sp=max((b for a,b in ivs if b>0),default=Fr(0)); sn=max((-a for a,b in ivs if a<0),default=Fr(0))
    if sn>sp: ivs=[(-b,-a) for a,b in ivs]; sp,sn=sn,sp
    lam=1/sp; ivs=[(a*lam,b*lam) for a,b in ivs]; s=sn*lam
    def side(sg,t):
        segs=sorted([(a,b) if sg>0 else (-b,-a) for a,b in ivs if (a>=0 if sg>0 else b<=0)])
        x0=segs[0][0]; l=(x0+2*t/3)/3
        def meas(lo,hi): return sum(max(Fr(0),min(b,hi)-max(a,lo)) for a,b in segs)
        botsegs=[(a,min(b,l)) for a,b in segs if a<l]
        if not botsegs or x0>t/3: return None
        r=max(b for a,b in botsegs)
        o=[(max(a,2*t/3),b) for a,b in segs if b>2*t/3]
        e1=(o[0][0]-2*t/3) if o else t/3
        hole=lambda lo,hi:(hi-lo)-meas(lo,hi)
        return dict(x0=x0,r=r,e1=e1,ha=hole(2*t/3,3*t/4),hb=hole(3*t/4,8*t/9),hc=hole(8*t/9,t),
                    bot=meas(x0,l),lk=meas(l,t/3),z1=meas(t/3,4*t/9),z2=meas(4*t/9,t/2),z3=meas(t/2,2*t/3))
    return s, side(1,Fr(1)), side(-1,s)
if __name__=="__main__":
    sets=json.load(open(sys.argv[1]))
    for ivs in sets:
        ivs=[(Fr(a),Fr(b)) for a,b in ivs]
        s,P,N=params(ivs)
        if P is None or N is None:
            print('skip (a side has no element <= t/3: covered by Lemma 0)'); continue
        fix={'s':float(s)}
        for nm,d in (('P',P),('N',N)):
            for k,v in d.items(): fix[nm+k]=float(v)
        json.dump(fix,open('fix.json','w'))
        out=subprocess.run([sys.executable,os.environ.get('RMODEL','robust2.py'),'120','0.7777777778'],capture_output=True,text=True,
                           env=dict(os.environ,FIXFILE='fix.json')).stdout
        line=[l for l in out.splitlines() if l.startswith('status')]
        print(ivs[:2],'... s=',float(s),'->',line[0] if line else out[-300:],flush=True)
