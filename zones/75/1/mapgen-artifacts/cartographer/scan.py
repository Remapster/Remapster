import json
from shapely.geometry import shape, LineString, Point
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
P=shape(d['features'][0]['geometry']).buffer(0)
H=[(832,928),(832,990),(832,1056),(832,1120),(896,1056),(896,1120),(768,1184),(768,1248),(832,1184),(960,1248),(960,1312),(1024,928),(1024,992),(1024,1184),(1024,1376),(1024,1440),(1024,1248)]
V=[(864,896),(992,896),(800,1152),(864,1152),(864,1216),(928,1216),(800,1280),(992,1344),(864,1280),(736,1152)]
def scan(x,y,h):
    out=[]
    for d in range(-9,10):
        l=LineString([(x-20,y+d),(x+20,y+d)]) if h else LineString([(x+d,y-20),(x+d,y+20)])
        g=P.intersection(l); w=[round(q.length,1) for q in getattr(g,'geoms',[g])]
        out.append(max(w) if w else 0)
    print((x,y),'H' if h else 'V',out)
for q in H: scan(*q,1)
for q in V: scan(*q,0)
