import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
def path(d):
    out=None
    for s in re.findall(r'M([^MZ]*)Z',d):
        p=Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)]).buffer(0)
        out=p if out is None else out.symmetric_difference(p)
    return out
t=open('drawing.svg').read()
fl=unary_union([path(re.search(r'id="floor-%d"[^>]*? d="([^"]*)"'%i,t).group(1)) for i in (1,2,3)])
R=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features']])
print('drawn',fl.area,'reach',R.area,'drawn not reach',fl.difference(R).area,'reach not drawn',R.difference(fl).area)
def parts(g,n,w):
    g=g.buffer(-w).buffer(w)
    ps=sorted(getattr(g,'geoms',[g]),key=lambda p:-p.area)[:n]
    for p in ps: print('  ',round(p.area),[round(v) for v in p.bounds])
print('reach not drawn, wider than 3px');parts(R.difference(fl),15,1.5)
print('drawn not reach, wider than 5px');parts(fl.difference(R),15,2.5)
