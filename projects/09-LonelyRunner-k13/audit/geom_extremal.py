# Geometry of E (ellipsoid) vs D (zonotope) at the extremal shape of R_13: one fast runner, 12 slow at u=t0.
import numpy as np, itertools
n=13; t0=0.0849
u=np.array([t0]*(n-1)+[1.0]); q=1+2*u-u*u
v=u.copy()
# dual vertices of D (in R^n, restricted to H=v^perp): w_ij=(v_j e_i - v_i e_j)/(v_i+v_j)
def hE(w): return np.sqrt(np.sum(q*w*w))
tight=[];slack=[]
for i,j in itertools.combinations(range(n),2):
    w=np.zeros(n); w[i]=v[j]; w[j]=-v[i]; w/= (v[i]+v[j])
    (tight if (i==n-1 or j==n-1) else slack).append((hE(w),w))
print('tight h_E range',min(h for h,_ in tight),max(h for h,_ in tight))
print('slack h_E max',max(h for h,_ in slack))
W=np.array([w for _,w in tight])
G=W@np.diag(q)@W.T
print('E-polar Gram of tight normals: diag',G[0,0],' offdiag',G[0,1])
# smallest eigenvalue: how far the tight parallelotope is from a cube around E
ev=np.linalg.eigvalsh(G); print('eig range',ev.min(),ev.max())
