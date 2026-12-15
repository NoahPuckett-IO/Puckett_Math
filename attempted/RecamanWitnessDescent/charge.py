import itertools, sys
from wd import analyze
def first_down_from(u,lev,a,b):   # first j in [a,b) with u_j=lev, u_{j+1}=lev-1
    for j in range(a,b):
        if u[j]==lev and u[j+1]==lev-1: return j
    return None
def last_down_from(u,lev,a,b):
    for j in range(b-1,a-1,-1):
        if u[j]==lev and u[j+1]==lev-1: return j
    return None
RULES={
 'A first down from q-1 after latest witness': lambda u,t,S: first_down_from(u,u[t]-1,max(S),t),
 'B first down from q-1 after earliest witness': lambda u,t,S: first_down_from(u,u[t]-1,min(S),t),
 'C last down from q-1 before t': lambda u,t,S: last_down_from(u,u[t]-1,0,t),
 'D last down from q+1 before t, else A': lambda u,t,S: (last_down_from(u,u[t]+1,0,t) if last_down_from(u,u[t]+1,0,t) is not None else first_down_from(u,u[t]-1,max(S),t)),
 'E last down from q+1 after latest witness, else A': lambda u,t,S: (last_down_from(u,u[t]+1,max(S),t) if last_down_from(u,u[t]+1,max(S),t) is not None else first_down_from(u,u[t]-1,max(S),t)),
 'F step at latest witness if down, else A': lambda u,t,S: (max(S) if u[max(S)+1]==u[max(S)]-1 else first_down_from(u,u[t]-1,max(S),t)),
}
L=int(sys.argv[1])
for name,rule in RULES.items():
    bad=None
    for n in range(1,L+1):
        for w in itertools.product('+-',repeat=n):
            u,W,D=analyze(w); tg={}
            for t,S in W.items():
                j=rule(u,t,S)
                if j is None or j in tg: bad=(''.join(w),t,j,tg.get(j)); break
                tg[j]=t
            if bad: break
        if bad: break
    print(('OK   ' if not bad else 'FAIL ')+name, '' if not bad else bad)
