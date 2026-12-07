import os,re,sys
root='FormalConjectures'
pats=['sufficiently large','for all large','all but finitely many','except (?:possibly )?(?:for )?finitely many',
      'finitely many (?:exceptions|cases|values|remaining)','remaining (?:cases|values|range)','open for (?:small|n ?[<≤]|the)',
      'for (?:all )?n ?(?:>|≥|.geq|.ge) ?[0-9]{2,}','verified (?:for|up to|computationally)','computer[- ]assisted','checked (?:up to|for all)']
rx=[re.compile(p,re.I) for p in pats]
out=[]
for dp,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith('.lean'): continue
        path=os.path.join(dp,f); t=open(path,encoding='utf-8',errors='replace').read()
        for m in re.finditer(r'/--(.*?)-/\s*@\[category research open[^\]]*\]\s*(?:set_option[^\n]*\n\s*)?theorem\s+([\w.\']+)',t,re.S):
            doc=' '.join(m.group(1).split()); name=m.group(2)
            hits=[r.pattern for r in rx if r.search(doc)]
            if hits:
                snip=[doc[max(0,mm.start()-200):mm.end()+200] for r in rx for mm in [r.search(doc)] if mm][:2]
                out.append((dp.split(os.sep)[1] if os.sep in dp else dp.split('/')[1], f, name, hits, snip, doc[:200]))
src={}
for o in out: src[o[0]]=src.get(o[0],0)+1
print('hits by source:',src, 'total',len(out))
with open('C:/Users/noahp/math/fc_threshold_hits.txt','w',encoding='utf-8') as fo:
    for s,f,name,hits,snip,head in sorted(out):
        fo.write(f'#### [{s}] {f} :: {name}\n  {head}\n  ' + '\n  '.join('...'+x+'...' for x in snip) + '\n\n')
