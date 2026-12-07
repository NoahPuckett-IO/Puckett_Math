import json, itertools
def D(A,h):
    W=set(4*a-b for a in A for b in A); return 4*len(A)+sum(a<h for a in A)-sum(w>-h for w in W)
HS=[0,1,2,3,4,5,6,8,10,12,16,1000]
bad=0
for S in range(5,17):
    d=json.load(open('runs_test/enum_S%d.json'%S))
    best={}
    for r in range(0,S):
        for mid in itertools.combinations(range(1,S),r):
            A=[0,*mid,S]; m=len(A)
            for hi,h in enumerate(HS):
                hh=min(h,S+1); v=D(A,hh)
                if v>best.get((m,hi),-10**9): best[(m,hi)]=v
    for m,row in d['maxD'].items():
        for hi,v in enumerate(row):
            if best[(int(m),hi)]!=v: bad+=1; print('MISMATCH',S,m,hi,v,best[(int(m),hi)])
    print(S,'ok' if not bad else 'bad', d['overall_max'], len(d['high_n5plus']), round(d['wall'],1))
