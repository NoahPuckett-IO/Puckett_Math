import sys,time; sys.path.insert(0,'.')
from lrc import all_minimal_covers
from collections import Counter
for k,p in [(9,79),(9,101),(10,101),(10,127),(11,127),(11,149),(12,149),(13,149)]:
    t=time.time(); res,nodes=all_minimal_covers(k,p)
    print(k,p,'covers',len(res),'sizes',sorted(Counter(len(c) for c in res).items()),'nodes',nodes,'nodes/cover %.0f'%(nodes/max(1,len(res))),'t %.1f'%(time.time()-t),flush=True)
