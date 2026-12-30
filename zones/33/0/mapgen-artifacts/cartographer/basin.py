import json,re
from shapely.geometry import shape,Polygon,LineString
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
def pts(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
    return [tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
W={i:pts('wall-%d'%i) for i in range(30,35)}
ring=W[30]+W[31]+W[32]+W[33]+W[34]
basin=Polygon(ring).buffer(0); print('basin px2',basin.area)
for f in ('walkable.geojson','reachable.geojson'):
    g=json.load(open(f)); print(f,len(g['features']),g['features'][0]['properties'])
    tot=0
    for ft in g['features']:
        a=shape(ft['geometry']).buffer(0).intersection(basin)
        tot+=a.area
        if a.area>40: print('  ',round(a.area),[round(v) for v in a.bounds],{k:v for k,v in ft['properties'].items() if k in('level','height','reached','doubtful','area')})
    print(f,'inside px2',round(tot))
g=json.load(open('stops.geojson'))
from collections import Counter
print(g['features'][0]['properties'])
for x,y in((827,802),(1221,802),(698,1200),(1348,1200),(1024,1440)):
    from shapely.geometry import Point
    b=Point(x,y).buffer(25)
    print((x,y),Counter(str(f['properties'].get('kind'))for f in g['features'] if shape(f['geometry']).intersects(b)))
