import json,math,subprocess,numpy as np
from shapely.geometry import shape,Polygon,box
from shapely import affinity
from scipy.optimize import minimize
P0=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features'] if f['properties'].get('piece')==0][0]
H=[]
def rect(cx,cy,t): return affinity.translate(affinity.rotate(box(-8,-4.75,8,4.75),t,origin=(0,0)),cx,cy)
def fit(q,c0,ts):
    best=None
    for t in ts:
        for dx in np.arange(-2.5,3,.5):
            for dy in np.arange(-2.5,3,.5):
                a=rect(c0[0]+dx,c0[1]+dy,t).intersection(q).area
                if best is None or a>best[0]: best=(a,c0[0]+dx,c0[1]+dy,t)
    return best
for r in P0.interiors:
    q=Polygon(r)
    if not 40<q.area/2.56<160: continue
    if q.area/2.56>100:
        for c,t in ((((884.5,1189.5),68),((872.5,1199),32)) if q.centroid.y<1210 else (((806,1229),52),((809.5,1249),88))):
            H.append(fit(q,c,range(t-12,t+13,3)))
    else: H.append(fit(q,q.centroid.coords[0],range(0,180,5)))
new=[]
for a,x,y,t in sorted(H,key=lambda h:(h[2]>1000,h[1])):
    c=[tuple(map(round,p)) for p in list(rect(x,y,t).exterior.coords)[:4]]
    g='east' if x>1300 else 'north-west' if y<1000 else 'south-west'
    print(g,round(x),round(y),t,round(a),c)
    new.append((g,'rm-s-wall_built','M'+' L'.join('%d,%d'%p for p in c)+' Z'))
new.append(('south-west','rm-s-wall_built','M779,1110 L783,1121 L783,1132'))
print(len(new)-1,'huts')
for g,k,d in new:
    o=subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="auto" class="{k}" data-layer="walls" d="{d}"/>'],capture_output=True,text=True); print((o.stdout+o.stderr).strip()[:160])
