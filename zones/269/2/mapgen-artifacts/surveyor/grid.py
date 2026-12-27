import subprocess,re,json
pts=[(u,v) for v in range(186,311,2) for u in range(162,336,2)]
import os
G={}
for i in range(0,len(pts),900):
    a=[str(x) for p in pts[i:i+900] for x in p]
    r=subprocess.run(['./mg','extract','probe','269/2','--trim','caves','--at']+a,capture_output=True,text=True)
    cur=None
    for l in open('scratch/probe.txt'):
        m=re.match(r'probe .* at \((\S+), (\S+)\)',l)
        if m: cur=(float(m[1]),float(m[2])); G[cur]={'f':[], 's':[]}; continue
        if '| unreached |' in l and cur: G[cur]['f'].append(float(l.split('|')[2]))
        m=re.match(r'\s+(-?[\d.]+) \| (\S+) (\S+) \|',l)
        if m and cur: G[cur]['s'].append((float(m[1]),m[3]))
json.dump([[k[0],k[1],v['f'],v['s']] for k,v in G.items()],open('scratch/grid.json','w'))
print(len(G), sum(1 for v in G.values() if v['f']))
