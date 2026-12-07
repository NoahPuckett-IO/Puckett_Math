import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if __name__ == '__main__':
    p = int(sys.argv[1]); sp = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    import gate_nockpt as G0
    t = time.time(); a0, o0 = G0.gate(13, p, 6, split=sp, verbose=False); t0 = time.time() - t
    os.environ['LRC_PACK'] = '1'
    import gate as G1
    ck = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'runs', 'ckpt_k13_p%d.jsonl' % p)
    if os.path.exists(ck): os.remove(ck)
    t = time.time(); a1, o1 = G1.gate(13, p, 6, split=sp, verbose=False); t1 = time.time() - t
    os.remove(ck)
    keys = ['ncanon', 'nrows', 'sizes', 'died', 'persistent_rows', 'persistent_orbits', 'kappa']
    print('identical:', all(a0[k] == a1[k] for k in keys) and sorted(o0) == sorted(o1))
    print('time ref %.1fs  pack %.1fs  speedup %.2fx | nodes %d -> %d' % (t0, t1, t0 / t1, a0['nodes'], a1['nodes']))
