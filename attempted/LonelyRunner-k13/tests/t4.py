import sys,time; sys.path.insert(0,'.')
import numpy as np
from lrc import lift_set, lift_set_simple
t=time.time()
w=np.array([[1,2,3,4,5]],dtype=np.int64)
a,_=lift_set(w,1,2,13,6,1000); print('dpll ok',len(a),time.time()-t,flush=True)
b,_=lift_set_simple(w,1,2,13,6,1000); print('simple',len(b),flush=True)
