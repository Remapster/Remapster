import re,json
from shapely.geometry import LineString,Polygon,MultiLineString
from shapely.ops import unary_union
s=open('drawing.svg').read()
def pts(d):
    return [ [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,]+(-?[\d.]+)',sub)] for sub in re.split('[Mm]',d) if sub.strip()]
els=re.findall(r'<path[^>]*>',s); W=[];F=[]
for e in els:
    i=re.search(r' id="([^"]*)"',e); d=re.search(r' d="([^"]*)"',e)
    if not i or not d: continue
    i=i[1]
    for q in pts(d[1]):
        if i.startswith(('wall','ledge')) and len(q)>1: W.append(LineString(q+([q[0]] if 'Z' in d[1].upper() else [])))
        if i=='floor-100' and len(q)>2: F.append(Polygon(q).buffer(0))
print(len(W),len(F),re.findall(r' d="([^"]{0,80})',s)[:2])
F.sort(key=lambda p:-p.area); fl=F[0]
for p in F[1:]: fl=fl.symmetric_difference(p)
w=unary_union(W).buffer(5)
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry']; c=g['coordinates']
    l=LineString(c) if g['type']=='LineString' else MultiLineString(c)
    r=l.intersection(fl).difference(w)
    if r.length>3: print(f['properties'],round(r.length,1),[round(x) for x in r.bounds])
