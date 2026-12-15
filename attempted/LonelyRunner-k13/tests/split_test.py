import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import gate_nockpt as G
if __name__ == '__main__':
    p = int(sys.argv[1]); SP1, SP2 = int(sys.argv[2]), int(sys.argv[3])
    res = {}
    for sp in (SP1, SP2):
        t = time.time(); a, o = G.gate(13, p, 4, split=sp, verbose=False); res[sp] = (a, o, time.time() - t)
    a1, o1, t1 = res[SP1]; a2, o2, t2 = res[SP2]
    keys = ['ncanon', 'nrows', 'sizes', 'died', 'persistent_rows', 'persistent_orbits', 'kappa']
    print('identical results:', all(a1[k] == a2[k] for k in keys) and sorted(o1) == sorted(o2))
    print('jobs split1 %d split2 %d | time %.1fs vs %.1fs | nodes %d vs %d' % (a1['jobs'], a2['jobs'], t1, t2, a1['nodes'], a2['nodes']))
