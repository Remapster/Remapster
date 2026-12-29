import json,sys
sys.path.insert(0,'.');import measure as M
d=json.load(open('walkable.geojson'))
tol=float(sys.argv[1]);want=sys.argv[2:]
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
for f in d['features']:
    p=f['properties'];n=str(p['piece']) if 'piece' in p else 'r%s'%p.get('sub_area')
    if n not in want: continue
    g=f['geometry']
    for P in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
        for i,r in enumerate(P):
            r=[tuple(q) for q in r]
            if min(q[0] for q in r)>1026 or area(r)<60: continue
            i0=max(range(len(r)),key=lambda k:r[k][0]); r=r[i0:]+r[1:i0+1] if r[0]==r[-1] else r[i0:]+r[:i0+1]
            import numpy as np; s=[r[k] for k in M.simplify(np.array(r,float),tol)]
            print(n,p.get('kind'),p['h'],'hole' if i else 'outer',round(area(r)),' '.join('%d,%d'%(round(x),round(y)) for x,y in s if x<=1030))
