import json
g=json.load(open('walkable.geojson'))
F=[(f['properties'],f['geometry']['coordinates']) for f in g['features'] if f['properties'].get('kind')=='walkable']
from collections import defaultdict
cell=defaultdict(set)
for p,c in F:
    for r in c:
        for (x0,y0),(x1,y1) in zip(r,r[1:]+r[:1]):
            n=int(max(abs(x1-x0),abs(y1-y0))/.5)+1
            for i in range(n+1):
                cell[(round((x0+(x1-x0)*i/n)),round((y0+(y1-y0)*i/n)))].add(p['piece'])
adj=defaultdict(list)
for k,s in cell.items():
    s=sorted(s)
    for i in range(len(s)):
        for j in range(i): adj[(s[j],s[i])].append(k)
H={p['piece']:(p['level'],p['h']) for p,c in F}
for k,v in sorted(adj.items()):
    xs=[a for a,b in v]; ys=[b for a,b in v]
    if len(v)>2: print(k,H[k[0]],H[k[1]],len(v),(min(xs),min(ys),max(xs),max(ys)))
for p,c in F:
    r=c[0]; print(p['piece'],p['level'],(min(x for x,y in r),min(y for x,y in r),max(x for x,y in r),max(y for x,y in r)))
