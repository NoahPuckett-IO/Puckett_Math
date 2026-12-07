import sys,time,random; sys.path.insert(0,'.')
import gate
k,p,ns=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
t=time.time(); jobs=gate.make_jobs(k,p,1); print('jobs',len(jobs),'make %.1fs'%(time.time()-t),flush=True)
gate._init(k,p,[2,2,2,2,2])
random.seed(7); sample=random.sample(jobs,min(ns,len(jobs)))
G=0;C=0;N=0;R=0
for j in sample:
    r=gate.run_job(j); G+=r['tgen'];C+=r['tcas'];N+=r['nodes'];R+=r['nrows']
    print('c2',j[0],'pre',j[1],'nodes',r['nodes'],'rows',r['nrows'],'sizes',r['sizes'],'gen %.2f cas %.2f'%(r['tgen'],r['tcas']),'surv',len(r['surv']),flush=True)
print('est total CPU h %.2f (gen %.2f)'%((G+C)/len(sample)*len(jobs)/3600, G/len(sample)*len(jobs)/3600))
