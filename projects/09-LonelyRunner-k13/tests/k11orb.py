import sys,time,json,collections; sys.path.insert(0,'.')
from gate import gate
from final import final_orbit, try_route
k,p=13,int(sys.argv[1])
if __name__=='__main__':
    agg,orbits=gate(k,p,int(sys.argv[2]) if len(sys.argv)>2 else 4,verbose=False)
    reps=sorted(orbits)
    print('rows',agg['nrows'],'sizes',agg['sizes'],'persist',len(reps),'gen %.0f cas %.0f'%(agg['tgen'],agg['tcas']),flush=True)
    json.dump([list(r) for r in reps],open('runs/orbits_k13_p%d.json'%p,'w'))
    dup=sum(1 for r in reps if len(set(r))<k)
    print('orbits with repeated class:',dup,flush=True)
    for r in reps[:5]+reps[len(reps)//2:len(reps)//2+3]:
        t=time.time(); f=final_orbit(k,p,r); print(r, f.get('route'), f['sizes'], f['unresolved'], '%.1fs'%(time.time()-t), flush=True)
    