import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import gate_nockpt as G0
import gate as G1
if __name__ == '__main__':
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 139
    ck = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'runs', 'ckpt_k13_p%d.jsonl' % p)
    if os.path.exists(ck): os.remove(ck)
    t=time.time(); a0,o0=G0.gate(13,p,4,verbose=False); t0=time.time()-t
    t=time.time(); a1,o1=G1.gate(13,p,4,verbose=False); t1=time.time()-t
    t=time.time(); a2,o2=G1.gate(13,p,4,verbose=False); t2=time.time()-t
    keys=['nodes','ncanon','nrows','sizes','died','persistent_rows','persistent_orbits','kappa','jobs']
    print('old vs new   :', all(a0[k]==a1[k] for k in keys) and sorted(o0)==sorted(o1))
    print('new vs resume:', all(a1[k]==a2[k] for k in keys) and sorted(o1)==sorted(o2))
    print('times old %.1fs new %.1fs resume %.1fs  orbits %d nodes %d' % (t0,t1,t2,a0['persistent_orbits'],a0['nodes']))
    os.remove(ck)
