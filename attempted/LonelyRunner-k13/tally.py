import json,glob,math,os,sys
k=int(sys.argv[1]) if len(sys.argv)>1 else 13
need={13:341.031991-math.log(360360),14:401.9846,15:483.2}[k]
rows={}
for d in sys.argv[2:] or ['runs']:
    for f in glob.glob(os.path.join(d,'k%d_p*.json'%k)):
        if '_old' in f or '_v2' in f: continue
        try: g=json.load(open(f))
        except Exception: continue
        if g.get('status')!='GATE_CLOSED': continue
        p=g['p']; rows.setdefault(p,[]).append((d,g['tgen']+g['tcas']))
mass=sum(math.log(p) for p in rows)
for p in sorted(rows): print(p, ' '.join('%s:%.2fh'%(os.path.basename(os.path.dirname(os.path.abspath(d+'/x'))) if False else d,c/3600) for d,c in rows[p]))
print('closed',len(rows),'mass %.3f need %.3f  remaining %.3f'%(mass,need,need-mass))
