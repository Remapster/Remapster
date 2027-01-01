import json,re
from shapely.geometry import Polygon,shape,Point
from shapely.ops import unary_union
t=open('out/drawing.svg').read()
def subs(d):
    for s in re.split('(?=M)',d):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
        if len(p)>2: yield p
def layer(f):
    return unary_union([shape(x['geometry']).buffer(0) for x in json.load(open(f))['features']])
W=layer('walkable.geojson');R=layer('reachable.geojson')
fl=None
for m in re.finditer(r'<path [^>]*data-layer="floor-L0"[^>]*>',t):
    i=re.search('id="([^"]*)"',m[0])[1]
    for p in subs(re.search(r' d="([^"]*)"',m[0])[1]):
        q=Polygon(p).buffer(0); fl=q if fl is None else fl.symmetric_difference(q)
for m in re.finditer(r'<path id="(ledge-[^"]*)"[^>]* d="([^"]*Z)"',t):
    q=Polygon(next(subs(m[2]))).buffer(0);a=q.area
    print(m[1],[round(v) for v in q.bounds],'yalm2',round(a/.64),'drawn floor %.2f walk %.2f reach %.2f'%(fl.intersection(q).area/a,W.intersection(q).area/a,R.intersection(q).area/a))
