import sys,time,random; sys.path.insert(0,'.')
import gate
k,p=int(sys.argv[1]),int(sys.argv[2])
jobs=gate.make_jobs(k,p,2); print('jobs',len(jobs),flush=True)
gate._init(k,p,[2,2,2,2,2])
random.seed(1); sample=random.sample(jobs,min(12,len(jobs)))
G=0;C=0;N=0;R=0
for j in sample:
    r=gate.run_job(j); G+=r['tgen'];C+=r['tcas'];N+=r['nodes'];R+=r['nrows']
    print(j[0],'nodes',r['nodes'],'rows',r['nrows'],'gen %.2f cas %.2f'%(r['tgen'],r['tcas']),'surv',len(r['surv']),flush=True)
print('per job gen %.2f cas %.2f  est total CPU h %.2f'%(G/len(sample),C/len(sample),(G+C)/len(sample)*len(jobs)/3600))
print('nodes/s %.0f'%(N/G))
