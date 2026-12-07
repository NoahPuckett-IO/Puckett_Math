# Witness-descent (Chardine 2612.03291, Conj 7.3): for a walk u_0..u_N (steps ±1), an up-step at time t (u_{t+1}=u_t+1)
# is witnessed by s<t if u_t = u_s+1 and sum_{i=s}^{t-1} (u_i - u_s) = -1.  Claim: #witnessed up-steps W <= #down-steps D.
import itertools, sys
def walk(w):
    u=[0]
    for c in w: u.append(u[-1]+(1 if c=='+' else -1))
    return u
def witnesses(u,t):
    q=u[t]; out=[]
    acc=0
    # scan s from t-1 down to 0, maintaining sum_{i=s}^{t-1} u_i
    S=0
    for s in range(t-1,-1,-1):
        S+=u[s]
        if u[s]==q-1 and S-(t-s)*u[s]==-1: out.append(s)
    return out
def analyze(w):
    u=walk(w); N=len(w)
    ups=[t for t in range(N) if u[t+1]==u[t]+1]; downs=[t for t in range(N) if u[t+1]==u[t]-1]
    W={t:witnesses(u,t) for t in ups}; W={t:s for t,s in W.items() if s}
    return u,W,downs
if __name__=='__main__':
    L=int(sys.argv[1]); worst=0
    for n in range(1,L+1):
        for w in itertools.product('+-',repeat=n):
            u,W,D=analyze(w)
            if len(W)-len(D)>worst: worst=len(W)-len(D); print('violation',''.join(w))
    print('max W-D up to length',L,':',worst)
