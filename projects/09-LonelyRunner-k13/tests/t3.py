import sys; sys.path.insert(0,'.')
from gate import gate
import json
for k in (5,6,7,8):
    for p in [q for q in range(2*k+3,90) if all(q%d for d in range(2,q))]:
        agg,orb=gate(k,p,8,(2,2,2,2,2),split=1)
        print(k,p,'kappa',agg['kappa'],'rows',agg['nrows'],'died',agg['died'],'persist',agg['persistent_orbits'],agg['orbit_list'][:3],round(agg['wall'],1),flush=True)
