import json,re
for m in '456789':
    s=open(f'maps/{m}/decor.svg').read()
    t=re.search(r'<path id="tower[^>]*>',s).group(0); d=re.search(r' d="([^"]*)"',t).group(1)
    pts=[]
    for c,a in re.findall(r'([MLCAZ])([^MLCAZ]*)',d):
        n=[float(x) for x in re.findall(r'-?[\d.]+',a)]
        k={'A':7,'C':6}.get(c,2)
        for i in range(0,len(n)-k+1,k): pts.append((n[i+k-2],n[i+k-1]))
    xs,ys=zip(*pts); print(m,'node bbox',min(xs),max(xs),min(ys),max(ys),'centre',(min(xs)+max(xs))/2,(min(ys)+max(ys))/2,re.search(r'class="[^"]*"',t).group(0),'unreached' in t)
    g=json.load(open(f'maps/{m}/walkable.geojson')); 
    def cross(y0,x0,x1,vert=False):
        out=[]
        def rings(o):
            if isinstance(o,list) and o and isinstance(o[0],list) and o[0] and isinstance(o[0][0],(int,float)): yield o
            elif isinstance(o,list):
                for q in o: yield from rings(q)
        for f in g['features']:
            for r in rings(f['geometry']['coordinates']):
                for p,q in zip(r,r[1:]):
                    if vert: p,q=p[::-1],q[::-1]
                    if (p[1]-y0)*(q[1]-y0)<0:
                        x=p[0]+(y0-p[1])/(q[1]-p[1])*(q[0]-p[0])
                        if x0<x<x1: out.append(round(x,1))
        return sorted(out)
    for y in range(814,882,5): print('  N neck y',y,cross(y,990,1058))
    if m in '6': 
        for x in range(1160,1245,6): print('  E neck x',x,cross(x,1000,1050,True))
    print(json.dumps(g)[:300])
